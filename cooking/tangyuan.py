"""Test Short for a possible cooking niche: tangyuan (winter-solstice rice balls),
low-poly 3D, flat pastel colours. Run: python cooking/tangyuan.py"""
import json
import math
import os
import random
import subprocess
import sys
from multiprocessing import Pool

import cairo
import numpy as np
import soundfile as sf

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path[:0] = [HERE, ROOT, os.path.join(ROOT, "toon")]
import lowpoly as lp  # noqa: E402
from lowpoly import BOX, CYL, HEMI, SPHERE, Scene, lathe  # noqa: E402

W, H, FPS = lp.W, lp.H, 30
TOTAL = 40.0
OUT = os.path.join(ROOT, "output", "cooking", "tangyuan")
FONT = "Luckiest Guy"

# ---------- palette (pastel) ----------
BG = ["#ffd9df", "#d6f2e6", "#fbe6c8", "#e4dcf7", "#d9ecfa", "#ffe0cc", "#f9d6e8", "#dfe9ff"]
TABLE, TABLE2 = "#f4dcb8", "#ecc99c"
DOUGH, FLOUR = "#fff6e8", "#fffdf8"
SESAME = "#5a4e66"
SYRUP, GINGER = "#f7c27e", "#f5e08f"
BLUE, PINK, LAV, MINT = "#a7d8ea", "#f7aab8", "#c2b2ec", "#a9e4c8"
WATER = "#bfe6f5"
WOOD, STEEL, RED = "#eab88a", "#e3e9f0", "#f29a9a"


# ---------- easing ----------
def cl(x, a=0.0, b=1.0):
    return max(a, min(b, x))


def seg(p, a, b):
    return cl((p - a) / (b - a)) if b > a else float(p >= a)


def eo(p):
    return 1 - (1 - p) ** 3


def eio(p):
    return 3 * p * p - 2 * p ** 3


def back(p, s=2.2):
    p -= 1
    return p * p * ((s + 1) * p + s) + 1


def pop(p):
    return back(cl(p)) if p > 0 else 0.0


# ---------- meshes ----------
def bowl_mesh(r=1.4, h=0.95, n=12):
    return lathe([(r * 0.42, 0), (r * 0.75, 0.22 * h), (r * 0.97, 0.72 * h), (r, h), (r * 0.9, h),
                  (r * 0.86, 0.75 * h), (r * 0.66, 0.36 * h), (0.0, 0.3 * h)], n)


def pot_mesh(r=1.35, h=1.6, n=12):
    return lathe([(r, 0), (r, h), (r * 0.92, h), (r * 0.92, 0.15), (0.0, 0.15)], n)


BOWL = bowl_mesh()
SMALL_BOWL = bowl_mesh(1.0, 0.7)
POT = pot_mesh()
TABLE_M = lathe([(5.5, -0.35), (5.5, 0), (0, 0)], 14)
DISC = lathe([(1, 0), (0, 0)], 12)          # flat, facing up
MOUND = lathe([(1, 0), (0.7, 0.35), (0.25, 0.55), (0, 0.6)], 10)
CUP = lathe([(0.32, 0), (0.42, 0.7), (0.36, 0.7), (0.0, 0.08)], 9)


def surface_r(r, h, y):
    """Inner radius of bowl_mesh(r, h) at height y (piecewise linear)."""
    pts = [(0.3 * h, r * 0.66), (0.36 * h, r * 0.66), (0.75 * h, r * 0.86), (h, r * 0.9)]
    for (y0, r0), (y1, r1) in zip(pts, pts[1:]):
        if y <= y1:
            return r0 + (r1 - r0) * cl((y - y0) / (y1 - y0 + 1e-9))
    return r * 0.9


def table(sc):
    sc.add(TABLE_M, TABLE, layer=0)


def ball(sc, pos, s=0.34, col=DOUGH, spin=0.0, squash=0.0, layer=2):
    sc.add(SPHERE, col, pos, (s * (1 + squash), s * (1 - squash), s * (1 + squash)), (0.3, spin, 0.2), layer=layer)


