"""Pictures and asserted numbers for computer-graphics Part 2 (lessons 25-34).

    python3 scripts/diagrams/cg_part2.py      # run from the vault root

Each function asserts the exact numbers its lesson prints before drawing.
Output: computer-graphics/images/part2-*.svg.
"""
import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from svgkit import INK, Svg  # noqa: E402
Svg.subscripts = True

OUT = os.path.join('computer-graphics', 'images')
BLUE, ORANGE, GREEN, PURPLE, RED, GREY = '#2563eb', '#f59e0b', '#059669', '#7c3aed', '#dc2626', '#6b7280'
LIGHT, FILL = '#e5e7eb', '#dbeafe'


def close(a, b, eps=1e-9):
    if isinstance(a, (tuple, list)):
        return all(abs(x - y) < eps for x, y in zip(a, b))
    return abs(a - b) < eps


def arrow(s, x1, y1, x2, y2, col=INK, w=2, dash=None):
    s.line(x1, y1, x2, y2, color=col, width=w, dash=dash)
    a = math.atan2(y2 - y1, x2 - x1)
    for d in (0.45, -0.45):
        s.line(x2, y2, x2 - 10 * math.cos(a + d), y2 - 10 * math.sin(a + d), color=col, width=w)


def box(s, x, y, w, h, text, col=BLUE, size=12.5, sub=None):
    s.rect(x, y, w, h, col, opacity=0.13, stroke=col, width=1.5)
    s.text(x + w / 2, y + (h / 2 + 5 if not sub else h / 2 - 3), text, size=size, weight='bold')
    if sub:
        s.text(x + w / 2, y + h / 2 + 15, sub, size=11, color=GREY)


# ---------------------------------------------------------------- lesson 25
def rendering_one_pixel():
    # One pixel, two ways. Camera at origin looking +z (down the page axis here
    # drawn left-to-right). Red triangle at depth 4, blue wall at depth 9.
    cam, red_z, wall_z = 0, 4, 9
    assert red_z < wall_z                      # nearer wins in both methods
    ray_red_t, ray_wall_t = red_z - cam, wall_z - cam
    assert (ray_red_t, ray_wall_t) == (4, 9)
    s = Svg(760, 420, 'One pixel drawn two ways. The camera looks along a ray that meets a red triangle at depth 4 and a blue wall at depth 9. '
                      'Rasterisation projects both shapes onto the pixel and the nearer depth, 4, wins. Ray tracing casts one ray for the pixel; '
                      'it meets the red triangle first at t = 4, so the pixel is red. Same answer, opposite loop order')
    # scene (top): camera left, shapes as vertical bars at their depths
    s.text(380, 28, 'the scene, from the side: camera, red triangle, blue wall', 13, weight='bold')
    camx, redx, wallx = 90, 330, 620
    s.rect(camx - 14, 45, 28, 90, INK)
    s.text(camx, 155, 'camera', 12, INK, 'middle', 'bold')
    s.rect(redx - 8, 55, 16, 120, RED, opacity=0.75)
    s.text(redx, 195, 'red triangle', 12, RED, 'middle', 'bold')
    s.text(redx, 213, 'depth 4', 11.5, RED, 'middle')
    s.rect(wallx - 8, 45, 16, 140, BLUE, opacity=0.6)
    s.text(wallx, 205, 'blue wall', 12, BLUE, 'middle', 'bold')
    s.text(wallx, 223, 'depth 9', 11.5, BLUE, 'middle')
    arrow(s, camx + 16, 90, wallx - 12, 90, ORANGE, 2.5, '7 4')
    s.text(360, 78, 'the pixel\u2019s ray: first hit red at t = 4', 12, ORANGE, 'middle', 'bold')
    s.circle(redx, 90, 7, ORANGE)
    # two flow boxes (bottom)
    box(s, 40, 260, 330, 62, 'rasterisation (object-order)', BLUE, 13, 'project both shapes; keep nearer depth 4')
    box(s, 390, 260, 330, 62, 'ray tracing (image-order)', ORANGE, 13, 'cast one ray; nearest hit is red')
    s.text(205, 355, 'triangle covers the pixel, wall covers it too;\ndepth test keeps red'.replace('\n', ' '), 12, BLUE, 'middle')
    s.text(555, 355, 'one ray per pixel; red triangle hit first', 12, ORANGE, 'middle')
    s.text(380, 400, 'same red pixel \u2014 but rasterisation loops over triangles, ray tracing over pixels', 13, weight='bold')
    s.save('part2-rendering-one-pixel.svg', OUT)


def rendering_equation_sum():
    # Worked example 2: L_e = 0, f_r = 0.5, two incoming directions.
    fr = 0.5
    dirs = [(1.0, math.cos(math.radians(0))), (1.4, math.cos(math.radians(60))), (2.0, math.cos(math.radians(90)))]
    terms = [fr * li * c for li, c in dirs]
    total = sum(terms)
    assert close(dirs[0][1], 1.0) and close(dirs[1][1], 0.5) and close(dirs[2][1], 0.0)
    assert close(terms, [0.5, 0.35, 0.0]) and close(total, 0.85)
    s = Svg(760, 430, 'The rendering equation at one non-emitting point with BRDF 0.5. Light arrives from straight above (cosine 1, strength 1.0, contributes 0.50), '
                      'from 60 degrees off the normal (cosine 0.5, strength 1.4, contributes 0.35), and grazing along the surface (cosine 0, strength 2.0, contributes nothing). '
                      'The total leaving light is 0.85')
    px, py = 170, 330
    s.line(50, py, 320, py, INK, 3)
    s.text(60, py + 28, 'surface at x', 12, INK, 'start', 'bold')
    arrow(s, px, py, px, py - 150, BLUE, 3)
    s.text(px + 14, py - 145, 'normal n', 12.5, BLUE, 'start', 'bold')
    s.circle(px, py, 6, RED)
    arrow(s, 40, 90, px - 10, py - 14, GREEN, 2.5)
    s.text(38, 78, '60\u00b0 off: cos = 0.5', 12, GREEN, 'start', 'bold')
    arrow(s, px - 22, 80, px - 6, py - 16, BLUE, 2.5)
    s.text(px - 14, 92, '0\u00b0: cos = 1', 12, BLUE, 'start', 'bold')
    arrow(s, 30, py - 4, px - 12, py - 2, GREY, 2, '6 4')
    s.text(40, py - 20, '90\u00b0 grazing: cos = 0', 12, GREY, 'start', 'bold')
    arrow(s, px + 10, py - 40, px + 150, py - 150, ORANGE, 2.5)
    s.text(px + 120, py - 165, 'L_o to the eye', 12.5, ORANGE, 'start', 'bold')
    s.text(430, 60, 'each direction: f_r \u00d7 L_i \u00d7 cos', 13, weight='bold', anchor='start')
    rows = [('0\u00b0', '1.0', '1', '0.5 \u00d7 1.0 \u00d7 1 = 0.50'),
            ('60\u00b0', '1.4', '0.5', '0.5 \u00d7 1.4 \u00d7 0.5 = 0.35'),
            ('90\u00b0', '2.0', '0', '0.5 \u00d7 2.0 \u00d7 0 = 0')]
    y = 105
    for ang, li, c, term in rows:
        s.text(430, y, f'angle {ang}:  L_i = {li},  cos = {c}', 12.5, INK, 'start')
        s.text(430, y + 22, term, 12.5, BLUE, 'start', 'bold')
        y += 56
    s.text(430, y + 10, 'L_o = L_e + sum = 0 + 0.85 = 0.85', 14, RED, 'start', 'bold')
    s.text(430, y + 40, 'strongest light (2.0) contributes nothing:', 12, GREY, 'start')
    s.text(430, y + 60, 'it arrives at 90\u00b0, so cos = 0', 12, GREY, 'start')
    s.save('part2-rendering-equation-sum.svg', OUT)


def rendering_pixel_area():
    # Worked example 3: pixel [0,1]x[0,1]; white = below the edge y = x/2.
    # White area = triangle (0,0),(1,0),(1,0.5): 1/2 * 1 * 0.5 = 0.25.
    samples = [(0.25, 0.25), (0.75, 0.25), (0.25, 0.75), (0.75, 0.75)]
    white = [p for p in samples if p[1] < p[0] / 2]
    assert white == [(0.75, 0.25)] and len(samples) == 4
    assert close(0.5 * 1 * 0.5, 0.25) and close(len(white) / 4, 0.25)
    # centre sample (0.5, 0.5): on/above the edge (edge height there is 0.25) -> black
    assert 0.5 > 0.5 / 2
    s = Svg(720, 380, 'One pixel split by an edge from its bottom-left corner to the middle of its right side. The white triangle below the edge has area one quarter, '
                      'so the true average colour is 0.25. The single centre sample lies in the black region and gives 0. Four sub-samples at the quarter points find '
                      'one white and three black, giving the estimate one quarter = 0.25, matching the true average')
    x0, y0, c = 120, 300, 220
    s.rect(x0, y0 - c, c, c, '#111827')
    s.path(f'M {x0} {y0} L {x0 + c} {y0} L {x0 + c} {y0 - c / 2} Z', INK, 2, fill='white')
    s.path(f'M {x0} {y0} L {x0 + c} {y0 - c / 2}', RED, 2.5)
    s.text(x0 + c / 2, y0 - c - 14, 'one pixel', 13, weight='bold')
    s.text(x0 + 115, y0 - 24, 'white', 12.5, INK, 'start', 'bold')
    s.text(x0 + c - 14, y0 - c + 26, 'black', 12.5, 'white', 'end', 'bold')
    for (sx, sy) in samples:
        X, Y = x0 + sx * c, y0 - sy * c
        col = GREEN if sy < sx / 2 else BLUE
        s.circle(X, Y, 8, col, INK)
    s.text(x0 + c + 30, y0 - c + 40, '2 \u00d7 2 samples:', 13, weight='bold', anchor='start')
    s.text(x0 + c + 30, y0 - c + 66, '1 white, 3 black', 12.5, anchor='start')
    s.text(x0 + c + 30, y0 - c + 92, 'estimate = 1/4 = 0.25', 12.5, GREEN, 'start', 'bold')
    s.text(x0 + c + 30, y0 - c + 118, 'true average = 1/4 = 0.25', 12.5, RED, 'start', 'bold')
    s.text(x0 + c + 30, y0 - c + 144, 'centre sample alone gives black = 0', 12.5, GREY, 'start')
    s.circle(x0 + c / 2, y0 - c / 2, 6, PURPLE, INK)
    s.text(x0 + c / 2, y0 + 28, 'purple dot: centre sample', 12, PURPLE, 'middle', 'bold')
    s.save('part2-rendering-pixel-area.svg', OUT)


def rendering_noise():
    sigma = 0.4
    ns = [16, 64, 256, 1024]
    errs = [sigma / math.sqrt(n) for n in ns]
    assert close(errs, [0.1, 0.05, 0.025, 0.0125])
    assert 64 == 4 * 16 and close(sigma / math.sqrt(64), sigma / math.sqrt(16) / 2)
    s = Svg(760, 400, 'Monte Carlo noise against samples per pixel, for a standard deviation of 0.4: 16 samples give noise 0.10, 64 give 0.05, '
                      '256 give 0.025 and 1024 give 0.0125. Quadrupling the samples only halves the noise, because error falls as 1 over the square root of N')
    x0, y0, w, h = 150, 320, 520, 240
    s.line(x0, y0, x0, y0 - h, INK, 2); s.line(x0, y0, x0 + w, y0, INK, 2)
    s.text(x0 - 12, y0 - h + 4, '0.10', 11, GREY, 'end')
    s.line(x0, y0 - h, x0 + w, y0 - h, GREY, 1, '4 3')
    s.text(x0 + 8, y0 - h - 18, 'noise \u2248 \u03c3/\u221aN,  \u03c3 = 0.4', 13, weight='bold', anchor='start')
    pts = []
    for n, e in zip(ns, errs):
        x = x0 + 40 + (math.log2(n) - 4) * 75
        y = y0 - e / 0.1 * h
        pts.append((x, y))
        s.circle(x, y, 6, BLUE)
        dy = 26 if n == 16 else -16
        s.text(x + (34 if n == 16 else 0), y + dy, f'N={n}: {e:g}', 12.5, BLUE, 'middle', 'bold')
        s.text(x, y0 + 24, f'{n}', 12, INK, 'middle', 'bold')
    s.path('M ' + ' L '.join(f'{x:.1f} {y:.1f}' for x, y in pts), BLUE, 2.5)
    s.text(x0 + w, y0 + 48, 'samples per pixel N', 12.5, weight='bold', anchor='end')
    s.text(430, 36, '4\u00d7 the samples  \u2192  half the noise', 14, RED, 'middle', 'bold')
    s.save('part2-rendering-noise.svg', OUT)


# ---------------------------------------------------------------- lesson 26
def mesh_square_count():
    # WE1: square, positions only. 4 shared verts, 2 triangles, 6 indices.
    v, tris, idx = 4, 2, 6
    pos_b = v * 3 * 4            # 3 floats x 4 bytes
    idx_b16 = idx * 2
    nonidx_b = tris * 3 * 3 * 4  # 6 vertex copies, positions only
    assert (pos_b, idx_b16, nonidx_b) == (48, 12, 72) and pos_b + idx_b16 == 60
    s = Svg(720, 380, 'A square counted two ways. Indexed: four shared vertices v0 to v3 (48 bytes of positions) plus six indices (12 bytes in 16-bit) = 60 bytes, triangles 0 1 2 and 0 2 3. '
                      'Non-indexed: six vertex copies = 72 bytes and no indices')
    x0, y0, c = 80, 300, 180
    pts = [(x0, y0), (x0 + c, y0), (x0 + c, y0 - c), (x0, y0 - c)]
    s.path(f'M {pts[0][0]} {pts[0][1]} L {pts[1][0]} {pts[1][1]} L {pts[2][0]} {pts[2][1]} Z', BLUE, 2.5, fill='#dbeafe')
    s.path(f'M {pts[0][0]} {pts[0][1]} L {pts[2][0]} {pts[2][1]} L {pts[3][0]} {pts[3][1]} Z', ORANGE, 2.5, fill='#fde68a')
    for i, (x, y) in enumerate(pts):
        s.circle(x, y, 7, RED)
        s.text(x + (14 if i in (1, 2) else -14), y + (18 if i < 2 else -14), f'v{i}', 13, RED, 'middle', 'bold')
    s.text(430, 80, 'indexed (positions only):', 13, weight='bold', anchor='start')
    for k, t in enumerate(('vertices: 4 shared corners', 'triangles: 0 1 2   and   0 2 3', 'indices: 6 numbers',
                           'positions: 4 \u00d7 3 floats \u00d7 4 B = 48 B', 'indices: 6 \u00d7 2 B = 12 B', 'total: 60 B')):
        s.text(430, 112 + k * 30, t, 12.5, BLUE if k == 5 else INK, 'start', 'bold' if k == 5 else 'normal')
    s.text(430, 310, 'non-indexed: 6 copies \u00d7 12 B = 72 B, no indices', 12.5, GREY, 'start')
    s.text(360, 360, 'the diagonal corners v0 and v2 are stored once, used twice', 12.5, weight='bold')
    s.save('part2-mesh-square-count.svg', OUT)


def mesh_cube_bytes():
    # WE2: cube positions only.
    verts_i, tris, idx = 8, 12, 36
    assert verts_i * 12 == 96 and idx * 2 + 96 == 168 and idx * 4 + 96 == 240
    assert tris * 3 * 12 == 432
    s = Svg(720, 420, 'A cube with positions only, counted three ways. Indexed with 16-bit indices: 8 vertices (96 bytes) plus 36 indices (72 bytes) = 168 bytes. '
                      'Indexed with 32-bit indices: 96 + 144 = 240 bytes. Non-indexed: 36 vertex copies = 432 bytes')
    front = [(110, 280), (250, 280), (250, 160), (110, 160)]
    back = [(x + 70, y - 70) for x, y in front]
    for a, b in [(front[i], front[(i + 1) % 4]) for i in range(4)] + [(back[i], back[(i + 1) % 4]) for i in range(4)] + list(zip(front, back)):
        s.line(a[0], a[1], b[0], b[1], BLUE, 2)
    for p in front + back:
        s.circle(p[0], p[1], 6, RED)
    s.text(195, 340, '8 corners, 12 triangles', 13, weight='bold')
    x = 400
    s.text(x, 80, 'positions only, 12 B per vertex:', 13, weight='bold', anchor='start')
    rows = [('indexed, 16-bit indices', '8 \u00d7 12 = 96 B  +  36 \u00d7 2 = 72 B', '168 B'),
            ('indexed, 32-bit indices', '96 B  +  36 \u00d7 4 = 144 B', '240 B'),
            ('non-indexed', '36 copies \u00d7 12 B, no indices', '432 B')]
    y = 120
    for name, calc, tot in rows:
        s.text(x, y, name, 12.5, INK, 'start', 'bold')
        s.text(x, y + 22, calc, 12, GREY, 'start')
        s.text(x + 290, y + 10, tot, 14, BLUE, 'end', 'bold')
        y += 58
    s.text(x, y + 16, 'sharing 36 copies down to 8 corners saves', 12.5, GREY, 'start')
    s.text(x, y + 38, '432 \u2212 168 = 264 B here (16-bit)', 12.5, GREEN, 'start', 'bold')
    s.save('part2-mesh-cube-bytes.svg', OUT)


