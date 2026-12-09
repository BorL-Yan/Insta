"""Illustrations of exam 2 («Այգի» / «Айги» fruit shop).

Usage:  python3 tools/exam2_images.py
Writes the same files into every images/ folder of exam-2.
"""
import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from svgkit import Scene, f, save  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT_DIRS = [os.path.join(ROOT, "exam-2", d, "images")
            for d in ("final-exam", "final-exam-ru", "solution", "solution-ru")]


def save_(name, scene):
    save(name, scene, OUT_DIRS)


# ---------------------------------------------------------------- fruit parts
def ball(s, stops, fx=0.35, fy=0.3):
    """Radial gradient with the light spot up and to the left."""
    gid = s.gid("b")
    st = "".join(f'<stop offset="{o}" stop-color="{c}"/>' for o, c in stops)
    s.defs.append(f'<radialGradient id="{gid}" cx="0.45" cy="0.42" r="0.62" fx="{fx}" fy="{fy}">{st}</radialGradient>')
    return f"url(#{gid})"


def soft_spot(s, cx, cy, r, color, op):
    """Round spot that fades out to its edge (blush, shade)."""
    s.circle(cx, cy, r, s.radial([(0, color, op), (1, color, 0)]))


def highlight(s, cx, cy, r, rot=-35, op=0.5):
    s.add(f'<ellipse cx="{f(cx - 0.4 * r)}" cy="{f(cy - 0.42 * r)}" rx="{f(0.2 * r)}" ry="{f(0.11 * r)}" '
          f'fill="#ffffff" opacity="{op}" transform="rotate({rot} {f(cx - 0.4 * r)} {f(cy - 0.42 * r)})"/>')


def leaf(s, x, y, length, angle, color="#22a447", vein="#15803d"):
    s.add(f'<g transform="translate({f(x)},{f(y)}) rotate({angle})">'
          f'<path d="M0,0 C{f(length * 0.3)},{f(-length * 0.32)} {f(length * 0.75)},{f(-length * 0.3)} {f(length)},0 '
          f'C{f(length * 0.75)},{f(length * 0.3)} {f(length * 0.3)},{f(length * 0.32)} 0,0 Z" fill="{color}"/>'
          f'<path d="M0,0 L{f(length * 0.92)},0" stroke="{vein}" stroke-width="{f(max(1.5, length * 0.03))}" '
          f'stroke-linecap="round"/></g>')


def stem(s, x, y, h, color="#7c4a1e"):
    s.add(f'<path d="M{f(x)},{f(y)} C{f(x + h * 0.05)},{f(y - h * 0.5)} {f(x + h * 0.2)},{f(y - h * 0.8)} '
          f'{f(x + h * 0.3)},{f(y - h)}" stroke="{color}" stroke-width="{f(max(2, h * 0.16))}" fill="none" '
          f'stroke-linecap="round"/>')


def apricot(s, cx, cy, r, with_leaf=True):
    stem(s, cx, cy - 0.9 * r, 0.3 * r)
    s.circle(cx, cy, r, ball(s, [(0, "#ffe08a"), (0.55, "#fbb03b"), (1, "#ec7c1f")]))
    soft_spot(s, cx + 0.3 * r, cy + 0.2 * r, 0.62 * r, "#f2542d", 0.45)
    s.add(f'<path d="M{f(cx - 0.04 * r)},{f(cy - 0.93 * r)} C{f(cx - 0.32 * r)},{f(cy - 0.4 * r)} '
          f'{f(cx - 0.34 * r)},{f(cy + 0.3 * r)} {f(cx - 0.18 * r)},{f(cy + 0.75 * r)}" stroke="#d9741c" '
          f'stroke-width="{f(0.05 * r)}" fill="none" stroke-linecap="round" opacity="0.7"/>')
    highlight(s, cx, cy, r)
    if with_leaf:
        leaf(s, cx + 0.06 * r, cy - 1.12 * r, 0.85 * r, -25)


def peach(s, cx, cy, r, with_leaf=True):
    stem(s, cx, cy - 0.9 * r, 0.28 * r)
    s.circle(cx, cy, r, ball(s, [(0, "#ffe6c4"), (0.5, "#ffb07c"), (1, "#f2706a")]))
    soft_spot(s, cx + 0.28 * r, cy + 0.1 * r, 0.68 * r, "#e5425c", 0.5)
    s.add(f'<path d="M{f(cx + 0.02 * r)},{f(cy - 0.95 * r)} C{f(cx + 0.36 * r)},{f(cy - 0.45 * r)} '
          f'{f(cx + 0.38 * r)},{f(cy + 0.3 * r)} {f(cx + 0.2 * r)},{f(cy + 0.78 * r)}" stroke="#d9505b" '
          f'stroke-width="{f(0.05 * r)}" fill="none" stroke-linecap="round" opacity="0.55"/>')
    highlight(s, cx, cy, r, op=0.45)
    if with_leaf:
        leaf(s, cx + 0.1 * r, cy - 1.1 * r, 0.95 * r, -35)
        leaf(s, cx + 0.05 * r, cy - 1.08 * r, 0.7 * r, -150, color="#36b45a")


