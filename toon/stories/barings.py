"""Barings (Nick Leeson, 1995): scenes for the Prof. Ledger Short. See toon/README.md."""
from kit import *  # noqa: F401,F403

HOOK = ("£800,000,000", "SECRETLY LOST")


def a1(ctx, lt, d, ink=None):
    bg(ctx, "#8ecae6", "#219ebc")
    rays(ctx, W / 2, 700, "#ffffff", 14, lt * 0.3, 0.12)
    for i in range(4):  # clouds
        x = (i * 330 + lt * 40) % (W + 300) - 150
        for k in range(3):
            circle(ctx, x + k * 60, 260 + i % 2 * 120, 55, "#ffffff", alpha=0.85)
    y = lerp(2300, 1300, back(prog(lt, 0, 0.55)))
    bank(ctx, 430, y, 0.85, ink=ink)
    cp = back(prog(lt, 0.35, 0.35))
    if cp > 0:
        ctx.save()
        ctx.translate(430, 640 + 10 * math.sin(lt * 4))
        ctx.scale(cp, cp)
        crown(ctx, 0, 0, 1.3, ink)
        ctx.restore()
    tx = lerp(1300, 860, back(prog(lt, 0.7, 0.4)))
    person(ctx, tx, 1480, 0.8, pattern=True, ink=ink or "#111111", arm_r=0.9 + 0.3 * math.sin(lt * 9),
           bob=abs(math.sin(lt * 6)) * 10)
    bp = back(prog(lt, 1.0, 0.3))
    if bp > 0:
        burst(ctx, tx + 120, 1020, 95 * bp, "#ffd166", "#111111", 12, lt)
        text(ctx, "28", tx + 120, 1022, 80 * bp, "#111111")
    for i in range(6):  # sparkles
        sp = (lt * 2 + i * 0.37) % 1
        sx, sy = 160 + i * 160, 860 + (i % 3) * 90
        text(ctx, "+", sx, sy, 60 * math.sin(math.pi * sp), "#ffffff")


def a3(ctx, lt, d, ink="#111111"):
    bg(ctx, "#2b9348", "#004b23")
    halftone(ctx, "#000000", 0.12)
    pts = [(80, 760), (250, 700), (380, 720), (520, 600), (650, 620), (800, 470), (1000, 380)]
    chart(ctx, pts, prog(lt, 0.0, d * 0.9), "#ffd166", 14)
    text(ctx, "JAPAN MARKET", 300, 300, 64, "#ffffff", ink="#111111", ow=12, scale=back(prog(lt, 0, 0.3)))
    for k in range(4):
        p = back(prog(lt, 0.25 + k * 0.32, 0.3))
        if p <= 0:
            continue
        n = 2 ** (k + 1)
        x = 190 + k * 235
        ctx.save()
        ctx.translate(x, 1420)
        ctx.scale(p, p)
        chips(ctx, 0, 0, n, 1.0, ["#e63946", "#1d3557", "#ffd166", "#f1faee"][k])
        ctx.restore()
        if k:
            burst(ctx, x, 1360 - n * 22 - 80, 70 * p, "#ffffff", "#111111", 10, lt)
            text(ctx, "x2", x, 1360 - n * 22 - 78, 64 * p, "#e63946")


def a4(ctx, lt, d, ink=None):
    q = ease_in(prog(lt, 0.0, 0.5))
    dx, dy = shake(lt, 40 * q)
    ctx.save()
    ctx.translate(dx, dy)
    bg(ctx, "#ff9f1c", "#9a031e")
    circle(ctx, 820, 520, 150, "#ffbf69", alpha=0.9)
    city(ctx, 1380, lt, q, ink)
    rrect(ctx, -50, 1380, W + 100, 700, 0)
    fill_stroke(ctx, "#3d2b1f")
    crack = [(-20, 1420), (160, 1470), (300, 1430), (420, 1560), (560, 1500), (700, 1620), (860, 1540), (1100, 1650)]
    line(ctx, partial(crack, prog(lt, 0.2, 0.6))[0], "#000000", 26)
    rnd = random.Random(int(lt * 15))
    for _ in range(int(30 * q)):
        circle(ctx, rnd.uniform(0, W), rnd.uniform(1100, 1500), rnd.uniform(10, 40), "#d9c5b2", alpha=0.5)
    bp = back(prog(lt, 0.1, 0.3))
    burst(ctx, W / 2, 380, 260 * bp, "#ffd166", "#111111", 16, lt * 2)
    text(ctx, "KOBE", W / 2 + dx, 390 + dy, 150 * bp, "#e63946", ink="#111111", ow=16, rot=0.06 * math.sin(lt * 30))
    ctx.restore()


