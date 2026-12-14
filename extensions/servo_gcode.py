#!/usr/bin/env python3
"""
MI GRBL Servo pen-plotter G-code generator for Inkscape 1.x (tested target: 1.4.x)

Rewrite of the old Inkscape 0.48 "servo.py" (Gcodetools/laser fork).
Produces the same style of G-code:

    M5                      <- pen up at start
    G90 / G21               <- absolute, millimetres
    G1 F<travel>
    G1 X.. Y..              <- travel to start of path
    M3 S90 / G4 P1          <- pen down (servo command) + delay
    G1 F<draw>
    G1 X.. Y.. ...          <- draw
    M5 / G4 P1              <- pen up + delay
    G1 F<travel>
    ...
    G1 X0 Y0                <- go home

Curves are flattened into short straight segments (G1) instead of arcs.
"""
import math
import os
import re

import inkex # type: ignore

# --------------------------------------------------------------------------
# Pure helpers (no Inkscape dependency, easy to test)
# --------------------------------------------------------------------------

def flatten_cubic(p0, p1, p2, p3, tol, out, depth=0):
    """Append points approximating a cubic bezier (excluding p0, including p3)."""
    # distance of control points from chord p0-p3
    dx, dy = p3[0] - p0[0], p3[1] - p0[1]
    d = math.hypot(dx, dy)
    if d < 1e-12:
        d1 = math.hypot(p1[0] - p0[0], p1[1] - p0[1])
        d2 = math.hypot(p2[0] - p0[0], p2[1] - p0[1])
    else:
        d1 = abs((p1[0] - p0[0]) * dy - (p1[1] - p0[1]) * dx) / d
        d2 = abs((p2[0] - p0[0]) * dy - (p2[1] - p0[1]) * dx) / d
    if depth >= 12 or max(d1, d2) <= tol:
        out.append(p3)
        return
    # de Casteljau split at t = 0.5
    m01 = ((p0[0] + p1[0]) / 2, (p0[1] + p1[1]) / 2)
    m12 = ((p1[0] + p2[0]) / 2, (p1[1] + p2[1]) / 2)
    m23 = ((p2[0] + p3[0]) / 2, (p2[1] + p3[1]) / 2)
    a = ((m01[0] + m12[0]) / 2, (m01[1] + m12[1]) / 2)
    b = ((m12[0] + m23[0]) / 2, (m12[1] + m23[1]) / 2)
    mid = ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2)
    flatten_cubic(p0, m01, a, mid, tol, out, depth + 1)
    flatten_cubic(mid, b, m23, p3, tol, out, depth + 1)


def flatten_subpath(sub, tol):
    """sub = CubicSuperPath subpath: list of [handle_in, point, handle_out]."""
    pts = [tuple(sub[0][1])]
    for i in range(1, len(sub)):
        p0 = tuple(sub[i - 1][1])
        p1 = tuple(sub[i - 1][2])
        p2 = tuple(sub[i][0])
        p3 = tuple(sub[i][1])
        flatten_cubic(p0, p1, p2, p3, tol, pts)
    return pts


def fmt(v):
    s = ("%.4f" % round(v, 4)).rstrip("0").rstrip(".")
    return "0" if s in ("", "-0") else s


def build_gcode(polylines, o):
    """polylines: list of [(x_mm, y_mm), ...]; o: dict of options."""
    g = []
    g.append(o["pen_up_cmd"])
    g.append("G90")
    g.append("G21")
    g.append("G1 F%d" % o["travel_speed"])
    delay = fmt(o["delay"])
    for pl in polylines:
        if len(pl) < 2:
            continue
        g.append("G1 X%s Y%s" % (fmt(pl[0][0]), fmt(pl[0][1])))
        g.append("%s S%d" % (o["pen_down_cmd"], o["angle"]))
        g.append("G4 P%s" % delay)
        g.append("G1 F%d" % o["draw_speed"])
        last = pl[0]
        for p in pl[1:]:
            if abs(p[0] - last[0]) < 1e-4 and abs(p[1] - last[1]) < 1e-4:
                continue
            g.append("G1 X%s Y%s" % (fmt(p[0]), fmt(p[1])))
            last = p
        g.append(o["pen_up_cmd"])
        g.append("G4 P%s" % delay)
        g.append("G1 F%d" % o["travel_speed"])
    g.append("G1 X0 Y0")
    return "\n".join(g) + "\n"