def steam(sc, t, base, n=5, spread=0.7, seed=1):
    rnd = random.Random(seed)
    for i in range(n):
        ph = (t * 0.45 + i / n) % 1
        x = base[0] + rnd.uniform(-spread, spread) + 0.15 * math.sin(t * 2 + i)
        z = base[2] + rnd.uniform(-spread * 0.5, spread * 0.5)
        sc.add(SPHERE, "#ffffff", (x, base[1] + ph * 1.6, z), 0.16 * math.sin(math.pi * ph) + 0.01,
               (0, i, 0), layer=3)


# ---------- scenes: each returns (eye, target) ----------
def cam(p, dist=7.2, height=4.4, orbit=0.25, ty=0.5, push=1.0):
    a = -0.15 + orbit * (p - 0.5)
    k = 1.0 + 0.12 * (1 - eo(cl(p * 3))) * push
    return (dist * k * math.sin(a), height * k, dist * k * math.cos(a)), (0, ty, 0)


def serving_bowl(sc, t, n_balls=5, fill=1.0, ginger=1.0, balls_in=None):
    sc.add(BOWL, PINK, layer=1)
    y = 0.8
    r = surface_r(1.4, 0.95, y) * 0.97
    if fill > 0:
        sc.add(DISC, SYRUP, (0, 0.3 + (y - 0.3) * fill, 0), (r * (0.75 + 0.25 * fill), 1, r * (0.75 + 0.25 * fill)),
               layer=2)
    for k in range(3):
        g = pop(ginger - k * 0.15) if ginger < 1 else 1.0
        a = k * 2.1 + 0.5
        sc.add(CYL, GINGER, (0.65 * math.cos(a), y + 0.03, 0.65 * math.sin(a)), (0.2 * g, 0.03, 0.2 * g),
               (0, a, 0), layer=2)
    for i in range(n_balls):
        g = 1.0 if balls_in is None else balls_in(i)
        if g <= 0:
            continue
        a = i * 2 * math.pi / n_balls + 0.3
        rr = 0.55 if n_balls > 1 else 0.0
        bob = 0.04 * math.sin(t * 3 + i)
        ball(sc, (rr * math.cos(a), y + 0.12 + bob + (1 - g) * 2.5, rr * math.sin(a)), 0.3, spin=t * 0.4 + i)


def s_hook(sc, p, t, d):
    table(sc)
    serving_bowl(sc, t)
    steam(sc, t, (0, 1.0, 0))
    return cam(p, dist=6.4, height=4.6, orbit=0.5, ty=0.45)


def s_dough(sc, p, t, d):
    table(sc)
    sc.add(BOWL, BLUE, layer=1)
    grow = pop(seg(p, 0.0, 0.14))
    melt = eio(seg(p, 0.5, 0.78))
    fs = grow * (1 - melt)
    if fs > 0.01:
        sc.add(MOUND, FLOUR, (0, 0.33, 0), (0.86 * fs, 1.1 * fs, 0.86 * fs), (0, 0.4, 0), layer=2)
    # water cup pours
    cin = eo(seg(p, 0.12, 0.25)) * (1 - eo(seg(p, 0.62, 0.75)))
    tilt = eio(seg(p, 0.22, 0.32)) * (1 - eio(seg(p, 0.52, 0.6)))
    if cin > 0.01:
        cx = 1.25 + (1 - cin) * 2.5
        sc.add(CUP, "#ffffff", (cx, 1.55, 0.2), 1.0, (0, 0, 1.6 * tilt), layer=3)
        sc.add(DISC, WATER, (cx - 0.05, 1.5 + 0.55 * (1 - tilt), 0.2), 0.3 * (1 - tilt * 0.6), (0, 0, 1.6 * tilt),
               layer=3)
        if tilt > 0.6:
            sc.add(CYL, WATER, (0.65, 1.05, 0.2), (0.05, 0.55, 0.05), layer=3)
    if melt > 0:
        sq = 0.12 * math.sin(seg(p, 0.6, 1.0) * 14) * (1 - seg(p, 0.6, 1.0))
        ball(sc, (0, 0.38 + 0.45 * melt, 0), 0.62 * eo(melt), squash=sq, spin=p * 2)
    return cam(p, dist=6.6, height=4.6, ty=0.6)