def mesh_cube_attributes():
    # WE3: one corner, three faces -> 3 copies; 6 faces x 4 corners = 24 verts.
    assert 6 * 4 == 24 and 24 * 32 == 768 and 768 + 36 * 2 == 840 and 768 + 36 * 4 == 912
    s = Svg(720, 410, 'One corner of a cube belongs to three faces, each needing its own normal and UVs, so the corner is stored three times with the same position and different attributes. '
                      'Six faces times four corners gives 24 vertices. At 32 bytes per vertex (position 12, normal 12, UV 8) that is 768 bytes, plus 72 bytes of 16-bit indices = 840 bytes')
    cx, cy = 220, 200
    # three faces meeting at the corner
    s.path(f'M {cx} {cy} L {cx + 130} {cy} L {cx + 130} {cy + 110} L {cx} {cy + 110} Z', BLUE, 2, fill='#dbeafe')
    s.path(f'M {cx} {cy} L {cx} {cy + 110} L {cx - 90} {cy + 160} L {cx - 90} {cy + 50} Z', GREEN, 2, fill='#d1fae5')
    s.path(f'M {cx} {cy} L {cx + 130} {cy} L {cx + 60} {cy - 80} L {cx - 90} {cy - 80} L {cx - 90} {cy + 50} Z', ORANGE, 2, fill='#fde68a')
    s.circle(cx, cy, 8, RED)
    s.text(cx + 65, cy + 135, 'front face', 12, BLUE, 'middle', 'bold')
    s.text(cx - 95, cy + 185, 'side face', 12, GREEN, 'middle', 'bold')
    s.text(cx + 10, cy - 105, 'top face', 12, ORANGE, 'middle', 'bold')
    s.text(cx, cy + 26, 'same position,\n3 copies'.replace('\n', ' '), 12, RED, 'middle', 'bold')
    x = 430
    s.text(x, 90, 'the corner counted properly:', 13, weight='bold', anchor='start')
    for k, t in enumerate(('1 position, but 3 faces meet here', 'each face wants its own normal + UVs', 'so the corner is stored 3\u00d7',
                           '6 faces \u00d7 4 corners = 24 vertices', 'per vertex: 12 + 12 + 8 = 32 B', 'vertices: 24 \u00d7 32 = 768 B',
                           'indices: 36 \u00d7 2 B = 72 B  (16-bit)', 'total = 840 B')):
        s.text(x, 128 + k * 32, t, 12.5, RED if k == len([1]) else INK, 'start', 'bold' if k in (3, 7) else 'normal')
    s.save('part2-mesh-cube-attributes.svg', OUT)


def mesh_sdf_points():
    # WE4: sphere r=2 at origin.
    def sd(p):
        return math.hypot(*p) - 2
    assert sd((1, 0)) == -1 and sd((0, 2)) == 0 and sd((3, 0)) == 1
    a, b = -1.0, 0.6
    assert min(a, b) == -1 and max(a, b) == 0.6 and max(a, -b) == -0.6
    s = Svg(720, 410, 'A sphere as a signed distance field, radius 2 at the origin. The point (1, 0) inside has distance -1. The point (0, 2) on the surface has distance 0. '
                      'The point (3, 0) outside has distance +1. For two shapes with distances -1 and 0.6 at a point: union is min = -1, intersection is max = 0.6, subtract is max(a, -b) = -0.6')
    cx, cy, r = 200, 210, 130
    s.circle(cx, cy, r, BLUE)
    s.circle(cx, cy, r, FILL, BLUE)
    s.circle(cx, cy, 4, INK)
    s.line(cx - r - 30, cy, cx + r + 30, cy, GREY, 1.2, '5 4')
    for (px, py), lab, col, dx, dy, anc in [((cx + r / 2, cy), '(1, 0): 1 \u2212 2 = \u22121 inside', GREEN, 10, 30, 'start'),
                                       ((cx, cy - r), '(0, 2): on it', RED, 12, -8, 'start'),
                                       ((cx + r + 45, cy), '(3, 0): 3 \u2212 2 = +1 outside', ORANGE, -14, -16, 'end')]:
        s.circle(px, py, 7, col)
        s.text(px + dx, py + dy, lab.replace('\n', ' '), 12, col, anc, 'bold')
    s.text(cx, cy + r + 34, 'sphere: f(p) = |p| \u2212 2', 13, weight='bold')
    x = 440
    s.text(x, 90, 'two shapes at one point:', 13, weight='bold', anchor='start')
    s.text(x, 120, 'a = \u22121 (inside A),  b = 0.6 (outside B)', 12.5, anchor='start')
    for k, (name, calc, res) in enumerate((('union = min(a, b)', 'min(\u22121, 0.6)', '\u22121: inside'),
                                           ('intersect = max(a, b)', 'max(\u22121, 0.6)', '0.6: outside'),
                                           ('A \u2212 B = max(a, \u2212b)', 'max(\u22121, \u22120.6)', '\u22120.6: inside'))):
        y = 165 + k * 62
        s.text(x, y, name, 12.5, INK, 'start', 'bold')
        s.text(x, y + 22, f'{calc} = {res}', 12.5, BLUE, 'start')
    s.save('part2-mesh-sdf-points.svg', OUT)


def mesh_euler():
    # WE5: closed tetrahedron V-E+F=2; open square (disk) =1.
    assert 4 - 6 + 4 == 2 and 4 - 5 + 2 == 1
    s = Svg(720, 380, 'Euler\u2019s formula V minus E plus F. A closed tetrahedron has 4 vertices, 6 edges and 4 triangular faces: 4 - 6 + 4 = 2. '
                      'An open square made of two triangles has 4 vertices, 5 edges (four sides and one diagonal) and 2 faces: 4 - 5 + 2 = 1, not 2, because it is not closed')
    # tetrahedron: triangle base + apex
    apex = (170, 80); base = [(90, 260), (260, 260), (175, 170)]
    for p, q in [(base[0], base[1]), (base[1], base[2]), (base[2], base[0])] + [(apex, p) for p in base]:
        s.line(p[0], p[1], q[0], q[1], BLUE, 2.5)
    s.path(f'M {base[0][0]} {base[0][1]} L {base[1][0]} {base[1][1]} L {apex[0]} {apex[1]} Z', BLUE, 1, fill='#dbeafe')
    for p in base + [apex]:
        s.circle(p[0], p[1], 6, RED)
    s.text(175, 320, 'tetrahedron: V=4, E=6, F=4', 13, BLUE, 'middle', 'bold')
    s.text(175, 344, '4 \u2212 6 + 4 = 2 (closed)', 13, GREEN, 'middle', 'bold')
    # open square
    x0, y0, c = 440, 280, 130
    pts = [(x0, y0), (x0 + c, y0), (x0 + c, y0 - c), (x0, y0 - c)]
    s.path(f'M {pts[0][0]} {pts[0][1]} L {pts[1][0]} {pts[1][1]} L {pts[2][0]} {pts[2][1]} Z', ORANGE, 2.5, fill='#fde68a')
    s.path(f'M {pts[0][0]} {pts[0][1]} L {pts[2][0]} {pts[2][1]} L {pts[3][0]} {pts[3][1]} Z', ORANGE, 2.5, fill='none')
    for p in pts:
        s.circle(p[0], p[1], 6, RED)
    s.text(505, 320, 'open square: V=4, E=5, F=2', 13, ORANGE, 'middle', 'bold')
    s.text(505, 344, '4 \u2212 5 + 2 = 1 (no lid)', 13, RED, 'middle', 'bold')
    s.save('part2-mesh-euler.svg', OUT)


# ---------------------------------------------------------------- lesson 27
def _smooth(t):
    return t * t * (3 - 2 * t)


def procedural_value_noise():
    # WE1: lattice (0,0)=0.2 (1,0)=0.8 (0,1)=0.6 (1,1)=0.4 at (0.25, 0.5)
    fx = fy = None
    sx, sy = 0.25, 0.5
    assert _smooth(sx) == 0.15625 and _smooth(sy) == 0.5
    bottom = 0.2 + _smooth(sx) * (0.8 - 0.2)
    top = 0.6 + _smooth(sx) * (0.4 - 0.6)
    result = bottom + _smooth(sy) * (top - bottom)
    assert close((bottom, top, result), (0.29375, 0.56875, 0.43125))
    flat = (0.2 + 0.25 * 0.6 + 0.6 + 0.25 * (-0.2)) / 2
    assert close(flat, 0.45)
    s = Svg(720, 420, 'Value noise in one unit square. The four lattice corners hold stored random values 0.2 bottom-left, 0.8 bottom-right, 0.6 top-left and 0.4 top-right. '
                      'At the point (0.25, 0.5) the fractional offsets ease to 0.15625 across and 0.5 up. Along the bottom edge this mixes to 0.29375, along the top to 0.56875, '
                      'and halfway up between them gives 0.43125')
    x0, y0, c = 90, 320, 240
    corners = {(0, 0): 0.2, (1, 0): 0.8, (0, 1): 0.6, (1, 1): 0.4}
    s.rect(x0, y0 - c, c, c, FILL, BLUE, 2)
    for (lx, ly), v in corners.items():
        X, Y = x0 + lx * c, y0 - ly * c
        s.circle(X, Y, 24, 'white', BLUE)
        s.text(X, Y + 4, f'{v}', 13, BLUE, 'middle', 'bold')
    # interpolation arms
    px, py = x0 + sx * c, y0 - sy * c
    s.line(x0, y0, x0 + c, y0, ORANGE, 2, '6 4'); s.line(x0, y0 - c, x0 + c, y0 - c, ORANGE, 2, '6 4')
    s.line(px, y0, px, y0 - c, ORANGE, 2, '6 4')
    s.circle(px, py, 8, RED)
    s.text(px + 16, py - 14, 'point (0.25, 0.5)', 12.5, RED, 'start', 'bold')
    s.text(185, y0 - 18, 'bottom mix = 0.29375', 12, ORANGE, 'middle', 'bold')
    s.text(185, y0 - c + 32, 'top mix = 0.56875', 12, ORANGE, 'middle', 'bold')
    x = 400
    s.text(x, 80, 'smoothstep first:', 13, weight='bold', anchor='start')
    s.text(x, 108, 's(0.25) = 0.25\u00b2 \u00d7 (3 \u2212 0.5) = 0.15625', 12.5, anchor='start')
    s.text(x, 134, 's(0.5) = 0.5', 12.5, anchor='start')
    s.text(x, 172, 'bottom: 0.2 + 0.15625 \u00d7 0.6 = 0.29375', 12.5, anchor='start')
    s.text(x, 198, 'top: 0.6 + 0.15625 \u00d7 (\u22120.2) = 0.56875', 12.5, anchor='start')
    s.text(x, 224, 'up halfway: 0.29375 + 0.5 \u00d7 0.275 = 0.43125', 12.5, RED, 'start', 'bold')
    s.text(x, 262, 'flat interpolation would give 0.45 here;', 12, GREY, 'start')
    s.text(x, 284, 'smoothstep eases near the lattice points', 12, GREY, 'start')
    s.save('part2-procedural-value-noise.svg', OUT)


def procedural_noise_line():
    # WE2: 1D values at integers 0,1,2,3 = 0, 1, 0.2, 0.8; at x=1.25
    vals = [0.0, 1.0, 0.2, 0.8]
    x = 1.25
    lin = vals[1] + 0.25 * (vals[2] - vals[1])
    smo = vals[1] + _smooth(0.25) * (vals[2] - vals[1])
    assert close((lin, smo), (0.8, 0.875))
    s = Svg(720, 390, 'One-dimensional value noise. Stored values at integer positions 0, 1, 2, 3 are 0, 1, 0.2 and 0.8. Straight-line interpolation between 1 and 2 gives 0.8 at x = 1.25. '
                      'Smoothstep eases the fraction 0.25 to 0.15625, giving 0.875: the curve runs flatter near each stored point, so there are no creases at the integers')
    x0, y0, sc = 80, 310, 52
    s.line(x0, y0, x0 + 3.6 * sc + 120, y0, INK, 2)
    s.line(x0, y0, x0, y0 - 170, INK, 2)
    for i, v in enumerate(vals):
        s.circle(x0 + i * sc * 2.2, y0 - v * 140, 7, BLUE)
        s.text(x0 + i * sc * 2.2, y0 - v * 140 - 16, f'{v:g}', 12, BLUE, 'middle', 'bold')
        s.text(x0 + i * sc * 2.2, y0 + 24, f'x={i}', 12, INK, 'middle', 'bold')
    # linear segments (grey dashed)
    pts = [(x0 + i * sc * 2.2, y0 - v * 140) for i, v in enumerate(vals)]
    s.path('M ' + ' L '.join(f'{a:.1f} {b:.1f}' for a, b in pts), GREY, 2, dash='7 5')
    # smoothstep curve sampled
    def curve(t):
        i = min(int(t), 2); f = t - i
        v = vals[i] + _smooth(f) * (vals[i + 1] - vals[i])
        return (x0 + t * sc * 2.2, y0 - v * 140)
    cpts = [curve(i / 60) for i in range(181)]
    s.path('M ' + ' L '.join(f'{a:.1f} {b:.1f}' for a, b in cpts), BLUE, 3)
    mx, my = curve(1.25)
    s.circle(mx, my, 8, RED)
    s.text(mx + 16, my - 16, 'smooth: 0.875', 12.5, RED, 'start', 'bold')
    lx, ly = x0 + 1.25 * sc * 2.2, y0 - 0.8 * 140
    s.circle(lx, ly, 7, ORANGE)
    s.text(lx - 16, ly + 30, 'straight: 0.8', 12.5, ORANGE, 'end', 'bold')
    s.line(mx, y0, mx, y0 + 6, RED, 2)
    s.text(500, 60, 'grey dashed: straight', 12, GREY, 'start')
    s.text(500, 84, 'blue: smoothstep', 12, BLUE, 'start', 'bold')
    s.text(500, 116, 'flat near each integer', 12, INK, 'start')
    s.save('part2-procedural-noise-line.svg', OUT)


def procedural_midpoint():
    # WE3: 1D midpoint displacement, endpoints 0 at x=0 and x=8.
    h = {0: 0.0, 8: 0.0}
    h[4] = (h[0] + h[8]) / 2 + 3.0
    assert h[4] == 3.0
    g1 = dict(h)
    h[2] = (h[0] + h[4]) / 2 - 1.5
    h[6] = (h[4] + h[8]) / 2 + 0.75
    assert (h[2], h[6]) == (0.0, 2.25)
    s = Svg(720, 500, 'Midpoint displacement in three generations. Generation 0 is a flat line from height 0 at x=0 to height 0 at x=8. '
                      'Generation 1 puts the midpoint at height 3 (average 0 plus offset +3). Generation 2 fills in x=2 at height 0 (average 1.5 minus 1.5) '
                      'and x=6 at height 2.25 (average 1.5 plus 0.75). The offsets halve each generation: 3, then at most 1.5')
    rows = [('generation 0: endpoints only', {0: 0, 8: 0}, 110, GREY),
            ('generation 1: +3 at x=4', dict(g1), 270, BLUE),
            ('generation 2: \u22121.5 at x=2, +0.75 at x=6', dict(h), 430, RED)]
    for ri, (lab, heights, yb, col) in enumerate(rows):
        xs = sorted(heights)
        s.text(60, yb + 42, lab, 12.5, col, 'start', 'bold')
        pts = ' L '.join(f'{90 + x * 62:.1f} {yb - heights[x] * 28:.1f}' for x in xs)
        s.path('M ' + pts, col, 3)
        for x in xs:
            X, Y = 90 + x * 62, yb - heights[x] * 28
            s.circle(X, Y, 6, col)
            s.text(X, Y - 14, f'{heights[x]:g}', 11.5, col, 'middle', 'bold')
            if ri == 2:
                s.text(X, yb + 66, f'x={x}', 11, GREY, 'middle')
    s.save('part2-procedural-midpoint.svg', OUT)


def _lsystem(axiom, rules, gens):
    out = [axiom]
    for _ in range(gens):
        out.append(''.join(rules.get(ch, ch) for ch in out[-1]))
    return out


def procedural_lsystem():
    # WE4: algae A->AB, B->A; and Koch F->F+F-F-F+F turtle segments
    gens = _lsystem('A', {'A': 'AB', 'B': 'A'}, 3)
    assert gens == ['A', 'AB', 'ABA', 'ABAAB'] and [len(g) for g in gens] == [1, 2, 3, 5]
    koch1 = _lsystem('F', {'F': 'F+F-F-F+F'}, 1)[1]
    assert koch1.count('F') == 5 and len(koch1) == 9
    s = Svg(720, 460, 'An L-system rewritten three times. Axiom A with rules A becomes AB and B becomes A gives A, AB, ABA, ABAAB: lengths 1, 2, 3, 5. '
                      'Below, the Koch rule F becomes F plus F minus F minus F plus F drawn with a turtle turning 90 degrees at each sign gives one square bump of 5 segments')
    y = 60
    for i, g in enumerate(gens):
        s.text(170, y, f'generation {i}:', 13, BLUE, 'end', 'bold')
        s.text(190, y, g, 15, INK, 'start', 'bold')
        s.text(190 + len(g) * 17 + 30, y, f'length {len(g)}', 12, GREY, 'start')
        y += 44
    s.text(170, y + 16, 'Koch, 1 generation:', 13, BLUE, 'end', 'bold')
    s.text(190, y + 16, koch1, 15, INK, 'start', 'bold')
    # turtle draw Koch gen1
    x, yy, ang = 120, 340, 0.0
    pts = [(x, yy)]
    for ch in koch1:
        if ch == 'F':
            x += 62 * math.cos(ang); yy -= 62 * math.sin(ang)
            pts.append((x, yy))
        elif ch == '+':
            ang += math.pi / 2
        elif ch == '-':
            ang -= math.pi / 2
    assert len(pts) == 6 and close(pts[-1], (120 + 3 * 62, 340))
    s.path('M ' + ' L '.join(f'{a:.1f} {b:.1f}' for a, b in pts), ORANGE, 3)
    s.text(430, 300, 'turtle: F = step forward,', 12.5, anchor='start')
    s.text(430, 326, '+ / \u2212 = turn 90\u00b0', 12.5, anchor='start')
    s.text(430, 352, '5 steps, 1 square bump', 12.5, ORANGE, 'start', 'bold')
    s.text(430, 386, 'generation 2 replaces each of the', 12, GREY, 'start')
    s.text(430, 408, '5 F\u2019s again: 25 steps', 12, GREY, 'start')
    s.save('part2-procedural-lsystem.svg', OUT)


