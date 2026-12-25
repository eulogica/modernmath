#!/usr/bin/env python3
"""Draw the figures of the area Geometry as SVG files, in this folder.

Every point is computed from the definitions of the pages, in coordinates with the second
axis upwards; only the function `at` turns them into the coordinates of the picture.

Usage: python3 figures/make_geometry.py
"""
from math import atan2, cos, hypot, pi, sin, sqrt
from pathlib import Path

HERE = Path(__file__).resolve().parent
INK, SOFT, FAINT = "#25303b", "#5d6873", "#b7bfc6"
BLUE, BLUE_FILL, ORANGE = "#2f63b8", "#dbe6f7", "#c4661f"
SERIF = "'STIX Two Text','Times New Roman',Times,serif"


def svg(width, height, body, title):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" '
            f'viewBox="0 0 {width} {height}" role="img" aria-label="{title}">\n'
            f'<title>{title}</title>\n'
            f'<g font-family="{SERIF}" font-size="17" fill="{INK}">\n'
            + "\n".join(body) + "\n</g>\n</svg>\n")


def text(x, y, s, size=18, italic=True, color=INK):
    style = ' font-style="italic"' if italic else ""
    return (f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size}" text-anchor="middle" '
            f'fill="{color}"{style}>{s}</text>')


class Panel:
    """A picture with the origin at (cx, cy) and the second axis upwards."""

    def __init__(self, cx, cy):
        self.cx, self.cy, self.body = cx, cy, []

    def at(self, p):
        return self.cx + p[0], self.cy - p[1]

    def line(self, p, q, color=INK, width=1.5, dash=None):
        (x1, y1), (x2, y2) = self.at(p), self.at(q)
        d = f' stroke-dasharray="{dash}"' if dash else ""
        self.body.append(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" '
                         f'stroke="{color}" stroke-width="{width}"{d}/>')

    def circle(self, p, r, color=INK, width=1.5, fill="none"):
        x, y = self.at(p)
        self.body.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}" fill="{fill}" '
                         f'stroke="{color}" stroke-width="{width}"/>')

    def dot(self, p, color=INK):
        self.circle(p, 3.6, color, 1, color)

    def label(self, p, s, dx=0, dy=0, color=INK, size=18, italic=True):
        x, y = self.at(p)
        self.body.append(text(x + dx, y - dy + 6, s, size, italic, color))

    def angle(self, a, o, b, r, color=INK, width=1.4):
        """The arc of the angle at o between a and b, with the radius r."""
        s = atan2(a[1] - o[1], a[0] - o[0])
        t = atan2(b[1] - o[1], b[0] - o[0])
        turn = (t - s + pi) % (2 * pi) - pi
        x1, y1 = self.at((o[0] + r * cos(s), o[1] + r * sin(s)))
        x2, y2 = self.at((o[0] + r * cos(t), o[1] + r * sin(t)))
        self.body.append(f'<path d="M{x1:.1f},{y1:.1f} A{r},{r} 0 0 {0 if turn > 0 else 1} '
                         f'{x2:.1f},{y2:.1f}" fill="none" stroke="{color}" stroke-width="{width}"/>')

    def right_angle(self, a, o, b, r=11, color=INK):
        u = [(a[i] - o[i]) / hypot(a[0] - o[0], a[1] - o[1]) * r for i in (0, 1)]
        v = [(b[i] - o[i]) / hypot(b[0] - o[0], b[1] - o[1]) * r for i in (0, 1)]
        self.line((o[0] + u[0], o[1] + u[1]), (o[0] + u[0] + v[0], o[1] + u[1] + v[1]), color, 1.2)
        self.line((o[0] + v[0], o[1] + v[1]), (o[0] + u[0] + v[0], o[1] + u[1] + v[1]), color, 1.2)


def polar(r, degrees):
    return r * cos(degrees * pi / 180), r * sin(degrees * pi / 180)


def foot(p, a, b):
    """The foot of the perpendicular from p to the line through a and b."""
    u = (b[0] - a[0], b[1] - a[1])
    t = ((p[0] - a[0]) * u[0] + (p[1] - a[1]) * u[1]) / (u[0] ** 2 + u[1] ** 2)
    return a[0] + t * u[0], a[1] + t * u[1]