def s_cut(sc, p, t, d):
    table(sc)
    sc.add(BOX, WOOD, (0, 0.12, 0), (1.9, 0.12, 0.9), layer=1)
    n = 6
    L = 2.8
    roll = eo(seg(p, 0.0, 0.25))
    chops = [0.3 + 0.1 * k for k in range(n - 1)]
    gaps = [eo(seg(p, c, c + 0.06)) * 0.14 for c in chops]
    w = L / n
    for k in range(n):
        shift = sum(gaps[:k]) - sum(gaps) / 2
        x = -L / 2 + w * (k + 0.5) + shift
        sc.add(CYL, DOUGH, (x * roll, 0.5, 0), (0.3 + 0.25 * (1 - roll), w / 2 * roll + 0.02 * (1 - roll), 0.3 + 0.25 * (1 - roll)),
               (0, 0, math.pi / 2), layer=2)
    # knife
    kin = eo(seg(p, 0.22, 0.3)) * (1 - eo(seg(p, 0.85, 0.95)))
    if kin > 0.01:
        k = min(n - 2, max(0, int((p - 0.27) / 0.1)))
        local = ((p - 0.27) % 0.1) / 0.1
        y = 0.6 + 0.8 * abs(math.cos(local * math.pi)) if 0.27 < p < 0.8 else 1.4
        x = -L / 2 + w * (k + 1) + sum(gaps[:k + 1]) - sum(gaps) / 2
        x += (1 - kin) * 3
        sc.add(BOX, STEEL, (x, y + 0.45, 0.15), (0.03, 0.45, 0.6), layer=3)
        sc.add(BOX, RED, (x, y + 0.6, 1.05), (0.07, 0.12, 0.35), layer=3)
    return cam(p, dist=6.3, height=4.2, orbit=0.3, ty=0.5)


def s_fill(sc, p, t, d):
    table(sc)
    sc.add(SMALL_BOWL, LAV, layer=1)
    rnd = random.Random(4)
    mash = eio(seg(p, 0.6, 0.85))
    floor = 0.32
    # sesame seeds rain
    for i in range(26):
        f = seg(p, 0.04 + i * 0.006, 0.2 + i * 0.006)
        if f <= 0 or mash >= 1:
            continue
        x, z = rnd.uniform(-0.45, 0.45), rnd.uniform(-0.45, 0.45)
        y = floor + 0.05 + rnd.uniform(0, 0.1) + (1 - eo(f)) * 3
        sc.add(SPHERE, SESAME, (x, y, z), (0.06, 0.035, 0.06), (0, rnd.uniform(0, 6), 0), layer=2)
    for i in range(4):  # sugar cubes
        f = seg(p, 0.24 + i * 0.03, 0.38 + i * 0.03)
        if f <= 0 or mash >= 1:
            continue
        a = i * 1.6
        sc.add(BOX, "#ffffff", (0.35 * math.cos(a), floor + 0.2 + (1 - eo(f)) * 3, 0.35 * math.sin(a)), 0.1 * (1 - mash),
               (0.4, a, 0.3), layer=2)
    f = seg(p, 0.4, 0.55)  # butter
    if f > 0 and mash < 1:
        sc.add(BOX, "#ffe9a3", (0.05, floor + 0.22 + (1 - eo(f)) * 3, 0.05), (0.26, 0.15, 0.18) * np.array(1 - mash + 0.001),
               (0, 0.5, 0), layer=2)
    if mash > 0:
        sc.add(MOUND, SESAME, (0, floor, 0), (0.62 * eo(mash), 0.5 * eo(mash), 0.62 * eo(mash)), (0, p * 3, 0), layer=2)
    if 0.55 < p < 0.95:  # spoon stirring
        a = (p - 0.55) * 30
        sp = eo(seg(p, 0.55, 0.62)) * (1 - eo(seg(p, 0.88, 0.95)))
        sx, sz = 0.3 * math.cos(a), 0.3 * math.sin(a)
        sc.add(SPHERE, STEEL, (sx, floor + 0.45, sz), (0.2 * sp, 0.06 * sp, 0.14 * sp), (0, -a, 0), layer=3)
        sc.add(BOX, STEEL, (sx + 0.4, floor + 0.95, sz), (0.04 * sp, 0.55 * sp, 0.04 * sp), (0, 0, -0.7), layer=3)
    return cam(p, dist=4.8, height=3.6, ty=0.35)


