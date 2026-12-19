"""Elon Musk, $200 billion lost (2022): scenes for the Prof. Ledger Short."""
from kit import *  # noqa: F401,F403

HOOK = ("$200 BILLION", "GONE")


def m0(ctx, lt, d):
    classroom(ctx, lt)
    chalk_text(ctx, "ELON MUSK", 520, 290, 130, prog(lt, 0.0, 0.55), T["yellow"])
    chalk_text(ctx, "-$200,000,000,000", 520, 520, 104, prog(lt, 0.5, 0.9), T["pink"])
    chalk_line(ctx, [(150, 600), (890, 590)], prog(lt, 1.3, 0.25), T["pink"])
    pts = [(260, 700), (420, 760), (520, 730), (700, 900), (860, 980)]
    chalk_line(ctx, pts, prog(lt, 0.9, 0.9), T["chalk"], 12)
    if lt > 1.7:
        chalk_line(ctx, [(800, 975), (860, 980), (850, 925)], 1.0, T["chalk"], 12)
    prof_on(ctx, lt, [(0, (520, 300)), (0.9, (700, 520))], brow=0.9 * prog(lt, 1.0, 0.2), impact_at=1.4)


def m1(ctx, lt, d, ink="#111111"):
    bg(ctx, "#ffd166", "#f77f00")
    rays(ctx, W / 2, 500, "#ffffff", 18, lt * 0.6, 0.22)
    text(ctx, "BIGGEST LOSSES EVER", W / 2, 250, 78 * back(prog(lt, 0, 0.3)), "#ffffff", ink=ink, ow=12)
    base = 1300
    for k, (h, col, lab) in enumerate(((220, "#adb5bd", "#2"), (300, "#adb5bd", "#3"), (660, "#e63946", "#1"))):
        x = [220, 860, 540][k]
        p = ease_out(prog(lt, 0.2 + k * 0.25, 0.5))
        rrect(ctx, x - 110, base - h * p, 220, h * p + 1, 14)
        fill_stroke(ctx, col, ink, 9)
        if p > 0.9:
            text(ctx, lab, x, base - h + 70, 90, "#ffffff", ink=ink, ow=12)
    if lt > 0.9:
        person(ctx, 540, base - 660, 0.5, jacket="#212529", ink=ink, arm_l=1.4, arm_r=1.4,
               bob=abs(math.sin(lt * 5)) * 10)
    stamp(ctx, "WORLD RECORD", W / 2, 1420, prog(lt, 1.1, 0.35), size=96)


def m2(ctx, lt, d):
    classroom(ctx, lt)
    pts = [(330, 560), (300, 330), (420, 450), (520, 260), (620, 450), (740, 330), (710, 560), (330, 560)]
    chalk_line(ctx, pts, prog(lt, 0.0, 0.6), T["yellow"], 12)
    chalk_text(ctx, "RICHEST", 520, 690, 120, prog(lt, 0.5, 0.5))
    chalk_text(ctx, "MAN ALIVE", 520, 830, 120, prog(lt, 0.8, 0.5))
    chalk_text(ctx, "2021", 860, 260, 90, prog(lt, 1.2, 0.3), T["pink"], rot=0.1)
    chalk_circle(ctx, 860, 262, 110, 70, prog(lt, 1.4, 0.4), T["pink"], 8)
    prof_on(ctx, lt, [(0, (520, 420)), (0.8, (520, 760))], brow=0.5)