def numbered_name(directory, filename):
    """servo.gcode -> servo_0001.gcode, servo_0002.gcode, ... (like the old script)"""
    name, ext = os.path.splitext(filename)
    pat = re.compile(r"^%s_0*(\d+)%s$" % (re.escape(name), re.escape(ext)))
    max_n = 0
    for s in os.listdir(directory):
        m = pat.match(s)
        if m:
            max_n = max(max_n, int(m.group(1)))
    return "%s_%04d%s" % (name, max_n + 1, ext)


# --------------------------------------------------------------------------
# Inkscape extension
# --------------------------------------------------------------------------

SHAPES = (inkex.PathElement, inkex.Rectangle, inkex.Circle, inkex.Ellipse,
          inkex.Line, inkex.Polyline, inkex.Polygon)


class ServoGcode(inkex.EffectExtension):

    def add_arguments(self, pars):
        pars.add_argument("--tab", type=str, default="splash")
        pars.add_argument("--pen_down_cmd", type=str, default="M3")
        pars.add_argument("--pen_up_cmd", type=str, default="M5")
        pars.add_argument("--travel_speed", type=int, default=1000)
        pars.add_argument("--draw_speed", type=int, default=500)
        pars.add_argument("--angle", type=int, default=90)
        pars.add_argument("--delay", type=float, default=1.0)
        pars.add_argument("--smoothness", type=float, default=0.05)
        pars.add_argument("--flip_y", type=inkex.Boolean, default=True)
        pars.add_argument("--directory", type=str, default="")
        pars.add_argument("--filename", type=str, default="servo.gcode")
        pars.add_argument("--add_suffix", type=inkex.Boolean, default=True)

    def _collect(self):
        """Selected shapes (and shapes inside selected groups); whole doc if nothing selected."""
        roots = list(self.svg.selection.values()) or [self.svg]
        seen, out = set(), []
        for r in roots:
            for n in r.iter():
                if isinstance(n, SHAPES) and n.get_id() not in seen:
                    seen.add(n.get_id())
                    out.append(n)
        return out

    def effect(self):
        o = vars(self.options)
        directory = os.path.expanduser(self.options.directory.strip() or "/home/lorddsp3/Documents")
        if not os.path.isdir(directory):
            raise inkex.AbortExtension("Directory does not exist:\n%s" % directory)

        # user units per millimetre, and page box (handles viewBox scaling)
        upmm = self.svg.unittouu("1mm")
        vb = self.svg.get_viewbox()
        y_bottom = vb[1] + vb[3]
        tol = max(self.options.smoothness, 0.001) * upmm

        polylines = []
        for node in self._collect():
            try:
                path = node.path.transform(node.composed_transform())
                csp = path.to_superpath()
            except Exception:
                continue
            for sub in csp:
                if len(sub) < 2:
                    continue
                pts = flatten_subpath(sub, tol)
                if self.options.flip_y:
                    pl = [(x / upmm, (y_bottom - y) / upmm) for x, y in pts]
                else:
                    pl = [(x / upmm, (y - vb[1]) / upmm) for x, y in pts]
                polylines.append(pl)

        if not polylines:
            raise inkex.AbortExtension(
                "No paths found. Select your drawing and use Path > Object to Path "
                "(Shift+Ctrl+C) for text, then try again.")

        gcode = build_gcode(polylines, o)

        name = self.options.filename.strip() or "servo.gcode"
        if self.options.add_suffix:
            name = numbered_name(directory, name)
        full = os.path.join(directory, name)
        try:
            with open(full, "w", newline="\n") as f:
                f.write(gcode)
        except OSError as e:
            raise inkex.AbortExtension("Cannot write file:\n%s\n%s" % (full, e))
        # SEND POPUP THAT FILE IS SAVED 
        self.msg("Saved %d path(s) to:\n%s" % (len(polylines), full))


if __name__ == "__main__":
    ServoGcode().run()