def s_shape(sc, p, t, d):
    table(sc)
    sc.add(lathe([(1.7, 0), (1.85, 0.12), (1.7, 0.12), (0, 0.06)], 12), MINT, layer=1)
    flat = eo(seg(p, 0.0, 0.18))
    wrap = eio(seg(p, 0.42, 0.62))
    y0 = 0.08
    if wrap < 1:
        sc.add(CYL, DOUGH, (0, y0 + 0.2 - 0.14 * flat, 0),
               ((0.32 + 0.38 * flat) * (1 - wrap * 0.6), 0.2 - 0.14 * flat + wrap * 0.2, (0.32 + 0.38 * flat) * (1 - wrap * 0.6)),
               layer=2)
    drop = seg(p, 0.2, 0.36)
    if drop > 0 and wrap < 0.8:
        sc.add(SPHERE, SESAME, (0, y0 + 0.3 + (1 - eo(drop)) * 2.5, 0), 0.22 * (1 - wrap * 0.5), layer=2, bias=0.3)
    if drop > 0.6 and drop < 1:
        pass
    if wrap > 0:
        roll = seg(p, 0.6, 0.8)
        ball(sc, (0, y0 + 0.36 * wrap, 0), 0.38 * eo(wrap), spin=roll * 8,
             squash=0.1 * math.sin(roll * 20) * (1 - roll))
    for i in range(4):  # more balls pop in around
        g = pop(seg(p, 0.75 + i * 0.05, 0.85 + i * 0.05))
        if g > 0:
            a = i * math.pi / 2 + 0.78
            ball(sc, (1.05 * math.cos(a), y0 + 0.3, 1.05 * math.sin(a)), 0.3 * g, spin=i)
    return cam(p, dist=5.2, height=3.9, orbit=0.4, ty=0.25)


def s_boil(sc, p, t, d):
    table(sc)
    sc.add(POT, LAV, layer=1)
    for sgn in (-1, 1):
        sc.add(BOX, LAV, (sgn * 1.5, 1.35, 0), (0.18, 0.07, 0.12), layer=1)
    wy = 1.42
    sc.add(DISC, WATER, (0, wy, 0), (1.22, 1, 1.22), layer=2)
    rnd = random.Random(7)
    for i in range(12):  # bubbles
        ph = (t * 1.3 + rnd.random()) % 1
        a, r = rnd.uniform(0, 6.3), rnd.uniform(0.2, 1.0)
        sc.add(SPHERE, "#e9f8fd", (r * math.cos(a), wy, r * math.sin(a)), 0.09 * math.sin(math.pi * ph) + 0.005, layer=2,
               bias=0.2)
    n = 5
    for i in range(n):
        a = i * 2 * math.pi / n
        x, z = 0.6 * math.cos(a), 0.6 * math.sin(a)
        fall = seg(p, 0.02 + i * 0.05, 0.14 + i * 0.05)
        up = pop(seg(p, 0.55 + i * 0.03, 0.68 + i * 0.03))
        if fall < 1 and fall > 0:
            ball(sc, (x, wy + 0.25 + (1 - fall ** 2) * 3.0, z), 0.28, spin=i, layer=3)
        elif fall >= 1 and up <= 0:
            sp = seg(p, 0.14 + i * 0.05, 0.24 + i * 0.05)  # splash
            if sp < 1:
                for k in range(5):
                    b = k * 1.26
                    sc.add(SPHERE, "#e9f8fd", (x + 0.3 * sp * math.cos(b), wy + 0.4 * math.sin(math.pi * sp),
                                               z + 0.3 * sp * math.sin(b)), 0.07 * (1 - sp) + 0.005, layer=3)
        elif up > 0:
            ball(sc, (x, wy + 0.08 + 0.05 * math.sin(t * 4 + i), z), 0.28 * up, spin=t + i, layer=3)
    steam(sc, t, (0, wy + 0.2, 0), n=6, spread=0.8, seed=3)
    return cam(p, dist=6.2, height=5.4, ty=0.9)


def s_serve(sc, p, t, d):
    table(sc)
    fill = eo(seg(p, 0.0, 0.25))
    serving_bowl(sc, t, fill=fill, ginger=seg(p, 0.2, 0.5) * 1.0001,
                 balls_in=lambda i: eo(seg(p, 0.45 + i * 0.07, 0.6 + i * 0.07)))
    if p > 0.7:
        steam(sc, t, (0, 1.0, 0))
    return cam(p, dist=6.2, height=4.8, orbit=0.4, ty=0.5)


