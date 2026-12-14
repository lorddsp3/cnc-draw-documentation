#!/usr/bin/env python3
import os
import tempfile
import shutil
import subprocess
import math
import inkex # type: ignore

try:
    import png
except ImportError:
    inkex.errormsg("The 'png' (pypng) module is missing. Install it with: pip3 install pypng, "
                   "or replace the old Python 2 png.py in the extension folder with the Python 3 version.")
    raise


def str2bool(s):
    return str(s).lower() in ('true', '1', 'yes')


def saw(x):
    # Symmetric triangle wave with period 4, varying between -1 and 1
    x = math.fmod(x, 4.0)
    x = math.fabs(x)
    if x > 2.0:
        y = 3 - x
    else:
        y = x - 1
    return y


def square(x):
    # Square wave with period 4, varying between -1 and 1
    x = math.fmod(x, 4.0)
    if 1.0 < x < 3.0:
        y = 1.0
    else:
        y = -1.0
    return y


class LineShading(inkex.EffectExtension):

    def add_arguments(self, pars):
        pars.add_argument('-p', '--palette', type=str, default='', help='Choose the colors...')
        pars.add_argument('--waveform', type=str, default='sin', help='Select the shape of the curve')
        pars.add_argument('--num_lines', type=int, default=50, help='Number of lines')
        pars.add_argument('--min_period', type=float, default=1.0,
                          help='Minimum period (corresponds to black pixels)')
        pars.add_argument('--max_period', type=float, default=4.0,
                          help='Maximum period (corresponds to white pixels)')
        pars.add_argument('--min_amplitude', type=float, default=0.0,
                          help='Minimum amplitude (corresponds to white pixels)')
        pars.add_argument('--max_amplitude', type=float, default=1.0,
                          help='Maximum amplitude (corresponds to black pixels)')
        pars.add_argument('--gamma', type=float, default=1.0, help='Gamma')
        pars.add_argument('--line_width', type=float, default=0.5, help='Line width')
        pars.add_argument('--units', type=str, default='mm', help='Units for line thickness')
        pars.add_argument('--remove', type=str2bool, default=False,
                          help='If True, source image is removed')
        pars.add_argument('--active-tab', type=str, default='', help='The selected UI-tab when OK was pressed')

    def drawfunction(self, image_w, image_h, file):
        with open(file, 'rb') as f:
            reader = png.Reader(file=f)
            w, h, pixels, metadata = reader.read_flat()
        matrice = [[1.0 for i in range(w)] for j in range(h)]
        gumma = self.options.gamma
        if metadata['alpha']:
            n = 4
        else:
            n = 3
        # RGB convert to grayscale 0.21R + 0.72G + 0.07B
        for y in range(h):
            for x in range(w):
                pixel_pos = (x + y * w) * n
                p = 1.0 - (pixels[pixel_pos] * 0.21 + pixels[(pixel_pos + 1)] * 0.72 +
                           pixels[(pixel_pos + 2)] * 0.07) / 255.0
                matrice[y][x] = math.pow(p, 1.0 / gumma)

        points = []
        step_y = image_h / h
        step_x = image_w / (w - 1)
        min_amplitude = self.options.min_amplitude * step_y / 2
        max_amplitude = self.options.max_amplitude * step_y / 2
        min_period = self.options.min_period * step_y
        max_period = self.options.max_period * step_y

        # Sinusoidal wave (optimized)
        if self.options.waveform == 'sin':
            for y in range(h):
                pi = math.pi
                phase = 0.0
                coord_x = 0.0
                amplitude = 0.0
                n_step = 0
                x0 = 0.0
                y0 = math.sin(phase) * (min_amplitude + (max_amplitude - min_amplitude) * matrice[y][0]) + (y + 0.5) * step_y
                points.append([' M ', [x0, y0]])
                for x in range(w):
                    period = min_period + (max_period - min_period) * (1 - matrice[y][x])
                    d_phase = 2.0 * pi / period * step_x
                    # calculate y
                    if phase > 2.0 * pi:
                        if n_step > 0:
                            x3 = coord_x
                            y3 = -amplitude / n_step + (y + 0.5) * step_y
                            x2 = x3 - (x3 - x0) * 0.32
                            y2 = y3
                            x1 = x0 + (x3 - x0) * 0.34
                            y1 = y0
                            x0 = x3
                            y0 = y3
                            points.append([' C ', [x1, y1, x2, y2, x3, y3]])
                            n_step = 0
                            amplitude = 0
                    elif phase < pi < (phase + d_phase):
                        if n_step > 0:
                            x3 = coord_x
                            y3 = amplitude / n_step + (y + 0.5) * step_y
                            x2 = x3 - (x3 - x0) * 0.34
                            y2 = y3
                            x1 = x0 + (x3 - x0) * 0.32
                            y1 = y0
                            x0 = x3
                            y0 = y3
                            points.append([' C ', [x1, y1, x2, y2, x3, y3]])
                            n_step = 0
                            amplitude = 0
                    phase = math.fmod(phase, 2.0 * pi)
                    # calculate x
                    if phase < 0.5 * pi < (phase + d_phase):
                        coord_x = (x - (phase - 0.5 * pi) / d_phase) * step_x
                    elif phase < 1.5 * pi < (phase + d_phase):
                        coord_x = (x - (phase - 1.5 * pi) / d_phase) * step_x
                    phase += d_phase
                    amplitude += (min_amplitude + (max_amplitude - min_amplitude) * matrice[y][x])
                    n_step += 1
                # add last point
                if n_step > 0:
                    phase = math.fmod(phase, 2.0 * pi)
                    if (0 < phase < 0.5 * pi) or (pi < phase < 1.5 * pi):
                        x3 = (w - 1) * step_x
                        y3 = amplitude * math.sin(phase) / n_step + (y + 0.5) * step_y
                        x2 = x3
                        y2 = y3
                        x1 = x0 + (x3 - x0) * 0.33
                        y1 = y0
                        points.append([' C ', [x1, y1, x2, y2, x3, y3]])
                    else:
                        if coord_x > (w - 1) * step_x:
                            coord_x = (w - 1) * step_x
                        x3 = coord_x
                        y3 = math.copysign(amplitude, math.sin(phase)) / n_step + (y + 0.5) * step_y
                        x2 = x3 - (x3 - x0) * 0.32
                        y2 = y3
                        x1 = x0 + (x3 - x0) * 0.34
                        y1 = y0
                        points.append([' C ', [x1, y1, x2, y2, x3, y3]])
                        if coord_x < (w - 1) * step_x:
                            x0 = x3
                            y0 = y3
                            x3 = (w - 1) * step_x
                            y3 = amplitude * math.sin(phase) / n_step + (y + 0.5) * step_y
                            x2 = x3
                            y2 = y3
                            x1 = x0 + (x3 - x0) * 0.33
                            y1 = y0
                            points.append([' C ', [x1, y1, x2, y2, x3, y3]])

        # Sinusoidal wave (Brute-force)
        elif self.options.waveform == 'sin_b':
            pi2 = math.pi * 2.0
            for y in range(h):
                phase = - pi2 / 4.0
                for x in range(w):
                    period = min_period + (max_period - min_period) * (1 - matrice[y][x])
                    amplitude = min_amplitude + (max_amplitude - min_amplitude) * matrice[y][x]
                    phase += pi2 * step_x / period
                    phase = math.fmod(phase, pi2)
                    if x == 0:
                        points.append([' M ', [x * step_x, amplitude * math.sin(phase) + (y + 0.5) * step_y]])
                    else:
                        points.append([' L ', [x * step_x, amplitude * math.sin(phase) + (y + 0.5) * step_y]])

        # Saw wave
        elif self.options.waveform == 'saw':
            for y in range(h):
                phase = 0.0
                coord_x = 0.0
                amplitude = 0.0
                n_step = 0.0
                for x in range(w):
                    period = min_period + (max_period - min_period) * (1 - matrice[y][x])
                    d_phase = 4.0 / period * step_x
                    if phase > 4.0:
                        coord_x = (x - (phase - 4.0) / d_phase) * step_x
                    elif phase < 2.0 < (phase + d_phase):
                        coord_x = (x - (phase - 2.0) / d_phase) * step_x
                    phase = math.fmod(phase, 4.0)
                    if (phase < 1.0 < (phase + d_phase)) or (phase < 3.0 < (phase + d_phase)):
                        if n_step > 0:
                            if coord_x == 0.0:
                                points.append([' M ', [coord_x, amplitude * square(phase - 1.0) / n_step + (y + 0.5) * step_y]])
                            else:
                                points.append([' L ', [coord_x, amplitude * square(phase - 1.0) / n_step + (y + 0.5) * step_y]])
                            n_step = 0
                            amplitude = 0
                    phase += d_phase
                    n_step += 1.0
                    amplitude += (min_amplitude + (max_amplitude - min_amplitude) * matrice[y][x])
                if n_step > 0:
                    points.append([' L ', [(w - 1) * step_x, amplitude * saw(phase - 1.0) / n_step + (y + 0.5) * step_y]])

        # Square wave
        else:
            for y in range(h):
                phase = 0.0
                coord_x = 0.0
                amplitude = 0.0
                n_step = 0
                for x in range(w):
                    period = min_period + (max_period - min_period) * (1 - matrice[y][x])
                    d_phase = 4.0 / period * step_x
                    if phase > 4.0:
                        coord_x = (x - (phase - 4.0) / d_phase) * step_x
                    elif phase < 2.0 < (phase + d_phase):
                        coord_x = (x - (phase - 2.0) / d_phase) * step_x
                    phase = math.fmod(phase, 4.0)
                    if phase < 1.0 < (phase + d_phase):
                        if n_step > 0:
                            if coord_x == 0.0:
                                points.append([' M ', [coord_x, amplitude / n_step + (y + 0.5) * step_y]])
                            else:
                                points.append([' L ', [coord_x, -amplitude / n_step + (y + 0.5) * step_y]])
                                points.append([' L ', [coord_x, amplitude / n_step + (y + 0.5) * step_y]])
                            n_step = 0
                            amplitude = 0
                    elif phase < 3.0 < (phase + d_phase):
                        if n_step > 0:
                            if coord_x == 0.0:
                                points.append([' M ', [coord_x, -amplitude / n_step + (y + 0.5) * step_y]])
                            else:
                                points.append([' L ', [coord_x, amplitude / n_step + (y + 0.5) * step_y]])
                                points.append([' L ', [coord_x, -amplitude / n_step + (y + 0.5) * step_y]])
                            n_step = 0
                            amplitude = 0
                    phase += d_phase
                    n_step += 1
                    amplitude += (min_amplitude + (max_amplitude - min_amplitude) * matrice[y][x])
                if n_step > 0:
                    if 3.0 > phase > 1.0:
                        points.append([' L ', [(w - 1) * step_x, amplitude / n_step + (y + 0.5) * step_y]])
                    else:
                        points.append([' L ', [(w - 1) * step_x, -amplitude / n_step + (y + 0.5) * step_y]])
        return points

    @staticmethod
    def format_path(points):
        # points is a list of [' M '|' L '|' C ', [numbers...]]
        parts = []
        for cmd, coords in points:
            parts.append(cmd.strip() + ' ' + ' '.join('%.4f' % c for c in coords))
        return ' '.join(parts)

    def draw_path(self, node, file):
        newpath = inkex.PathElement()
        line_width = self.options.line_width
        units = self.options.units
        stroke_w = self.svg.unittouu(str(line_width) + units)
        style = {'stroke': '#000000', 'fill': 'none', 'stroke-linejoin': 'round',
                 'stroke-linecap': 'round', 'stroke-width': str(stroke_w)}
        newpath.set('style', ';'.join('%s:%s' % kv for kv in style.items()))
        x = node.get('x', '0')
        y = node.get('y', '0')
        newpath.set('transform', 'translate(' + x + ',' + y + ')')
        image_w = float(node.get('width'))
        image_h = float(node.get('height'))
        newpath.set('d', self.format_path(self.drawfunction(image_w, image_h, file)))
        newpath.set(inkex.addNS('label', 'inkscape'), 'Line_Shading')
        node.getparent().append(newpath)

    def export_png(self, node, file):
        image_w = float(node.get('width'))
        image_h = float(node.get('height'))
        min_period = self.options.min_period
        max_period = self.options.max_period
        point_per_min_period = 8.0
        current_file = self.options.input_file
        h_png = float(self.options.num_lines)
        if min_period < max_period:
            w_png = round(point_per_min_period * image_w * h_png / min_period / image_h)
        else:
            w_png = round(point_per_min_period * image_w * h_png / max_period / image_h)
        node_id = node.get('id')
        exe = os.environ.get('INKSCAPE_COMMAND', 'inkscape')
        cmd = [exe, current_file,
               "--export-type=png",
               "--export-filename=" + file,
               "--export-width=" + str(int(w_png)),
               "--export-height=" + str(int(h_png)),
               "--export-background=rgb(255, 255, 255)",
               "--export-background-opacity=255",
               "--export-id=" + node_id]
        proc = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
        if proc.returncode != 0 or not os.path.exists(file):
            raise inkex.AbortExtension("PNG export failed:\n" + proc.stderr.decode(errors='replace'))

    def effect(self):
        for node in self.svg.selected.values():
            if node.tag == inkex.addNS('image', 'svg'):
                tmp_dir = tempfile.mkdtemp()
                try:
                    png_temp_file = os.path.join(tmp_dir, "LineShading.png")
                    self.export_png(node, png_temp_file)
                    self.draw_path(node, png_temp_file)
                finally:
                    shutil.rmtree(tmp_dir, ignore_errors=True)
                if self.options.remove:
                    node.getparent().remove(node)
                return
        inkex.errormsg("Please select an image")


if __name__ == '__main__':
    LineShading().run()