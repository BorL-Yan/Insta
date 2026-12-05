"""Generate the flat-style SVG illustrations used by the exam page.

Usage:  python3 tools/generate_images.py
Writes the same files into the images folder of final-exam, final-exam-ru,
solution and solution-ru.
Only the standard library is needed.
"""
import math
import os
import random

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT_DIRS = [os.path.join(ROOT, d, "images") for d in ("final-exam", "final-exam-ru", "solution", "solution-ru")]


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


def save(name, scene, mirror=False):
    body = "\n".join(scene.body)
    if mirror:  # flip the whole picture left to right
        body = f'<g transform="translate({scene.w},0) scale(-1,1)">\n{body}\n</g>'
    svg = (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {scene.w} {scene.h}" '
        f'width="{scene.w}" height="{scene.h}" preserveAspectRatio="xMidYMid slice">\n'
        f'<defs>{"".join(scene.defs)}</defs>\n' + body + "\n</svg>\n"
    )
    for d in OUT_DIRS:
        os.makedirs(d, exist_ok=True)
        with open(os.path.join(d, name), "w", encoding="utf-8") as fh:
            fh.write(svg)


# ---------------------------------------------------------------- scenes
def hero():
    s = Scene(1600, 800, 1)
    s.sky([(0, "#1b2a4a"), (0.45, "#5b4f85"), (0.78, "#d9826b"), (1, "#f3b884")])
    s.stars(60, 260)
    s.sun(1010, 455, 60, "#ffd9a0", glow="#ffb37a", glow_r=260)
    # Ararat: Masis and Sis
    masis = [(-60, 660), (150, 590), (330, 470), (470, 350), (560, 268), (622, 232), (690, 262),
             (800, 345), (900, 425), (960, 455), (1040, 418), (1112, 382), (1175, 420),
             (1300, 500), (1450, 580), (1660, 640), (1660, 800), (-60, 800)]
    s.poly(masis, "#5d5a8c")
    s.poly([(470, 350), (560, 268), (622, 232), (690, 262), (790, 338), (752, 352), (715, 330),
            (680, 362), (640, 336), (600, 370), (560, 344), (520, 372), (500, 352)], "#efe2ec")
    s.poly([(1072, 402), (1112, 382), (1150, 404), (1130, 414), (1112, 404), (1092, 416)], "#efe2ec")
    s.poly([(622, 232), (690, 262), (800, 345), (900, 425), (960, 455), (760, 800), (640, 800)], "#1b1833", ' opacity="0.22"')
    s.poly([(1112, 382), (1175, 420), (1300, 500), (1450, 580), (1250, 800), (1140, 800)], "#1b1833", ' opacity="0.22"')
    s.hills(668, 22, 1.6, "#3f3c6b")
    s.hills(712, 26, 2.2, "#2e2b52")
    s.church(330, 706, 120, "#25223f", "#1c1a33", dark="#14122a", cross="#14122a")
    s.hills(760, 22, 2.6, "#1d1b36")
    for x, h in [(80, 70), (120, 52), (1420, 64), (1465, 84), (1510, 58), (1560, 72)]:
        s.pine(x, 772, h, "#15142a", trunk="#15142a")
    # darkening layer so that white text is readable
    s.rect(0, 0, 1600, 800, s.linear([(0, "#0f172a", 0.55), (0.6, "#0f172a", 0.35), (1, "#0f172a", 0.55)]))
    # mirrored: big Masis on the right and small Sis on the left, as seen from Armenia
    save("hero.svg", s, mirror=True)