def s_bite(sc, p, t, d):
    table(sc)
    sc.add(lathe([(1.5, 0), (1.65, 0.1), (1.5, 0.1), (0, 0.05)], 12), BLUE, layer=1)
    op = eio(seg(p, 0.1, 0.4))
    c = (0, 0.85, 0)
    R = 0.8
    for sgn in (-1, 1):
        rz = -sgn * math.pi / 2
        ry = sgn * op * 0.95
        pos = (c[0] + sgn * (0.02 + 0.55 * op), c[1] - 0.25 * op, c[2])
        sc.add(HEMI, DOUGH, pos, R, (0, ry, rz), layer=2)
        Rm = lp.rot(0, ry, rz)
        nrm = Rm @ np.array([0, -1.0, 0])
        if op > 0.05:
            sc.add(CYL, SESAME, np.array(pos) + nrm * 0.02, (0.55 * R, 0.012, 0.55 * R), (0, ry, rz), layer=2, bias=0.6)
    for k in range(4):  # filling oozes
        f = seg(p, 0.35 + k * 0.08, 0.6 + k * 0.08)
        if f > 0:
            sc.add(SPHERE, SESAME, (-0.1 + 0.07 * k, 0.65 - 0.5 * eo(f), 0.35), 0.11 * math.sin(math.pi * cl(f * 0.9 + 0.1)) + 0.04,
                   layer=3)
    return cam(p, dist=5.0, height=3.6, orbit=0.35, ty=0.6)


SCENES = [s_hook, s_dough, s_cut, s_fill, s_shape, s_boil, s_serve, s_bite]
LABELS = {1: ["1 CUP GLUTINOUS RICE FLOUR", "~100 ML WARM WATER"],
          3: ["3 TBSP BLACK SESAME", "2 TBSP SUGAR", "1.5 TBSP BUTTER"],
          5: ["FLOAT + 2 MIN"],
          6: ["GINGER + BROWN SUGAR"]}


# ---------- 2D overlay ----------
def rgb(ctx, col, a=1.0):
    c = lp.hexrgb(col)
    ctx.set_source_rgba(c[0], c[1], c[2], a)


def text(ctx, s, x, y, size, col="#ffffff", ink="#4a3f5c", ow=12, scale=1.0, alpha=1.0):
    if scale <= 0.01 or alpha <= 0:
        return
    ctx.save()
    ctx.select_font_face(FONT)
    ctx.set_font_size(size)
    xb, yb, w, h, xa, _ = ctx.text_extents(s)
    ctx.translate(x, y)
    ctx.scale(scale, scale)
    ctx.move_to(-xa / 2, -(yb + h / 2))
    ctx.text_path(s)
    if ink:
        rgb(ctx, ink, alpha)
        ctx.set_line_width(ow)
        ctx.set_line_join(cairo.LINE_JOIN_ROUND)
        ctx.stroke_preserve()
    rgb(ctx, col, alpha)
    ctx.fill()
    ctx.restore()


def pill(ctx, x, y, w, h, col, a=1.0):
    r = h / 2
    ctx.new_path()
    ctx.arc(x - w / 2 + r, y, r, math.pi / 2, 3 * math.pi / 2)
    ctx.arc(x + w / 2 - r, y, r, -math.pi / 2, math.pi / 2)
    ctx.close_path()
    rgb(ctx, col, a)
    ctx.fill()


def text_w(ctx, s, size):
    ctx.select_font_face(FONT)
    ctx.set_font_size(size)
    return ctx.text_extents(s)[4]


def background(ctx, i, t):
    rgb(ctx, BG[i % len(BG)])
    ctx.paint()
    rnd = random.Random(i)
    for k in range(7):  # soft confetti dots
        x = rnd.uniform(0, W)
        y = (rnd.uniform(0, H) - t * 25 * (k % 3 + 1)) % H
        ctx.arc(x, y, rnd.uniform(14, 40), 0, 2 * math.pi)
        rgb(ctx, "#ffffff", 0.35)
        ctx.fill()
    if i in (0, 7):  # big pastel moon: the longest night
        ctx.arc(W * 0.78, 330, 120, 0, 2 * math.pi)
        rgb(ctx, "#fff6c8")
        ctx.fill()
        ctx.arc(W * 0.78 + 50, 300, 110, 0, 2 * math.pi)
        rgb(ctx, BG[i % len(BG)])
        ctx.fill()