def inscribed_angles():
    r = 140
    left = Panel(180, 172)
    o, a, b = (0, 0), polar(r, 210), polar(r, 330)
    p, p2, q = polar(r, 118), polar(r, 62), polar(r, 285)
    left.circle(o, r)
    left.line(a, b, width=2)
    for end in (a, b):
        left.line(o, end, SOFT, 1.4, "6,4")
        left.line(p, end, BLUE)
        left.line(p2, end, BLUE)
        left.line(q, end, ORANGE)
    left.angle(a, p, b, 30, BLUE)
    left.angle(a, p2, b, 30, BLUE)
    left.angle(a, o, b, 20, SOFT)
    left.angle(a, q, b, 18, ORANGE)
    for x in (o, a, b, p, p2, q):
        left.dot(x)
    left.label(o, "O", 0, 17)
    left.label(a, "A", -16, -6)
    left.label(b, "B", 16, -6)
    left.label(p, "P", -9, 17)
    left.label(p2, "P′", 13, 17)
    left.label(q, "Q", 6, -19)
    left.label(p, "θ", 9, -45, BLUE)
    left.label(p2, "θ", -11, -45, BLUE)
    left.label(o, "2θ", 0, -36, SOFT)
    left.label(q, "π − θ", -6, 27, ORANGE, 16)
    left.body.append(text(180, 352, "(a)", 16, False, SOFT))

    right = Panel(590, 172)
    s = 105
    c, x = (45, 0), (-190, -40)
    d = hypot(x[0] - c[0], x[1] - c[1])
    base = atan2(x[1] - c[1], x[0] - c[0]) * 180 / pi
    t = polar(s, base - atan2(sqrt(d * d - s * s), s) * 180 / pi)
    t = (c[0] + t[0], c[1] + t[1])
    aim = (0, -52)                                  # the secant passes through this point
    u = ((aim[0] - x[0]), (aim[1] - x[1]))
    n = hypot(*u)
    u = (u[0] / n, u[1] / n)
    f = foot(c, x, aim)
    h = sqrt(s * s - (f[0] - c[0]) ** 2 - (f[1] - c[1]) ** 2)
    a2, b2 = (f[0] - h * u[0], f[1] - h * u[1]), (f[0] + h * u[0], f[1] + h * u[1])
    right.circle(c, s)
    right.line(x, b2, BLUE, 1.8)
    right.line(x, t, ORANGE, 1.8)
    right.line(c, t, SOFT, 1.4, "6,4")
    right.line(c, x, SOFT, 1.4, "6,4")
    right.right_angle(c, t, x, color=SOFT)
    for y in (c, x, t, a2, b2):
        right.dot(y)
    right.label(c, "O", 13, 8)
    right.label(x, "P", -14, 0)
    right.label(t, "T", -8, 16)
    right.label(a2, "A", -7, -18)
    right.label(b2, "B", 14, -8)
    right.body.append(text(590, 352, "(b)", 16, False, SOFT))
    return svg(780, 365, left.body + right.body,
               "Left: a circle with a chord; the angles over the chord at two points of one arc are "
               "equal, the angle at the centre is twice as large, and the angle at a point of the "
               "other arc is supplementary. Right: a tangent and a line that meets the circle in "
               "two points, both from a point outside")


def euler_line():
    r = 195
    fig = Panel(330, 212)
    o, a, b, c = (0, 0), polar(r, 52), polar(r, 208), polar(r, 332)
    h = (a[0] + b[0] + c[0], a[1] + b[1] + c[1])
    g, n = (h[0] / 3, h[1] / 3), (h[0] / 2, h[1] / 2)
    mids = [((x[0] + y[0]) / 2, (x[1] + y[1]) / 2)
            for x, y in ((b, c), (c, a), (a, b), (a, h), (b, h), (c, h))]
    feet = [foot(a, b, c), foot(b, c, a), foot(c, a, b)]
    fig.circle(o, r, SOFT, 1.3)
    fig.circle(n, r / 2, BLUE, 1.8, "none")
    for x, y in zip((a, b, c), feet):
        fig.line(x, y, FAINT, 1.4)
    for x, y in ((a, b), (b, c), (c, a)):
        fig.line(x, y, INK, 2)
    ends = [(-1.05 * h[0], -1.05 * h[1]), (1.95 * h[0], 1.95 * h[1])]
    fig.line(*ends, ORANGE, 1.8)
    for x in mids + feet:
        fig.dot(x, BLUE)
    for x in (a, b, c):
        fig.dot(x)
    for x in (o, g, n, h):
        fig.dot(x, ORANGE)
    fig.label(a, "A", 9, 14)
    fig.label(b, "B", -14, -10)
    fig.label(c, "C", 14, -10)
    for x, s in ((o, "O"), (g, "G"), (n, "N")):
        fig.label(x, s, 5, 16, ORANGE)
    fig.label(h, "H", 15, 18, ORANGE)               # to the right of the altitude
    # the nine-point circle passes through the nine points
    assert all(abs(hypot(x[0] - n[0], x[1] - n[1]) - r / 2) < 1e-6 for x in mids + feet)
    return svg(660, 430, fig.body, "A triangle with its circumscribed circle and its three altitudes, the Euler line "
               "through the circumcentre, the centroid, and the orthocentre, and the nine-point "
               "circle with its nine points")


def sphere_inversion():
    r, k = 125, 185
    fig = Panel(190, 190)
    o, f = (0, 0), (k, 0)
    d = (r * r / k, 0)
    fig.circle(o, r)
    fig.line((k, -165), (k, 170), BLUE, 2)
    fig.circle((d[0] / 2, 0), d[0] / 2, ORANGE, 2)
    p = (k, 120)
    q = tuple(r * r / (p[0] ** 2 + p[1] ** 2) * x for x in p)
    fig.line(o, p, SOFT, 1.4, "6,4")
    fig.line(o, f, SOFT, 1.4, "6,4")
    fig.line(q, d, SOFT, 1.2)
    fig.right_angle(o, q, d, 9, SOFT)
    fig.right_angle(o, f, p, 9, SOFT)
    for x in (o, f, d, p, q):
        fig.dot(x)
    fig.label(o, "O", -13, -8)
    fig.label(f, "F", 14, 0)
    fig.label(p, "P", 14, 4)
    fig.label(q, "ι(P)", -6, 18)
    fig.label(d, "ι(F)", 21, -16)
    fig.label((k, -150), "H", 15, 0, BLUE)
    fig.label((d[0] / 2, -d[0] / 2), "T", 0, -17, ORANGE)
    assert abs(hypot(q[0] - d[0] / 2, q[1]) - d[0] / 2) < 1e-9
    return svg(430, 380, fig.body, "The inversion in a circle: a line outside the circle is mapped to a smaller "
               "circle that passes through the centre")


if __name__ == "__main__":
    for name, draw in (("inscribed-angles", inscribed_angles), ("euler-line", euler_line),
                       ("sphere-inversion", sphere_inversion)):
        (HERE / f"{name}.svg").write_text(draw(), encoding="utf-8", newline="\n")
        print(name)