def garni():
    s = Scene(800, 500, 2)
    s.sky([(0, "#8ecae6"), (1, "#e3f4fb")])
    s.cloud(150, 90, 1.0)
    s.cloud(620, 70, 0.8)
    s.mountains(330, 4, 60, 130, "#9db4c8", snow="#f4f8fb", snow_from=230)
    s.hills(360, 18, 1.3, "#b7c77e")
    # basalt cliff with columns
    cliff = [(-10, 330), (170, 312), (330, 300), (520, 302), (690, 318), (810, 330), (810, 500), (-10, 500)]
    s.poly(cliff, "#8c9466")
    s.poly([(0, 380), (800, 380), (800, 500), (0, 500)], "#5d5f63")
    for i in range(0, 820, 22):
        shade = "#4a4c50" if (i // 22) % 2 else "#6b6d72"
        top = 380 + (6 if (i // 22) % 3 == 0 else 0)
        s.rect(i, top, 20, 120, shade)
    s.poly([(0, 372), (800, 372), (800, 392), (0, 392)], "#8c9466")
    # temple
    cx, base = 400, 312
    s.rect(cx - 150, base - 14, 300, 14, "#bfa982")
    s.rect(cx - 138, base - 26, 276, 12, "#d1bd96")
    s.rect(cx - 126, base - 36, 252, 10, "#dfcca5")
    for i in range(8):
        x = cx - 116 + i * 32.5
        s.rect(x, base - 120, 14, 84, "#e6d6b3")
        s.rect(x + 9, base - 120, 5, 84, "#c8b48c")
        s.rect(x - 3, base - 124, 20, 6, "#d6c39d")
    s.rect(cx - 128, base - 140, 256, 18, "#d9c7a0")
    s.rect(cx - 128, base - 124, 256, 4, "#bfa982")
    s.poly([(cx - 134, base - 140), (cx, base - 192), (cx + 134, base - 140)], "#e3d3ae")
    s.poly([(cx - 104, base - 146), (cx, base - 182), (cx + 104, base - 146)], "#cdb990")
    for x in (60, 92, 700, 735, 760):
        s.pine(x, 336, 56, "#4f7a4a")
    save("garni.svg", s)


def sevan():
    s = Scene(800, 500, 3)
    s.sky([(0, "#a9d6f0"), (1, "#f0f8fc")])
    s.cloud(560, 80, 0.9)
    s.cloud(140, 120, 0.6, opacity=0.8)
    s.mountains(290, 5, 50, 120, "#8ea5bd", snow="#f3f7fb", snow_from=200)
    s.mountains(300, 4, 20, 50, "#7891a8", shade_op=0.1)
    s.rect(0, 290, 800, 210, s.linear([(0, "#5aa6d0"), (1, "#1d5f8c")]))
    for y, x, w in [(318, 420, 160), (342, 520, 120), (372, 360, 220), (410, 560, 150), (446, 420, 260)]:
        s.rect(x, y, w, 3, "#ffffff", ' opacity="0.35" rx="1.5"')
    # peninsula with monastery
    s.path("M-20,330 C60,300 140,270 230,268 C300,268 340,300 380,330 Z", "#8f9d5a")
    s.path("M-20,330 C60,312 140,298 230,296 C300,298 340,314 380,330 Z", "#6f7d45")
    s.church(205, 272, 110, "#7a5a4c", "#5b4036", dark="#3f2b24")
    # reflection
    s.add('<g opacity="0.16" transform="translate(0,660) scale(1,-1)">'
          '<path d="M-20,330 C60,300 140,270 230,268 C300,268 340,300 380,330 Z" fill="#1d3b5a"/></g>')
    s.rect(0, 440, 800, 60, s.linear([(0, "#e9d8b4"), (1, "#d6c094")]))
    s.path("M0,440 C200,428 420,452 800,436 L800,446 C420,462 200,438 0,452 Z", "#ffffff", ' opacity="0.7"')
    save("sevan.svg", s)


def dilijan():
    s = Scene(800, 500, 4)
    s.sky([(0, "#cfe8e6"), (1, "#f5fbf7")])
    s.sun(640, 110, 34, "#fff4cf", glow="#fff4cf", glow_r=110)
    s.mountains(250, 4, 50, 110, "#a7c8bd", shade_op=0.1)
    s.rect(0, 220, 800, 50, s.linear([(0, "#ffffff", 0), (1, "#ffffff", 0.7)]))
    layers = [(300, 26, "#8dbb98", "#5f9670", 26, 34), (360, 30, "#5e9d6f", "#3f7a52", 40, 50),
              (430, 26, "#3c7c55", "#245a3b", 60, 76)]
    for base, amp, fill, tree, hmin, hmax in layers:
        yfn = s.hill_with_y(base, amp, 1.4, fill)
        x = -10
        while x < 820:
            s.pine(x, yfn(x) + 8, s.rng.uniform(hmin, hmax), tree)
            x += s.rng.uniform(hmin * 0.45, hmin * 0.9)
    s.rect(0, 470, 800, 30, "#1f4d33")
    save("dilijan.svg", s)


def tatev():
    s = Scene(800, 500, 5)
    s.sky([(0, "#9fcdee"), (1, "#eaf6fc")])
    s.cloud(130, 70, 0.7)
    s.mountains(250, 4, 60, 140, "#93a8bd", snow="#f2f6fa", snow_from=150)
    s.mountains(300, 5, 30, 80, "#7f9a7a", shade_op=0.12)
    # gorge
    s.poly([(-10, 260), (120, 280), (230, 330), (330, 420), (380, 500), (-10, 500)], "#6e7d46")
    s.poly([(-10, 300), (110, 320), (220, 370), (300, 450), (330, 500), (-10, 500)], "#566437")
    s.poly([(380, 500), (420, 420), (480, 330), (520, 268), (810, 262), (810, 500)], "#7a6a4a")
    s.poly([(420, 420), (480, 330), (520, 268), (560, 268), (500, 380), (450, 500), (380, 500)], "#5f5238")
    s.poly([(520, 262), (810, 256), (810, 276), (520, 274)], "#7d8b4c")
    s.path("M330,500 C350,470 370,470 390,500 Z", "#4f8fb8")
    # monastery: wall + church
    s.rect(560, 236, 220, 28, "#9b8164")
    for i in range(11):
        s.rect(562 + i * 20, 228, 12, 10, "#9b8164")
    s.church(670, 236, 120, "#a88c6c", "#7b6149", dark="#4f3d2c")
    # ropeway
    s.add('<path d="M-10,150 Q300,215 820,200" stroke="#3b3b3b" stroke-width="2" fill="none"/>')
    s.add('<line x1="300" y1="188" x2="300" y2="200" stroke="#3b3b3b" stroke-width="2"/>')
    s.rect(284, 200, 32, 22, "#d9412b", ' rx="4"')
    s.rect(289, 204, 22, 8, "#cfe9f7", ' rx="2"')
    for x in (30, 70, 600, 760):
        s.pine(x, 300 if x < 300 else 262, 42, "#3f6b3c")
    save("tatev.svg", s)


def jermuk():
    s = Scene(800, 500, 6)
    s.sky([(0, "#b8def3"), (1, "#eef8fc")])
    s.mountains(170, 3, 30, 70, "#a3b7c8", shade_op=0.1)
    # cliffs
    s.poly([(-10, 120), (180, 140), (300, 150), (340, 500), (-10, 500)], "#7b6450")
    s.poly([(460, 150), (600, 130), (810, 118), (810, 500), (430, 500)], "#7b6450")
    for y in range(170, 500, 34):
        s.rect(-10, y, 320, 6, "#66523f", ' opacity="0.7"')
        s.rect(470, y + 12, 340, 6, "#66523f", ' opacity="0.7"')
    s.poly([(240, 146), (300, 150), (340, 500), (260, 500)], "#5a4636", ' opacity="0.6"')
    # waterfall
    s.rect(300, 150, 160, 300, s.linear([(0, "#bfe6f7"), (1, "#e9f8ff")]))
    rng = s.rng
    for i in range(14):
        x = 304 + i * 11 + rng.uniform(-2, 2)
        s.rect(x, 150, rng.uniform(2, 5), 300, "#ffffff", f' opacity="{rng.uniform(0.4, 0.9):.2f}"')
    s.add('<ellipse cx="380" cy="462" rx="260" ry="46" fill="#4aa3cf"/>')
    s.add('<ellipse cx="380" cy="452" rx="120" ry="18" fill="#ffffff" opacity="0.85"/>')
    for x, y, r in [(310, 446, 16), (350, 440, 20), (410, 440, 22), (450, 446, 16)]:
        s.circle(x, y, r, "#ffffff", ' opacity="0.9"')
    for x in (20, 60, 100, 150, 520, 580, 640, 700, 760):
        s.pine(x, 140 if x < 300 else 128, rng.uniform(50, 70), "#3d6e45")
    save("jermuk.svg", s)


def gyumri():
    s = Scene(800, 500, 7)
    s.sky([(0, "#f7b267"), (0.6, "#f8d7a4"), (1, "#fdf0dc")])
    s.sun(150, 150, 46, "#fff1cc", glow="#ffe0a3", glow_r=160)
    s.mountains(300, 3, 40, 90, "#c99a7a", shade_op=0.1)
    s.rect(0, 300, 800, 200, "#d9b48f")
    colors = ["#4a3f3d", "#5c4a45", "#3f3634", "#664f48"]
    x = -10
    i = 0
    while x < 820:
        w = s.rng.choice([90, 110, 130])
        h = s.rng.choice([110, 130, 150])
        c = colors[i % 4]
        y = 430 - h
        if i == 3:
            x += 10
            s.church(x + 80, 430, 150, "#55433f", "#3d302d", dark="#2a201e")
            x += 170
            i += 1
            continue
        s.rect(x, y, w, h, c)
        s.poly([(x - 6, y), (x + w / 2, y - 34), (x + w + 6, y)], "#2f2725")
        s.rect(x - 4, y - 2, w + 8, 6, "#2f2725")
        for row in range(2):
            for col in range(max(1, int(w // 40))):
                wx = x + 14 + col * 38
                wy = y + 22 + row * 52
                if wx + 18 > x + w - 6:
                    continue
                s.path(
                    f"M{wx},{wy + 34} V{wy + 9} A9,9 0 0 1 {wx + 18},{wy + 9} V{wy + 34} Z",
                    "#f6c16a" if s.rng.random() < 0.55 else "#2a2220",
                )
        x += w + 6
        i += 1
    s.rect(0, 430, 800, 70, "#8c7a6b")
    for xx in range(0, 800, 40):
        s.rect(xx, 462, 22, 4, "#d8c9b7")
    save("gyumri.svg", s)


def gallery_lake():
    s = Scene(800, 600, 8)
    s.sky([(0, "#3d3b77"), (0.5, "#c9668a"), (1, "#f7b27d")])
    s.sun(520, 330, 46, "#ffe3b0", glow="#ffb48a", glow_r=200)
    s.mountains(360, 4, 90, 200, "#4b4478", snow="#f6dbe3", snow_from=230, shade="#120f2a", shade_op=0.25)
    s.mountains(372, 5, 30, 70, "#36315e", shade="#120f2a", shade_op=0.2)
    s.rect(0, 360, 800, 240, s.linear([(0, "#e79a8f"), (0.5, "#7d5d8f"), (1, "#2f2c55")]))
    s.rect(480, 370, 80, 4, "#ffe3b0", ' opacity="0.8" rx="2"')
    s.rect(460, 392, 120, 3, "#ffe3b0", ' opacity="0.55" rx="1.5"')
    s.rect(490, 414, 60, 3, "#ffe3b0", ' opacity="0.4" rx="1.5"')
    s.path("M0,520 C160,500 260,520 420,560 L420,600 L0,600 Z", "#1e1b3a")
    for x, h in [(40, 90), (90, 120), (140, 80), (200, 100)]:
        s.pine(x, 540, h, "#141229", trunk="#141229")
    save("gallery-1.svg", s)


def gallery_night():
    s = Scene(800, 600, 9)
    s.sky([(0, "#0b1026"), (0.7, "#2b2f62"), (1, "#4b4a85")])
    s.stars(160, 380)
    s.circle(620, 120, 44, "#f4efd9")
    s.circle(604, 108, 8, "#e3dcc0")
    s.circle(634, 134, 6, "#e3dcc0")
    s.mountains(400, 4, 90, 180, "#232554", snow="#c9cde8", snow_from=270, shade="#05061a", shade_op=0.3)
    s.hills(470, 24, 1.5, "#171a3d")
    s.hills(540, 18, 2, "#0f1130")
    # tent with light
    s.circle(560, 540, 90, s.radial([(0, "#ffc46b", 0.5), (1, "#ffc46b", 0)]))
    s.poly([(500, 560), (560, 470), (620, 560)], "#f08c3a")
    s.poly([(545, 560), (560, 520), (575, 560)], "#ffd27a")
    for x, h in [(80, 90), (130, 120), (180, 80), (700, 110), (750, 90)]:
        s.pine(x, 560, h, "#0a0c24", trunk="#0a0c24")
    save("gallery-2.svg", s)


def gallery_autumn():
    s = Scene(800, 600, 10)
    s.sky([(0, "#f6d6a8"), (1, "#fff6e8")])
    s.sun(180, 140, 40, "#fff0c9", glow="#ffd99a", glow_r=150)
    s.mountains(330, 4, 60, 140, "#c7a27c", shade_op=0.12)
    layers = [(380, 30, "#d59a4f", ["#e07a2f", "#f2b33d", "#c8552a"]),
              (460, 34, "#b9783a", ["#d9512c", "#f0a530", "#a23b22"]),
              (540, 26, "#8c5a2e", ["#e86a2a", "#f7c548", "#b0402a"])]
    for base, amp, fill, cols in layers:
        yfn = s.hill_with_y(base, amp, 1.2, fill)
        x = 10
        while x < 800:
            h = s.rng.uniform(40, 70) * (1 + (base - 380) / 300)
            s.round_tree(x, yfn(x) + 6, h, s.rng.choice(cols))
            x += s.rng.uniform(40, 90)
    save("gallery-3.svg", s)


def gallery_winter():
    s = Scene(800, 600, 11)
    s.sky([(0, "#b9d7ee"), (1, "#f3f8fc")])
    s.mountains(360, 4, 120, 230, "#e9f1f8", shade="#5d7fa3", shade_op=0.28)
    s.mountains(400, 5, 40, 90, "#dbe7f2", shade="#5d7fa3", shade_op=0.22)
    yfn = s.hill_with_y(470, 20, 1.3, "#eef4fa")
    for x in range(-10, 820, 46):
        s.pine(x + s.rng.uniform(-10, 10), yfn(x) + 10, s.rng.uniform(60, 100), "#2f5d50", snow="#ffffff")
    s.rect(0, 540, 800, 60, "#e3edf6")
    s.stars(40, 600, color="#ffffff")
    save("gallery-4.svg", s)


def gallery_road():
    s = Scene(800, 600, 12)
    s.sky([(0, "#8fc9ea"), (1, "#e8f6fd")])
    s.cloud(600, 90, 1.0)
    s.cloud(200, 60, 0.7)
    s.mountains(300, 4, 80, 170, "#8aa0b8", snow="#f4f8fb", snow_from=180)
    s.hills(330, 16, 1.4, "#a9cf7f")
    s.hills(390, 22, 1.1, "#7fb35e")
    s.hills(470, 26, 0.9, "#5f9a45")
    # winding road
    left, right = [], []
    for i in range(41):
        t = i / 40
        y = lerp(600, 338, t ** 0.8)
        cx = 400 + 170 * math.sin(t * math.pi * 1.6) * (1 - t) + 40 * t
        w = lerp(170, 4, t)
        left.append((cx - w, y))
        right.append((cx + w, y))
    s.poly(left + right[::-1], "#d9c49a")
    s.poly([(x + (r[0] - x) * 0.47, y) for (x, y), r in zip(left, right)] +
           [(x + (r[0] - x) * 0.53, y) for (x, y), r in zip(left[::-1], right[::-1])], "#f5ead2")
    for x, y, h in [(80, 470, 70), (120, 480, 90), (690, 460, 80), (730, 470, 60)]:
        s.round_tree(x, y, h, "#4d8a3a")
    save("gallery-5.svg", s)


if __name__ == "__main__":
    for fn in (hero, garni, sevan, dilijan, tatev, jermuk, gyumri,
               gallery_lake, gallery_night, gallery_autumn, gallery_winter, gallery_road):
        fn()
    print("done:", ", ".join(sorted(os.listdir(OUT_DIRS[0]))))