def a5(ctx, lt, d, ink=None):
    bg(ctx, "#370617", "#03071e")
    for gx in range(0, W, 120):
        line(ctx, [(gx, 200), (gx, 1450)], "#ffffff", 2, alpha=0.08)
    for gy in range(200, 1450, 120):
        line(ctx, [(0, gy), (W, gy)], "#ffffff", 2, alpha=0.08)
    pts = [(60, 380), (200, 330), (300, 420), (380, 360), (470, 600), (560, 560), (650, 900), (760, 850), (860, 1250), (1000, 1500)]
    head = chart(ctx, pts, prog(lt, 0.0, d * 0.7), "#ff2e4d", 18)
    p = prog(lt, 0.0, d * 0.7)
    if p > 0.3:
        ctx.save()
        ctx.translate(*head)
        ctx.rotate(1.1)
        poly(ctx, [(0, -60), (90, 0), (0, 60)], "#ff2e4d", "#111111", 8)
        ctx.restore()
    particles(ctx, lt, 18, 7, lambda c, x, y, a, r: bill(c, x, y, a, r, 0.9, "#c1121f"), speed=(500, 900))
    gp = prog(lt, 0.35, 0.3)
    if gp > 0:
        rnd = random.Random(int(lt * 25))
        for k in range(3):
            off = rnd.uniform(-14, 14) * (1 - gp)
            text(ctx, "CRASH", W / 2 + off * (k - 1) * 2, 300, 190 * back(gp),
                 ["#00f5d4", "#ff006e", "#ffffff"][k], ink="#111111" if k == 2 else None, ow=16,
                 alpha=0.8 if k < 2 else 1)


def a7(ctx, lt, d, ink=None):
    bg(ctx, "#ffe8a3", "#f4a261")
    halftone(ctx, "#ffffff", 0.18)
    crack = prog(lt, 0.1, d * 0.35)
    col = prog(lt, d * 0.42, d * 0.4)
    dx, dy = shake(lt, 22 * col * (1 - col) * 4)
    ctx.save()
    ctx.translate(dx, dy)
    bank(ctx, W / 2, 1420, 1.0, ink=ink, crack=crack, collapse=col)
    ctx.restore()
    tp = back(prog(lt, 0.0, 0.3))
    text(ctx, "233 YEARS", W / 2, 300, 120 * tp, "#111111", rot=-0.04)
    if crack > 0.2:
        line(ctx, [(220, 300), (220 + 640 * ease_out(prog(lt, 0.3, 0.3)), 300)], "#e63946", 18)
    cp = prog(lt, d * 0.55, 0.5)
    if cp > 0:
        coin(ctx, W / 2, lerp(-200, 720, ease_out(cp)), 170, flip=(1 - ease_out(cp)) * 14)
        stamp(ctx, "SOLD", W / 2, 1000, prog(lt, d * 0.55 + 0.45, 0.35), size=130)


def a8(ctx, lt, d, ink="#111111"):
    bg(ctx, "#a9d6e5", "#2c7da0")
    fp = prog(lt, 0, d * 0.45)
    if fp < 1:
        plane(ctx, lerp(-300, W + 300, fp), lerp(700, 300, fp), 1.3)
        for k in range(6):
            circle(ctx, lerp(-300, W + 300, fp) - 260 - k * 70, lerp(700, 300, fp) + 40 + k * 18, 26 - 3 * k,
                   "#ffffff", alpha=0.7)
        text(ctx, "FLED", W / 2, 1150, 160 * back(prog(lt, 0.1, 0.3)), "#ffffff", ink="#111111", ow=16)
    else:
        bg(ctx, "#6c757d", "#212529")
        person(ctx, W / 2, 1400, 0.95, jacket="#f77f00", ink=ink, arm_l=-0.4, arm_r=-0.4)
        bars(ctx, prog(lt, d * 0.45, 0.35))
        stamp(ctx, "CAUGHT", W / 2, 420, prog(lt, d * 0.45 + 0.3, 0.35), size=130)


