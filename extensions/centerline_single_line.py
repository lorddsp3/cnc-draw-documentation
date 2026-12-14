#!/usr/bin/env python
"""
Centerline (single line) - Inkscape 1.x extension

Converts filled shapes (e.g. from Trace Bitmap) into single-line centerline
paths so that G-code is generated once per stroke instead of twice
(once for each outline edge).

Steps:
  1. Flatten selected shapes to polygons
  2. Rasterize them (even-odd fill) into a binary grid
  3. Thin the grid to a 1-pixel skeleton (Zhang-Suen)
  4. Trace the skeleton into polylines, prune spurs, simplify
  5. Write the polylines back as stroke-only <path> elements

Requires: numpy (bundled with Inkscape 1.x on Windows/macOS).
"""
import sys

try:
    import numpy as np
except ImportError:
    np = None

import inkex
from inkex import Transform, PathElement

SHAPE_TYPES = tuple(
    getattr(inkex, n)
    for n in ("PathElement", "Rectangle", "Circle", "Ellipse", "Polygon", "Polyline")
    if hasattr(inkex, n)
)


# ----------------------------------------------------------------------------
# Geometry helpers
# ----------------------------------------------------------------------------
def flatten_superpath(csp, steps=10):
    """Flatten a CubicSuperPath into a list of polygons (lists of (x, y))."""
    polys = []
    for sub in csp:
        pts = []
        for i in range(len(sub) - 1):
            p0 = sub[i][1]
            c1 = sub[i][2]
            c2 = sub[i + 1][0]
            p1 = sub[i + 1][1]
            is_line = (c1 == p0 and c2 == p1)
            n = 1 if is_line else steps
            for k in range(n):
                t = k / float(n)
                mt = 1.0 - t
                x = (mt ** 3 * p0[0] + 3 * mt * mt * t * c1[0]
                     + 3 * mt * t * t * c2[0] + t ** 3 * p1[0])
                y = (mt ** 3 * p0[1] + 3 * mt * mt * t * c1[1]
                     + 3 * mt * t * t * c2[1] + t ** 3 * p1[1])
                pts.append((x, y))
        if sub:
            pts.append((sub[-1][1][0], sub[-1][1][1]))
        if len(pts) >= 3:
            polys.append(pts)
    return polys


def rdp(points, eps):
    """Iterative Ramer-Douglas-Peucker simplification."""
    n = len(points)
    if n < 3 or eps <= 0:
        return points
    keep = [False] * n
    keep[0] = keep[-1] = True
    stack = [(0, n - 1)]
    while stack:
        a, b = stack.pop()
        ax, ay = points[a]
        bx, by = points[b]
        dx, dy = bx - ax, by - ay
        denom = (dx * dx + dy * dy) ** 0.5
        dmax, idx = -1.0, -1
        for i in range(a + 1, b):
            px, py = points[i]
            if denom == 0:
                d = ((px - ax) ** 2 + (py - ay) ** 2) ** 0.5
            else:
                d = abs(dy * px - dx * py + bx * ay - by * ax) / denom
            if d > dmax:
                dmax, idx = d, i
        if dmax > eps and idx != -1:
            keep[idx] = True
            stack.append((a, idx))
            stack.append((idx, b))
    return [p for p, k in zip(points, keep) if k]


# ----------------------------------------------------------------------------
# Raster + thinning
# ----------------------------------------------------------------------------
def rasterize(polys, width, height):
    """Even-odd scanline fill of polygons (already in pixel coordinates)."""
    edges = []
    for poly in polys:
        m = len(poly)
        for i in range(m):
            x0, y0 = poly[i]
            x1, y1 = poly[(i + 1) % m]
            if y0 != y1:
                edges.append((x0, y0, x1, y1))
    img = np.zeros((height, width), dtype=np.uint8)
    if not edges:
        return img
    e = np.array(edges, dtype=float)
    x0, y0, x1, y1 = e[:, 0], e[:, 1], e[:, 2], e[:, 3]
    ymin = np.minimum(y0, y1)
    ymax = np.maximum(y0, y1)
    slope = (x1 - x0) / (y1 - y0)
    for row in range(height):
        yc = row + 0.5
        sel = (ymin <= yc) & (yc < ymax)
        if not sel.any():
            continue
        xs = x0[sel] + (yc - y0[sel]) * slope[sel]
        xs.sort()
        if len(xs) % 2:
            xs = xs[:-1]
        idx = np.clip(np.ceil(xs - 0.5).astype(int), 0, width)
        diff = np.zeros(width + 1, dtype=np.int32)
        signs = np.ones(len(idx), dtype=np.int32)
        signs[1::2] = -1
        np.add.at(diff, idx, signs)
        img[row] = (np.cumsum(diff)[:width] > 0)
    return img