def chunks(text_, n=4):
    w = text_.split()
    return [" ".join(w[i:i + n]) for i in range(0, len(w), n)]


def caption(ctx, line, lt):
    parts = chunks(line["text"])
    total = sum(len(c) for c in parts)
    acc = 0
    cur = parts[-1]
    for c in parts:
        acc += len(c)
        if lt < line["dur"] * acc / total:
            cur = c
            break
    size = 70
    while text_w(ctx, cur.upper(), size) > W - 200:
        size -= 4
    text(ctx, cur.upper(), W / 2, 1440, size, "#ffffff", "#4a3f5c", 14)


def overlay(ctx, i, lt, line, t):
    d = line["dur"]
    if i == 0:
        s = pop(lt / 0.5)
        text(ctx, "TANGYUAN", W / 2, 300, 150, "#ffffff", "#e0748b", 22, scale=s)
        text(ctx, "WINTER SOLSTICE RICE BALLS", W / 2, 420, 52, "#e0748b", None, scale=pop((lt - 0.3) / 0.5))
    elif i == 7:
        s = pop((lt - d * 0.55) / 0.5)
        text(ctx, "HAPPY", W / 2, 260, 110, "#ffffff", "#7c6bc4", 18, scale=s)
        text(ctx, "WINTER SOLSTICE", W / 2, 380, 96, "#ffffff", "#7c6bc4", 18, scale=pop((lt - d * 0.55 - 0.15) / 0.5))
    else:
        s = pop(lt / 0.4)
        lab = "STEP " + line["step"]
        w = text_w(ctx, lab, 64) + 80
        ctx.save()
        ctx.translate(W / 2, 290)
        ctx.scale(s, s)
        pill(ctx, 0, 0, w, 110, "#ffffff", 0.92)
        text(ctx, lab, 0, 4, 64, "#e0748b", None)
        ctx.restore()
    labs = LABELS.get(i, [])
    for k, lab in enumerate(labs):
        s = pop((lt - 0.4 - k * 0.55) / 0.4)
        if s <= 0:
            continue
        y = 1200 + k * 82 - (len(labs) - 1) * 41
        w = text_w(ctx, lab, 44) + 60
        ctx.save()
        ctx.translate(W / 2, y)
        ctx.scale(s, s)
        pill(ctx, 0, 0, w, 70, "#4a3f5c", 0.85)
        text(ctx, lab, 0, 3, 44, "#ffffff", None)
        ctx.restore()
    caption(ctx, line, lt)


# ---------- frames ----------
STATE = {}


def scene_at(t):
    lines = STATE["lines"]
    i = 0
    for k, ln in enumerate(lines):
        if t >= ln["start"] - 0.05:
            i = k
    nxt = lines[i + 1]["start"] - 0.05 if i + 1 < len(lines) else TOTAL
    return i, t - (lines[i]["start"] - 0.05 if i else 0), nxt - (lines[i]["start"] - 0.05 if i else 0)


def frame(n):
    t = n / FPS
    i, lt, span = scene_at(t)
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    ctx = cairo.Context(surf)
    background(ctx, i, t)
    sc = Scene()
    p = cl(lt / span)
    eye, tgt = SCENES[i](sc, p, t, span)
    lp.render(ctx, sc, eye, tgt, fov=29, cy=H * 0.49)
    line = STATE["lines"][i]
    overlay(ctx, i, lt, line, t)
    if lt < 0.12 and i > 0:  # quick white flash on cuts
        ctx.set_source_rgba(1, 1, 1, 0.8 * (1 - lt / 0.12))
        ctx.paint()
    surf.flush()
    return bytes(surf.get_data())


def _init(state):
    STATE.update(state)


# ---------- audio ----------
def voice(lines):
    from kokoro_onnx import Kokoro
    k = Kokoro(os.path.join(ROOT, "models", "kokoro-v1.0.onnx"), os.path.join(ROOT, "models", "voices-v1.0.bin"))
    audio, t, sr = [], 0.35, 24000
    audio.append(np.zeros(int(sr * 0.35), np.float32))
    out = []
    for ln in lines:
        a, sr = k.create(ln["text"], voice="af_heart", speed=0.95, lang="en-us")
        out.append({**ln, "start": t, "dur": len(a) / sr})
        gap = 0.55
        audio += [a.astype(np.float32), np.zeros(int(sr * gap), np.float32)]
        t += len(a) / sr + gap
    sf.write(os.path.join(OUT, "voice.wav"), np.concatenate(audio), sr)
    return out