def b0(ctx, lt, d):
    classroom(ctx, lt)
    p1 = prog(lt, 0.0, 0.75)
    chalk_text(ctx, "£800,000,000", 520, 360, 150, p1, T["yellow"])
    chalk_line(ctx, [(140, 450), (900, 440)], prog(lt, 0.7, 0.2))
    chalk_line(ctx, [(160, 478), (880, 470)], prog(lt, 0.85, 0.2))
    chalk_text(ctx, "SECRETLY LOST!", 520, 600, 110, prog(lt, 0.9, 0.5), T["pink"], rot=-0.05)
    sp = prog(lt, 0.2, 0.8)  # chalk stick figure
    chalk_line(ctx, [(300, 760), (300, 930)], sp)
    circle(ctx, 300, 720, 40 * clamp(sp * 3), None, T["chalk"], 9, alpha=0.9)
    chalk_line(ctx, [(240, 820), (300, 790), (360, 820)], sp)
    chalk_line(ctx, [(260, 1010), (300, 930), (340, 1010)], sp)
    chalk_text(ctx, "?", 400, 700, 110, prog(lt, 0.8, 0.2))
    tgt = prof_on(ctx, lt, [(0, (700, 700)), (0.6, (760, 420))], G["mouth"], brow=0.8 * prog(lt, 0.6, 0.2),
                  impact_at=0.75)
    if 0.7 < lt < 1.2:
        k = prog(lt, 0.7, 0.5)
        for i in range(10):  # chalk dust from the slam
            a = i * 0.63
            circle(ctx, tgt[0] + 120 * k * math.cos(a), tgt[1] + 120 * k * math.sin(a), 10 * (1 - k), T["chalk"])


def b2(ctx, lt, d):
    classroom(ctx, lt)
    chalk_text(ctx, "SECRET ACCOUNT", 520, 300, 96, prog(lt, 0, 0.5))
    for k in range(5):
        chalk_text(ctx, "8", 250 + k * 130, 560, 240, prog(lt, 0.3 + k * 0.18, 0.15), T["yellow"])
    cp = prog(lt, 1.2, 0.5)
    if cp > 0:
        pts = [(540 + 440 * math.cos(a), 560 + 170 * math.sin(a)) for a in np.linspace(3.5, 3.5 + 2 * math.pi, 40)]
        chalk_line(ctx, pts, cp, T["pink"], 10)
    for k, (lx, ly) in enumerate(((180, 900), (520, 960), (860, 900))):
        p = prog(lt, 0.6 + k * 0.25, 0.3)
        chalk_text(ctx, "LOSS", lx, ly, 70, p, T["pink"])
        chalk_line(ctx, [(lx, ly - 50), (lerp(lx, 540, 0.6), 760)], prog(lt, 0.8 + k * 0.25, 0.25), T["pink"], 8)
    prof_on(ctx, lt, [(0, (520, 320)), (0.5, (560, 560)), (1.4, (520, 930))], G["mouth"], brow=0.3)


def b6(ctx, lt, d):
    classroom(ctx, lt)
    n = 827_000_000 * ease_out(prog(lt, 0.0, 0.8))
    chalk_text(ctx, money(n), 520, 420, 145, 1.0, T["yellow"])
    pts = [(160, 620), (330, 650), (420, 610), (560, 820), (700, 780), (880, 1000)]
    chalk_line(ctx, pts, prog(lt, 0.2, 0.7), T["pink"], 12)
    chalk_text(ctx, "GONE!", 300, 900, 120, prog(lt, 0.8, 0.3), T["pink"], rot=-0.1)
    prof_on(ctx, lt, [(0, (600, 450)), (0.8, (880, 990))], G["mouth"], brow=-1.0, impact_at=0.95)


def b9(ctx, lt, d):
    classroom(ctx, lt)
    sp = prog(lt, 0.0, 0.7)
    chalk_line(ctx, [(540, 560), (540, 820)], sp)
    circle(ctx, 540, 500, 60 * clamp(sp * 3), None, T["chalk"], 10, alpha=0.9)
    chalk_line(ctx, [(450, 650), (540, 610), (630, 650)], sp)
    chalk_line(ctx, [(480, 960), (540, 820), (600, 960)], sp)
    cp = prog(lt, 0.6, 0.5)
    if cp > 0:
        pts = [(540 + 260 * math.cos(a), 700 + 330 * math.sin(a)) for a in np.linspace(4, 4 + 2 * math.pi, 40)]
        chalk_line(ctx, pts, cp, T["yellow"], 10)
    chalk_text(ctx, "THIS MAN", 300, 300, 100, prog(lt, 0.9, 0.4), T["yellow"], rot=-0.08)
    prof_on(ctx, lt, [(0, (700, 900)), (0.8, (560, 520))], G["mouth"], brow=0.5)


SCENES = [b0, cut(a1, 0.3), b2, cut(a3, 0.5), cut(a4, 1.0, 10), cut(a5, 1.0), b6, cut(a7, 0.8), cut(a8, 0.4), b9]
TRANS = ["iris", "page", "iris", "whip", "glitch", "page", "iris", "spin", "zoom"]