def zhang_suen(img):
    """Vectorised Zhang-Suen thinning. img: 2D uint8 of 0/1."""
    img = img.astype(np.int16)
    changed = True
    while changed:
        changed = False
        for step in (0, 1):
            P = np.pad(img, 1)
            p2 = P[:-2, 1:-1]
            p3 = P[:-2, 2:]
            p4 = P[1:-1, 2:]
            p5 = P[2:, 2:]
            p6 = P[2:, 1:-1]
            p7 = P[2:, :-2]
            p8 = P[1:-1, :-2]
            p9 = P[:-2, :-2]
            B = p2 + p3 + p4 + p5 + p6 + p7 + p8 + p9
            seq = [p2, p3, p4, p5, p6, p7, p8, p9, p2]
            A = np.zeros_like(img)
            for i in range(8):
                A += ((seq[i] == 0) & (seq[i + 1] == 1)).astype(np.int16)
            if step == 0:
                c1 = (p2 * p4 * p6) == 0
                c2 = (p4 * p6 * p8) == 0
            else:
                c1 = (p2 * p4 * p8) == 0
                c2 = (p2 * p6 * p8) == 0
            m = (img == 1) & (B >= 2) & (B <= 6) & (A == 1) & c1 & c2
            if m.any():
                img[m] = 0
                changed = True
    return img.astype(np.uint8)


# ----------------------------------------------------------------------------
# Skeleton -> polylines
# ----------------------------------------------------------------------------
OFFS = [(-1, -1), (-1, 0), (-1, 1), (0, -1), (0, 1), (1, -1), (1, 0), (1, 1)]


def _connected(cells):
    """True if the given pixels are all 8-connected to each other."""
    cells = list(cells)
    if len(cells) <= 1:
        return True
    cs = set(cells)
    seen = {cells[0]}
    stack = [cells[0]]
    while stack:
        r, c = stack.pop()
        for dr, dc in OFFS:
            q = (r + dr, c + dc)
            if q in cs and q not in seen:
                seen.add(q)
                stack.append(q)
    return len(seen) == len(cs)


def clean_pixels(pixels):
    """Remove redundant corner pixels (staircases) that create fake junctions.
    A pixel is removed only if its neighbours stay connected without it."""
    changed = True
    while changed:
        changed = False
        for p in sorted(pixels):
            r, c = p
            nb = [(r + dr, c + dc) for dr, dc in OFFS if (r + dr, c + dc) in pixels]
            if len(nb) >= 2 and _connected(nb):
                pixels.discard(p)
                changed = True
    return pixels


