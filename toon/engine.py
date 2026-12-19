"""Tiny 2D animation kit on cairo: easing, text, shapes, characters, transitions.
Everything is drawn procedurally: no image generation, no quota."""
import math
import random

import cairo

W, H = 1080, 1920
FPS = 30


# ---------- maths ----------
def clamp(x, a=0.0, b=1.0):
    return max(a, min(b, x))


def prog(t, start, dur):
    return clamp((t - start) / dur) if dur > 0 else float(t >= start)


def lerp(a, b, p):
    return a + (b - a) * p


def ease_out(p):
    return 1 - (1 - p) ** 3


def ease_in(p):
    return p ** 3


def ease_io(p):
    return 3 * p * p - 2 * p * p * p


def back(p, s=1.9):
    p -= 1
    return p * p * ((s + 1) * p + s) + 1


def elastic(p):
    if p <= 0 or p >= 1:
        return p
    return 2 ** (-10 * p) * math.sin((p * 10 - 0.75) * 2 * math.pi / 3) + 1


def shake(t, amp, freq=31.0, seed=0):
    return (amp * math.sin(t * freq + seed) * math.cos(t * freq * 0.73 + 2 * seed),
            amp * math.cos(t * freq * 1.13 + seed) * math.sin(t * freq * 0.61 + 3 * seed))


def hexc(h, a=1.0):
    h = h.lstrip("#")
    al = int(h[6:8], 16) / 255 if len(h) == 8 else a
    return (int(h[0:2], 16) / 255, int(h[2:4], 16) / 255, int(h[4:6], 16) / 255, al)


def shade(c, k):
    r, g, b, _ = hexc(c)
    return "#%02x%02x%02x" % (int(r * 255 * k), int(g * 255 * k), int(b * 255 * k))


def rgba(ctx, c, a=None):
    if isinstance(c, str):
        c = hexc(c)
    if len(c) == 3:
        c = (*c, 1.0)
    ctx.set_source_rgba(c[0], c[1], c[2], c[3] if a is None else c[3] * a)


# ---------- primitives ----------
def rrect(ctx, x, y, w, h, r):
    r = max(min(r, w / 2, h / 2), 0.1)
    ctx.new_sub_path()
    ctx.arc(x + w - r, y + r, r, -math.pi / 2, 0)
    ctx.arc(x + w - r, y + h - r, r, 0, math.pi / 2)
    ctx.arc(x + r, y + h - r, r, math.pi / 2, math.pi)
    ctx.arc(x + r, y + r, r, math.pi, 3 * math.pi / 2)
    ctx.close_path()


def fill_stroke(ctx, fill, ink=None, lw=8, alpha=1.0):
    if fill is not None:
        rgba(ctx, fill, alpha)
        if ink:
            ctx.fill_preserve()
        else:
            ctx.fill()
    if ink:
        rgba(ctx, ink, alpha)
        ctx.set_line_width(lw)
        ctx.set_line_join(cairo.LINE_JOIN_ROUND)
        ctx.stroke()
    ctx.new_path()


def circle(ctx, x, y, r, fill, ink=None, lw=8, alpha=1.0):
    ctx.new_path()
    ctx.arc(x, y, max(r, 0.1), 0, 2 * math.pi)
    fill_stroke(ctx, fill, ink, lw, alpha)


def ellipse(ctx, x, y, rx, ry, fill, ink=None, lw=8, alpha=1.0, rot=0.0):
    ctx.new_path()
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(rot)
    ctx.scale(max(rx, 0.1), max(ry, 0.1))
    ctx.arc(0, 0, 1, 0, 2 * math.pi)
    ctx.restore()
    fill_stroke(ctx, fill, ink, lw, alpha)


def poly(ctx, pts, fill, ink=None, lw=8, alpha=1.0):
    ctx.new_path()
    ctx.move_to(*pts[0])
    for p in pts[1:]:
        ctx.line_to(*p)
    ctx.close_path()
    fill_stroke(ctx, fill, ink, lw, alpha)


def line(ctx, pts, color, lw=8, alpha=1.0, dash=None):
    ctx.new_path()
    ctx.move_to(*pts[0])
    for p in pts[1:]:
        ctx.line_to(*p)
    rgba(ctx, color, alpha)
    ctx.set_line_width(lw)
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.set_line_join(cairo.LINE_JOIN_ROUND)
    ctx.set_dash(dash or [])
    ctx.stroke()
    ctx.set_dash([])


