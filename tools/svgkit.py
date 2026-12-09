"""Small toolkit for the flat-style SVG illustrations of the exams.

Used by exam1_images.py and exam2_images.py. Only the standard library is needed.
"""
import math
import os
import random


# ---------------------------------------------------------------- helpers
def f(v):
    return f"{v:.1f}".rstrip("0").rstrip(".")


def pts(points):
    return " ".join(f"{f(x)},{f(y)}" for x, y in points)


def lerp(a, b, t):
    return a + (b - a) * t


def lerp_pt(p, q, t):
    return (lerp(p[0], q[0], t), lerp(p[1], q[1], t))


class Scene:
    def __init__(self, w, h, seed):
        self.w, self.h = w, h
        self.rng = random.Random(seed)
        self.defs = []
        self.body = []
        self._gid = 0

    def gid(self, prefix):
        self._gid += 1
        return f"{prefix}{self._gid}"

    def linear(self, stops, x1=0, y1=0, x2=0, y2=1):
        gid = self.gid("g")
        parts = []
        for st in stops:
            o, c = st[0], st[1]
            op = f' stop-opacity="{st[2]}"' if len(st) > 2 else ""
            parts.append(f'<stop offset="{o}" stop-color="{c}"{op}/>')
        s = "".join(parts)
        self.defs.append(f'<linearGradient id="{gid}" x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}">{s}</linearGradient>')
        return f"url(#{gid})"

    def radial(self, stops):
        gid = self.gid("r")
        s = "".join(
            f'<stop offset="{o}" stop-color="{c}" stop-opacity="{op}"/>' for o, c, op in stops
        )
        self.defs.append(f'<radialGradient id="{gid}">{s}</radialGradient>')
        return f"url(#{gid})"

    def add(self, s):
        self.body.append(s)

    # -- primitives
    def rect(self, x, y, w, h, fill, extra=""):
        self.add(f'<rect x="{f(x)}" y="{f(y)}" width="{f(w)}" height="{f(h)}" fill="{fill}"{extra}/>')

    def poly(self, points, fill, extra=""):
        self.add(f'<polygon points="{pts(points)}" fill="{fill}"{extra}/>')

    def circle(self, x, y, r, fill, extra=""):
        self.add(f'<circle cx="{f(x)}" cy="{f(y)}" r="{f(r)}" fill="{fill}"{extra}/>')

    def path(self, d, fill, extra=""):
        self.add(f'<path d="{d}" fill="{fill}"{extra}/>')

    # -- scene pieces
    def sky(self, stops):
        self.rect(0, 0, self.w, self.h, self.linear(stops))

    def sun(self, x, y, r, color, glow=None, glow_r=None):
        if glow:
            g = self.radial([(0, glow, 0.55), (1, glow, 0)])
            self.circle(x, y, glow_r or r * 3, g)
        self.circle(x, y, r, color)

    def stars(self, n, max_y, color="#ffffff"):
        for _ in range(n):
            x = self.rng.uniform(0, self.w)
            y = self.rng.uniform(0, max_y)
            r = self.rng.choice([0.8, 1, 1.2, 1.5, 2])
            self.circle(x, y, r, color, f' opacity="{self.rng.uniform(0.4, 1):.2f}"')

    def cloud(self, x, y, s, color="#ffffff", opacity=0.9):
        parts = [
            f'<ellipse cx="{f(x)}" cy="{f(y)}" rx="{f(60 * s)}" ry="{f(22 * s)}"/>',
            f'<circle cx="{f(x - 22 * s)}" cy="{f(y - 14 * s)}" r="{f(24 * s)}"/>',
            f'<circle cx="{f(x + 14 * s)}" cy="{f(y - 22 * s)}" r="{f(30 * s)}"/>',
            f'<circle cx="{f(x + 42 * s)}" cy="{f(y - 6 * s)}" r="{f(18 * s)}"/>',
        ]
        self.add(f'<g fill="{color}" opacity="{opacity}">{"".join(parts)}</g>')

    def mountains(self, base, peaks, minh, maxh, fill, shade="#000000", shade_op=0.16,
                  snow=None, snow_from=None, snow_frac=0.38, x0=-60, x1=None):
        """Layer of polygonal mountains. Returns the list of peak points."""
        rng = self.rng
        x1 = self.w + 60 if x1 is None else x1
        span = (x1 - x0) / peaks
        ridge = [(x0, base - rng.uniform(0, minh * 0.4))]
        peak_list = []
        for i in range(peaks):
            px = x0 + span * (i + 0.5) + rng.uniform(-0.22, 0.22) * span
            py = base - rng.uniform(minh, maxh)
            prev = ridge[-1]
            sh = lerp_pt(prev, (px, py), 0.5)
            ridge.append((sh[0] + rng.uniform(-8, 8), sh[1] + rng.uniform(-14, 10)))
            ridge.append((px, py))
            peak_list.append(len(ridge) - 1)
            if i < peaks - 1:
                vx = x0 + span * (i + 1) + rng.uniform(-0.12, 0.12) * span
                vy = base - rng.uniform(0, minh * 0.55)
            else:
                vx, vy = x1, base - rng.uniform(0, minh * 0.4)
            sh = lerp_pt((px, py), (vx, vy), 0.5)
            ridge.append((sh[0] + rng.uniform(-8, 8), sh[1] + rng.uniform(-14, 10)))
            ridge.append((vx, vy))
        poly = [(x0, self.h)] + ridge + [(x1, self.h)]
        self.poly(poly, fill)
        tops = []
        for idx in peak_list:
            peak = ridge[idx]
            lsh, rsh = ridge[idx - 1], ridge[idx + 1]
            rval = ridge[idx + 2]
            tops.append(peak)
            if snow and (snow_from is None or peak[1] < snow_from):
                a = lerp_pt(peak, rsh, snow_frac * 1.6)
                b = lerp_pt(peak, lsh, snow_frac * 1.6)
                jag = []
                for k in range(1, 5):
                    p = lerp_pt(a, b, k / 5)
                    jag.append((p[0], p[1] + (14 if k % 2 else 4) + rng.uniform(-3, 3)))
                self.poly([peak, a] + jag + [b], snow)
            bottom_x = lerp(peak[0], rval[0], 0.25)
            self.poly([peak, rsh, rval, (bottom_x, self.h)], shade, f' opacity="{shade_op}"')
        return tops

    def hills(self, base, amp, waves, fill, phase=None):
        rng = self.rng
        phase = rng.uniform(0, math.tau) if phase is None else phase
        phase2 = rng.uniform(0, math.tau)
        d = [f"M0,{self.h}"]
        steps = 48
        for i in range(steps + 1):
            x = self.w * i / steps
            y = base - amp * (0.65 * math.sin(phase + waves * math.tau * i / steps)
                              + 0.35 * math.sin(phase2 + waves * 2.3 * math.tau * i / steps))
            d.append(f"L{f(x)},{f(y)}")
        d.append(f"L{self.w},{self.h}Z")
        self.path("".join(d), fill)

    def hill_y(self, base, amp, waves, phase, phase2, x):
        t = x / self.w
        return base - amp * (0.65 * math.sin(phase + waves * math.tau * t)
                             + 0.35 * math.sin(phase2 + waves * 2.3 * math.tau * t))

    def hill_with_y(self, base, amp, waves, fill):
        """Like hills(), but returns a function giving the ridge height at x."""
        p1, p2 = self.rng.uniform(0, math.tau), self.rng.uniform(0, math.tau)
        d = [f"M0,{self.h}"]
        steps = 48
        for i in range(steps + 1):
            x = self.w * i / steps
            d.append(f"L{f(x)},{f(self.hill_y(base, amp, waves, p1, p2, x))}")
        d.append(f"L{self.w},{self.h}Z")
        self.path("".join(d), fill)
        return lambda x: self.hill_y(base, amp, waves, p1, p2, x)

    def pine(self, x, y, h, color, trunk="#5b4636", snow=None):
        w = h * 0.36
        tiers = [
            [(x, y - h), (x - w * 0.55, y - h * 0.48), (x + w * 0.55, y - h * 0.48)],
            [(x, y - h * 0.78), (x - w * 0.78, y - h * 0.22), (x + w * 0.78, y - h * 0.22)],
            [(x, y - h * 0.55), (x - w, y - h * 0.06), (x + w, y - h * 0.06)],
        ]
        self.rect(x - w * 0.09, y - h * 0.1, w * 0.18, h * 0.12, trunk)
        for t in tiers:
            self.poly(t, color)
        if snow:
            top = tiers[0]
            self.poly([top[0], lerp_pt(top[0], top[1], 0.45), (x, y - h * 0.8), lerp_pt(top[0], top[2], 0.45)], snow)
            for t in tiers[1:]:
                self.poly([lerp_pt(t[0], t[1], 0.55), t[1], lerp_pt(t[1], t[2], 0.35)], snow, ' opacity="0.9"')

    def round_tree(self, x, y, h, color, trunk="#6b4b35"):
        self.rect(x - h * 0.05, y - h * 0.45, h * 0.1, h * 0.45, trunk)
        self.circle(x, y - h * 0.62, h * 0.32, color)
        self.circle(x - h * 0.1, y - h * 0.7, h * 0.12, "#ffffff", ' opacity="0.18"')

    def church(self, x, y, s, wall, roof, dark=None, cross="#2d2a26"):
        """Simple Armenian church: hall, gable roof, drum and conical dome."""
        dark = dark or roof
        bw, bh = s, s * 0.5
        self.rect(x - bw / 2, y - bh, bw, bh, wall)
        self.poly([(x - bw / 2 - s * 0.04, y - bh), (x, y - bh - s * 0.22), (x + bw / 2 + s * 0.04, y - bh)], roof)
        dw, dh = s * 0.3, s * 0.26
        dy = y - bh - s * 0.12
        self.rect(x - dw / 2, dy - dh, dw, dh, wall)
        self.poly([(x - dw / 2 - s * 0.05, dy - dh), (x, dy - dh - s * 0.3), (x + dw / 2 + s * 0.05, dy - dh)], roof)
        cy = dy - dh - s * 0.3
        self.rect(x - s * 0.012, cy - s * 0.12, s * 0.024, s * 0.12, cross)
        self.rect(x - s * 0.045, cy - s * 0.09, s * 0.09, s * 0.022, cross)
        # door and windows
        self.path(
            f"M{f(x - s * 0.07)},{f(y)} V{f(y - s * 0.2)} A{f(s * 0.07)},{f(s * 0.07)} 0 0 1 {f(x + s * 0.07)},{f(y - s * 0.2)} V{f(y)} Z",
            dark,
        )
        for wx in (x - s * 0.3, x + s * 0.3):
            self.rect(wx - s * 0.02, y - bh * 0.75, s * 0.04, s * 0.12, dark)
        self.rect(x - s * 0.018, dy - dh * 0.8, s * 0.036, dh * 0.55, dark)


def save(name, scene, out_dirs, mirror=False):
    body = "\n".join(scene.body)
    if mirror:  # flip the whole picture left to right
        body = f'<g transform="translate({scene.w},0) scale(-1,1)">\n{body}\n</g>'
    svg = (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {scene.w} {scene.h}" '
        f'width="{scene.w}" height="{scene.h}" preserveAspectRatio="xMidYMid slice">\n'
        f'<defs>{"".join(scene.defs)}</defs>\n' + body + "\n</svg>\n"
    )
    for d in out_dirs:
        os.makedirs(d, exist_ok=True)
        with open(os.path.join(d, name), "w", encoding="utf-8") as fh:
            fh.write(svg)