def pomegranate(s, cx, cy, r):
    crown = [(cx - 0.22 * r, cy - 0.86 * r), (cx - 0.26 * r, cy - 1.16 * r), (cx - 0.11 * r, cy - 1.02 * r),
             (cx, cy - 1.22 * r), (cx + 0.11 * r, cy - 1.02 * r), (cx + 0.26 * r, cy - 1.16 * r),
             (cx + 0.22 * r, cy - 0.86 * r)]
    s.poly(crown, "#a3171b")
    s.circle(cx, cy, r, ball(s, [(0, "#ff7a7a"), (0.55, "#dc2626"), (1, "#8f1414")]))
    soft_spot(s, cx + 0.3 * r, cy + 0.28 * r, 0.6 * r, "#6b0f0f", 0.3)
    highlight(s, cx, cy, r, op=0.45)


def pomegranate_half(s, cx, cy, r):
    s.circle(cx, cy, r, "#b91c1c")
    s.circle(cx, cy, r * 0.9, "#fde3e3")
    rng = s.rng
    for _ in range(70):
        a = rng.uniform(0, math.tau)
        d = math.sqrt(rng.uniform(0, 1)) * r * 0.78
        x, y = cx + d * math.cos(a), cy + d * math.sin(a)
        s.circle(x, y, r * 0.085, ball(s, [(0, "#ff8a8a"), (1, "#c8102e")], 0.3, 0.3))
    for a in (0, 120, 240):
        s.add(f'<line x1="{f(cx)}" y1="{f(cy)}" x2="{f(cx + r * 0.88 * math.cos(math.radians(a)))}" '
              f'y2="{f(cy + r * 0.88 * math.sin(math.radians(a)))}" stroke="#f7d4d4" stroke-width="{f(r * 0.06)}"/>')


def vine_leaf(s, cx, cy, r, angle=0, color="#3fa34d"):
    pts = []
    for i in range(10):
        a = math.radians(angle - 90 + i * 36)
        rr = r if i % 2 == 0 else r * 0.62
        pts.append((cx + rr * math.cos(a), cy + rr * math.sin(a)))
    s.poly(pts, color)
    for i in (0, 2, 8):
        a = math.radians(angle - 90 + i * 36 + 180)
        s.add(f'<line x1="{f(cx)}" y1="{f(cy)}" x2="{f(cx - r * 0.8 * math.cos(a))}" '
              f'y2="{f(cy - r * 0.8 * math.sin(a))}" stroke="#2b7a38" stroke-width="{f(r * 0.05)}"/>')


def grapes(s, cx, top, g, rows=(4, 4, 3, 3, 2, 1)):
    stem(s, cx, top - 0.6 * g, 1.6 * g, color="#6b4423")
    grad = ball(s, [(0, "#c4b5fd"), (0.5, "#7c3aed"), (1, "#3b0f80")])
    for i, n in enumerate(rows):
        y = top + i * 1.55 * g
        x0 = cx - (n - 1) * 0.95 * g + (0.2 * g if i % 2 else 0)
        for k in range(n):
            x = x0 + k * 1.9 * g
            s.circle(x, y, g, grad)
            s.circle(x - 0.35 * g, y - 0.38 * g, 0.22 * g, "#ffffff", ' opacity="0.5"')


def shadow(s, cx, cy, rx, ry, op=0.12):
    s.add(f'<ellipse cx="{f(cx)}" cy="{f(cy)}" rx="{f(rx)}" ry="{f(ry)}" fill="#3f2a14" opacity="{op}"/>')


def fruit_tree(s, x, y, h, canopy, fruit, n_fruit=7):
    s.rect(x - h * 0.05, y - h * 0.42, h * 0.1, h * 0.42, "#7a5232")
    s.circle(x, y - h * 0.62, h * 0.34, canopy)
    s.circle(x - h * 0.14, y - h * 0.72, h * 0.14, "#ffffff", ' opacity="0.12"')
    rng = s.rng
    for _ in range(n_fruit):
        a = rng.uniform(0, math.tau)
        d = rng.uniform(0.1, 0.8) * h * 0.3
        s.circle(x + d * math.cos(a), y - h * 0.62 + d * math.sin(a), max(1.6, h * 0.045), fruit)


