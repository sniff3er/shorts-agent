"""MC Hammer: $33 million, then bankruptcy (1996): scenes for the Prof. Ledger Short."""
from kit import *  # noqa: F401,F403

HOOK = ("$33,000,000", "THEN BROKE")


def vinyl(ctx, x, y, r, spin, ink="#111111"):
    circle(ctx, x, y, r, "#111111", ink, 8)
    for k in range(1, 5):
        circle(ctx, x, y, r * (0.4 + k * 0.12), None, "#333333", 3)
    circle(ctx, x, y, r * 0.32, "#ffd166", ink, 6)
    a = spin
    line(ctx, [(x + r * 0.5 * math.cos(a), y + r * 0.5 * math.sin(a)),
               (x + r * 0.9 * math.cos(a), y + r * 0.9 * math.sin(a))], "#ffffff", 6, alpha=0.5)
    circle(ctx, x, y, 10, "#111111")


def mansion(ctx, x, y, s, ink="#111111"):
    rrect(ctx, x - 380 * s, y - 360 * s, 760 * s, 360 * s, 10)
    fill_stroke(ctx, "#fefae0", ink, 9)
    poly(ctx, [(x - 420 * s, y - 360 * s), (x, y - 560 * s), (x + 420 * s, y - 360 * s)], "#bc6c25", ink, 9)
    for c in range(6):
        rrect(ctx, x - 330 * s + c * 115 * s, y - 320 * s, 70 * s, 100 * s, 6)
        fill_stroke(ctx, "#8ecae6", ink, 5)
    for c in range(4):
        rrect(ctx, x - 300 * s + c * 170 * s, y - 380 * s - 0, 26 * s, 380 * s, 4)
        fill_stroke(ctx, "#ffffff", ink, 5)
    rrect(ctx, x - 60 * s, y - 170 * s, 120 * s, 170 * s, 8)
    fill_stroke(ctx, "#6f4518", ink, 7)


def palm(ctx, x, y, s, t, ink="#111111"):
    line(ctx, [(x, y), (x + 20 * s, y - 200 * s), (x + 10 * s, y - 400 * s)], "#8d6e63", 26 * s)
    for k in range(5):
        a = -math.pi / 2 + (k - 2) * 0.6 + 0.08 * math.sin(t * 2 + k)
        ellipse(ctx, x + 10 * s + 110 * s * math.cos(a), y - 400 * s + 60 * s * math.sin(a), 120 * s, 30 * s,
                "#2d6a4f", ink, 6, rot=a)


def gavel(ctx, x, y, s, rot, ink="#111111"):
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(rot)
    rrect(ctx, -20 * s, 0, 40 * s, 360 * s, 14)
    fill_stroke(ctx, "#8d6e63", ink, 8)
    rrect(ctx, -130 * s, -70 * s, 260 * s, 110 * s, 20)
    fill_stroke(ctx, "#6f4518", ink, 9)
    ctx.restore()


def h0(ctx, lt, d):
    classroom(ctx, lt)
    chalk_text(ctx, "MC HAMMER", 520, 280, 130, prog(lt, 0.0, 0.5), T["yellow"])
    chalk_text(ctx, "$33,000,000", 520, 520, 150, prog(lt, 0.5, 0.7), T["chalk"])
    chalk_line(ctx, [(520, 610), (520, 760)], prog(lt, 1.3, 0.2), T["pink"], 12)
    chalk_line(ctx, [(480, 720), (520, 760), (560, 720)], prog(lt, 1.45, 0.15), T["pink"], 12)
    chalk_text(ctx, "$0", 520, 880, 170, prog(lt, 1.6, 0.3), T["pink"])
    prof_on(ctx, lt, [(0, (520, 290)), (0.9, (520, 530)), (1.7, (520, 880))], brow=0.9 * prog(lt, 1.6, 0.2),
            impact_at=1.8)