def m3(ctx, lt, d, ink="#111111"):
    bg(ctx, "#4cc9f0", "#3a0ca3")
    halftone(ctx, "#ffffff", 0.1)
    y = lerp(2200, 1400, back(prog(lt, 0, 0.5)))
    rrect(ctx, 220, y - 900, 640, 900, 16)
    fill_stroke(ctx, "#e9ecef", ink, 10)
    for r in range(8):
        for c in range(4):
            rrect(ctx, 270 + c * 150, y - 860 + r * 105, 90, 70, 6)
            fill_stroke(ctx, "#4dabf7" if (r + c) % 3 else "#ffd166", ink, 5)
    rrect(ctx, 300, y - 980, 480, 100, 14)
    fill_stroke(ctx, "#1d9bf0", ink, 9)
    text(ctx, "TWITTER", 540, y - 930, 76, "#ffffff")
    n = 44_000_000_000 * ease_out(prog(lt, 0.4, 1.0))
    text(ctx, money(n, "$"), W / 2, 260, 96, "#ffd166", ink=ink, ow=16, shadow=True)
    stamp(ctx, "BOUGHT!", 760, 1250, prog(lt, 1.4, 0.35), rot=0.12, size=110)
    particles(ctx, lt, 14, 4, lambda c, x, yy, a, r: bill(c, x, yy, a, r, 0.9), speed=(300, 600))