def partial(pts, p):
    """Polyline cut at fraction p of its length; returns (points, head)."""
    if p <= 0:
        return [pts[0], pts[0]], pts[0]
    seg = [math.dist(pts[i], pts[i + 1]) for i in range(len(pts) - 1)]
    goal, out = sum(seg) * clamp(p), [pts[0]]
    for i, s in enumerate(seg):
        if goal <= s:
            f = goal / s if s else 1
            q = (lerp(pts[i][0], pts[i + 1][0], f), lerp(pts[i][1], pts[i + 1][1], f))
            out.append(q)
            return out, q
        goal -= s
        out.append(pts[i + 1])
    return out, pts[-1]


def bg(ctx, top, bottom):
    g = cairo.LinearGradient(0, 0, 0, H)
    g.add_color_stop_rgba(0, *hexc(top))
    g.add_color_stop_rgba(1, *hexc(bottom))
    ctx.set_source(g)
    ctx.paint()


def rays(ctx, x, y, color, n=16, spin=0.0, alpha=0.18, r=2600):
    for i in range(n):
        a0 = spin + i * 2 * math.pi / n
        a1 = a0 + math.pi / n
        poly(ctx, [(x, y), (x + r * math.cos(a0), y + r * math.sin(a0)),
                   (x + r * math.cos(a1), y + r * math.sin(a1))], color, alpha=alpha)