def procedural_fbm():
    # WE5: octaves amps 1, 0.5, 0.25; values 0.6, 0.8, 0.2 -> (0.6+0.4+0.05)/1.75 = 0.6
    amps, vals = [1.0, 0.5, 0.25], [0.6, 0.8, 0.2]
    contribs = [a * v for a, v in zip(amps, vals)]
    total = sum(contribs) / sum(amps)
    assert close(contribs, [0.6, 0.4, 0.05]) and close(sum(contribs), 1.05) and close(total, 0.6)
    heights = [[0, 2, 1], [3, 5, 2], [1, 2, 0]]
    assert len(heights) == 3 and all(len(r) == 3 for r in heights)
    s = Svg(720, 430, 'Fractional Brownian motion at one point, three octaves. Octave values 0.6, 0.8 and 0.2 with amplitudes 1, 0.5 and 0.25 contribute 0.60, 0.40 and 0.05. '
                      'The sum 1.05 divided by the amplitude sum 1.75 gives 0.6. At right, a tiny 3 by 3 terrain height grid: 9 vertices, 4 squares, 8 triangles')
    y = 90
    s.text(70, 60, 'octave', 12.5, GREY, 'start', 'bold')
    s.text(190, 60, 'value \u00d7 amplitude', 12.5, GREY, 'start', 'bold')
    for i, (a, v, c) in enumerate(zip(amps, vals, contribs)):
        s.text(70, y, f'{i + 1} (freq \u00d7{2 ** i})', 12.5, INK, 'start')
        s.text(190, y, f'{v} \u00d7 {a} = {c:g}', 12.5, INK, 'start')
        s.rect(320, y - 14, c * 220, 16, BLUE, opacity=0.55)
        y += 52
    s.text(70, y + 14, 'sum = 1.05;  amplitudes sum to 1.75', 12.5, anchor='start')
    s.text(70, y + 42, 'normalised value = 1.05 / 1.75 = 0.6', 14, RED, 'start', 'bold')
    # tiny terrain grid (top view with heights)
    gx, gy, cell = 470, 110, 62
    for r in range(3):
        for c_ in range(3):
            h = heights[r][c_]
            s.rect(gx + c_ * cell, gy + r * cell, cell, cell, BLUE, opacity=0.08 + 0.07 * h, stroke=BLUE)
            s.text(gx + c_ * cell + cell / 2, gy + r * cell + cell / 2 + 5, str(h), 14, INK, 'middle', 'bold')
    s.text(470, 330, '3\u00d73 heights: 9 vertices', 12.5, BLUE, 'start', 'bold')
    s.text(470, 354, '4 squares = 8 triangles = 24 indices', 12.5, anchor='start')
    s.save('part2-procedural-fbm.svg', OUT)


# ---------------------------------------------------------------- lesson 28
def transform_chain_point():
    # WE1: (1,1,0) -M(T(1,0,-2))-> (2,1,-2) -V(T(0,0,-2))-> (2,1,-4)
    # P: fov 90 (tan=1), aspect 2, near 1 far 11: clip (1, 1, 2.6, 4), NDC (0.25,0.25,0.65), viewport 800x600 -> (500, 375 from bottom)
    world = (2, 1, -2); view = (2, 1, -4)
    clip = (0.5 * view[0], 1.0 * view[1], -1.2 * view[2] - 2.2, 4)
    assert close(clip[:3], (1.0, 1.0, 2.6)) and clip[3] == 4
    ndc = tuple(c / clip[3] for c in clip[:3])
    assert close(ndc, (0.25, 0.25, 0.65))
    px, py = (ndc[0] + 1) / 2 * 800, (ndc[1] + 1) / 2 * 600
    assert (px, py) == (500.0, 375.0)
    s = Svg(780, 430, 'One point through the whole transform pipeline. Model point (1, 1, 0) by M translated (1, 0, -2) gives world (2, 1, -2). '
                      'By V translated (0, 0, -2) gives view (2, 1, -4). Projection with 90 degree field of view, aspect 2, near 1, far 11 gives clip (1, 1, 2.6, 4). '
                      'Dividing by w = 4 gives NDC (0.25, 0.25, 0.65). The 800 by 600 viewport maps that to pixel (500, 375) from the bottom-left')
    stages = [('model\n(1, 1, 0, 1)', BLUE), ('M: translate\n(1, 0, \u22122)', BLUE),
              ('world\n(2, 1, \u22122, 1)', GREEN), ('V: translate\n(0, 0, \u22122)', GREEN),
              ('view\n(2, 1, \u22124, 1)', ORANGE), ('P: fov 90\u00b0, aspect 2\nnear 1, far 11', ORANGE),
              ('clip\n(1, 1, 2.6, 4)', PURPLE), ('divide by w=4\nNDC (0.25, 0.25, 0.65)', PURPLE),
              ('viewport 800\u00d7600\npixel (500, 375)', RED)]
    x, y, w, h, gap = 25, 60, 238, 74, 18
    for i, (t, col) in enumerate(stages):
        r, c_ = divmod(i, 3)
        X, Y = x + c_ * (w + gap), y + r * (h + 46)
        lines = t.split('\n')
        s.rect(X, Y, w, h, col, opacity=0.13, stroke=col, width=1.8)
        s.text(X + w / 2, Y + 32, lines[0], 13, col, 'middle', 'bold')
        s.text(X + w / 2, Y + 54, lines[1], 12, INK, 'middle')
        if c_ < 2:
            arrow(s, X + w + 2, Y + h / 2, X + w + gap - 2, Y + h / 2, INK, 2)
        elif r < 2:
            arrow(s, X + w / 2, Y + h + 2, X + w / 2, Y + h + 42, INK, 2)
    s.text(390, 400, 'x and y both pass the clip test: 1 \u2264 w = 4, and z: 2.6 \u2264 4', 12.5, GREY, 'middle', 'bold')
    s.save('part2-transform-chain-point.svg', OUT)


def transform_order():
    # WE2: Rz90 then T(2,0) vs T then Rz90 on (1,0)
    a = (2, 1); b = (0, 3)
    assert a != b
    s = Svg(720, 400, 'Composition order matters. Starting from (1, 0): rotate 90 degrees first, (1, 0) to (0, 1), then translate by (2, 0) gives (2, 1). '
                      'Translate first, (1, 0) to (3, 0), then rotate gives (0, 3). Same two matrices, opposite order, different points')
    A = (110, 300); sc = 78
    def P(p):
        return (A[0] + p[0] * sc, A[1] - p[1] * sc)
    s.line(P((-0.6, 0))[0], P((-0.6, 0))[1], P((3.6, 0))[0], P((3.6, 0))[1], GREY, 1.2)
    s.line(P((0, -0.6))[0], P((0, -0.6))[1], P((0, 3.6))[0], P((0, 3.6))[1], GREY, 1.2)
    paths = [([(1, 0), (0, 1), (2, 1)], BLUE, 'rotate, then translate: (2, 1)'),
             ([(1, 0), (3, 0), (0, 3)], RED, 'translate, then rotate: (0, 3)')]
    for pts, col, lab in paths:
        native = [P(p) for p in pts]
        s.path('M ' + ' L '.join(f'{a:.1f} {b:.1f}' for a, b in native), col, 3)
        for (X, Y), p in zip(native, pts):
            s.circle(X, Y, 7, col)
        s.text(native[-1][0] + 14, native[-1][1] - 10, lab, 12.5, col, 'start', 'bold')
    s.circle(*P((1, 0)), 9, INK)
    s.text(P((1, 0))[0] + 14, P((1, 0))[1] + 26, 'start (1, 0)', 12.5, INK, 'start', 'bold')
    s.text(500, 80, 'rightmost matrix acts first:', 13, weight='bold', anchor='start')
    s.text(500, 106, 'M = T \u00b7 R means rotate, then translate', 12.5, anchor='start')
    s.text(500, 132, 'M = R \u00b7 T means translate, then rotate', 12.5, anchor='start')
    s.save('part2-transform-order.svg', OUT)


def transform_normal():
    # WE3: surface dir (1,1), normal (-1,1); scale x by 3 -> dir (3,1)
    # wrong normal (-3,1): dot -8; correct (M^-1)^T n = (-1/3, 1): dot 0; normalised (-0.316, 0.949)
    wrong_dot = 3 * -3 + 1 * 1
    corr = (-1 / 3, 1.0)
    corr_dot = 3 * corr[0] + 1 * corr[1]
    L = math.hypot(*corr)
    unit = (corr[0] / L, corr[1] / L)
    assert wrong_dot == -8 and close(corr_dot, 0.0) and close(unit, (-0.316228, 0.948683), 1e-6)
    s = Svg(720, 420, 'Normals under non-uniform scale. A surface direction (1, 1) has normal (-1, 1) at right angles. Stretching x by 3 makes the surface direction (3, 1). '
                      'Using the same scale on the normal gives (-3, 1), dot product -8 with the surface: not perpendicular. The inverse transpose gives (-0.33, 1), dot 0, '
                      'which renormalised is (-0.32, 0.95)')
    O = (140, 330); sc = 62
    def P(p):
        return (O[0] + p[0] * sc, O[1] - p[1] * sc)
    panels = [('before', BLUE), ('after x\u00d73: wrong', RED), ('after x\u00d73: right', GREEN)]
    for pi, (lab, col) in enumerate(panels):
        ox = 30 + pi * 240
        def Q(p, ox=ox):
            return (ox + 110 + p[0] * 46, 300 - p[1] * 46)
        s.text(ox + 110, 60, lab, 12, col, 'middle', 'bold')
        if pi == 0:
            d, n = (1, 1), (-1, 1)
        elif pi == 1:
            d, n = (3, 1), (-3, 1)
        else:
            d, n = (3, 1), corr
        a = Q((-d[0] * 0.9, -d[1] * 0.9)); b = Q((d[0] * 0.9, d[1] * 0.9))
        s.line(a[0], a[1], b[0], b[1], GREY, 3)
        o = Q((0, 0)); t = Q((n[0] * 1.3, n[1] * 1.3))
        arrow(s, o[0], o[1], t[0], t[1], col, 3)
        s.circle(*o, 5, INK)
        note = ['surface (1, 1), n (\u22121, 1): dot = 0', 'n = (\u22123, 1): dot = \u22128', 'n = (\u22121/3, 1): dot = 0'][pi]
        s.text(ox + 110, 350, note, 12, col, 'middle', 'bold')
    s.text(360, 395, 'correct, renormalised: (\u22120.32, 0.95)', 13, GREEN, 'middle', 'bold')
    s.save('part2-transform-normal.svg', OUT)


def transform_depth_precision():
    # WE4: precision ~ n/z^2
    def prec(n, z):
        return n / (z * z)
    assert close(prec(0.1, 100) / prec(0.01, 100), 10.0)
    assert close(prec(0.01, 10) / prec(0.01, 100), 100.0)
    s = Svg(720, 400, 'Depth precision proportional to near plane over distance squared. At distance 100, moving the near plane from 0.01 to 0.1 gives ten times the precision. '
                      'At near 0.01, distance 10 has one hundred times the precision of distance 100. Precision falls with the square of distance')
    x0, y0 = 120, 320
    s.line(x0, y0, x0, y0 - 220, INK, 2); s.line(x0, y0, x0 + 540, y0, INK, 2)
    bars = [('z=100, n=0.01', prec(0.01, 100), GREY), ('z=100, n=0.1', prec(0.1, 100), BLUE),
            ('z=10, n=0.01', prec(0.01, 10), GREEN)]
    mx = prec(0.01, 10)
    for i, (lab, v, col) in enumerate(bars):
        h = v / mx * 200
        bx = x0 + 30 + i * 170
        s.rect(bx, y0 - h, 90, h, col, opacity=0.7)
        s.text(bx + 45, y0 + 26, lab, 12, col, 'middle', 'bold')
        s.text(bx + 45, y0 - h - 12, f'{v:g}', 12.5, col, 'middle', 'bold')
        if i == 0:
            s.text(bx + 45, y0 - 34, 'bar \u2248 0 at this scale', 11, GREY, 'middle')
    s.text(150, 36, 'precision \u221d n / z\u00b2', 15, weight='bold', anchor='start')
    s.text(150, 62, 'ten times the near plane = ten times the precision', 12.5, anchor='start')
    s.text(150, 88, 'ten times the distance = one hundredth  \u00b7  push near out first', 12.5, RED, 'start', 'bold')
    s.save('part2-transform-depth.svg', OUT)


def transform_behind_camera():
    # WE5: view point (1,1,2) behind camera; P as WE1: clip (0.5, 1, -4.6, -2); clip test fails
    clip = (0.5 * 1, 1.0 * 1, -1.2 * 2 - 2.2, -2)
    assert close(clip, (0.5, 1.0, -4.6, -2))
    assert not (-clip[3] <= clip[0] <= clip[3])  # -w <= x <= w is 2 <= 0.5 <= -2: false
    ndc_x = clip[0] / clip[3]
    assert close(ndc_x, -0.25)
    s = Svg(720, 400, 'A point behind the camera. View point (1, 1, 2) has positive z, behind a camera looking down -z. Projection gives clip (0.5, 1, -4.6, -2) with w = -2. '
                      'The clip test -w <= x <= w reads 2 <= 0.5 <= -2, which is false, so it is clipped. Dividing anyway would give x -0.25 in NDC, looking safely inside')
    # camera + view axis
    cx, cy = 120, 200
    s.rect(cx - 16, cy - 45, 32, 90, INK)
    s.text(cx, cy + 70, 'camera', 12.5, INK, 'middle', 'bold')
    s.text(cx, cy - 62, 'looks along \u2212z (right)', 12, GREY, 'middle')
    arrow(s, cx + 20, cy, 380, cy, BLUE, 2.5, '7 4')
    s.text(270, cy + 36, 'in front: z negative', 12, BLUE, 'middle', 'bold')
    bx, by = 90, 320
    s.circle(bx, by, 8, RED)
    s.text(bx + 16, by + 4, 'behind: view point (1, 1, 2), clip w = \u22122', 12.5, RED, 'start', 'bold')
    arrow(s, bx, cy + 50, bx, by - 10, RED, 2, '5 4')
    s.text(430, 130, 'clip test:  \u2212w \u2264 x \u2264 w', 14, weight='bold', anchor='start')
    s.text(430, 160, 'reads  2 \u2264 0.5 \u2264 \u22122  \u2014 false: clipped', 12.5, RED, 'start', 'bold')
    s.text(430, 196, 'divide anyway: x/w = \u22120.25', 12.5, anchor='start')
    s.text(430, 222, 'looks inside NDC [\u22121, 1] \u2014 but it is behind you', 12.5, GREY, 'start')
    s.save('part2-transform-behind.svg', OUT)


# ---------------------------------------------------------------- lesson 29
def raster_edge_fill():
    # WE1: triangle (0,0) (6,0) (0,6); edges AB, BC, CA
    def E(a, b, p):
        return (b[0] - a[0]) * (p[1] - a[1]) - (b[1] - a[1]) * (p[0] - a[0])
    A, B, C = (0, 0), (6, 0), (0, 6)
    def vals(p):
        return (E(A, B, p), E(B, C, p), E(C, A, p))
    assert vals((0.5, 0.5)) == (3, 30, 3)
    assert vals((5.5, 0.5)) == (3, 0, 33)      # exactly on BC
    assert vals((5.5, 1.5)) == (9, -6, 33)     # outside BC
    inside = [(i + 0.5, j + 0.5) for i in range(7) for j in range(7)
              if all(v >= 0 for v in vals((i + 0.5, j + 0.5)))]
    assert len(inside) == 21
    s = Svg(720, 440, 'Filling the triangle (0, 0), (6, 0), (0, 6) by edge functions. A pixel centre is covered when all three edge values are zero or positive. '
                      'Centre (0.5, 0.5) gives 3, 30, 3: inside. Centre (5.5, 0.5) gives 3, 0, 33: the middle edge is exactly 0, the centre lies on the hypotenuse, and zero counts as covered. '
                      'Centre (5.5, 1.5) gives 9, -6, 33: outside. 21 pixel centres pass, close to the triangle area of 18')
    x0, y0, sc = 90, 350, 52
    def P(p):
        return (x0 + p[0] * sc, y0 - p[1] * sc)
    for i in range(6):
        for j in range(6):
            cx, cy = x0 + i * sc, y0 - (j + 1) * sc
            cov = (i + 0.5, j + 0.5) in inside
            s.rect(cx, cy, sc, sc, BLUE if cov else '#f3f4f6', opacity=0.35 if cov else 1, stroke=GREY)
    tri = [P(A), P(B), P(C)]
    s.path('M ' + ' L '.join(f'{a:.1f} {b:.1f}' for a, b in tri) + ' Z', RED, 3)
    for lab, p, col, dx, dy, anc in [('(0.5, 0.5): 3, 30, 3 in', (0.5, 0.5), GREEN, 14, 4, 'start'),
                                     ('(5.5, 0.5): 3, 0, 33 on edge', (5.5, 0.5), ORANGE, 0, 40, 'middle'),
                                     ('(5.5, 1.5): 9, \u22126, 33 out', (5.5, 1.5), RED, 14, 4, 'start')]:
        X, Y = P(p)
        s.circle(X, Y, 8, col, INK)
        s.text(X + dx, Y + dy, lab, 12, col, anc, 'bold')
    s.text(520, 90, '21 centres pass all three tests', 13, weight='bold', anchor='start')
    s.text(520, 118, 'triangle area = 18, so 21 is close', 12.5, GREY, 'start')
    s.text(520, 146, 'zero counts as covered:', 12.5, ORANGE, 'start', 'bold')
    s.text(520, 172, 'on the hypotenuse exactly', 12.5, anchor='start')
    s.save('part2-raster-edge-fill.svg', OUT)