def h1(ctx, lt, d, ink="#111111"):
    bg(ctx, "#f72585", "#7209b7")
    rays(ctx, W / 2, 650, "#ffffff", 20, lt * 0.8, 0.15)
    vinyl(ctx, W / 2, 650, 330 * back(prog(lt, 0, 0.4)), lt * 9)
    n = 10_000_000 * ease_out(prog(lt, 0.3, 1.0))
    text(ctx, f"{int(n):,}", W / 2, 1120, 120, "#ffd166", ink=ink, ow=16, shadow=True)
    text(ctx, "COPIES SOLD", W / 2, 1260, 80 * back(prog(lt, 0.6, 0.3)), "#ffffff", ink=ink, ow=12)
    text(ctx, "1990", 200, 260, 100 * back(prog(lt, 0.1, 0.3)), "#ffffff", ink=ink, ow=12, rot=-0.12)
    for k in range(5):
        q = (lt * 0.8 + k * 0.2) % 1
        text(ctx, "♪", 140 + k * 200, 1400 - 900 * q, 90, "#ffd166", font="DejaVu Sans", ink=ink, ow=6, alpha=1 - q)


def h2(ctx, lt, d, ink="#111111"):
    bg(ctx, "#8ecae6", "#219ebc")
    circle(ctx, 880, 280, 110, "#ffd166", ink, 8)
    rrect(ctx, -20, 1250, W + 40, 700, 0)
    fill_stroke(ctx, "#52b788", ink, 8)
    ellipse(ctx, 540, 1390, 330, 60, "#48cae4", ink, 8)  # pool
    y = lerp(2100, 1250, back(prog(lt, 0, 0.55)))
    mansion(ctx, 540, y, 1.05, ink)
    palm(ctx, 90, 1300, 1.0, lt, ink)
    palm(ctx, 990, 1300, 0.9, lt + 1, ink)
    stamp(ctx, "MANSION", 540, 420, prog(lt, 0.8, 0.35), color="#ffffff", size=110)
    for k in range(6):
        sp = (lt * 2 + k * 0.31) % 1
        text(ctx, "+", 150 + k * 160, 620 + (k % 2) * 80, 70 * math.sin(math.pi * sp), "#ffffff")