def skeleton_to_branches(skel, min_spur):
    """Trace the skeleton and return LONG chains of pixels (branches are
    joined straight through junctions)."""
    ys, xs = np.nonzero(skel)
    pixels = set(zip(ys.tolist(), xs.tolist()))
    if not pixels:
        return []
    pixels = clean_pixels(pixels)

    nbrs = {}
    for (r, c) in pixels:
        nbrs[(r, c)] = [(r + dr, c + dc) for dr, dc in OFFS if (r + dr, c + dc) in pixels]
    deg = {p: len(n) for p, n in nbrs.items()}
    visited = set()

    def ekey(a, b):
        return (a, b) if a < b else (b, a)

    def walk(start, first):
        path = [start, first]
        visited.add(ekey(start, first))
        prev, cur = start, first
        while deg[cur] == 2 and cur != start:
            nxt = None
            for q in nbrs[cur]:
                if q != prev:
                    nxt = q
                    break
            if nxt is None or ekey(cur, nxt) in visited:
                break
            visited.add(ekey(cur, nxt))
            path.append(nxt)
            prev, cur = cur, nxt
        return path

    raw = []
    for p in pixels:
        if deg[p] != 2:
            for q in nbrs[p]:
                if ekey(p, q) not in visited:
                    raw.append(walk(p, q))
    for p in pixels:
        for q in nbrs[p]:
            if ekey(p, q) not in visited:
                raw.append(walk(p, q))

    # junction clusters (adjacent pixels with degree >= 3 count as one junction)
    cluster = {}
    cid = 0
    for p in pixels:
        if deg[p] >= 3 and p not in cluster:
            cid += 1
            cluster[p] = cid
            stack = [p]
            while stack:
                cur = stack.pop()
                for q in nbrs[cur]:
                    if deg[q] >= 3 and q not in cluster:
                        cluster[q] = cid
                        stack.append(q)

    # union-find so that junctions joined by a short connector become one
    parent = {k: k for k in set(cluster.values())}

    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    conn_len = max(5, min_spur)
    branches = []
    for b in raw:
        closed = (b[0] == b[-1])
        if closed and min_spur > 0 and len(b) < min_spur:
            continue  # tiny pinhole loop
        if not closed and min_spur > 0 and len(b) < min_spur:
            if deg[b[0]] == 1 or deg[b[-1]] == 1:
                continue  # short spur / speck
        if (not closed and b[0] in cluster and b[-1] in cluster
                and len(b) <= conn_len):
            ra, rb = find(cluster[b[0]]), find(cluster[b[-1]])
            if ra != rb:
                parent[ra] = rb
            continue  # short connector between two junctions -> merge them
        branches.append(b)

    def direction(b, side):
        k = min(8, len(b) - 1)
        if side == 0:
            a, e = b[k], b[0]
        else:
            a, e = b[-1 - k], b[-1]
        dr, dc = e[0] - a[0], e[1] - a[1]
        n = (dr * dr + dc * dc) ** 0.5 or 1.0
        return (dr / n, dc / n)

    # collect branch ends per junction cluster
    ends = {}
    for i, b in enumerate(branches):
        for side in (0, 1):
            pt = b[0] if side == 0 else b[-1]
            if pt in cluster:
                ends.setdefault(find(cluster[pt]), []).append((i, side))

    links = {}
    for cl, lst in ends.items():
        cand = []
        for x in range(len(lst)):
            for y in range(x + 1, len(lst)):
                (i, si), (j, sj) = lst[x], lst[y]
                if i == j and len(branches[i]) < 4:
                    continue
                di = direction(branches[i], si)
                dj = direction(branches[j], sj)
                score = -(di[0] * dj[0] + di[1] * dj[1])
                if score > 0.3:
                    cand.append((score, lst[x], lst[y]))
        cand.sort(reverse=True)
        used = set()
        for score, e1, e2 in cand:
            if e1 in used or e2 in used:
                continue
            used.add(e1)
            used.add(e2)
            links[e1] = e2
            links[e2] = e1

    seen_b = set()
    chains = []

    def run(b, e):
        pts = []
        while True:
            seen_b.add(b)
            seg = branches[b] if e == 0 else branches[b][::-1]
            pts.extend(seg)
            nxt = links.get((b, 1 - e))
            if nxt is None or nxt[0] in seen_b:
                break
            b, e = nxt
        return pts

    for i in range(len(branches)):
        for e in (0, 1):
            if i not in seen_b and (i, e) not in links:
                chains.append(run(i, e))
    for i in range(len(branches)):
        if i not in seen_b:
            chains.append(run(i, 0))
    return chains