def raster_barycentric_colour():
    # WE2: same triangle, colours A red B green C blue, point (1.5,1.5): lambdas (0.5,0.25,0.25)
    lam = (0.5, 0.25, 0.25)
    cols = [(255, 0, 0), (0, 255, 0), (0, 0, 255)]
    mix = tuple(sum(lam[i] * cols[i][c] for i in range(3)) for c in range(3))
    assert close(mix, (127.5, 63.75, 63.75))
    s = Svg(720, 420, 'Barycentric colour at pixel centre (1.5, 1.5) in the triangle (0, 0), (6, 0), (0, 6) with red, green and blue corners. '
                      'The weights are 0.5 for A, 0.25 for B and 0.25 for C, so the colour is (127.5, 63.75, 63.75): half-strength red with quarter green and blue')
    x0, y0, sc = 90, 330, 52
    def P(p):
        return (x0 + p[0] * sc, y0 - p[1] * sc)
    A, B, C, Pp = (0, 0), (6, 0), (0, 6), (1.5, 1.5)
    for p, q, col in [(A, Pp, ORANGE), (B, Pp, GREEN), (C, Pp, BLUE)]:
        a, b = P(p), P(q)
        s.line(a[0], a[1], b[0], b[1], col, 2.5)
    tri = [P(A), P(B), P(C)]
    s.path('M ' + ' L '.join(f'{a:.1f} {b:.1f}' for a, b in tri) + ' Z', INK, 2.5)
    for p, lab, col, dx, dy in [(A, 'A (0,0) red', RED, -8, 24), (B, 'B (6,0) green', GREEN, 10, 10), (C, 'C (0,6) blue', BLUE, 14, 20)]:
        X, Y = P(p)
        s.circle(X, Y, 8, col)
        s.text(X + dx, Y + dy, lab, 12.5, col, 'start' if dx > 0 else 'end', 'bold')
    X, Y = P(Pp)
    s.circle(X, Y, 8, INK)
    s.text(X + 14, Y - 14, 'P (1.5, 1.5)', 12.5, INK, 'start', 'bold')
    x = 450
    s.text(x, 90, 'weights from the edge functions:', 13, weight='bold', anchor='start')
    for k, t in enumerate(('\u03bb_A = 18/36 = 0.5', '\u03bb_B = 9/36 = 0.25', '\u03bb_C = 9/36 = 0.25', 'sum = 1.0',
                          'colour = (127.5, 63.75, 63.75)')):
        s.text(x, 126 + k * 32, t, 12.5, RED if k == 4 else INK, 'start', 'bold' if k == 4 else 'normal')
    s.rect(x, 300, 150, 46, '#804040', stroke=GREY)
    s.text(x + 75, 322, 'the blended swatch', 11.5, 'white', 'middle', 'bold')
    s.save('part2-raster-barycentric-colour.svg', OUT)


def raster_perspective_correct():
    # WE3: edge A(w=1,a=0) to B(w=4,a=12), screen midpoint lambdas 0.5/0.5
    num = 0.5 * (0 / 1) + 0.5 * (12 / 4)
    den = 0.5 * (1 / 1) + 0.5 * (1 / 4)
    corr = num / den
    naive = 0.5 * 0 + 0.5 * 12
    assert close((num, den, corr, naive), (1.5, 0.625, 2.4, 6.0))
    s = Svg(720, 400, 'Perspective-correct interpolation along one edge. Near end attribute 0 at w = 1, far end attribute 12 at w = 4. At the screen midpoint, '
                      'straight interpolation gives 6. Interpolating attribute over w and 1 over w then dividing gives 1.5 over 0.625 = 2.4, correctly pulled toward the near end')
    x0, y0, L = 100, 300, 440
    s.line(x0, y0, x0 + L, y0, INK, 3)
    s.circle(x0, y0, 9, BLUE); s.circle(x0 + L, y0, 9, RED)
    s.text(x0, y0 - 34, 'near: a=0, w=1', 12.5, BLUE, 'middle', 'bold')
    s.text(x0 + L, y0 - 34, 'far: a=12, w=4', 12.5, RED, 'middle', 'bold')
    mx = x0 + L / 2
    s.circle(mx, y0, 8, GREEN)
    s.text(mx, y0 + 34, 'screen midpoint', 12.5, INK, 'middle', 'bold')
    # naive midpoint marker (same place) vs correct position a=2.4 -> fraction along screen?
    # correct value 2.4 corresponds to attribute fraction 0.2 linearly in attribute space; show on second bar
    y2 = 215
    s.line(x0, y2, x0 + L, y2, GREY, 2)
    s.circle(x0 + 0.2 * L, y2, 8, GREEN)
    s.text(x0 + 0.2 * L, y2 - 22, 'correct value 2.4 sits here', 12.5, GREEN, 'middle', 'bold')
    s.circle(x0 + 0.5 * L, y2, 8, ORANGE)
    s.text(x0 + 0.5 * L + 90, y2 + 28, 'naive 6 sits at the middle', 12.5, ORANGE, 'start', 'bold')
    s.text(100, 100, 'numerator: 0.5\u00d70 + 0.5\u00d7(12/4) = 1.5', 13, anchor='start', weight='bold')
    s.text(100, 128, 'denominator: 0.5\u00d71 + 0.5\u00d7(1/4) = 0.625', 13, anchor='start')
    s.text(100, 156, 'correct attribute = 1.5 / 0.625 = 2.4   (naive = 6)', 13, RED, 'start', 'bold')
    s.save('part2-raster-perspective-correct.svg', OUT)


def raster_zbuffer_steps():
    # WE4: clear 1.0; red 0.6 passes; blue 0.3 passes; green 0.45 fails
    buf = 1.0; steps = []
    for name, d in [('red', 0.6), ('blue', 0.3), ('green', 0.45)]:
        passed = d < buf
        if passed:
            buf = d
        steps.append((name, d, passed, buf))
    assert steps == [('red', 0.6, True, 0.6), ('blue', 0.3, True, 0.3), ('green', 0.45, False, 0.3)]
    cols = {'red': RED, 'blue': BLUE, 'green': GREEN}
    s = Svg(740, 400, 'The z-buffer at one pixel. Cleared to 1.0, far. Red at depth 0.6 passes and is stored. Blue at 0.3 is nearer: passes and replaces red. '
                      'Green at 0.45 is farther than the stored 0.3: fails and is discarded. The pixel ends blue however the three fragments arrived')
    s.text(370, 36, 'one pixel, buffer cleared to 1.0 (far)', 13, weight='bold')
    x, y = 60, 80
    for name, d, passed, stored in [('start', None, None, 1.0)] + steps:
        col = GREY if name == 'start' else cols[name]
        s.rect(x, y, 150, 110, col, opacity=0.25, stroke=col, width=2)
        s.circle(x + 75, y + 34, 14, col)
        lab = f'buffer {stored:g}' if d is None else f'{name} d={d:g}'
        s.text(x + 75, y + 66, lab, 12.5, col, 'middle', 'bold')
        sub = 'cleared' if d is None else ('pass: stored' if passed else 'fail: kept')
        s.text(x + 75, y + 90, sub, 12, GREEN if passed else (GREY if d is None else RED), 'middle', 'bold')
        if x < 560:
            arrow(s, x + 154, y + 55, x + 176, y + 55, INK, 2.5)
        x += 176
    s.text(370, 250, 'final pixel: blue, buffer 0.3', 15, BLUE, 'middle', 'bold')
    s.text(370, 282, 'arrive in any order: the smallest depth still ends stored', 12.5, GREY, 'middle')
    s.text(370, 330, 'smaller depth = nearer here; conventions that keep larger depth just flip the test', 12, GREY, 'middle')
    s.save('part2-raster-zbuffer-steps.svg', OUT)


def raster_blend_order_fresh():
    # WE5: white base; red a=0.5, blue a=0.25 both orders
    def over(top, a, dst):
        return tuple(a * t + (1 - a) * d for t, d in zip(top, dst))
    white = (1, 1, 1); red = (1, 0, 0); blue = (0, 0, 1)
    rb = over(blue, 0.25, over(red, 0.5, white))    # red first, then blue
    br = over(red, 0.5, over(blue, 0.25, white))    # blue first, then red
    assert close(rb, (0.75, 0.375, 0.625)) and close(br, (0.875, 0.375, 0.5)) and rb != br
    def sw(c):
        return '#%02x%02x%02x' % tuple(round(255 * v) for v in c)
    s = Svg(720, 420, 'Blending order with unequal alphas over white. Red (alpha 0.5) then blue (alpha 0.25): white to (1, 0.5, 0.5) to (0.75, 0.375, 0.625). '
                      'Blue then red: white to (0.75, 0.75, 1) to (0.875, 0.375, 0.5). The red and blue channels both differ, so transparent order matters')
    rows = [('red first, then blue', [((1, 0.5, 0.5), 'white \u2192 red\u00d70.5'), (rb, 'then blue\u00d70.25')], RED),
            ('blue first, then red', [((0.75, 0.75, 1), 'white \u2192 blue\u00d70.25'), (br, 'then red\u00d70.5')], BLUE)]
    for ri, (lab, cells, col) in enumerate(rows):
        y = 80 + ri * 170
        s.text(60, y - 18, lab, 13.5, col, 'start', 'bold')
        for ci, (c, note) in enumerate(cells):
            X = 60 + ci * 330
            s.rect(X, y, 260, 84, sw(c), stroke=GREY, width=1.5)
            s.text(X + 130, y + 36, f'({c[0]:g}, {c[1]:g}, {c[2]:g})', 13, 'white' if sum(c) < 1.6 else INK, 'middle', 'bold')
            s.text(X + 130, y + 60, note, 12, 'white' if sum(c) < 1.6 else INK, 'middle')
            if ci == 0:
                arrow(s, X + 264, y + 42, X + 326, y + 42, INK, 2.5)
    s.text(360, 400, 'same two layers, different order, different red channel: 0.75 vs 0.875', 13, weight='bold')
    s.save('part2-raster-blend-fresh.svg', OUT)


# ---------------------------------------------------------------- lesson 30
def shading_lambert_colour():
    # WE1: n=(0,0,1), l=(0.6,0,0.8) dot 0.8; albedo (0.8,0.2,0.1), Li = pi white -> (0.64,0.16,0.08)
    dot = 0.6 * 0 + 0 * 0 + 0.8 * 1
    assert close(dot, 0.8) and close(math.hypot(0.6, 0.8), 1.0)
    out = tuple(a * dot for a in (0.8, 0.2, 0.1))  # (rho/pi)*pi*dot per channel
    assert close(out, (0.64, 0.16, 0.08))
    s = Svg(720, 400, 'Lambertian shading at one point. Normal (0, 0, 1), light direction (0.6, 0, 0.8) already unit length, dot product 0.8. '
                      'With white light of intensity pi and albedo (0.8, 0.2, 0.1), the pi cancels and each channel is albedo times 0.8: (0.64, 0.16, 0.08)')
    O = (180, 300)
    s.line(70, 300, 320, 300, INK, 3)
    s.text(80, 326, 'surface, n = (0, 0, 1)', 12, INK, 'start', 'bold')
    arrow(s, O[0], O[1], O[0], O[1] - 150, BLUE, 3)
    s.text(O[0] + 14, O[1] - 140, 'n', 14, BLUE, 'start', 'bold')
    arrow(s, O[0], O[1], O[0] + 120, O[1] - 160, ORANGE, 3)
    s.text(O[0] + 112, O[1] - 172, 'l = (0.6, 0, 0.8)', 12.5, ORANGE, 'end', 'bold')
    s.circle(*O, 7, RED)
    x = 430
    s.text(x, 90, 'dot: 0\u00d70.6 + 0\u00d70 + 1\u00d70.8 = 0.8', 13, weight='bold', anchor='start')
    s.text(x, 126, 'L_o = (\u03c1/\u03c0) \u00d7 \u03c0 \u00d7 0.8 per channel:', 12.5, anchor='start')
    for k, (ch, a, o) in enumerate((('R', 0.8, 0.64), ('G', 0.2, 0.16), ('B', 0.1, 0.08))):
        s.text(x, 158 + k * 32, f'{ch}: {a} \u00d7 0.8 = {o}', 12.5, INK, 'start')
    s.rect(x, 270, 150, 46, '#a32914', stroke=GREY)
    s.text(x + 75, 292, 'the shaded colour', 11.5, 'white', 'middle', 'bold')
    s.text(x + 75, 310, '(0.64, 0.16, 0.08)', 11, 'white', 'middle')
    s.save('part2-shading-lambert-colour.svg', OUT)


def shading_two_lights():
    # WE2: albedo grey 0.5; A white dot .8 -> .4/channel; B tinted dot .6 -> (.3,.15,0); sum (.7,.55,.4)
    a_contrib = tuple(0.5 * 0.8 for _ in range(3))
    b_contrib = tuple(0.5 * 0.6 * t for t in (1.0, 0.5, 0.0))
    total = tuple(x + y for x, y in zip(a_contrib, b_contrib))
    assert close(a_contrib, (0.4, 0.4, 0.4)) and close(b_contrib, (0.3, 0.15, 0.0)) and close(total, (0.7, 0.55, 0.4))
    s = Svg(720, 420, 'Two lights summed at one point, grey albedo 0.5. Light A white, dot 0.8, contributes 0.4 per channel. Light B tinted (1, 0.5, 0), dot 0.6, contributes (0.3, 0.15, 0). '
                      'The sum is (0.7, 0.55, 0.4). A third light behind the surface would add 0 through the max(0, dot) clamp')
    O = (170, 310)
    s.line(60, 310, 340, 310, INK, 3)
    arrow(s, O[0], O[1], O[0], O[1] - 140, BLUE, 3)
    s.text(O[0] + 12, O[1] - 130, 'n', 14, BLUE, 'start', 'bold')
    arrow(s, O[0], O[1], O[0] + 110, O[1] - 147, ORANGE, 3)
    s.text(O[0] + 116, O[1] - 152, 'A: dot 0.8, white', 12.5, ORANGE, 'start', 'bold')
    arrow(s, O[0], O[1], O[0] - 140, O[1] - 84, GREEN, 3)
    s.text(28, O[1] - 52, 'B: dot 0.6, tinted', 12.5, GREEN, 'start', 'bold')
    s.circle(*O, 7, RED)
    x = 430
    s.text(x, 90, 'per light: albedo \u00d7 dot \u00d7 colour', 13, weight='bold', anchor='start')
    s.text(x, 126, 'A: 0.5 \u00d7 0.8 \u00d7 (1,1,1) = (0.4, 0.4, 0.4)', 12.5, anchor='start')
    s.text(x, 156, 'B: 0.5 \u00d7 0.6 \u00d7 (1,0.5,0) = (0.3, 0.15, 0)', 12.5, anchor='start')
    s.text(x, 196, 'sum = (0.7, 0.55, 0.4)', 14, RED, 'start', 'bold')
    s.rect(x, 230, 150, 46, '#b38c66', stroke=GREY)
    s.text(x + 75, 252, 'the summed colour', 11.5, 'white', 'middle', 'bold')
    s.text(x + 75, 270, '(0.7, 0.55, 0.4)', 11, 'white', 'middle')
    s.text(x, 316, 'behind-surface light: max(0, dot) = 0', 12, GREY, 'start')
    s.save('part2-shading-two-lights.svg', OUT)


