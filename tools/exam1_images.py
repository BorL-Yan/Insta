"""Illustrations of exam 1 («Ճամփա» / «Чампа»).

Usage:  python3 tools/exam1_images.py
Writes the same files into every images/ folder of exam-1.
"""
import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from svgkit import Scene, lerp, lerp_pt, save  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT_DIRS = [os.path.join(ROOT, "exam-1", d, "images")
            for d in ("final-exam", "final-exam-ru", "solution", "solution-ru")]


def save_(name, scene, mirror=False):
    save(name, scene, OUT_DIRS, mirror)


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
    save_("hero.svg", s, mirror=True)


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
    save_("garni.svg", s)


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
    save_("sevan.svg", s)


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
    save_("dilijan.svg", s)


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
    save_("tatev.svg", s)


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
    save_("jermuk.svg", s)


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
    save_("gyumri.svg", s)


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
    save_("gallery-1.svg", s)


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
    save_("gallery-2.svg", s)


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
    save_("gallery-3.svg", s)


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
    save_("gallery-4.svg", s)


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
    save_("gallery-5.svg", s)


if __name__ == "__main__":
    for fn in (hero, garni, sevan, dilijan, tatev, jermuk, gyumri,
               gallery_lake, gallery_night, gallery_autumn, gallery_winter, gallery_road):
        fn()
    print("done:", ", ".join(sorted(os.listdir(OUT_DIRS[0]))))