def h3(ctx, lt, d):
    classroom(ctx, lt)
    chalk_text(ctx, "PAYROLL:", 300, 270, 100, prog(lt, 0.0, 0.4))
    n = int(200 * ease_out(prog(lt, 0.3, 1.3)))
    chalk_text(ctx, f"{n} PEOPLE", 720, 270, 100, 1.0 if lt > 0.3 else 0, T["yellow"])
    shown = int(48 * ease_out(prog(lt, 0.3, 1.3)))
    for k in range(shown):  # tiny chalk people
        x, y = 140 + (k % 12) * 70, 420 + (k // 12) * 140
        chalk_circle(ctx, x, y, 14, 14, 1.0, None, 5)
        chalk_line(ctx, [(x, y + 14), (x, y + 60)], 1.0, None, 5)
        chalk_line(ctx, [(x - 18, y + 90), (x, y + 60), (x + 18, y + 90)], 1.0, None, 5)
    prof_on(ctx, lt, [(0, (300, 280)), (0.8, (720, 280)), (1.6, (500, 640))], brow=0.9, impact_at=1.7)


def h4(ctx, lt, d, ink="#111111"):
    bg(ctx, "#ffe8a3", "#f4a261")
    halftone(ctx, "#ffffff", 0.2)
    safe(ctx, W / 2, 950, 1.0, 0.55)
    rnd = random.Random(3)
    for k in range(26):  # money flying OUT fast
        p = (lt * rnd.uniform(0.9, 1.6) + rnd.random()) % 1
        a = rnd.uniform(-2.6, -0.5)
        bill(ctx, W / 2 + 900 * p * math.cos(a), 950 + 900 * p * math.sin(a), lt * 5 + k, rnd, 1.0)
    for k in range(3):  # a trickle coming IN
        p = (lt * 0.5 + k / 3) % 1
        bill(ctx, lerp(100, W / 2 - 80, p), 1450 - 400 * p, 0.3, rnd, 0.7)
    text(ctx, "OUT", 790, 330, 170 * back(prog(lt, 0.2, 0.3)), "#e63946", ink=ink, ow=16, rot=0.08)
    text(ctx, "in", 170, 1300, 80 * back(prog(lt, 0.8, 0.3)), "#2b9348", ink=ink, ow=10, rot=-0.1)


def h5(ctx, lt, d):
    classroom(ctx, lt)
    chalk_text(ctx, "THE HITS", 520, 300, 140, prog(lt, 0, 0.4))
    chalk_text(ctx, "STOPPED.", 520, 470, 140, prog(lt, 0.4, 0.4), T["pink"])
    pts = [(160, 640), (320, 620), (440, 680), (560, 800), (700, 900), (880, 990)]
    chalk_line(ctx, pts, prog(lt, 0.6, 0.6), T["pink"], 12)
    prof_on(ctx, lt, [(0, (520, 310)), (0.6, (700, 900))], brow=-0.9, impact_at=0.5)


def h6(ctx, lt, d, ink="#111111"):
    bg(ctx, "#6f4518", "#2b170b")
    for x in range(60, W, 160):  # court columns
        rrect(ctx, x, 200, 60, 1250, 10)
        fill_stroke(ctx, "#99582a", alpha=0.5)
    rrect(ctx, 140, 1100, 800, 200, 16)  # bench
    fill_stroke(ctx, "#8d6e63", ink, 10)
    hit = prog(lt, 0.5, 0.15)
    rot = lerp(-1.1, 0.25, ease_in(hit)) if lt < 0.65 else 0.25 - 0.1 * prog(lt, 0.65, 0.2)
    gavel(ctx, 700, 760, 1.3, rot, ink)
    if 0.6 < lt < 1.0:
        burst(ctx, 540, 1100, 220 * prog(lt, 0.6, 0.2), "#ffd166", ink, 12, lt)
    stamp(ctx, "BANKRUPT", W / 2, 470, prog(lt, 0.65, 0.35), size=130)
    text(ctx, "1996", 220, 300, 100 * back(prog(lt, 0.1, 0.3)), "#ffffff", ink=ink, ow=12, rot=-0.1)


def h7(ctx, lt, d):
    classroom(ctx, lt)
    chalk_text(ctx, "DEBTS:", 520, 300, 120, prog(lt, 0, 0.4))
    n = 13_000_000 * ease_out(prog(lt, 0.3, 0.9))
    chalk_text(ctx, money(n, "$") + "+", 520, 560, 150, 1.0 if lt > 0.3 else 0, T["pink"])
    chalk_circle(ctx, 520, 560, 450, 140, prog(lt, 1.2, 0.5), T["yellow"], 9)
    prof_on(ctx, lt, [(0, (520, 310)), (0.9, (520, 560))], brow=-0.6)


def h8(ctx, lt, d):
    classroom(ctx, lt)
    chalk_text(ctx, "BIGGEST STAR IN AMERICA", 520, 270, 76, prog(lt, 0, 0.6))
    chalk_text(ctx, "BROKE", 520, 480, 200, prog(lt, 0.7, 0.4), T["pink"], rot=-0.05)
    chalk_text(ctx, "MC HAMMER", 520, 800, 140, prog(lt, 1.4, 0.5), T["yellow"])
    chalk_circle(ctx, 520, 800, 400, 120, prog(lt, 1.9, 0.5), T["yellow"], 9)
    prof_on(ctx, lt, [(0, (520, 280)), (0.8, (520, 480)), (1.6, (520, 800))], brow=-0.3, impact_at=0.9)


SCENES = [h0, cut(h1, 0.8), cut(h2, 0.6), h3, cut(h4, -0.6, 4), h5, cut(h6, 1.0, 8), h7, h8]
TRANS = ["glitch", "whip", "iris", "page", "zoom", "stripes", "spin", "flash"]