def crate(s, x, y, w, h, fruits):
    """Wooden crate; fruits = list of (kind, color) drawn first, peeking out."""
    rng = s.rng
    for i in range(int(w // (h * 0.32))):
        fx = x + h * 0.2 + i * h * 0.32 + rng.uniform(-3, 3)
        kind = rng.choice(fruits)
        r = h * 0.2
        if kind == "apricot":
            s.circle(fx, y - r * 0.2, r, ball(s, [(0, "#ffe08a"), (0.6, "#fbb03b"), (1, "#ec7c1f")]))
        elif kind == "pomegranate":
            s.circle(fx, y - r * 0.2, r, ball(s, [(0, "#ff7a7a"), (0.6, "#dc2626"), (1, "#8f1414")]))
        else:
            s.circle(fx, y - r * 0.2, r, ball(s, [(0, "#ffe6c4"), (0.6, "#ffb07c"), (1, "#f2706a")]))
    s.rect(x, y, w, h, "#c98a4b")
    for k in range(1, 3):
        s.rect(x, y + k * h / 3 - 2, w, 4, "#a86b33")
    s.rect(x, y, w * 0.06, h, "#b07337")
    s.rect(x + w * 0.94, y, w * 0.06, h, "#b07337")
    s.rect(x, y, w, 6, "#dba06a")


# ---------------------------------------------------------------- scenes
def hero():
    s = Scene(600, 480, 21)
    s.circle(300, 250, 215, "#dcfce7")
    s.circle(492, 96, 46, "#fef3c7")
    s.circle(110, 420, 26, "#fde68a", ' opacity="0.8"')
    leaf(s, 70, 140, 60, -30, color="#86efac", vein="#4ade80")
    leaf(s, 520, 330, 52, 20, color="#86efac", vein="#4ade80")
    # handle behind the fruit
    s.add('<path d="M140,296 C140,70 460,70 460,296" stroke="#9a4f12" stroke-width="18" fill="none" stroke-linecap="round"/>')
    s.add('<path d="M140,296 C140,70 460,70 460,296" stroke="#c2721f" stroke-width="8" fill="none" stroke-linecap="round"/>')
    shadow(s, 300, 448, 175, 18)
    # fruit
    leaf(s, 300, 190, 78, -50)
    pomegranate(s, 292, 236, 66)
    leaf(s, 400, 200, 66, -70, color="#36b45a")
    peach(s, 392, 262, 56, with_leaf=False)
    apricot(s, 205, 270, 44, with_leaf=False)
    apricot(s, 330, 290, 40, with_leaf=False)
    apricot(s, 440, 296, 34, with_leaf=False)
    # basket front
    body = "M126,290 L474,290 L440,428 C436,442 426,448 412,448 L188,448 C174,448 164,442 160,428 Z"
    cid = s.gid("clip")
    s.defs.append(f'<clipPath id="{cid}"><path d="{body}"/></clipPath>')
    s.path(body, "#b8651f")
    weave = []
    for i in range(7):
        y = 300 + i * 22
        weave.append(f'<rect x="100" y="{y}" width="400" height="10" fill="#9a4f12" opacity="0.55"/>')
    for i in range(14):
        x = 140 + i * 26
        weave.append(f'<rect x="{x}" y="290" width="4" height="170" fill="#d6893f" opacity="0.45"/>')
    s.add(f'<g clip-path="url(#{cid})">{"".join(weave)}</g>')
    s.rect(112, 278, 376, 26, "#d17a2a", ' rx="13"')
    s.rect(112, 292, 376, 12, "#a9561a", ' rx="6"')
    # grapes hang over the front of the basket
    vine_leaf(s, 150, 262, 40, -30)
    grapes(s, 168, 290, 14, rows=(4, 4, 3, 3, 2, 1))
    save_("hero.svg", s)


def product(name, bg, draw):
    s = Scene(400, 400, sum(map(ord, name)))
    s.rect(0, 0, 400, 400, bg)
    s.circle(200, 205, 150, "#ffffff", ' opacity="0.55"')
    draw(s)
    save_(name, s)


def products():
    def apricots(s):
        shadow(s, 205, 318, 140, 16)
        apricot(s, 150, 240, 78, with_leaf=False)
        apricot(s, 262, 250, 72)
        leaf(s, 118, 168, 70, -140, color="#36b45a")

    def pomegranates(s):
        shadow(s, 200, 320, 145, 16)
        pomegranate(s, 165, 225, 92)
        pomegranate_half(s, 283, 272, 50)

    def grape_bunch(s):
        shadow(s, 205, 335, 95, 12)
        vine_leaf(s, 160, 112, 62, -25)
        vine_leaf(s, 252, 110, 48, 25, color="#4caf50")
        grapes(s, 205, 135, 21, rows=(5, 4, 4, 3, 2, 1))

    def peaches(s):
        shadow(s, 205, 320, 140, 16)
        peach(s, 245, 232, 88)
        peach(s, 138, 262, 58, with_leaf=False)

    product("apricot.svg", "#fef3c7", apricots)
    product("pomegranate.svg", "#fee2e2", pomegranates)
    product("grapes.svg", "#ede9fe", grape_bunch)
    product("peach.svg", "#ffedd5", peaches)


def garden_orchard():
    s = Scene(800, 600, 31)
    s.sky([(0, "#8ecbef"), (1, "#eaf6fc")])
    s.cloud(160, 90, 0.8)
    # Ararat: small Sis on the left, big Masis on the right
    s.poly([(-20, 330), (120, 300), (230, 252), (270, 240), (310, 256), (380, 236), (450, 180),
            (520, 140), (560, 152), (640, 210), (740, 280), (820, 310), (820, 400), (-20, 400)], "#a9b8cc")
    s.poly([(450, 180), (520, 140), (560, 152), (612, 190), (590, 198), (565, 184), (540, 205),
            (515, 186), (490, 206), (470, 192)], "#f8fafc")
    s.poly([(250, 248), (270, 240), (292, 250), (280, 256), (268, 250), (258, 258)], "#f8fafc")
    s.poly([(520, 140), (560, 152), (640, 210), (740, 280), (820, 310), (820, 400), (600, 400)], "#5d6f8a", ' opacity="0.18"')
    s.rect(0, 330, 800, 270, "#a7cf6b")
    bands = [(345, "#9bc65f"), (372, "#b5d878"), (405, "#93bf55"), (445, "#acd270"), (500, "#86b54a"), (565, "#9fca62")]
    for y, c in bands:
        s.rect(0, y, 800, 600 - y, c)
    rows = [(352, 34, 26), (384, 46, 36), (424, 64, 50), (478, 90, 74), (556, 130, 112)]
    for y, h, step in rows:
        x = -10 + s.rng.uniform(0, step)
        while x < 820:
            fruit_tree(s, x, y, h, s.rng.choice(["#4e9a3f", "#5aa646", "#468f39"]), "#f59e0b",
                       n_fruit=6 if h < 60 else 9)
            x += step + h * 0.25
    save_("garden-1.svg", s)


def garden_vineyard():
    s = Scene(800, 600, 32)
    s.sky([(0, "#f9c784"), (0.6, "#fde7c0"), (1, "#fff7e8")])
    s.sun(620, 130, 50, "#fff3d1", glow="#ffe1a3", glow_r=170)
    s.mountains(300, 4, 60, 140, "#c9a27f", shade_op=0.1)
    s.hills(330, 18, 1.2, "#b9c77a")
    yfn = s.hill_with_y(390, 24, 0.9, "#8fb35a")
    rng = s.rng
    for i in range(9):
        y0 = 405 + i * 24 + i * i * 1.6
        size = 3 + i * 1.1
        x = -10
        while x < 820:
            y = y0 + (yfn(x) - 390) * (1 - i / 10)
            s.circle(x, y, size, "#3f7d2e" if i % 2 else "#4f9137")
            if rng.random() < 0.18 and i > 3:
                s.circle(x + size * 0.4, y + size * 0.9, size * 0.45, "#6d28d9")
            x += size * 1.5
    s.rect(0, 585, 800, 15, "#6f9a40")
    save_("garden-2.svg", s)


def garden_harvest():
    s = Scene(800, 600, 33)
    s.sky([(0, "#9fd3f0"), (1, "#eef8fd")])
    # cards crop the picture to a wide strip (about y 90..510): keep it all there
    s.cloud(600, 150, 0.9)
    s.hills(220, 20, 1.3, "#9cc97a")
    s.hills(260, 22, 1.0, "#80b85e")
    for x in range(20, 820, 70):
        fruit_tree(s, x + s.rng.uniform(-10, 10), 272, s.rng.uniform(70, 95), "#4e9a3f",
                   s.rng.choice(["#dc2626", "#f59e0b"]), n_fruit=8)
    s.rect(0, 300, 800, 300, "#8cc063")
    s.rect(0, 300, 800, 8, "#7aae52")
    shadow(s, 400, 478, 370, 22, op=0.15)
    crate(s, 50, 350, 220, 120, ["apricot"])
    crate(s, 290, 335, 220, 135, ["pomegranate"])
    crate(s, 530, 355, 220, 115, ["peach", "apricot"])
    for x, y, h in [(30, 495, 30), (775, 500, 26)]:
        leaf(s, x, y, h * 2, -50, color="#5aa646")
    save_("garden-3.svg", s)


if __name__ == "__main__":
    hero()
    products()
    garden_orchard()
    garden_vineyard()
    garden_harvest()
    print("done:", ", ".join(sorted(os.listdir(OUT_DIRS[0]))))