def shading_specular():
    # WE3: n=(0,0,1) l=(0.6,0,0.8) v=(0,0,1); h=(0.6,0,1.8)/sqrt(3.6); n.h=0.9487; r=(-0.6,0,0.8) r.v=0.8
    nh = 1.8 / math.sqrt(3.6)
    blinn = 0.4 * nh ** 16
    phong = 0.4 * 0.8 ** 16
    assert close(nh, 0.948683, 1e-6) and close(blinn, 0.172187, 1e-5) and close(phong, 0.011259, 1e-5)
    s = Svg(720, 430, 'Specular terms at one point with normal up, light direction (0.6, 0, 0.8), viewer overhead (0, 0, 1). '
                      'The halfway vector is (0.32, 0, 0.95), so n dot h is 0.949 and Blinn-Phong gives 0.4 times 0.949 to the 16 = 0.172. '
                      'The reflection vector is (-0.6, 0, 0.8), r dot v is 0.8, and Phong gives 0.4 times 0.8 to the 16 = 0.011')
    O = (170, 320); sc = 150
    s.line(60, 320, 380, 320, INK, 3)
    vecs = [((0, 1), BLUE, 'n (and v)', -12, -8, 'end'), ((0.6, 0.8), ORANGE, 'l = (0.6, 0, 0.8)', 12, -8, 'start'),
            ((0.316, 0.949), GREEN, 'h = (0.32, 0, 0.95)', 34, -20, 'start'), ((-0.6, 0.8), PURPLE, 'r = (\u22120.6, 0, 0.8)', 12, -8, 'start')]
    for (vx, vy), col, lab, dx, dy, anc in vecs:
        # z-component drawn vertical, x horizontal
        arrow(s, O[0], O[1], O[0] + vx * sc, O[1] - vy * sc, col, 2.5)
        s.text(O[0] + vx * sc + dx, O[1] - vy * sc + dy, lab, 12, col, anc, 'bold')
    s.circle(*O, 7, RED)
    x = 460
    s.text(x, 90, 'ks = 0.4, shininess 16:', 13, weight='bold', anchor='start')
    s.text(x, 126, 'Blinn\u2013Phong: 0.4 \u00d7 0.949\u00b9\u2076 = 0.172', 12.5, GREEN, 'start', 'bold')
    s.text(x, 156, 'Phong:       0.4 \u00d7 0.8\u00b9\u2076  = 0.011', 12.5, PURPLE, 'start', 'bold')
    s.text(x, 196, 'same light, same viewer:', 12.5, anchor='start')
    s.text(x, 222, 'h stays near n where r has', 12.5, anchor='start')
    s.text(x, 248, 'already swung away from v', 12.5, anchor='start')
    s.text(x, 282, 'view overhead, light slanted:', 12, GREY, 'start')
    s.text(x, 306, 'the highlight the eye sees is', 12, GREY, 'start')
    s.text(x, 330, 'the halfway one', 12, GREY, 'start')
    s.save('part2-shading-specular.svg', OUT)


def shading_fresnel():
    # WE4: Schlick F0=0.04 at cos 1, 0.5, 0.1
    def F(c):
        return 0.04 + 0.96 * (1 - c) ** 5
    assert close((F(1), F(0.5), F(0.1)), (0.04, 0.07, 0.6068704))
    s = Svg(720, 400, 'Schlick Fresnel for a dielectric with F0 = 0.04. Head-on (cosine 1) reflectance is 0.04. At 60 degrees (cosine 0.5) it is 0.07. '
                      'Near grazing (cosine 0.1) it is 0.607. Reflectance barely moves until the angle grows, then rushes to 1 at grazing')
    x0, y0, w, h = 110, 330, 500, 240
    s.line(x0, y0, x0, y0 - h, INK, 2); s.line(x0, y0, x0 + w, y0, INK, 2)
    pts = []
    for i in range(101):
        c = i / 100
        X = x0 + (1 - c) * w       # angle grows to the right: head-on left, grazing right
        Y = y0 - F(c) * h
        pts.append((X, Y))
    s.path('M ' + ' L '.join(f'{a:.1f} {b:.1f}' for a, b in pts), BLUE, 3)
    for c, lab in [(1.0, 'head-on: 0.04'), (0.5, '60\u00b0: 0.07'), (0.1, 'grazing: 0.607')]:
        X = x0 + (1 - c) * w; Y = y0 - F(c) * h
        s.circle(X, Y, 7, RED)
        s.text(X, Y - 16, lab, 12.5, RED, 'middle', 'bold')
    s.text(x0 + w, y0 + 28, 'view angle \u2192 grazing', 12.5, weight='bold', anchor='end')
    s.text(x0, y0 + 28, 'head-on', 12, GREY, 'start')
    s.text(x0, y0 - h - 16, 'F (reflectance)', 12.5, weight='bold', anchor='start')
    s.text(430, 60, 'F = F\u2080 + (1 \u2212 F\u2080)(1 \u2212 cos\u03b8)\u2075', 13, weight='bold', anchor='start')
    s.save('part2-shading-fresnel.svg', OUT)


def shading_gamma():
    # WE5: sRGB 0.5 -> linear 0.5^2.2 = 0.2176; treating as linear overstates by 0.5/0.2176 = 2.30x
    lin = 0.5 ** 2.2
    assert close(lin, 0.217638, 1e-6) and close(0.5 / lin, 2.298, 1e-3)
    s = Svg(720, 400, 'The gamma curve y = x to the 2.2 against the line y = x. A mid-grey sRGB value 0.5 converts to linear 0.218. '
                      'Treating 0.5 as already linear overstates it by a factor of about 2.3, which is why mid-tones go dark when the conversion is skipped')
    x0, y0, w, h = 110, 330, 440, 240
    s.line(x0, y0, x0, y0 - h, INK, 2); s.line(x0, y0, x0 + w, y0, INK, 2)
    pts = [(x0 + w * i / 100, y0 - h * (i / 100) ** 2.2) for i in range(101)]
    s.path('M ' + ' L '.join(f'{a:.1f} {b:.1f}' for a, b in pts), BLUE, 3)
    s.line(x0, y0, x0 + w, y0 - h, GREY, 2, '7 4')
    X, Y = x0 + 0.5 * w, y0 - h * lin
    s.circle(X, Y, 8, RED)
    s.text(X + 14, Y - 10, 'sRGB 0.5 \u2192 linear 0.218', 13, RED, 'start', 'bold')
    X2, Y2 = x0 + 0.5 * w, y0 - 0.5 * h
    s.circle(X2, Y2, 8, ORANGE)
    s.text(X2 + 26, Y2 + 32, 'treated as linear: 0.5', 12.5, ORANGE, 'start', 'bold')
    s.line(X, Y, X2, Y2, RED, 1.5, '4 3')
    s.text(x0 + w, y0 + 28, 'value', 12.5, weight='bold', anchor='end')
    s.text(x0, y0 - h - 16, 'converted value', 12.5, weight='bold', anchor='start')
    s.text(430, 60, 'blue: y = x^2.2', 12.5, BLUE, 'start', 'bold')
    s.text(430, 86, 'grey dashed: y = x (no conversion)', 12.5, GREY, 'start')
    s.text(430, 122, 'factor at mid-grey: 0.5 / 0.218 \u2248 2.3\u00d7', 12.5, RED, 'start', 'bold')
    s.save('part2-shading-gamma.svg', OUT)


# ---------------------------------------------------------------- lesson 31
def texture_bilinear():
    # WE1: texel centres (0,0)=200 (1,0)=100 (0,1)=50 (1,1)=0 at (0.25,0.5)
    bottom = 200 + 0.25 * (100 - 200)
    top = 50 + 0.25 * (0 - 50)
    result = bottom + 0.5 * (top - bottom)
    assert close((bottom, top, result), (175.0, 37.5, 106.25))
    s = Svg(720, 450, 'Bilinear filtering of four texels with values 200, 100, 50 and 0 at their centres. At the sample point (0.25, 0.5): along the bottom row the mix is 175, '
                      'along the top row 37.5, and halfway up between them the result is 106.25')
    x0, y0, c = 100, 320, 176
    vals = {(0, 0): 200, (1, 0): 100, (0, 1): 50, (1, 1): 0}
    for (tx, ty), v in vals.items():
        # texel square centred on its centre coordinate: square from centre-0.5..+0.5 in texel units
        X, Y = x0 + tx * c, y0 - ty * c
        s.rect(X - c / 2, Y - c / 2, c, c, '#%02x%02x%02x' % (v, v, v), stroke=INK, width=1.5)
        s.text(X, Y + 5, str(v), 15, 'white' if v < 160 else INK, 'middle', 'bold')
    px, py = x0 + 0.25 * c, y0 - 0.5 * c
    s.circle(px, py, 9, RED, INK)
    s.text(px + 16, py - 14, 'sample (0.25, 0.5)', 12.5, RED, 'start', 'bold')
    s.text(60, 436, 'texel centres at integer coordinates; each square is one texel\u2019s cell', 12, GREY, 'start')
    x = 440
    s.text(x, 100, 'bottom row: 200 + 0.25\u00d7(\u2212100) = 175', 12.5, anchor='start')
    s.text(x, 132, 'top row:    50 + 0.25\u00d7(\u221250)  = 37.5', 12.5, anchor='start')
    s.text(x, 164, 'halfway up: 175 + 0.5\u00d7(37.5 \u2212 175)', 12.5, anchor='start')
    s.text(x, 196, '           = 106.25', 13, RED, 'start', 'bold')
    s.text(x, 236, 'nearest texel would give 200:', 12.5, GREY, 'start')
    s.text(x, 262, 'bilinear blends all four by distance', 12.5, GREY, 'start')
    s.save('part2-texture-bilinear.svg', OUT)


def texture_mip_choice():
    # WE2: footprint 32x32 -> level 5 (512->16); footprint 64x4 -> worst level 6
    assert math.log2(32) == 5 and 512 // 2 ** 5 == 16
    assert math.log2(64) == 6 and 512 // 2 ** 6 == 8
    s = Svg(720, 420, 'Choosing a mip level from the footprint. A pixel covering 32 by 32 texels selects level 5 of a 512 texture, where one texel is 16 by 16: texel about pixel. '
                      'A stretched footprint 64 by 4 selects level 6 from the worst axis under trilinear filtering, blurring the sharp axis too; anisotropic filtering samples along the long axis at a sharper level')
    cases = [('square footprint\n32 \u00d7 32 texels', 'level 5', '512 \u2192 16 \u00d7 16', BLUE),
             ('stretched footprint\n64 \u00d7 4 texels', 'level 6 (worst axis)', '512 \u2192 8 \u00d7 8', RED),
             ('same footprint,\nanisotropic', 'several samples\nat level 5 along x', 'sharp axis kept', GREEN)]
    for i, (foot, lev, res, col) in enumerate(cases):
        x = 40 + i * 235
        s.rect(x, 90, 205, 150, col, opacity=0.13, stroke=col, width=2)
        for k, line in enumerate(foot.split('\n')):
            s.text(x + 102, 126 + k * 22, line, 12.5, INK, 'middle', 'bold')
        s.text(x + 102, 186, lev.replace('\n', ' '), 12.5, col, 'middle', 'bold')
        s.text(x + 102, 212, res, 12, GREY, 'middle')
    s.text(360, 290, 'level = log\u2082(worst footprint axis), because each level halves the texture', 13, weight='bold')
    s.text(360, 322, '32 texels across \u2192 level 5; 64 across \u2192 level 6', 12.5, GREY, 'middle')
    s.text(360, 362, 'trilinear picks by the worst axis: the 4-texel axis gets level-6 blur it did not need', 12.5, RED, 'middle', 'bold')
    s.save('part2-texture-mip-choice.svg', OUT)


def texture_wrap_modes():
    # WE3: u=-0.25 and u=1.25 under repeat/mirror/clamp
    def repeat(u):
        return u - math.floor(u)
    def mirror(u):
        m = u - 2 * math.floor(u / 2)
        return m if m <= 1 else 2 - m
    assert close(repeat(-0.25), 0.75) and close(mirror(-0.25), 0.25)
    assert close(repeat(1.25), 0.25) and close(mirror(1.25), 0.75)
    assert max(0.0, min(1.0, -0.25)) == 0.0 and max(0.0, min(1.0, 1.25)) == 1.0
    s = Svg(720, 430, 'Wrap modes at u = -0.25 and u = 1.25. Repeat wraps into [0, 1]: 0.75 and 0.25. Mirror folds back: 0.25 and 0.75. Clamp pins to the edge: 0 and 1. '
                      'The same texture repeats or folds, but the samples land in different places')
    x0, sc = 80, 190
    s.line(x0, 150, x0 + 3 * sc, 150, INK, 2.5)
    for v in (-1, 0, 1, 2):
        s.line(x0 + (v + 1) * sc, 138, x0 + (v + 1) * sc, 162, INK, 2)
        s.text(x0 + (v + 1) * sc, 182, str(v), 12, INK, 'middle', 'bold')
    s.text(x0 + sc / 2, 120, 'texture spans u in [0, 1]', 12, BLUE, 'middle', 'bold')
    for u, lab, col, y in [(-0.25, 'u = \u22120.25', RED, 230), (1.25, 'u = 1.25', ORANGE, 310)]:
        X = x0 + (u + 1) * sc
        s.circle(X, 150, 8, col, INK)
        s.text(X, y - 18, lab, 13, col, 'middle', 'bold')
        results = [('repeat', repeat(u)), ('mirror', mirror(u)), ('clamp', max(0.0, min(1.0, u)))]
        for i, (name, r) in enumerate(results):
            RX = 90 + i * 220
            s.text(RX, y + 22, f'{name} \u2192 {r:g}', 13, col, 'start', 'bold')
            s.circle(x0 + (r + 1) * sc, 150, 6, col, INK)
    s.text(360, 400, 'repeat: u \u2212 floor(u);  mirror: fold every other tile;  clamp: pin to [0, 1]', 12.5, GREY, 'middle')
    s.save('part2-texture-wrap.svg', OUT)