def music(cuts, path, sr=44100):
    """Soft pentatonic pluck loop, no drums."""
    from music import pluck
    tr = np.zeros(int(sr * (TOTAL + 1)))
    beat = 60 / 92
    scale = [293.7, 329.6, 370.0, 440.0, 493.9, 587.3, 659.3, 740.0]
    rnd = random.Random(11)
    mel = [rnd.choice(range(len(scale))) for _ in range(16)]
    bass = [146.8, 123.5, 110.0, 130.8]

    def add(x, at, g):
        s = int(at * sr)
        e = min(len(tr), s + len(x))
        if s < len(tr):
            tr[s:e] += g * x[:e - s]
    b, t = 0, 0.0
    while t < TOTAL:
        if b % 2 == 0:
            add(pluck(scale[mel[(b // 2) % 16]] * (1 if b % 8 < 4 else 1), beat * 0.9, 0.25, 4), t, 0.35)
        if b % 4 == 0:
            add(pluck(bass[(b // 4) % 4], beat * 3.5, 0.8, 3), t, 0.45)
        add(pluck(scale[(b * 3) % 8] * 2, beat * 0.3, 0.06, 2), t + beat / 2, 0.06)
        b += 1
        t += beat
    for c in cuts:
        add(pluck(1174.7, 0.4, 0.12, 2), c, 0.25)
        add(pluck(1568.0, 0.4, 0.12, 2), c + 0.07, 0.18)
    end = int(sr * TOTAL)
    tr = tr[:end]
    tr[-int(sr):] *= np.linspace(1, 0, int(sr))
    tr = tr / (np.abs(tr).max() + 1e-9) * 0.8
    sf.write(path, tr.astype(np.float32), sr)


def main():
    os.makedirs(OUT, exist_ok=True)
    from render import ensure_fonts
    ensure_fonts()
    script = json.load(open(os.path.join(HERE, "tangyuan.json")))
    lines = voice(script["lines"])
    end = lines[-1]["start"] + lines[-1]["dur"]
    print(f"narration ends at {end:.1f}s (video {TOTAL:.0f}s)")
    json.dump(lines, open(os.path.join(OUT, "timing.json"), "w"), indent=1)
    music([ln["start"] for ln in lines[1:]], os.path.join(OUT, "music.wav"))
    state = {"lines": lines}
    if len(sys.argv) > 1:  # preview stills: python cooking/tangyuan.py 1.5 6 ...
        _init(state)
        for s in sys.argv[1:]:
            data = frame(int(float(s) * FPS))
            surf = cairo.ImageSurface.create_for_data(bytearray(data), cairo.FORMAT_ARGB32, W, H)
            surf.write_to_png(os.path.join(OUT, f"still_{s}.png"))
        return
    vid = os.path.join(OUT, "video.mp4")
    enc = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "bgra", "-s", f"{W}x{H}",
                            "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "medium", "-crf", "18",
                            "-pix_fmt", "yuv420p", vid], stdin=subprocess.PIPE)
    with Pool(os.cpu_count(), initializer=_init, initargs=(state,)) as pool:
        for fr in pool.imap(frame, range(int(TOTAL * FPS)), chunksize=4):
            enc.stdin.write(fr)
    enc.stdin.close()
    enc.wait()
    final = os.path.join(OUT, "short_tangyuan.mp4")
    fc = ("[1:a]aresample=48000,acompressor=threshold=0.1:ratio=3,volume=2.5,alimiter=limit=0.89[v];"
          "[2:a]aresample=48000,volume=0.22[m];[v][m]amix=inputs=2:duration=longest:normalize=0,alimiter=limit=0.9[a]")
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", vid, "-i", os.path.join(OUT, "voice.wav"),
                    "-i", os.path.join(OUT, "music.wav"), "-filter_complex", fc, "-map", "0:v", "-map", "[a]",
                    "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-t", str(TOTAL), "-movflags", "+faststart", final],
                   check=True)
    os.remove(vid)
    print("done:", final)


if __name__ == "__main__":
    main()