# ----------------------------------------------------------------------------
# Extension
# ----------------------------------------------------------------------------
class CenterlineSingleLine(inkex.EffectExtension):
    def add_arguments(self, pars):
        pars.add_argument("--tab", type=str, default="main")
        pars.add_argument("--resolution", type=int, default=1500)
        pars.add_argument("--simplify", type=float, default=1.0)
        pars.add_argument("--min_spur", type=int, default=10)
        pars.add_argument("--stroke_width", type=float, default=0.5)
        pars.add_argument("--delete_original", type=inkex.Boolean, default=False)
        pars.add_argument("--hide_original", type=inkex.Boolean, default=True)

    def collect_shapes(self):
        shapes = []
        seen = set()
        for sel in self.svg.selection:
            candidates = [sel] + list(sel.descendants())
            for el in candidates:
                if isinstance(el, SHAPE_TYPES) and id(el) not in seen:
                    seen.add(id(el))
                    shapes.append(el)
        return shapes

    def effect(self):
        if np is None:
            raise inkex.AbortExtension(
                "numpy was not found in Inkscape's Python. "
                "Install it (pip install numpy) for the Python Inkscape uses.")

        if not self.svg.selection:
            raise inkex.AbortExtension("Please select the traced shapes first.")

        for sel in self.svg.selection:
            if sel.tag_name == "image":
                raise inkex.AbortExtension(
                    "Selected object is a bitmap. Run Path > Trace Bitmap first, "
                    "then select the resulting shapes.")

        shapes = self.collect_shapes()
        if not shapes:
            raise inkex.AbortExtension("No path/shape objects found in the selection.")

        # 1. Flatten all shapes into world-coordinate polygons
        shape_polys = []  # one list of polygons per element
        for el in shapes:
            try:
                ct = el.composed_transform()
                path = el.path.to_absolute().transform(ct)
                csp = path.to_superpath()
            except Exception:
                continue
            fp = flatten_superpath(csp)
            if fp:
                shape_polys.append(fp)
        polys = [p for sp in shape_polys for p in sp]

        if not polys:
            raise inkex.AbortExtension("Could not read any geometry from the selection.")

        allx = [p[0] for poly in polys for p in poly]
        ally = [p[1] for poly in polys for p in poly]
        minx, maxx = min(allx), max(allx)
        miny, maxy = min(ally), max(ally)
        w = max(maxx - minx, 1e-6)
        h = max(maxy - miny, 1e-6)

        pad = 3
        scale = float(self.options.resolution) / max(w, h)
        W = int(w * scale) + 2 * pad + 1
        H = int(h * scale) + 2 * pad + 1

        # 2-3. Rasterize each shape on its own (even-odd inside a shape, so holes
        # work) and OR them together, so overlapping shapes don't cancel out.
        img = np.zeros((H, W), dtype=np.uint8)
        for sp in shape_polys:
            pp = [[((x - minx) * scale + pad, (y - miny) * scale + pad)
                   for (x, y) in poly] for poly in sp]
            img |= rasterize(pp, W, H)
        filled = int(img.sum())
        if filled == 0:
            raise inkex.AbortExtension("Nothing was rasterized from the selection.")
        if filled > 0.6 * W * H:
            self.msg("Warning: the selection covers most of its bounding box "
                     "(maybe a background rectangle or inverted trace is selected).")
        skel = zhang_suen(img)

        # 4. Trace skeleton
        branches = skeleton_to_branches(skel, self.options.min_spur)
        if not branches:
            branches = skeleton_to_branches(skel, 0)
        if not branches:
            raise inkex.AbortExtension("No centerlines found. Try a higher resolution.")

        # Output goes into the parent of the first shape
        first = shapes[0]
        parent = first.getparent()
        try:
            inv = -parent.composed_transform()
        except Exception:
            inv = Transform()

        group = inkex.Group()
        group.set("id", self.svg.get_unique_id("centerline"))
        group.label = "Centerlines"
        parent.append(group)

        style = str(inkex.Style({
            "fill": "none",
            "stroke": "#000000",
            "stroke-width": str(self.options.stroke_width),
            "stroke-linecap": "round",
            "stroke-linejoin": "round",
        }))

        count = 0
        for b in branches:
            # pixel (row, col) -> world user units
            pts = [((c + 0.5 - pad) / scale + minx, (r + 0.5 - pad) / scale + miny)
                   for (r, c) in b]
            # simplify in pixel space equivalent
            tol = self.options.simplify / scale
            pts = rdp(pts, tol)
            if len(pts) < 2:
                continue
            out = []
            for (x, y) in pts:
                tx, ty = inv.apply_to_point((x, y))
                out.append((tx, ty))
            d = "M " + " L ".join("{:.4f} {:.4f}".format(x, y) for x, y in out)
            el = PathElement()
            el.set("d", d)
            el.set("style", style)
            group.append(el)
            count += 1

        # 5. Handle originals
        for el in shapes:
            par = el.getparent()
            if par is None:
                continue  # already removed
            if self.options.delete_original:
                par.remove(el)
            elif self.options.hide_original:
                st = el.style
                st["display"] = "none"
                el.set("style", str(st))

        self.msg("Created {} single-line paths.".format(count))


if __name__ == "__main__":
    CenterlineSingleLine().run()