def m4(ctx, lt, d):
    classroom(ctx, lt)
    chalk_text(ctx, "TESLA STOCK", 330, 300, 84, prog(lt, 0.0, 0.5))
    for k in range(4):
        p = prog(lt, 0.2 + k * 0.15, 0.3)
        if p > 0:
            x, y = 170 + (k % 2) * 200, 430 + (k // 2) * 220
            chalk_line(ctx, [(x, y), (x + 160, y), (x + 160, y + 170), (x, y + 170), (x, y)], p, T["chalk"], 7)
            chalk_text(ctx, "T", x + 80, y + 85, 90, p, T["yellow"])
    chalk_line(ctx, [(570, 640), (690, 640)], prog(lt, 0.8, 0.3), T["pink"], 12)
    chalk_line(ctx, [(660, 610), (690, 640), (660, 670)], prog(lt, 1.0, 0.2), T["pink"], 12)
    chalk_text(ctx, "SELL!", 830, 560, 110, prog(lt, 1.0, 0.25), T["pink"], rot=-0.1)
    chalk_text(ctx, "SELL!", 830, 720, 110, prog(lt, 1.3, 0.25), T["pink"], rot=0.08)
    chalk_text(ctx, "$$$ BILLIONS", 520, 960, 90, prog(lt, 1.6, 0.4), T["yellow"])
    prof_on(ctx, lt, [(0, (330, 300)), (0.9, (830, 640))], brow=-0.4)


def m5(ctx, lt, d, ink="#111111"):
    dx, dy = shake(lt, 18 * prog(lt, 0.6, 0.2) * (1 - prog(lt, 0.8, 0.8)))
    ctx.save()
    ctx.translate(dx, dy)
    bg(ctx, "#1b0f2e", "#000000")
    for gx in range(0, W, 120):
        line(ctx, [(gx, 180), (gx, 1450)], "#ffffff", 2, alpha=0.07)
    pts = [(60, 400), (200, 340), (330, 460), (430, 420), (540, 680), (650, 640), (760, 1000), (880, 940), (1010, 1380)]
    p = prog(lt, 0.0, d * 0.65)
    head = chart(ctx, pts, p, "#ff2e4d", 18)
    if p > 0.3:
        ctx.save()
        ctx.translate(*head)
        ctx.rotate(1.25)
        poly(ctx, [(0, -60), (90, 0), (0, 60)], "#ff2e4d", ink, 8)
        ctx.restore()
    gp = back(prog(lt, 0.7, 0.3))
    if gp > 0:
        burst(ctx, 330, 1150, 210 * gp, "#ff2e4d", ink, 14, lt)
        text(ctx, "-60%", 330, 1155, 130 * gp, "#ffffff", ink=ink, ow=14)
    text(ctx, "TESLA", 760, 250, 110 * back(prog(lt, 0.1, 0.3)), "#ffffff", ink=ink, ow=14)
    ctx.restore()


def m6(ctx, lt, d):
    classroom(ctx, lt)
    fall = ease_in(prog(lt, 0.7, 0.6))
    ctx.save()
    ctx.translate(520, 420 + 380 * fall)
    ctx.rotate(1.2 * fall)
    pts = [(-190, 150), (-220, -80), (-100, 40), (0, -150), (100, 40), (220, -80), (190, 150), (-190, 150)]
    chalk_line(ctx, pts, prog(lt, 0.0, 0.5), T["yellow"], 12)
    ctx.restore()
    chalk_line(ctx, [(300, 250), (760, 650)], prog(lt, 0.45, 0.2), T["pink"], 16)
    chalk_line(ctx, [(760, 250), (300, 650)], prog(lt, 0.6, 0.2), T["pink"], 16)
    chalk_text(ctx, "CROWN LOST", 520, 960, 120, prog(lt, 1.2, 0.5), T["pink"], rot=-0.04)
    prof_on(ctx, lt, [(0, (520, 420)), (0.9, (560, 860))], brow=-0.8, impact_at=0.7)


def m7(ctx, lt, d, ink="#111111"):
    bg(ctx, "#2d6a4f", "#081c15")
    rays(ctx, W / 2, 760, "#ffd166", 20, lt * 0.7, 0.2)
    o = ease_out(prog(lt, 0.1, 0.6))
    if o > 0.02:
        rrect(ctx, 540 - 360 * o, 420, 360 * o, 640, 20)
        fill_stroke(ctx, "#fff8e7", ink, 10)
    rrect(ctx, 540, 420, 360, 640, 20)
    fill_stroke(ctx, "#fff8e7" if o > 0.5 else "#c9a227", ink, 10)
    if o > 0.6:
        text(ctx, "RECORDS", 720, 540, 62, "#c9a227")
        for k in range(5):
            line(ctx, [(590, 640 + k * 60), (860, 640 + k * 60)], "#adb5bd", 6)
        text(ctx, "-$200B", 360, 700, 86 * back(prog(lt, 0.7, 0.3)), "#e63946", ink=ink, ow=8)
    stamp(ctx, "BIGGEST LOSS EVER", W / 2, 1250, prog(lt, 1.0, 0.35), color="#ffd166", size=80)
    for k in range(8):
        sp = (lt * 1.5 + k * 0.13) % 1
        text(ctx, "+", 140 + k * 115, 300 + (k % 3) * 60, 70 * math.sin(math.pi * sp), "#ffd166")


def m8(ctx, lt, d):
    classroom(ctx, lt)
    chalk_text(ctx, "STILL WORTH...", 520, 300, 100, prog(lt, 0.0, 0.5))
    chalk_text(ctx, "$100,000,000,000+", 520, 560, 98, prog(lt, 0.45, 0.9), T["yellow"])
    chalk_text(ctx, "(not bad)", 700, 800, 90, prog(lt, 1.4, 0.4), T["pink"], rot=-0.06)
    prof_on(ctx, lt, [(0, (520, 300)), (0.6, (700, 560))], brow=0.4)


def m9(ctx, lt, d):
    classroom(ctx, lt)
    chalk_text(ctx, "BIGGEST LOSS EVER", 520, 300, 96, prog(lt, 0.0, 0.6), T["pink"])
    chalk_text(ctx, "BY", 520, 520, 90, prog(lt, 0.7, 0.2))
    chalk_text(ctx, "ELON MUSK", 520, 700, 140, prog(lt, 0.9, 0.5), T["yellow"])
    chalk_circle(ctx, 520, 700, 400, 120, prog(lt, 1.4, 0.5), T["yellow"], 9)
    prof_on(ctx, lt, [(0, (520, 300)), (0.9, (520, 700))], brow=0.8, impact_at=1.5)


SCENES = [m0, cut(m1, 1.0, 6), m2, cut(m3, 0.5), m4, cut(m5, 1.0, 10), m6, cut(m7, 0.8), m8, m9]
TRANS = ["zoom", "iris", "whip", "page", "glitch", "iris", "stripes", "page", "flash"]