def halftone(ctx, color, alpha=0.12, step=36, r=7):
    rgba(ctx, color, alpha)
    for yy in range(0, H + step, step):
        for xx in range(0 if (yy // step) % 2 else step // 2, W + step, step):
            ctx.new_sub_path()
            ctx.arc(xx, yy, r, 0, 2 * math.pi)
    ctx.fill()


def vignette(ctx, strength=0.55):
    g = cairo.RadialGradient(W / 2, H / 2, H * 0.25, W / 2, H / 2, H * 0.78)
    g.add_color_stop_rgba(0, 0, 0, 0, 0)
    g.add_color_stop_rgba(1, 0, 0, 0, strength)
    ctx.set_source(g)
    ctx.paint()


def speed_lines(ctx, t, alpha, color="#ffffff", n=46, seed=3, cx=W / 2, cy=H / 2):
    if alpha <= 0.01:
        return
    rnd = random.Random(seed + int(t * 20))
    for _ in range(n):
        a = rnd.uniform(0, 2 * math.pi)
        r0 = rnd.uniform(380, 700)
        r1 = r0 + rnd.uniform(500, 1400)
        line(ctx, [(cx + r0 * math.cos(a), cy + r0 * math.sin(a)),
                   (cx + r1 * math.cos(a), cy + r1 * math.sin(a))],
             color, lw=rnd.uniform(3, 12), alpha=alpha)


def particles(ctx, t, n, seed, draw, area=(0, 0, W, H), speed=(200, 500)):
    rnd = random.Random(seed)
    x0, y0, x1, y1 = area
    for i in range(n):
        x = rnd.uniform(x0, x1)
        v = rnd.uniform(*speed)
        y = (rnd.uniform(y0, y1) + v * t) % (y1 - y0 + 300) + y0 - 150
        a = rnd.uniform(0, 6.3) + t * rnd.uniform(-4, 4)
        draw(ctx, x + 30 * math.sin(t * 2 + i), y, a, rnd)


# ---------- text ----------
def text(ctx, s, x, y, size, color="#ffffff", font="Luckiest Guy", align="c", ink=None,
         ow=10, alpha=1.0, rot=0.0, scale=1.0, clip_p=None, shadow=False):
    """Text centred on (x, y) (align c), or starting/ending at x (l/r).
    clip_p 0..1 reveals it left to right (hand-writing effect). Returns the advance."""
    if alpha <= 0 or scale <= 0.001:
        return 0
    ctx.save()
    ctx.select_font_face(font, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_NORMAL)
    ctx.set_font_size(size)
    xb, yb, w, h, xa, _ = ctx.text_extents(s)
    ctx.translate(x, y)
    ctx.rotate(rot)
    ctx.scale(scale, scale)
    ox = {"c": -xa / 2, "l": 0, "r": -xa}[align]
    oy = -(yb + h / 2)
    if clip_p is not None:
        ctx.rectangle(ox - 30, oy + yb - 60, (xa + 60) * clamp(clip_p), h + 120)
        ctx.clip()
    if shadow:
        ctx.move_to(ox + 9, oy + 11)
        ctx.text_path(s)
        rgba(ctx, (0, 0, 0, 0.5), alpha)
        ctx.fill()
    ctx.move_to(ox, oy)
    ctx.text_path(s)
    if ink:
        rgba(ctx, ink, alpha)
        ctx.set_line_width(ow)
        ctx.set_line_join(cairo.LINE_JOIN_ROUND)
        ctx.stroke_preserve()
    rgba(ctx, color, alpha)
    ctx.fill()
    ctx.restore()
    return xa * scale


def text_w(ctx, s, size, font="Luckiest Guy"):
    ctx.select_font_face(font, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_NORMAL)
    ctx.set_font_size(size)
    return ctx.text_extents(s)[4]


def money(n, sym="£"):
    return f"{sym}{int(n):,}"


# ---------- props ----------
def person(ctx, x, y, s=1.0, jacket="#e8553a", skin="#f2c6a0", pants="#2b2d42", ink=None,
           arm_l=0.0, arm_r=0.0, bob=0.0, pattern=False, lw=8, hair="#3a2618"):
    """Faceless flat character standing with feet at (x, y)."""
    y -= bob
    for dx, a in ((-34, 0.05), (34, -0.05)):
        ctx.save()
        ctx.translate(x + dx * s, y - 150 * s)
        ctx.rotate(a)
        rrect(ctx, -22 * s, 0, 44 * s, 150 * s, 18 * s)
        fill_stroke(ctx, pants, ink, lw)
        ctx.restore()
    for sx, a in ((-1, arm_l), (1, arm_r)):
        ctx.save()
        ctx.translate(x + sx * 78 * s, y - 330 * s)
        ctx.rotate(sx * (0.25 + a))
        rrect(ctx, -20 * s, 0, 40 * s, 150 * s, 18 * s)
        fill_stroke(ctx, jacket, ink, lw)
        circle(ctx, 0, 160 * s, 24 * s, skin, ink, lw)
        ctx.restore()
    rrect(ctx, x - 90 * s, y - 360 * s, 180 * s, 220 * s, 50 * s)
    fill_stroke(ctx, jacket, ink, lw)
    if pattern:
        rnd = random.Random(5)
        ctx.save()
        rrect(ctx, x - 90 * s, y - 360 * s, 180 * s, 220 * s, 50 * s)
        ctx.clip()
        for _ in range(16):
            circle(ctx, x + rnd.uniform(-90, 90) * s, y + rnd.uniform(-360, -140) * s,
                   rnd.uniform(14, 30) * s, rnd.choice(["#ffd23f", "#3bceac", "#ee4266", "#540d6e"]))
        ctx.restore()
        rrect(ctx, x - 90 * s, y - 360 * s, 180 * s, 220 * s, 50 * s)
        fill_stroke(ctx, None, ink or "#00000044", lw)
    circle(ctx, x, y - 440 * s, 72 * s, skin, ink, lw)
    ellipse(ctx, x, y - 492 * s, 76 * s, 34 * s, hair, ink, lw)


def silhouette(ctx, x, y, s, color="#000000", alpha=1.0):
    circle(ctx, x, y - 440 * s, 74 * s, color, alpha=alpha)
    rrect(ctx, x - 100 * s, y - 360 * s, 200 * s, 260 * s, 60 * s)
    fill_stroke(ctx, color, alpha=alpha)
    rrect(ctx, x - 70 * s, y - 140 * s, 140 * s, 140 * s, 20 * s)
    fill_stroke(ctx, color, alpha=alpha)


def bank(ctx, x, y, s=1.0, ink=None, crack=0.0, collapse=0.0, lw=8, name="BARINGS"):
    """Classic bank with columns; base centre at (x, y). collapse 0..1 drops the pieces."""
    rnd = random.Random(11)

    def piece(dx, draw):
        d = rnd.uniform(0.0, 0.35)
        r = rnd.uniform(-1.2, 1.2)
        if collapse > 0:
            p = ease_in(clamp((collapse - d) / 0.65))
            ctx.save()
            ctx.translate(dx * p * 0.6 * s, p * 1100)
            ctx.translate(x, y - 300 * s)
            ctx.rotate(r * p)
            ctx.translate(-x, -(y - 300 * s))
            draw()
            ctx.restore()
        else:
            draw()

    stone, dark = "#f1e9d2", "#b9ab88"
    piece(0, lambda: (rrect(ctx, x - 330 * s, y - 60 * s, 660 * s, 60 * s, 6), fill_stroke(ctx, dark, ink, lw)))
    piece(0, lambda: (rrect(ctx, x - 300 * s, y - 100 * s, 600 * s, 44 * s, 6), fill_stroke(ctx, stone, ink, lw)))
    for i in range(5):
        cx = x + (-240 + i * 120) * s
        piece((i - 2) * 160, lambda cx=cx: (rrect(ctx, cx - 30 * s, y - 400 * s, 60 * s, 300 * s, 8),
                                            fill_stroke(ctx, stone, ink, lw)))
    piece(-200, lambda: (rrect(ctx, x - 320 * s, y - 460 * s, 640 * s, 64 * s, 6), fill_stroke(ctx, stone, ink, lw)))
    piece(200, lambda: poly(ctx, [(x - 340 * s, y - 460 * s), (x, y - 640 * s), (x + 340 * s, y - 460 * s)],
                            stone, ink, lw))
    piece(0, lambda: text(ctx, name, x, y - 428 * s, 46 * s, "#5a4a2a"))
    if crack > 0:
        pts = [(x - 20 * s, y - 640 * s), (x + 30 * s, y - 520 * s), (x - 40 * s, y - 420 * s),
               (x + 50 * s, y - 280 * s), (x - 10 * s, y - 120 * s), (x + 20 * s, y)]
        line(ctx, partial(pts, crack)[0], "#2b2118", lw=12 * s)


def crown(ctx, x, y, s, ink=None):
    poly(ctx, [(x - 90 * s, y + 40 * s), (x - 110 * s, y - 50 * s), (x - 50 * s, y - 5 * s), (x, y - 80 * s),
               (x + 50 * s, y - 5 * s), (x + 110 * s, y - 50 * s), (x + 90 * s, y + 40 * s)],
         "#ffd166", ink or "#a87b14", 8)
    for dx in (-110, 0, 110):
        circle(ctx, x + dx * s, y + (-50 if dx else -80) * s, 14 * s, "#ef476f", ink, 5)


def coin(ctx, x, y, r, flip=0.0, label="£1"):
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(max(abs(math.cos(flip)), 0.04), 1)
    circle(ctx, 0, 0, r, "#f7c948", "#7a5200", 12)
    circle(ctx, 0, 0, r * 0.78, None, "#d9a520", 8)
    if math.cos(flip) > 0:
        text(ctx, label, 0, 0, r * 0.9, "#8a5f00")
    ctx.restore()


def bill(ctx, x, y, a, rnd, s=1.0, color="#5fb36b"):
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(a)
    ctx.scale(max(abs(math.cos(a * 1.7)), 0.1) * s, s)
    rrect(ctx, -60, -32, 120, 64, 8)
    fill_stroke(ctx, color, "#1f3d24", 5)
    circle(ctx, 0, 0, 16, "#ffffff", alpha=0.5)
    ctx.restore()


def paper(ctx, x, y, a, rnd, s=1.0):
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(a)
    rrect(ctx, -55 * s, -70 * s, 110 * s, 140 * s, 6)
    fill_stroke(ctx, "#fff8e7", "#1b1b1b", 5)
    text(ctx, "LOSS", 0, -20 * s, 34 * s, "#e63946")
    for k in range(3):
        line(ctx, [(-35 * s, (15 + k * 20) * s), (35 * s, (15 + k * 20) * s)], "#999999", 4)
    ctx.restore()


def safe(ctx, x, y, s, door=0.0, ink="#1b1b1b", lw=8):
    rrect(ctx, x - 230 * s, y - 230 * s, 460 * s, 460 * s, 30 * s)
    fill_stroke(ctx, "#5c677d", ink, lw)
    rrect(ctx, x - 190 * s, y - 190 * s, 380 * s, 380 * s, 20 * s)
    fill_stroke(ctx, "#11141c", ink, lw)
    ctx.save()
    ctx.translate(x - 190 * s, y)
    ctx.scale(max(1 - door, 0.05), 1)
    rrect(ctx, 0, -190 * s, 380 * s, 380 * s, 20 * s)
    fill_stroke(ctx, "#7d8597", ink, lw)
    circle(ctx, 190 * s, 0, 90 * s, "#adb5bd", ink, lw)
    for k in range(8):
        a = k * math.pi / 4 + door * 6
        line(ctx, [(190 * s + 60 * s * math.cos(a), 60 * s * math.sin(a)),
                   (190 * s + 88 * s * math.cos(a), 88 * s * math.sin(a))], ink, 6)
    ctx.restore()


def city(ctx, base, t, quake=0.0, ink=None, lw=6):
    rnd = random.Random(21)
    x = -20
    while x < W + 40:
        w = rnd.uniform(110, 190)
        h = rnd.uniform(300, 680)
        tilt = quake * rnd.uniform(-0.16, 0.16)
        dx, dy = shake(t, 16 * quake, seed=x)
        ctx.save()
        ctx.translate(x + w / 2 + dx, base + dy)
        ctx.rotate(tilt)
        rrect(ctx, -w / 2, -h, w, h, 6)
        fill_stroke(ctx, rnd.choice(["#3d405b", "#4a4e69", "#22223b", "#5c5470"]), ink, lw)
        for wy in range(int(h // 70)):
            for wx in range(int(w // 50)):
                if rnd.random() < 0.7:
                    rrect(ctx, -w / 2 + 18 + wx * 50, -h + 24 + wy * 70, 24, 34, 3)
                    fill_stroke(ctx, "#ffd166" if rnd.random() < 0.6 else "#14213d")
        ctx.restore()
        x += w + rnd.uniform(-10, 20)


def chart(ctx, pts, p, color, lw=16):
    seg, head = partial(pts, p)
    line(ctx, seg, color, lw * 2.8, alpha=0.2)
    line(ctx, seg, color, lw)
    circle(ctx, head[0], head[1], lw * 1.1, "#ffffff")
    return head


def stamp(ctx, s, x, y, p, color="#e63946", rot=-0.18, size=120):
    """Rubber stamp slamming in (p 0..1)."""
    if p <= 0:
        return
    k = lerp(3.0, 1.0, ease_out(clamp(p * 1.6)))
    a = clamp(p * 3)
    w = text_w(ctx, s, size)
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(rot)
    ctx.scale(k, k)
    rrect(ctx, -w / 2 - 34, -size * 0.72, w + 68, size * 1.44, 20)
    fill_stroke(ctx, None, color, 14, alpha=a)
    text(ctx, s, 0, 0, size, color, alpha=a)
    ctx.restore()


def bars(ctx, drop, x0=160, x1=920, top=200, bottom=1380):
    y = lerp(top - (bottom - top) - 100, top, ease_out(drop))
    for i in range(7):
        bx = lerp(x0, x1, i / 6)
        rrect(ctx, bx - 18, y, 36, bottom - top, 16)
        fill_stroke(ctx, "#adb5bd", "#212529", 8)
    rrect(ctx, x0 - 40, y - 30, x1 - x0 + 80, 56, 12)
    fill_stroke(ctx, "#6c757d", "#212529", 8)


def plane(ctx, x, y, s, rot=-0.15):
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(rot)
    ctx.scale(s, s)
    poly(ctx, [(-20, 0), (60, 0), (-60, 150), (-110, 150)], "#ced4da", "#212529", 8)
    rrect(ctx, -170, -34, 340, 68, 34)
    fill_stroke(ctx, "#f8f9fa", "#212529", 8)
    poly(ctx, [(-20, 0), (60, 0), (-60, -140), (-110, -140)], "#ced4da", "#212529", 8)
    poly(ctx, [(-160, -10), (-115, -10), (-150, -100), (-185, -100)], "#e63946", "#212529", 8)
    for i in range(4):
        circle(ctx, 20 + i * 34, -8, 9, "#4dabf7")
    ctx.restore()


def chips(ctx, x, y, n, s=1.0, color="#e63946"):
    for k in range(n):
        ellipse(ctx, x, y - k * 22 * s, 70 * s, 24 * s, color, "#1b1b1b", 6)
        ellipse(ctx, x, y - k * 22 * s, 40 * s, 12 * s, None, "#ffffff", 5)


def burst(ctx, x, y, r, color="#ffd166", ink="#111111", spikes=14, rot=0.0, lw=9):
    pts = []
    for i in range(spikes * 2):
        a = rot + i * math.pi / spikes
        rr = r if i % 2 == 0 else r * 0.68
        pts.append((x + rr * math.cos(a), y + rr * math.sin(a)))
    poly(ctx, pts, color, ink, lw)


# ---------- professor (original character) ----------
def professor(ctx, x, y, s=1.0, mouth=0.0, blink=False, brow=0.0, arm=-0.6, look=(0, 0),
              ink="#1d1a17", lw=9, body=True, pointer=True, tilt=0.0, arm2=0.0, reach=640, pside=1, jacket="#8b5e3c", bow="#d62828"):
    """'Prof. Ledger': bald, white side hair, round glasses, big moustache, red bow tie,
    tweed jacket, pointer stick. (x, y) = centre of the head."""
    dark = shade(jacket, 0.82)
    lapel = shade(jacket, 0.88)
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(tilt)
    ctx.scale(s, s)
    if body:
        poly(ctx, [(-260, 620), (-220, 210), (-90, 140), (90, 140), (220, 210), (260, 620)],
             jacket, ink, lw)
        rgba(ctx, dark)
        for k in range(-200, 260, 46):
            ctx.rectangle(k, 220, 4, 400)
        ctx.fill()
        poly(ctx, [(-70, 150), (0, 340), (70, 150)], "#fdfcf7", ink, lw)
        poly(ctx, [(-70, 150), (-20, 340), (-150, 250)], lapel, ink, lw)
        poly(ctx, [(70, 150), (20, 340), (150, 250)], lapel, ink, lw)
        poly(ctx, [(0, 178), (-74, 136), (-74, 220)], bow, ink, lw)
        poly(ctx, [(0, 178), (74, 136), (74, 220)], bow, ink, lw)
        circle(ctx, 0, 178, 19, shade(bow, 0.75), ink, 6)
        ctx.save()
        ctx.translate(-pside * 190, 240)
        ctx.rotate(math.pi / 2 + pside * (0.35 + arm2))
        rrect(ctx, -34, -34, 200, 68, 34)
        fill_stroke(ctx, jacket, ink, lw)
        circle(ctx, 206, 0, 40, "#f4c7a1", ink, lw)
        ctx.restore()
    for sx in (-1, 1):
        circle(ctx, sx * 150, 10, 34, "#f4c7a1", ink, lw)
        for k in range(3):
            circle(ctx, sx * (152 + 10 * k), -64 + 36 * k, 42, "#f8f9fa", ink, lw)
    ellipse(ctx, 0, 0, 150, 165, "#f4c7a1", ink, lw)
    ellipse(ctx, -55, -108, 42, 18, "#ffffff", alpha=0.5, rot=-0.4)
    by = -82 - 24 * max(brow, 0)
    for sx in (-1, 1):
        rot = sx * (0.12 if brow >= 0 else -0.35)
        ellipse(ctx, sx * 62, by + (12 if brow < 0 else 0), 48, 15, "#f8f9fa", ink, 6, rot=rot)
    for sx in (-1, 1):
        circle(ctx, sx * 62, -20, 50, "#e7f5ff", ink, lw)
        if blink:
            line(ctx, [(sx * 62 - 22, -20), (sx * 62 + 22, -20)], ink, 8)
        else:
            circle(ctx, sx * 62 + look[0] * 14, -20 + look[1] * 12, 13 + 5 * max(brow, 0), ink)
            circle(ctx, sx * 62 + look[0] * 14 + 5, -25 + look[1] * 12, 4, "#ffffff")
    line(ctx, [(-12, -20), (12, -20)], ink, 8)
    circle(ctx, 0, 40, 34, "#e8957c", ink, lw)
    ellipse(ctx, 0, 114 + 22 * mouth, 44, 6 + 46 * mouth, "#5a1a1a", ink, lw)
    if mouth > 0.3:
        ellipse(ctx, 0, 132 + 32 * mouth, 26, 10 * mouth, "#e5626a")
    for sx in (-1, 1):
        ellipse(ctx, sx * 52, 88 - 8 * mouth, 66, 28, "#f8f9fa", ink, lw, rot=sx * 0.18)
    if body:
            ctx.save()
            ctx.translate(pside * 190, 240)
            ctx.rotate(arm)
            rrect(ctx, -34, -34, 230, 68, 34)
            fill_stroke(ctx, jacket, ink, lw)
            if pointer:
                line(ctx, [(250, 0), (reach, 0)], ink, 24)
                line(ctx, [(250, 0), (reach, 0)], "#a0703f", 14)
                circle(ctx, reach + 4, 0, 13, "#fdfcf7", ink, 5)
            circle(ctx, 236, 0, 42, "#f4c7a1", ink, lw)
            ctx.restore()
    ctx.restore()


# ---------- transitions between two finished frames ----------
def paint(ctx, surf, alpha=1.0, dx=0.0, dy=0.0, scale=1.0, rot=0.0, cx=W / 2, cy=H / 2):
    ctx.save()
    ctx.translate(cx + dx, cy + dy)
    ctx.rotate(rot)
    ctx.scale(scale, scale)
    ctx.translate(-cx, -cy)
    ctx.set_source_surface(surf, 0, 0)
    ctx.paint_with_alpha(alpha)
    ctx.restore()


def transition(ctx, kind, a, b, p, t, focus=(W / 2, H / 2)):
    e = ease_io(p)
    if kind == "whip":
        paint(ctx, a, dx=-W * ease_in(p) * 1.1)
        paint(ctx, b, dx=W * (1 - ease_out(p)) * 1.1)
        speed_lines(ctx, t, 0.6 * math.sin(math.pi * p))
    elif kind == "zoom":
        paint(ctx, a, scale=1 + 3 * ease_in(p), alpha=1 - e, cx=focus[0], cy=focus[1])
        paint(ctx, b, scale=lerp(0.4, 1, back(e)), alpha=e)
        speed_lines(ctx, t, 0.6 * math.sin(math.pi * p))
    elif kind == "iris":
        paint(ctx, a)
        r = 2300 * ease_in(p) + 1
        ctx.save()
        ctx.new_path()
        ctx.arc(focus[0], focus[1], r, 0, 2 * math.pi)
        ctx.clip()
        paint(ctx, b)
        ctx.restore()
        ctx.new_path()
        ctx.arc(focus[0], focus[1], r, 0, 2 * math.pi)
        rgba(ctx, "#ffd166")
        ctx.set_line_width(28)
        ctx.stroke()
    elif kind == "stripes":
        paint(ctx, a)
        n = 9
        for i in range(n):
            q = clamp(p * 1.8 - i * 0.08)
            ctx.save()
            ctx.rectangle(0 if i % 2 else W * (1 - ease_out(q)), i * H / n, W * ease_out(q), H / n + 1)
            ctx.clip()
            paint(ctx, b)
            ctx.restore()
    elif kind == "flash":
        paint(ctx, a if p < 0.5 else b, scale=1 + 0.1 * math.sin(math.pi * p))
        ctx.set_source_rgba(1, 1, 1, math.sin(math.pi * p) ** 2)
        ctx.paint()
    elif kind == "glitch":
        rnd = random.Random(int(t * 60))
        paint(ctx, a if p < 0.5 else b)
        for _ in range(14):
            y0 = rnd.uniform(0, H)
            h = rnd.uniform(20, 180)
            ctx.save()
            ctx.rectangle(0, y0, W, h)
            ctx.clip()
            paint(ctx, b if rnd.random() < p else a, dx=rnd.uniform(-140, 140))
            ctx.restore()
        ctx.set_source_rgba(1, 0, 0.3, 0.18 * math.sin(math.pi * p))
        ctx.paint()
    elif kind == "spin":
        paint(ctx, a, rot=-1.2 * ease_in(p), scale=max(1 - 0.7 * ease_in(p), 0.05), alpha=1 - e)
        paint(ctx, b, rot=0.8 * (1 - ease_out(p)), scale=lerp(1.8, 1, ease_out(p)), alpha=e)
    elif kind == "page":
        paint(ctx, a, dy=-H * 0.25 * ease_in(p), alpha=1 - 0.5 * e)
        paint(ctx, b, dy=H * (1 - ease_out(p)))
        line(ctx, [(0, H * (1 - ease_out(p))), (W, H * (1 - ease_out(p)))], "#111111", 18)
    else:
        paint(ctx, a if p < 0.5 else b)