def texture_mip_memory():
    # WE4: 256x256 RGBA (4 B), sum texels levels 256..1
    sizes = [256 // 2 ** i for i in range(9)]
    texels = sum(n * n for n in sizes)
    assert sizes == [256, 128, 64, 32, 16, 8, 4, 2, 1] and texels == 87381
    assert texels * 4 == 349524 and 256 * 256 * 4 == 262144
    s = Svg(720, 410, 'Mip chain memory for a 256 by 256 RGBA texture at 4 bytes per texel. Level 0 is 262144 bytes. All nine levels down to 1 by 1 total 87381 texels, '
                      '349524 bytes: one third more than level 0 alone, the 4/3 of the geometric series')
    x0, y0 = 110, 330
    s.line(x0, y0, x0, y0 - 230, INK, 2); s.line(x0, y0, x0 + 480, y0, INK, 2)
    for i, n in enumerate(sizes):
        h = max(3, (n * n) / (256 * 256) * 220)
        bx = x0 + 14 + i * 52
        s.rect(bx, y0 - h, 36, h, BLUE, opacity=0.7)
        if 0 < i < 5:
            s.text(bx + 18, y0 - h - 10, str(n), 11.5, BLUE, 'middle', 'bold')
        elif i == 8:
            s.text(bx + 18, y0 - 22, '1', 11.5, BLUE, 'middle', 'bold')
    s.text(x0 + 480, y0 + 26, 'mip level (each side halves)', 12, weight='bold', anchor='end')
    s.text(210, 70, 'level 0: 256\u00d7256 \u00d7 4 B = 262144 B', 13, weight='bold', anchor='start')
    s.text(210, 100, 'whole chain: 87381 texels \u00d7 4 B = 349524 B', 13, RED, 'start', 'bold')
    s.text(210, 130, 'extra cost: 87380 B \u2248 +33%', 12.5, GREY, 'start')
    s.save('part2-texture-mip-memory.svg', OUT)


def texture_compression_memory():
    # WE5: 1024x1024 RGBA uncompressed vs BC1 (4 bits/texel) vs BC7 (8 bits/texel), level 0 only
    px = 1024 * 1024
    assert px * 4 == 4194304 and px // 2 == 524288 and px * 1 == 1048576
    s = Svg(720, 400, 'Memory for a 1024 by 1024 texture at level 0. Uncompressed RGBA at 4 bytes per texel: 4194304 bytes (4 MiB). BC1 at 4 bits per texel: 524288 bytes (8 to 1). '
                      'BC7 at 8 bits per texel: 1048576 bytes (4 to 1). Fixed block sizes keep every texel randomly accessible')
    bars = [('uncompressed\nRGBA 32 bits/texel', 4194304, GREY), ('BC7\n8 bits/texel (4:1)', 1048576, BLUE), ('BC1\n4 bits/texel (8:1)', 524288, GREEN)]
    x0, y0 = 120, 322
    s.line(x0, y0, x0, y0 - 220, INK, 2); s.line(x0, y0, x0 + 520, y0, INK, 2)
    for i, (lab, v, col) in enumerate(bars):
        h = v / 4194304 * 200
        bx = x0 + 36 + i * 165
        s.rect(bx, y0 - h, 95, h, col, opacity=0.7)
        s.text(bx + 47, y0 - h - 12, f'{v:,}', 12, col, 'middle', 'bold')
        s.text(bx + 47, y0 + 24, lab.replace('\n', ' '), 11, col, 'middle', 'bold')
    s.text(460, 60, 'bytes, 1024\u00d71024 level 0', 13, weight='bold', anchor='start')
    s.save('part2-texture-compression.svg', OUT)


# ---------------------------------------------------------------- lesson 32
def gpu_stage_trace():
    # WE1: cube 24 stored vertices, 12 triangles; each triangle covers 21 fragments (lesson 29 count)
    verts, tris, per_tri = 24, 12, 21
    frags = tris * per_tri
    assert frags == 252 and verts * 1 == 24
    s = Svg(760, 440, 'One indexed cube traced through the pipeline stages. The vertex shader runs once per stored vertex: 24 invocations for the 24 attribute-split corners. '
                      'Clipping passes all 12 triangles (assumed). The rasteriser produces 21 fragments per triangle, 252 in all, and the fragment shader runs once per fragment: 252 invocations')
    stages = [('vertex buffer\n24 stored vertices', BLUE), ('vertex shader\n24 invocations', BLUE),
              ('clip + cull\n12 triangles pass', GREY), ('rasteriser\n21 fragments each', GREY),
              ('fragment shader\n252 invocations', ORANGE), ('depth + blend\n\u2192 framebuffer', GREY)]
    x, y, w, h = 30, 70, 220, 86
    for i, (t, col) in enumerate(stages):
        r, c_ = divmod(i, 3)
        X, Y = x + c_ * (w + 34), y + r * (h + 70)
        l1, l2 = t.split('\n')
        s.rect(X, Y, w, h, col, opacity=0.13, stroke=col, width=1.8)
        s.text(X + w / 2, Y + 38, l1, 13, col, 'middle', 'bold')
        s.text(X + w / 2, Y + 62, l2, 12.5, INK, 'middle')
        if c_ < 2:
            arrow(s, X + w + 3, Y + h / 2, X + w + 31, Y + h / 2, INK, 2.5)
        elif r == 0:
            arrow(s, X + w / 2, Y + h + 4, X + w / 2, Y + h + 64, INK, 2.5)
    s.text(380, 346, 'vertex work scales with vertices (24); fragment work with covered pixels (252)', 13, weight='bold')
    s.text(380, 374, 'assumed: all triangles pass clipping, each covers 21 pixel centres', 12, GREY, 'middle')
    s.text(380, 408, 'blue/orange: stages you program; grey: fixed-function you configure', 12.5, GREY, 'middle')
    s.save('part2-gpu-stage-trace.svg', OUT)


def gpu_resolution_test():
    # WE2: 1920x1080 -> 960x540 is 1/4 pixels; fps 30 -> 31 (unchanged) => CPU-bound
    full = 1920 * 1080; half = 960 * 540
    assert full == 2073600 and half == 518400 and full // half == 4
    s = Svg(720, 420, 'The resolution test. At 1920 by 1080 the frame rate is 30 fps over 2073600 pixels. Halving each dimension quarters the pixels to 518400, but the frame rate stays 30 fps. '
                      'Fragment work quartered and nothing sped up, so the bottleneck is not the GPU fragments: it is the CPU submitting work')
    cases = [('1920\u00d71080\n2073600 pixels', 30, BLUE), ('960\u00d7540\n518400 pixels (1/4)', 31, GREEN)]
    x0, y0 = 130, 330
    s.line(x0, y0, x0, y0 - 200, INK, 2); s.line(x0, y0, x0 + 380, y0, INK, 2)
    for i, (lab, fps, col) in enumerate(cases):
        h = fps / 40 * 180
        bx = x0 + 50 + i * 180
        s.rect(bx, y0 - h, 90, h, col, opacity=0.7)
        s.text(bx + 45, y0 - h - 12, f'{fps} fps', 13, col, 'middle', 'bold')
        s.text(bx + 45, y0 + 24, lab.replace('\n', ' '), 11.5, col, 'middle', 'bold')
    s.text(480, 110, 'pixels quartered, fps flat', 14, RED, 'start', 'bold')
    s.text(480, 142, '\u2192 not fragment-bound:', 12.5, anchor='start')
    s.text(480, 168, 'look at draw calls and', 12.5, anchor='start')
    s.text(480, 194, 'CPU submission, not shaders', 12.5, anchor='start')
    s.text(480, 232, 'GPU-bound would have sped up', 12, GREY, 'start')
    s.text(480, 258, 'toward 4\u00d7 (fragment work \u00f7 4)', 12, GREY, 'start')
    s.save('part2-gpu-resolution-test.svg', OUT)


def gpu_stage_work():
    # WE3: one triangle, 3 vertices, 50000 fragments
    frags, verts = 50000, 3
    assert frags // verts == 16666 and frags / verts > 1000
    s = Svg(720, 400, 'Invocation counts for one big triangle covering 50000 fragments. Work moved to the vertex shader runs 3 times, once per vertex. '
                      'The same work in the fragment shader runs 50000 times, once per fragment: over sixteen thousand times as often')
    rows = [('per-object uniform', '1', BLUE, 'set once for the draw'), ('vertex shader', '3', GREEN, 'once per vertex'),
            ('fragment shader', '50000', ORANGE, 'once per covered fragment')]
    y = 110
    for lab, n, col, note in rows:
        s.text(80, y, lab, 13, col, 'start', 'bold')
        s.text(330, y, n, 15, col, 'start', 'bold')
        s.text(470, y, note, 12, GREY, 'start')
        y += 56
    s.text(80, y + 20, '50000 / 3 \u2248 16667\u00d7 more invocations in the fragment shader', 13, RED, 'start', 'bold')
    s.text(80, y + 54, 'exact only when the interpolated result is what you wanted:', 12.5, anchor='start')
    s.text(80, y + 80, 'moving work upstream trades invocations for interpolation error', 12.5, anchor='start')
    s.save('part2-gpu-stage-work.svg', OUT)


def gpu_buffering_trace():
    # WE4: GPU lag 2 frames; copies needed 3. Simulate: CPU frame f writes copy f%N; GPU reads frame f-2's copy.
    def safe(ncopies, lag):
        # frame f reuses the copy of frame f-N; the GPU is still reading frame f-lag.
        # Safe iff the reused frame is already finished: f-N < f-lag, i.e. N > lag.
        return all(f - ncopies < f - lag for f in range(ncopies, 12))
    assert safe(3, 2) and not safe(2, 2)
    s = Svg(720, 420, 'Buffer cycling with the GPU two frames behind. With three copies, frames 0 to 5 cycle copies A, B, C, A, B, C while the GPU still reads the frame two back: '
                      'every write lands on a copy whose frame is finished. With two copies, frame 4 would overwrite copy A while the GPU still reads frame 2 from it')
    frames = list(range(6))
    copies3 = ['A', 'B', 'C', 'A', 'B', 'C']
    y = 100
    s.text(80, y - 30, 'triple buffering (N=3, lag 2):', 13, weight='bold', anchor='start')
    for f, c in zip(frames, copies3):
        x = 80 + f * 100
        s.rect(x, y, 84, 64, BLUE, opacity=0.13, stroke=BLUE, width=1.8)
        s.text(x + 42, y + 28, f'frame {f}', 12, INK, 'middle', 'bold')
        s.text(x + 42, y + 50, f'copy {c}', 12, BLUE, 'middle', 'bold')
    s.text(80, y + 104, 'CPU writes frame f into copy f mod 3; GPU at that moment reads frame f\u22122: different copy, safe', 12.5, GREY, 'start')
    s.text(80, y + 140, 'double buffering (N=2) fails at frame 4: copy A still holds frame 2, still being read', 12.5, RED, 'start', 'bold')
    s.text(80, y + 176, 'rule: copies needed = GPU lag + 1; fences tell the CPU when a copy is free', 12.5, anchor='start')
    s.save('part2-gpu-buffering.svg', OUT)


def gpu_warp_divergence():
    # WE5: path A 10 instr, path B 6 instr; uniform A =10/warp; divergent =16/warp; 1-of-32 active = 1/32 efficiency on B path
    assert 10 + 6 == 16 and close(1 / 32, 0.03125)
    s = Svg(720, 420, 'Warp divergence costs. All 32 threads take path A: 10 instructions per warp. One thread takes path B as well: the warp executes A then B, 16 instructions, '
                      'with one thread active on B: 1 of 32 lanes useful there. Uniform branches cost only the taken path')
    rows = [('all threads: path A only', '10 instr / warp', BLUE), ('any thread: path B too', '10 + 6 = 16 instr / warp', RED),
            ('uniform branch (whole draw)', 'taken path only', GREEN)]
    y = 110
    for lab, v, col in rows:
        s.text(70, y, lab, 13, col, 'start', 'bold')
        s.text(430, y, v, 12.5, INK, 'start')
        y += 52
    s.text(70, y + 22, 'divergent warp: both paths run, serialised, masked lanes idle', 13, RED, 'start', 'bold')
    s.text(70, y + 54, 'path B with 1 of 32 threads active: 3.125% lane efficiency on that path', 12.5, anchor='start')
    s.save('part2-gpu-warp-divergence.svg', OUT)


# ---------------------------------------------------------------- lesson 33
def ray_sphere_hit():
    # WE1: o=(0,1,2) d=(0,0,1) centre (0,1,7) r=2: (t-5)^2=4, t=3 hit, point (0,1,5)
    o = (0, 1, 2); c = (0, 1, 7); r = 2
    L = tuple(c[i] - o[i] for i in range(3))
    tca = L[2]  # d=(0,0,1), d.L = 5
    disc = tca * tca - (sum(v * v for v in L) - r * r)
    assert tca == 5 and disc == 4
    t_hit = tca - math.sqrt(disc)
    assert t_hit == 3
    hit = tuple(o[i] + (0, 0, 1)[i] * t_hit for i in range(3))
    assert hit == (0, 1, 5)
    s = Svg(720, 400, 'Ray sphere hit in the z-y plane. Ray from o (0, 1, 2) along +z meets sphere centre (0, 1, 7) radius 2. '
                      'The quadratic (t-5) squared = 4 gives t = 3 and t = 7; the nearer positive root t = 3 is the hit at (0, 1, 5), the second root is the exit')
    ox, oy, sc = 90, 230, 46
    def P(z, y):
        return (ox + z * sc, oy - (y - 1) * sc)
    s.line(P(0, 1)[0], P(0, 1)[1], P(10, 1)[0], P(10, 1)[1], GREY, 1.5, '6 4')
    cx, cy = P(7, 1)
    s.circle(cx, cy, 2 * sc, BLUE, BLUE)
    s.circle(cx, cy, 2 * sc, '#dbeafe', BLUE)
    arrow(s, *P(1, 1), *P(4.4, 1), ORANGE, 3)
    for z, lab, col in [(2, 'o at z=2', INK), (5, 'hit t=3: (0,1,5)', RED), (7, 'centre z=7', BLUE), (9, 'exit t=7', GREY)]:
        X, Y = P(z, 1)
        s.circle(X, Y, 7, col)
        dy = -52 if z == 5 else (36 if z in (2, 7) else -52)
        s.text(X, Y + dy, lab, 12, col, 'middle', 'bold')
    s.text(90, 80, '(z axis \u2192, sphere slice)', 12, GREY, 'start')
    s.text(430, 90, '(t\u22125)\u00b2 = 4  \u2192  t = 3 or 7', 13, weight='bold', anchor='start')
    s.text(430, 120, 'nearer positive root = hit', 12.5, RED, 'start', 'bold')
    s.save('part2-ray-sphere-hit.svg', OUT)


def ray_sphere_cases():
    # WE2: o=(0,0,0) d=(1,0,0): miss centre(6,3,0)r2 disc<0; behind centre(-4,0,0)r1 roots -5,-3; inside centre(0,0,0)r2 roots -2,2
    def roots(c, r):
        L = c; tca = L[0]
        disc = tca * tca - (sum(v * v for v in L) - r * r)
        if disc < 0:
            return None
        s = math.sqrt(disc)
        return (tca - s, tca + s)
    assert roots((6, 3, 0), 2) is None
    assert roots((-4, 0, 0), 1) == (-5, -3)
    assert roots((0, 0, 0), 2) == (-2, 2)
    s = Svg(720, 430, 'Three ray sphere cases with ray from origin along +x. Miss: centre (6, 3, 0) radius 2, closest approach 3, discriminant negative. '
                      'Behind: centre (-4, 0, 0) radius 1, roots -5 and -3, both behind the origin. Inside: origin at the centre of a radius 2 sphere, roots -2 and 2, hit at the exit t = 2')
    panels = [('miss: closest approach 3 > r=2', (6, 3), 2, 'disc < 0: no roots', RED),
              ('behind: roots \u22125, \u22123', (-4, 0), 1, 'no t > 0: no hit', ORANGE),
              ('inside: roots \u22122, 2', (0, 0), 2, 'hit = exit at t = 2', GREEN)]
    for i, (lab, cen, r, note, col) in enumerate(panels):
        ox = 40 + i * 235; oy = 250
        def P(pt, ox=ox, oy=oy):
            return (ox + 55 + (pt[0]) * 13, oy - pt[1] * 13)
        s.text(ox + 110, 80, lab, 12, col, 'middle', 'bold')
        s.line(P((-6, 0))[0], P((0, 0))[1], P((9, 0))[0], P((0, 0))[1], GREY, 1.5, '6 4')
        cx, cy = P(cen)
        s.circle(cx, cy, r * 13, col, col)
        s.circle(cx, cy, r * 13, '#f3f4f6', col)
        oxp, oyp = P((0, 0))
        s.circle(oxp, oyp, 6, INK)
        s.text(oxp, oyp + 30, 'o', 12, INK, 'middle', 'bold')
        s.text(ox + 110, oy + 86, note, 12, col, 'middle', 'bold')
    s.text(360, 390, 'discriminant < 0: miss. both roots < 0: behind. one root > 0: that root is the hit', 12.5, GREY, 'middle')
    s.save('part2-ray-sphere-cases.svg', OUT)


def ray_shading_hit():
    # WE3: hit (0,1,5) on centre (0,1,7) r2, n=(0,0,-1); light dir (0,0,-1) dot 1; blocker centre (0,1,1) r=0.5 on shadow ray
    n = (0, 0, -1); l = (0, 0, -1)
    dot = sum(a * b for a, b in zip(n, l))
    assert dot == 1
    # shadow ray o=(0,1,5) d=(0,0,-1), blocker c=(0,1,1): L=(0,0,-4), tca=4, disc=16-(16-0.25)=0.25 roots 3.5,4.5
    tca, disc = 4, 16 - (16 - 0.25)
    assert close(disc, 0.25) and close(tca - math.sqrt(disc), 3.5)
    s = Svg(720, 420, 'Shading a hit point and testing its shadow. The ray hits (0, 1, 5) with normal (0, 0, -1) facing the light head-on: dot 1, diffuse would be the full albedo. '
                      'But a blocker sphere at (0, 1, 1) radius 0.5 sits on the shadow ray at t = 3.5, so the point is in shadow and direct light contributes 0')
    ox, oy, sc = 90, 230, 46
    def P(z, y=1):
        return (ox + z * sc, oy - (y - 1) * sc)
    cx, cy = P(7)
    s.circle(cx, cy, 2 * sc, '#dbeafe', BLUE)
    bx, by = P(1)
    s.circle(bx, by, 0.5 * sc, '#fee2e2', RED)
    hx, hy = P(5)
    s.circle(hx, hy, 9, INK)
    arrow(s, hx, hy, hx - 90, hy, GREEN, 3)  # normal/light direction toward -z (left)
    s.text(hx - 98, hy + 28, 'n, l = (0,0,\u22121): dot = 1', 12, GREEN, 'end', 'bold')
    s.text(hx, hy - 70, 'hit (0,1,5)', 12.5, INK, 'middle', 'bold')
    arrow(s, hx, hy, bx + 24, by, ORANGE, 2.5, '7 4')
    s.text(bx + 8, by - 52, 'blocker hit at t = 3.5', 12.5, ORANGE, 'start', 'bold')
    s.text(bx, by + 52, 'blocker (0,1,1) r=0.5', 12, RED, 'middle', 'bold')
    s.text(450, 90, 'unshadowed diffuse would be albedo \u00d7 1', 12.5, anchor='start')
    s.text(450, 120, 'shadowed: direct light = 0', 13.5, RED, 'start', 'bold')
    s.text(60, 392, 'one shadow ray toward the light; any hit on it means shadowed', 12.5, GREY, 'start')
    s.save('part2-ray-shading-hit.svg', OUT)


def ray_sah_cost():
    # WE4: A=100; splits: (20,10|80,90)=74; (50,50|50,50)=50; (10,40|90,60)=58
    def cost(al, nl, ar, nr):
        return al / 100 * nl + ar / 100 * nr
    assert (cost(20, 10, 80, 90), cost(50, 50, 50, 50), cost(10, 40, 90, 60)) == (74, 50, 58)
    s = Svg(720, 420, 'Surface area heuristic costs for splitting a box of area 100. Split 1 areas 20 and 80 with 10 and 90 objects costs 74. '
                      'Split 2 areas 50 and 50 with 50 objects each costs 50 and wins. Split 3 areas 10 and 90 costs 58')
    splits = [('split 1', 20, 10, 80, 90, 74, RED), ('split 2 (wins)', 50, 50, 50, 50, 50, GREEN), ('split 3', 10, 40, 90, 60, 58, GREY)]
    y = 100
    for lab, al, nl, ar, nr, c, col in splits:
        s.text(110, y - 18, lab, 13, col, 'start', 'bold')
        s.rect(110, y, al * 3.2, 52, col, opacity=0.3, stroke=col)
        s.rect(110 + al * 3.2, y, ar * 3.2, 52, col, opacity=0.12, stroke=col)
        s.text(110 + al * 1.6, y + 32, f'A={al}, n={nl}', 12, col, 'middle', 'bold')
        s.text(110 + al * 3.2 + ar * 1.6, y + 32, f'A={ar}, n={nr}', 12, INK, 'middle')
        s.text(560, y + 32, f'cost = {c}', 13, col, 'start', 'bold')
        y += 92
    s.text(360, 392, 'cost = (A_L/A)\u00b7n_L + (A_R/A)\u00b7n_R: minimise expected objects tested', 12.5, GREY, 'middle')
    s.save('part2-ray-sah.svg', OUT)


def ray_recursion_count():
    # WE5: Whitted, every hit spawns reflect+refract; maxDepth=2: calls 1+2+4=7
    levels = [2 ** d for d in range(3)]
    assert levels == [1, 2, 4] and sum(levels) == 7
    s = Svg(720, 430, 'Whitted recursion counted with a depth cap of 2. Depth 0: the primary ray, 1 call. Depth 1: reflected and refracted rays from the mirror hit, 2 calls. '
                      'Depth 2: each spawns two more, 4 calls, then the cap stops recursion. 7 trace calls in all, shadow rays excluded')
    pos = [(360, 60, 'depth 0: primary ray\n1 call', BLUE), (190, 190, 'depth 1: reflect', ORANGE), (530, 190, 'depth 1: refract', PURPLE),
           (90, 320, 'depth 2', GREY), (290, 320, 'depth 2', GREY), (430, 320, 'depth 2', GREY), (630, 320, 'depth 2', GREY)]
    edges = [(0, 1), (0, 2), (1, 3), (1, 4), (2, 5), (2, 6)]
    for a, b in edges:
        s.line(pos[a][0], pos[a][1] + 26, pos[b][0], pos[b][1] - 26, GREY, 2)
    for x, y, t, col in pos:
        s.rect(x - 62, y - 26, 124, 52, col, opacity=0.15, stroke=col, width=1.8)
        lines = t.split('\n')
        s.text(x, y - 2, lines[0], 12, col, 'middle', 'bold')
        if len(lines) > 1:
            s.text(x, y + 16, lines[1], 11.5, INK, 'middle')
    s.text(360, 400, 'calls per depth: 1, 2, 4 \u2014 total 7 at cap 2; each extra depth level doubles the tree', 13, weight='bold')
    s.save('part2-ray-recursion.svg', OUT)


# ---------------------------------------------------------------- lesson 34
def anim_smoothstep():
    # WE1: A=0 B=100 segment; linear vs smoothstep positions at t=.25,.5,.75
    def ss(t):
        return t * t * (3 - 2 * t)
    assert [round(ss(t) * 100, 4) for t in (0.25, 0.5, 0.75)] == [15.625, 50.0, 84.375]
    s = Svg(720, 400, 'Easing a move from 0 to 100. Linear interpolation gives 25, 50 and 75 at quarters. Smoothstep eases the fraction first: 0.15625, 0.5 and 0.84375, giving 15.625, 50 and 84.375: '
                      'slow at both ends, fast in the middle, and 50 at halfway either way')
    x0, y0, w, h = 110, 330, 440, 230
    s.line(x0, y0, x0, y0 - h, INK, 2); s.line(x0, y0, x0 + w, y0, INK, 2)
    s.line(x0, y0, x0 + w, y0 - h, GREY, 2, '7 4')
    pts = [(x0 + w * i / 100, y0 - h * ss(i / 100)) for i in range(101)]
    s.path('M ' + ' L '.join(f'{a:.1f} {b:.1f}' for a, b in pts), BLUE, 3)
    for t in (0.25, 0.5, 0.75):
        X, Y = x0 + w * t, y0 - h * ss(t)
        s.circle(X, Y, 7, RED)
        s.text(X, Y - 16, f'{ss(t) * 100:g}', 12.5, RED, 'middle', 'bold')
    s.text(x0 + w, y0 + 26, 't (segment progress)', 12, weight='bold', anchor='end')
    s.text(x0, y0 - h + 16, 'position 0 \u2192 100', 12.5, weight='bold', anchor='start')
    s.text(190, 50, 'blue: smoothstep', 12.5, BLUE, 'start', 'bold')
    s.text(190, 76, 'grey dashed: linear (25, 50, 75)', 12.5, GREY, 'start')
    s.save('part2-anim-smoothstep.svg', OUT)


def anim_slerp():
    # WE2: q0 identity, q1 = 90deg about z (quat angle 45deg); slerp angles even, nlerp bunch/length
    th = math.radians(45)
    expect = {0.25: (0.7857, 0.2759, 22.5), 0.5: (0.5412, 0.5412, 45.0), 0.75: (0.2759, 0.7857, 67.5)}
    for t, (ew0, ew1, ea) in expect.items():
        w0 = math.sin((1 - t) * th) / math.sin(th); w1 = math.sin(t * th) / math.sin(th)
        q = (w0 + w1 * math.cos(th), w1 * math.sin(th))
        ang = 2 * math.degrees(math.atan2(q[1], q[0]))
        assert close((w0, w1), (ew0, ew1), 1e-3) and close(ang, ea, 0.1) and close(math.hypot(*q), 1.0, 1e-9)
    s = Svg(720, 420, 'SLERP between rotations 0 and 90 degrees. The quaternion angle is 45 degrees. At t = 0.25 the sine weights are 0.786 and 0.276 and the result is 22.5 degrees exactly on the arc. '
                      'At t = 0.5 both weights are 0.541 and the result is 45 degrees, unit length. Normalised lerp at t = 0.25 gives 21.6 degrees instead: bunched near the ends')
    O = (170, 330); R = 210
    def P(deg):
        a = math.radians(deg)
        return (O[0] + R * math.cos(a), O[1] - R * math.sin(a))
    arc = [P(d) for d in range(0, 91, 3)]
    s.path('M ' + ' L '.join(f'{a:.1f} {b:.1f}' for a, b in arc), BLUE, 3)
    s.line(O[0], O[1], *P(90), GREY, 1.5, '6 4'); s.line(O[0], O[1], *P(0), GREY, 1.5, '6 4')
    for d, col, lab in [(0, INK, '0\u00b0'), (22.5, RED, 'slerp 22.5\u00b0'), (45, RED, '45\u00b0'), (67.5, RED, '67.5\u00b0'), (90, INK, '90\u00b0')]:
        X, Y = P(d)
        s.circle(X, Y, 7, col)
        s.text(X + 8, Y - 10, lab, 12, col, 'start', 'bold')
    for d in (21.6, 68.4):
        X, Y = P(d)
        s.circle(X, Y, 6, ORANGE, INK)
    s.text(450, 110, 'orange dots: normalised lerp', 12.5, ORANGE, 'start', 'bold')
    s.text(450, 136, 'at t = 0.25: 21.6\u00b0, not 22.5\u00b0', 12.5, anchor='start')
    s.text(450, 172, 'slerp weights at t=0.25:', 12.5, anchor='start')
    s.text(450, 198, '0.786 \u00b7 q0 + 0.276 \u00b7 q1', 12.5, BLUE, 'start', 'bold')
    s.text(450, 232, 'result stays unit length for all t', 12.5, GREY, 'start')
    s.save('part2-anim-slerp.svg', OUT)


def anim_skinning():
    # WE5: identity (4,1), bent (3,0), weights .75/.25 -> (3.75, .75); 180 twist matrices average to zero (2D)
    res = (0.75 * 4 + 0.25 * 3, 0.75 * 1 + 0.25 * 0)
    assert close(res, (3.75, 0.75))
    avg180 = tuple(((1 if i == j else 0) + (-1 if i == j else 0)) / 2 for i in (0, 1) for j in (0, 1))
    assert avg180 == (0, 0, 0, 0)
    s = Svg(720, 420, 'Linear blend skinning at an elbow with uneven weights. Vertex (4, 1): bone 1 (unbent) puts it at (4, 1), bone 2 bent 90 degrees puts it at (3, 0). '
                      'Weights 0.75 and 0.25 blend to (3.75, 0.75). At a 180 degree twist the two rotation matrices average to the zero matrix and the joint collapses')
    O = (90, 300); sc = 40
    def P(p):
        return (O[0] + p[0] * sc, O[1] - p[1] * sc)
    s.line(*P((0, 0)), *P((4, 0)), BLUE, 5)
    s.line(*P((4, 0)), *P((8, 0)), GREY, 3)
    s.line(*P((4, 0)), *P((4, 4)), GREEN, 3)
    for p, col, lab, dx, dy, anc in [((4, 1), RED, 'vertex (4, 1)', -12, -14, 'end'), ((3, 0), GREEN, 'bone 2: (3, 0)', -12, 26, 'end'), ((3.75, 0.75), PURPLE, 'blend (3.75, 0.75)', 14, 20, 'start')]:
        X, Y = P(p)
        s.circle(X, Y, 8, col, INK)
        s.text(X + dx, Y + dy, lab, 12.5, col, anc, 'bold')
    s.text(460, 110, '0.75 \u00d7 (4, 1) + 0.25 \u00d7 (3, 0)', 13, weight='bold', anchor='start')
    s.text(460, 140, '= (3.75, 0.75)', 13, PURPLE, 'start', 'bold')
    s.text(460, 182, '180\u00b0 twist: (I + R\u2081\u2088\u2080)/2 = zero', 12.5, RED, 'start', 'bold')
    s.text(460, 210, 'the candy wrapper: the joint collapses', 12.5, GREY, 'start')
    s.save('part2-anim-skinning.svg', OUT)


def anim_accumulator():
    # WE3: h=0.01; frames [.025,.005,.03,.012]
    acc = 0.0; steps_per = []
    for f in (0.025, 0.005, 0.03, 0.012):
        acc += f
        n = int(acc / 0.01 + 1e-9)
        acc -= n * 0.01
        steps_per.append(n)
    assert steps_per == [2, 1, 3, 1] and close(acc, 0.002) and close(acc / 0.01, 0.2)
    s = Svg(720, 420, 'Fixed timestep accumulator with step h = 0.01 seconds. Frame times 0.025, 0.005, 0.03, 0.012 seconds run 2, 1, 3, 1 physics steps, '
                      'leaving 0.002 seconds in the accumulator: render interpolation alpha 0.2 between the last two physics states. 7 steps in all, none skipped or doubled')
    frames = [(0.025, 2, 0.005), (0.005, 1, 0.0), (0.03, 3, 0.0), (0.012, 1, 0.002)]
    y = 110
    s.text(70, y - 24, 'frame time', 12, GREY, 'start', 'bold')
    s.text(300, y - 24, 'physics steps', 12, GREY, 'start', 'bold')
    s.text(480, y - 24, 'accumulator left', 12, GREY, 'start', 'bold')
    for ft, n, left in frames:
        col = BLUE if n else GREY
        s.text(70, y, f'{ft:g} s', 13, INK, 'start', 'bold')
        for k in range(n):
            s.rect(300 + k * 34, y - 16, 26, 20, col, opacity=0.55, stroke=col)
        s.text(480, y, f'{left:g} s', 13, RED if left else INK, 'start', 'bold')
        y += 52
    s.text(70, y + 16, 'total: 7 fixed steps; leftover 0.002 s \u2192 render alpha = 0.002 / 0.01 = 0.2', 13, RED, 'start', 'bold')
    s.text(70, y + 52, 'variable frame times in, fixed physics steps out: same sim on every machine', 12.5, GREY, 'start')
    s.save('part2-anim-accumulator.svg', OUT)


def anim_euler_steps():
    # WE4: drop from y=10, dt=0.5, semi-implicit vs explicit, 2 steps
    def run(mode):
        y, v, pts = 10.0, 0.0, [(0, 10.0)]
        for k in range(1, 3):
            if mode == 'semi':
                v -= 9.81 * 0.5
                y += v * 0.5
            else:
                y += v * 0.5
                v -= 9.81 * 0.5
            pts.append((k * 0.5, y))
        return pts, v
    semi, vs = run('semi'); expl, ve = run('expl')
    assert all(abs(a - b) < 1e-9 for a, b in zip([y for _, y in semi], [10.0, 7.5475, 2.6425])) and close(vs, -9.81)
    assert all(abs(a - b) < 1e-9 for a, b in zip([y for _, y in expl], [10.0, 10.0, 7.5475]))
    s = Svg(720, 430, 'Semi-implicit against explicit Euler dropping from rest at height 10 with dt = 0.5 seconds, gravity 9.81. '
                      'Semi-implicit updates velocity first: after 1 second height 2.64. Explicit moves with the old velocity: height 7.55 after 1 second, one whole step behind')
    x0, ytop, scx, scy = 100, 80, 200, 24
    s.line(x0, ytop, x0, ytop + 280, INK, 2); s.line(x0, ytop + 10 * scy, x0 + 460, ytop + 10 * scy, INK, 2)
    s.text(x0 + 430, ytop + 10 * scy + 22, 'ground y=0', 12, GREY, 'end')
    for pts, col, lab in [(semi, BLUE, 'semi-implicit: v first, then move'), (expl, RED, 'explicit: move with old v')]:
        native = [(x0 + t * scx, ytop + (10 - y) * scy) for t, y in pts]
        s.path('M ' + ' L '.join(f'{a:.1f} {b:.1f}' for a, b in native), col, 3)
        for (X, Y), (t, yv) in zip(native, pts):
            s.circle(X, Y, 7, col)
            s.text(X + 12, Y - 10, f'y={yv:g}', 12, col, 'start', 'bold')
        s.text(native[-1][0] + 16, native[-1][1] + 4, lab, 12.5, col, 'start', 'bold')
    s.text(300, 42, 'dt = 0.5 s: visibly coarse, which is the point', 12.5, GREY, 'start')
    s.save('part2-anim-euler-steps.svg', OUT)


# ---------------------------------------------------------------- lesson 39
def adobe_raster_memory():
    # WE1: bytes = W*H*(bpp/8)
    cases = [('1000\u00d71000 grey\n8 bits/pixel', 1000 * 1000 * 1, GREY),
             ('800\u00d7600 colour\n24 bits/pixel', 800 * 600 * 3, BLUE),
             ('1920\u00d71080 RGBA\n32 bits/pixel', 1920 * 1080 * 4, GREEN)]
    assert [c[1] for c in cases] == [1000000, 1440000, 8294400]
    s = Svg(720, 410, 'Uncompressed raster memory. A 1000 by 1000 greyscale image at 1 byte per pixel is 1000000 bytes. An 800 by 600 colour image at 3 bytes per pixel is 1440000 bytes. '
                      'A 1920 by 1080 RGBA image at 4 bytes per pixel is 8294400 bytes. Memory is width times height times bytes per pixel, before any compression')
    x0, y0 = 120, 330
    s.line(x0, y0, x0, y0 - 220, INK, 2); s.line(x0, y0, x0 + 520, y0, INK, 2)
    mx = 8294400
    for i, (lab, v, col) in enumerate(cases):
        h = v / mx * 200
        bx = x0 + 40 + i * 170
        s.rect(bx, y0 - h, 95, h, col, opacity=0.7)
        s.text(bx + 47, y0 - h - 12, f'{v:,}', 12, col, 'middle', 'bold')
        s.text(bx + 47, y0 + 24, lab.replace('\n', ' '), 11.5, col, 'middle', 'bold')
    s.text(430, 60, 'bytes = width \u00d7 height \u00d7 bytes/pixel', 13, weight='bold', anchor='start')
    s.text(430, 88, 'uncompressed, level 0: no mipmaps here', 12, GREY, 'start')
    s.save('part2-adobe-raster-memory.svg', OUT)


def adobe_scaling():
    # WE2: raster 200x200 RGB = 120000 B; saved at 2000x2000 = 12000000 B (100x). Vector path ~200 B assumed, size-independent.
    assert 200 * 200 * 3 == 120000 and 2000 * 2000 * 3 == 12000000 and 12000000 // 120000 == 100
    s = Svg(720, 460, 'Scaling a logo. A raster logo stored at 200 by 200 colour pixels is 120000 bytes. Displayed ten times bigger each pixel becomes a 10 by 10 block, and saving that display size as raster is 12000000 bytes, one hundred times more for ten times wider. '
                      'A vector logo stores path commands such as centre and radius, a few hundred bytes at any display size, redrawn sharp at every size')
    x0, y0, cell = 80, 210, 42
    pat = [[BLUE, BLUE, ORANGE, BLUE], [BLUE, ORANGE, ORANGE, BLUE], [BLUE, BLUE, ORANGE, BLUE]]
    for r in range(3):
        for c_ in range(4):
            s.rect(x0 + c_ * cell * 2, y0 - r * cell * 2, cell * 2, cell * 2, pat[r][c_], stroke=INK)
    s.text(x0 + 160, y0 + 112, 'raster: pixels stretched \u2192 blocks', 12.5, RED, 'middle', 'bold')
    s.text(x0 + 160, y0 + 138, '200\u00d7200 saved \u2192 2000\u00d72000: \u00d7100 bytes', 12, GREY, 'middle')
    cx, cy = 540, 170
    s.circle(cx, cy, 95, GREEN, GREEN)
    s.circle(cx, cy, 95, 'none', GREEN)
    s.text(cx, cy - 130, 'vector: circle centre + radius + fill', 12.5, GREEN, 'middle', 'bold')
    s.text(cx, 320, 'redrawn sharp at any size; file size unchanged', 12, GREY, 'middle')
    s.text(360, 440, 'same logo, two stores: pixels scale with area; paths do not', 13, weight='bold')
    s.save('part2-adobe-scaling.svg', OUT)


def adobe_formats():
    # WE3: photo 4000x3000 RGB raw 36,000,000 B; at assumed 12:1 JPEG 3,000,000 B. Layered model: 3 layers x 48,000,000 = 144,000,000 B raw.
    raw = 4000 * 3000 * 3
    assert raw == 36000000 and raw // 12 == 3000000 and 3 * 4000 * 3000 * 4 == 144000000
    s = Svg(720, 420, 'Format choice costs, with stated assumptions. A 4000 by 3000 colour photo is 36000000 bytes uncompressed. At an assumed 12 to 1 JPEG ratio it is 3000000 bytes. '
                      'A layered working file storing three full-size RGBA layers holds 144000000 bytes before compression: layers are editing power paid for in megabytes')
    bars = [('photo raw\n4000\u00d73000 RGB', 36000000, GREY), ('photo as JPEG\nassumed 12:1', 3000000, BLUE), ('3 RGBA layers\nraw model', 144000000, RED)]
    x0, y0 = 110, 330
    s.line(x0, y0, x0, y0 - 220, INK, 2); s.line(x0, y0, x0 + 540, y0, INK, 2)
    mx = 144000000
    for i, (lab, v, col) in enumerate(bars):
        h = max(4, v / mx * 200)
        bx = x0 + 36 + i * 175
        s.rect(bx, y0 - h, 100, h, col, opacity=0.7)
        s.text(bx + 50, y0 - h - 12, f'{v//1000000} MB', 12.5, col, 'middle', 'bold')
        s.text(bx + 50, y0 + 24, lab.replace('\n', ' '), 11, col, 'middle', 'bold')
    s.text(430, 55, 'ratios/layers are the example\u2019s stated assumptions', 12, GREY, 'start')
    s.save('part2-adobe-formats.svg', OUT)


# ---------------------------------------------------------------- lesson 40
def maya_workspace():
    s = Svg(720, 430, 'Maya workspace concepts, schematically: not a screenshot. The viewport shows the scene in perspective and orthographic views. '
                      'The outliner lists the scene hierarchy of objects and transforms. The channel box and attribute editor show and edit an object\u2019s transform values. '
                      'The timeline and graph editor hold animation keys over frames')
    box(s, 40, 60, 300, 180, 'viewport', BLUE, 14, 'the scene, several cameras')
    box(s, 380, 60, 300, 180, 'outliner', GREEN, 14, 'hierarchy: what contains what')
    box(s, 40, 270, 300, 110, 'channel box / attribute editor', ORANGE, 12.5, 'selected object\u2019s translate, rotate, scale')
    box(s, 380, 270, 300, 110, 'timeline + graph editor', PURPLE, 12.5, 'keys over frames; curves between them')
    s.text(360, 36, 'schematic panels \u2014 concepts for a first session, not a screenshot', 12.5, GREY, 'middle')
    s.text(360, 415, 'the four questions every session answers: what do I see, what exists, what are its values, when does it move', 12, weight='bold')
    s.save('part2-maya-workspace.svg', OUT)


def maya_poly_count():
    # WE1: plane 2x2 subdivisions: verts 3x3=9, quad faces 4, triangles 8 when triangulated. Cube primitive: 8 verts, 12 edges, 6 quad faces, 12 tris exported, 24 attr-split verts with normals/UV.
    assert 3 * 3 == 9 and 2 * 2 * 2 == 8
    assert 6 * 2 == 12 and 6 * 4 == 24
    s = Svg(720, 420, 'Polygon counts a modeller meets first. A plane with 2 by 2 subdivisions has 9 vertices in a 3 by 3 grid, 4 quad faces, and 8 triangles when triangulated for export. '
                      'A cube primitive has 8 corners, 12 edges and 6 quad faces; exported with normals and UVs it stores 24 vertices and 12 triangles, as in lesson 26')
    gx, gy, cell = 90, 90, 62
    for r in range(2):
        for c_ in range(2):
            X, Y = gx + c_ * cell, gy + r * cell
            s.rect(X, Y, cell, cell, BLUE, opacity=0.18, stroke=BLUE, width=2)
            s.line(X, Y, X + cell, Y + cell, GREY, 1.2, '5 4')
    for r in range(3):
        for c_ in range(3):
            s.circle(gx + c_ * cell, gy + r * cell, 6, RED)
    s.text(gx + 62, gy + 2 * cell + 34, 'plane, 2\u00d72 subdivisions: 9 verts, 4 quads = 8 tris', 12.5, BLUE, 'middle', 'bold')
    # cube schematic
    front = [(430, 220), (540, 220), (540, 120), (430, 120)]
    back = [(x + 46, y - 46) for x, y in front]
    for a, b in [(front[i], front[(i + 1) % 4]) for i in range(4)] + [(back[i], back[(i + 1) % 4]) for i in range(4)] + list(zip(front, back)):
        s.line(a[0], a[1], b[0], b[1], GREEN, 2.5)
    for p in front + back:
        s.circle(p[0], p[1], 6, RED)
    s.text(510, 270, 'cube primitive: 8 verts, 6 faces', 12.5, GREEN, 'middle', 'bold')
    s.text(510, 296, 'exported: 24 verts (normals/UV), 12 tris', 12.5, INK, 'middle')
    s.save('part2-maya-poly-count.svg', OUT)


def maya_timeline():
    # WE2: keys frame1 val0, frame25 val100, 24 fps. frame13 linear = 50. time span = (25-1)/24 = 1 s.
    assert (25 - 1) / 24 == 1.0
    v13 = 0 + (13 - 1) / (25 - 1) * (100 - 0)
    assert v13 == 50.0
    s = Svg(720, 420, 'Graph editor idea. Keys at frame 1 value 0 and frame 25 value 100. At 24 frames per second the keys are one second apart. '
                      'With linear tangents frame 13, halfway in time, has value 50. Stepped tangents would hold 0 until frame 25 and jump')
    x0, y0, w, h = 110, 330, 460, 220
    s.line(x0, y0, x0, y0 - h, INK, 2); s.line(x0, y0, x0 + w, y0, INK, 2)
    # linear curve
    s.line(x0, y0, x0 + w, y0 - h, PURPLE, 3)
    # stepped
    s.line(x0, y0, x0 + w, y0, GREY, 2, '7 4')
    s.line(x0 + w, y0, x0 + w, y0 - h, GREY, 2, '7 4')
    for fx, fy, lab in [(1, 0, 'key f1: 0'), (13, 50, 'f13: 50 (linear)')]:
        X = x0 + (fx - 1) / 24 * w; Y = y0 - fy / 100 * h
        s.circle(X, Y, 8, RED, INK)
        s.text(X, Y - 16, lab, 12, RED, 'middle', 'bold')
    X, Y = x0 + w, y0 - h
    s.circle(X, Y, 8, RED, INK)
    s.text(X - 12, Y + 30, 'key f25: 100', 12, RED, 'end', 'bold')
    s.text(x0 + w, y0 + 26, 'frame (24 fps: f1\u2192f25 = 1 s)', 12, weight='bold', anchor='end')
    s.text(x0, y0 - h - 14, 'value', 12.5, weight='bold', anchor='start')
    s.text(430, 70, 'purple: linear between keys', 12.5, PURPLE, 'start', 'bold')
    s.text(430, 96, 'grey dashed: stepped (hold, then jump)', 12.5, GREY, 'start')
    s.save('part2-maya-timeline.svg', OUT)


def maya_formats():
    # WE3: illustrative model - cube positions 24 verts x 3 numbers x 4 B = 288 B binary data; text at assumed 8 chars/number = 576 chars for the numbers alone.
    assert 24 * 3 * 4 == 288 and 24 * 3 * 8 == 576
    s = Svg(720, 430, 'Maya file formats, schematically. A .ma file is ASCII text: human-readable commands and numbers, larger and slower to parse, friendly to version control. '
                      'A .mb file is binary: compact and fast to load, opaque to a text editor. For the cube\u2019s 72 position numbers alone, binary data is 288 bytes; at an assumed 8 characters per number in text, 576 characters before any command words')
    # .ma card
    s.rect(40, 70, 310, 230, '#d1fae5', stroke=GREEN, width=2)
    s.text(195, 98, '.ma \u2014 Maya ASCII (schematic lines)', 12.5, GREEN, 'middle', 'bold')
    for k, line in enumerate(('// a cube, as text commands (schematic)', 'create transform "pCube1"', 'position numbers as text: 1.000000', '...one number per token...')):
        s.text(60, 134 + k * 30, line, 11.5, INK, 'start')
    s.text(195, 272, 'readable, diffable, bigger', 12, GREY, 'middle')
    # .mb card
    s.rect(380, 70, 310, 230, '#dbeafe', stroke=BLUE, width=2)
    s.text(535, 98, '.mb \u2014 Maya Binary', 12.5, BLUE, 'middle', 'bold')
    for k in range(4):
        s.text(535, 134 + k * 30, '\u00b7 \u00b7 \u00b7 packed bytes \u00b7 \u00b7 \u00b7'.replace('\u00b7', '\u2022'), 13, INK, 'middle')
    s.text(535, 272, 'compact, fast load, opaque', 12, GREY, 'middle')
    s.text(360, 340, 'position numbers alone: binary 72 \u00d7 4 B = 288 B; text at 8 chars/number = 576 chars', 12.5, weight='bold')
    s.text(360, 372, 'assumed text width, for the comparison: real .ma files also carry command words and structure', 12, GREY, 'middle')
    s.text(360, 408, 'native .ma/.mb reopen in Maya; renderers/games take exported meshes (e.g. FBX/OBJ)', 12.5, BLUE, 'middle', 'bold')
    s.save('part2-maya-formats.svg', OUT)


# ---------------------------------------------------------------- checkpoint 4
def checkpoint_asserts():
    """Every number in checkpoint-4.md, asserted before the paper is written."""
    # Q1 rendering equation: Le .3, fr .4: dirs (Li2 cos1), (Li1 cos.5) -> 1.3
    assert close(0.3 + 0.4 * 2 * 1 + 0.4 * 1 * 0.5, 1.3)
    # Q2 pixel white area: triangle base1 height.6 -> .3
    assert close(0.5 * 1 * 0.6, 0.3)
    # Q3 grid 4x4 verts: 16 verts, 18 tris (3x3 quads x2), 54 indices; bytes 16*12 + 54*2 = 300? (see paper: asked total)
    assert 16 * 12 + 18 * 3 * 2 == 300
    # Q4 SDF intersection max(-0.5, 1.5)
    assert max(-0.5, 1.5) == 1.5
    # Q5 value noise: bottom .5 top .4 sy smooth(.25)=.15625 -> .484375
    assert close(0.25 ** 2 * (3 - 2 * 0.25), 0.15625)
    assert close(0.5 + 0.15625 * (0.4 - 0.5), 0.484375)
    # Q6 L-system X->XXY, Y->X from X: lengths 1, 3, 7, 17
    s = 'X'
    for _ in range(3):
        s = ''.join({'X': 'XXY', 'Y': 'X'}[ch] for ch in s)
    assert len(s) == 17, s
    # Q7 clip (-1,2,.5,4): NDCx=-.25, W1000 pixel x = 375
    assert close((-1 / 4 + 1) / 2 * 1000, 375)
    # Q8 normal diag(4,1) on (1,1): (0.25,1) unit y = 1/sqrt(1.0625)
    assert close(1 / math.sqrt(1.0625), 0.970143, 1e-6)
    # Q10 z-buffer smaller-nearer: depths .7,.4,.55 -> stored .4
    buf = 1.0
    for d in (0.7, 0.4, 0.55):
        if d < buf:
            buf = d
    assert buf == 0.4
    # Q11 Lambert green: albedo .3 * dot .8
    assert close(0.3 * 0.8, 0.24)
    # Q12 Blinn: n.h = 1.8/sqrt(3.6), squared 0.9; ks .5 alpha2 -> .45
    assert close((1.8 / math.sqrt(3.6)) ** 2, 0.9) and close(0.5 * 0.9, 0.45)
    # Q13 bilinear (raw fractions, as in lesson 31): bottom 100, top 170, fy .25 -> 117.5
    assert close(40 + 0.75 * 80, 100) and close(80 + 0.75 * 120, 170)
    assert close(100 + 0.25 * (170 - 100), 117.5)
    # Q14 mirror: u=-0.6 -> mod2 1.4 -> fold 0.6
    m = -0.6 - 2 * math.floor(-0.6 / 2)
    assert close(2 - m, 0.6)
    # Q15 fragments: 30 tris x 80 = 2400
    assert 30 * 80 == 2400
    # Q17 ray-sphere: centre (6,0) r2 along +x: roots 4, 8; hit (4,0), normal (-1,0)
    disc = 36 - (36 - 4)
    assert disc == 4 and 6 - math.sqrt(disc) == 4 and 6 + math.sqrt(disc) == 8
    # Q18 SAH: A=80 split 20/60 n 30/70 -> 60
    assert close(20 / 80 * 30 + 60 / 80 * 70, 60)
    # Q19 accumulator h=.02 frames .05,.015 -> steps 2+1=3, leftover .005
    acc, tot = 0.0, 0
    for f in (0.05, 0.015):
        acc += f
        while acc >= 0.02 - 1e-12:
            tot += 1; acc -= 0.02
    assert tot == 3 and close(acc, 0.005)
    # Q20 semi-implicit dt .1: v = -9.81*.1
    assert close(-9.81 * 0.1, -0.981)
    print('checkpoint-4 numbers: all asserted')


def checkpoint_edgefill_29():
    # Q9: triangle (0,0) (8,0) (0,4); centres (i+.5, j+.5) with px+2py<=8  <=> i+2j<=6
    inside = [(i, j) for i in range(8) for j in range(4) if i + 2 * j <= 6]
    assert len(inside) == 16, inside
    s = Svg(720, 420, 'Covered pixel centres for the triangle (0, 0), (8, 0), (0, 4). The hypotenuse runs from (8, 0) to (0, 4): line x + 2y = 8. '
                      'Centres (i+0.5, j+0.5) pass when i + 2j <= 6: rows of 7, 5, 3 and 1 centres, 16 in all, equal to the triangle area of 16')
    x0, y0, sc = 90, 340, 56
    for i in range(8):
        for j in range(4):
            X, Y = x0 + i * sc, y0 - (j + 1) * sc
            cov = (i, j) in inside
            s.rect(X, Y, sc, sc, BLUE if cov else '#f3f4f6', opacity=0.35 if cov else 1, stroke=GREY)
            if cov:
                s.circle(X + sc / 2, Y + sc / 2, 5, RED)
    tri = [(x0, y0), (x0 + 8 * sc, y0), (x0, y0 - 4 * sc)]
    s.path('M ' + ' L '.join(f'{a:.1f} {b:.1f}' for a, b in tri) + ' Z', RED, 3)
    s.text(90, 378, '16 centres: rows 7, 5, 3, 1 \u2014 triangle area = 16', 13, weight='bold', anchor='start')
    s.text(90, 404, 'test: (i+0.5) + 2(j+0.5) \u2264 8  \u2194  i + 2j \u2264 6', 12.5, RED, 'start', 'bold')
    s.save('part2-checkpoint-edgefill.svg', OUT)


def checkpoint_ray_33():
    # Q17: o=(0,0) d=(1,0) centre (6,0) r2 in slice: hit t=4 at (4,0), exit t=8, normal (-1,0)
    s = Svg(720, 400, 'Ray sphere sketch answer. Ray from origin along +x meets circle centre (6, 0) radius 2. Roots t = 4 and t = 8. '
                      'Hit at (4, 0), the leftmost point, with outward normal (-1, 0) pointing back along the ray. The exit root is not shaded')
    ox, oy, sc = 90, 220, 52
    def P(x, y):
        return (ox + x * sc, oy - y * sc)
    cx, cy = P(6, 0)
    s.circle(cx, cy, 2 * sc, '#dbeafe', BLUE)
    arrow(s, *P(0, 0), *P(3.4, 0), ORANGE, 3)
    s.line(*P(4, 0), *P(8, 0), GREY, 2, '6 4')
    for pt, lab, col, dy in [((0, 0), 'origin o', INK, 34), ((4, 0), 'hit (4, 0), t=4', RED, -20), ((6, 0), 'centre (6, 0)', BLUE, 34), ((8, 0), 'exit t=8', GREY, 38)]:
        X, Y = P(*pt)
        s.circle(X, Y, 7, col)
        s.text(X, Y + dy, lab, 12, col, 'middle', 'bold')
    hx, hy = P(4, 0)
    arrow(s, hx, hy, hx - 70, hy, GREEN, 3)
    s.text(hx - 78, hy - 14, 'normal (\u22121, 0)', 12.5, GREEN, 'end', 'bold')
    s.text(430, 80, 'roots: t = 6 \u00b1 2 = 4, 8', 13, weight='bold', anchor='start')
    s.text(430, 108, 'smallest positive root = hit', 12.5, RED, 'start', 'bold')
    s.save('part2-checkpoint-ray.svg', OUT)


if __name__ == '__main__':
    rendering_one_pixel()
    rendering_equation_sum()
    rendering_pixel_area()
    rendering_noise()
    mesh_square_count()
    mesh_cube_bytes()
    mesh_cube_attributes()
    mesh_sdf_points()
    mesh_euler()
    procedural_value_noise()
    procedural_noise_line()
    procedural_midpoint()
    procedural_lsystem()
    procedural_fbm()
    transform_chain_point()
    transform_order()
    transform_normal()
    transform_depth_precision()
    transform_behind_camera()
    shading_lambert_colour()
    shading_two_lights()
    shading_specular()
    shading_fresnel()
    shading_gamma()
    gpu_stage_trace()
    gpu_resolution_test()
    gpu_stage_work()
    gpu_buffering_trace()
    gpu_warp_divergence()
    ray_sphere_hit()
    ray_sphere_cases()
    ray_shading_hit()
    ray_sah_cost()
    ray_recursion_count()
    anim_smoothstep()
    anim_slerp()
    anim_skinning()
    anim_accumulator()
    anim_euler_steps()
    adobe_raster_memory()
    adobe_scaling()
    adobe_formats()
    maya_workspace()
    maya_poly_count()
    maya_timeline()
    maya_formats()
    checkpoint_asserts()
    checkpoint_edgefill_29()
    checkpoint_ray_33()
    texture_bilinear()
    texture_mip_choice()
    texture_wrap_modes()
    texture_mip_memory()
    texture_compression_memory()
    raster_edge_fill()
    raster_barycentric_colour()
    raster_perspective_correct()
    raster_zbuffer_steps()
    raster_blend_order_fresh()
