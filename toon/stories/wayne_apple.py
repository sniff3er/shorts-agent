"""Ronald Wayne / Apple: scenes for the Prof. Ledger Short. See toon/README.md."""
from kit import *  # noqa: F401,F403

HOOK = ("$800", "FOR 10% OF APPLE")


def fruit(ctx, x, y, r, ink="#111111", color="#e63946"):
    """A plain apple (the fruit, no bite, no logo)."""
    ellipse(ctx, x - r * 0.35, y, r * 0.75, r * 0.85, color, ink, 8)
    ellipse(ctx, x + r * 0.35, y, r * 0.75, r * 0.85, color, ink, 8)
    ellipse(ctx, x, y + 4, r * 0.55, r * 0.7, color)
    line(ctx, [(x, y - r * 0.8), (x + r * 0.15, y - r * 1.2)], "#6f4518", 10)
    ellipse(ctx, x + r * 0.38, y - r * 1.05, r * 0.3, r * 0.14, "#52b788", ink, 6, rot=-0.5)
    ellipse(ctx, x - r * 0.4, y - r * 0.3, r * 0.14, r * 0.22, "#ffffff", alpha=0.6, rot=0.4)


def house(ctx, x, y, s, ink="#111111", wall="#ffe8a3"):
    rrect(ctx, x - 200 * s, y - 260 * s, 400 * s, 260 * s, 8)
    fill_stroke(ctx, wall, ink, 9)
    poly(ctx, [(x - 240 * s, y - 250 * s), (x, y - 470 * s), (x + 240 * s, y - 250 * s)], "#9d4edd", ink, 9)
    rrect(ctx, x - 150 * s, y - 210 * s, 100 * s, 90 * s, 6)
    fill_stroke(ctx, "#8ecae6", ink, 6)
    rrect(ctx, x + 40 * s, y - 170 * s, 90 * s, 170 * s, 6)
    fill_stroke(ctx, "#6f4518", ink, 7)


def calendar(ctx, x, y, s, n, ink="#111111"):
    rrect(ctx, x - 170 * s, y - 190 * s, 340 * s, 380 * s, 20 * s)
    fill_stroke(ctx, "#ffffff", ink, 9)
    rrect(ctx, x - 170 * s, y - 190 * s, 340 * s, 110 * s, 20 * s)
    fill_stroke(ctx, "#e63946", ink, 9)
    text(ctx, "DAY", x, y - 135 * s, 60 * s, "#ffffff")
    text(ctx, str(n), x, y + 60 * s, 200 * s, "#111111")


def w0(ctx, lt, d):
    classroom(ctx, lt)
    chalk_text(ctx, "APPLE'S", 330, 290, 110, prog(lt, 0.0, 0.4), T["chalk"])
    chalk_text(ctx, "3RD FOUNDER", 560, 420, 110, prog(lt, 0.3, 0.5), T["chalk"])
    chalk_text(ctx, "$800", 520, 690, 260, prog(lt, 1.2, 0.5), T["yellow"])
    chalk_line(ctx, [(240, 860), (800, 860)], prog(lt, 1.8, 0.3), T["pink"], 12)
    chalk_text(ctx, "SOLD OUT", 520, 950, 100, prog(lt, 2.0, 0.4), T["pink"], rot=-0.04)
    prof_on(ctx, lt, [(0, (330, 290)), (0.5, (560, 420)), (1.3, (520, 690)), (2.2, (520, 950))],
            brow=-0.3 + 1.2 * prog(lt, 1.2, 0.2), impact_at=1.5)


def w1(ctx, lt, d, ink="#111111"):
    bg(ctx, "#ffd6a5", "#f4845f")
    rays(ctx, W / 2, 700, "#ffffff", 16, lt * 0.5, 0.18)
    cols = ["#3a86ff", "#06d6a0", "#ffd166"]
    for k, x in enumerate((230, 540, 850)):
        p = back(prog(lt, 0.05 + k * 0.15, 0.45))
        person(ctx, x, lerp(1900, 1350, p), 0.85, jacket=cols[k], ink=ink,
               arm_r=0.2 + (0.4 * math.sin(lt * 7) if k == 2 else 0), bob=abs(math.sin(lt * 6 + k)) * 8)
    for k, (x, lab) in enumerate(((230, "45%"), (540, "45%"), (850, "10%"))):
        tp = back(prog(lt, 0.8 + k * 0.2, 0.35))
        if tp > 0:
            hot = k == 2
            burst(ctx, x, 560, (130 if hot else 100) * tp, "#ffffff" if not hot else "#ffd166", ink, 12, lt * (0.8 if hot else 0.2))
            text(ctx, lab, x, 566, (70 if hot else 54) * tp, "#111111")
    text(ctx, "WAYNE", 850, 320, 90 * back(prog(lt, 1.4, 0.3)), "#ffffff", ink=ink, ow=12, rot=0.05)
    line(ctx, [(850, 380), (850, 450)], "#ffffff", 10, alpha=prog(lt, 1.5, 0.2))


def w2(ctx, lt, d):
    classroom(ctx, lt)
    rrect(ctx, 150, 250, 330, 380, 8)
    fill_stroke(ctx, None, T["chalk"], 7)
    chalk_line(ctx, [(315, 580), (315, 430)], prog(lt, 0.1, 0.3), "#b08968", 14)
    chalk_circle(ctx, 315, 390, 110, 80, prog(lt, 0.3, 0.5), "#95d5b2", 10)
    chalk_text(ctx, "LOGO #1", 315, 690, 70, prog(lt, 0.7, 0.4), T["yellow"])
    rrect(ctx, 560, 250, 340, 440, 8)
    fill_stroke(ctx, None, T["chalk"], 7)
    chalk_text(ctx, "CONTRACT", 730, 310, 64, prog(lt, 1.3, 0.4))
    for k in range(4):
        chalk_line(ctx, [(600, 400 + k * 70), (860, 400 + k * 70)], prog(lt, 1.6 + k * 0.12, 0.2), T["chalk"], 6)
    chalk_line(ctx, [(620, 650), (680, 620), (720, 655), (790, 615)], prog(lt, 2.2, 0.4), T["pink"], 8)
    chalk_text(ctx, "BY WAYNE", 400, 880, 120, prog(lt, 2.4, 0.4), T["pink"], rot=-0.03)
    prof_on(ctx, lt, [(0, (315, 400)), (1.4, (730, 450)), (2.3, (700, 640))], brow=0.4)


def w3(ctx, lt, d, ink="#111111"):
    bg(ctx, "#1b4332", "#40916c")
    halftone(ctx, "#ffffff", 0.07)
    particles(ctx, lt, 14, 7, lambda c, x, y, a, r: bill(c, x, y, a, r, 1.0), speed=(250, 550))
    bank(ctx, 540, 1050, 0.95, ink=ink, name="LOAN")
    n = 15000 * ease_out(prog(lt, 0.4, 1.2))
    sp = back(prog(lt, 0.3, 0.35))
    rrect(ctx, 540 - 300 * sp, 240 - 90 * sp, 600 * sp, 180 * sp, 24)
    fill_stroke(ctx, "#ffffff", ink, 10)
    text(ctx, money(n, "$"), 540, 245, 110 * sp, "#2d6a4f")
    for k in range(5):
        p = back(prog(lt, 1.0 + k * 0.12, 0.3))
        rrect(ctx, 120 + k * 175, 1330 - 40 * (1 - p), 140 * p, 100 * p, 10)
        fill_stroke(ctx, "#dee2e6", ink, 6)
    stamp(ctx, "FIRST ORDER", 540, 1220, prog(lt, 1.5, 0.35), color="#ffd166", rot=0.05, size=70)


def w4(ctx, lt, d, ink="#111111"):
    bg(ctx, "#3c096c", "#7b2cbf")
    q = prog(lt, 1.6, 0.6)
    house(ctx, 540, 1100 + 8 * math.sin(lt * 40) * q, 1.15, ink=ink)
    for k, x in enumerate((140, 940)):
        p = ease_out(prog(lt, 0.4 + k * 0.2, 0.8))
        silhouette(ctx, lerp(-200 if k == 0 else 1280, x, p), 1450, 0.75, color="#10002b")
    text(ctx, "CREDITORS", 540, 1330, 70 * back(prog(lt, 0.8, 0.3)), "#ffffff", ink=ink, ow=10)
    stamp(ctx, "HIS HOUSE", 540, 310, prog(lt, 1.3, 0.35), color="#ff4d6d", rot=-0.06, size=120)
    stamp(ctx, "NOT THEIRS", 560, 470, prog(lt, 2.6, 0.35), color="#ffd166", rot=0.05, size=80)


def w5(ctx, lt, d):
    classroom(ctx, lt)
    day = int(clamp(1 + 11 * ease_io(prog(lt, 0.2, 1.4)), 1, 12))
    for k in range(day):
        chalk_text(ctx, "|", 200 + (k % 6) * 120 + (k // 6) * 40, 330 + (k // 6) * 170, 140, 1.0,
                   T["pink"] if k == 11 else T["chalk"])
    chalk_text(ctx, f"{day} DAYS", 520, 720, 170, prog(lt, 0.2, 0.4), T["yellow"])
    chalk_text(ctx, "-> SOLD BACK", 540, 930, 110, prog(lt, 1.7, 0.4), T["pink"], rot=-0.03)
    prof_on(ctx, lt, [(0, (300, 330)), (1.0, (520, 720)), (1.8, (540, 930))], brow=-0.6, impact_at=1.8)


def w6(ctx, lt, d, ink="#111111"):
    bg(ctx, "#caf0f8", "#48cae4")
    rays(ctx, W / 2, 760, "#ffffff", 12, -lt * 0.4, 0.2)
    pp = back(prog(lt, 0.0, 0.4))
    ctx.save()
    ctx.translate(540, 820)
    ctx.rotate(-0.06)
    ctx.scale(max(pp, 0.01), max(pp, 0.01))
    rrect(ctx, -300, -420, 600, 840, 16)
    fill_stroke(ctx, "#fff8e7", ink, 10)
    text(ctx, "RELEASE", 0, -320, 90, "#111111")
    for k in range(6):
        line(ctx, [(-220, -180 + k * 75), (220, -180 + k * 75)], "#adb5bd", 8)
    line(ctx, partial([(-200, 320), (-120, 260), (-60, 330), (40, 250), (160, 320)], prog(lt, 0.6, 0.6))[0], "#1d3557", 9)
    ctx.restore()
    cp = back(prog(lt, 1.3, 0.4))
    if cp > 0:
        coin(ctx, 800, 330, 150 * cp, flip=0.35 * math.sin(lt * 5), label="$1,500")
    stamp(ctx, "NO CLAIMS", 540, 1380, prog(lt, 1.8, 0.35), rot=0.06, size=90)


def w7(ctx, lt, d, ink="#111111"):
    bg(ctx, "#000814", "#003566")
    rays(ctx, W / 2, 700, "#ffd60a", 20, lt * 1.0, 0.2 * prog(lt, 0.3, 0.5))
    particles(ctx, lt, 18, 11, lambda c, x, y, a, r: bill(c, x, y, a, r, 0.9), speed=(400, 800))
    fp = back(prog(lt, 0.0, 0.5))
    fruit(ctx, W / 2, 700, 230 * fp + 15 * math.sin(lt * 5) * fp, ink=ink, color="#d00000")
    burst(ctx, W / 2, 320, 150 * back(prog(lt, 0.2, 0.3)), "#ffd60a", ink, 12, lt * 0.5)
    text(ctx, "10%", W / 2, 326, 90 * back(prog(lt, 0.25, 0.3)), "#111111")
    n = 100e9 * ease_in(prog(lt, 0.6, 1.4))
    text(ctx, money(n, "$") + ("+" if n >= 100e9 else ""), W / 2, 1180, 96, "#ffd60a", ink=ink, ow=12, alpha=prog(lt, 0.6, 0.2))
    stamp(ctx, "TODAY", W / 2, 1360, prog(lt, 2.0, 0.35), color="#ffffff", rot=-0.05, size=90)


def w8(ctx, lt, d):
    classroom(ctx, lt)
    chalk_text(ctx, "NO REGRETS", 520, 330, 140, prog(lt, 0.0, 0.6), T["yellow"])
    chalk_text(ctx, "10%", 300, 650, 170, prog(lt, 0.8, 0.4), T["chalk"])
    chalk_text(ctx, "=", 520, 650, 150, prog(lt, 1.1, 0.2), T["chalk"])
    chalk_text(ctx, "$800", 740, 650, 170, prog(lt, 1.3, 0.4), T["pink"])
    cp = prog(lt, 1.7, 0.5)
    if cp > 0:
        pts = [(740 + 190 * math.cos(a), 640 + 110 * math.sin(a)) for a in np.linspace(4, 4 + 2 * math.pi, 40)]
        chalk_line(ctx, pts, cp, T["yellow"], 10)
    prof_on(ctx, lt, [(0, (520, 330)), (1.0, (300, 650)), (1.6, (740, 650))], brow=-0.2 + 0.8 * prog(lt, 1.6, 0.3))


SCENES = [w0, cut(w1, 0.3), w2, cut(w3, 0.5), cut(w4, -0.7, 5), w5, cut(w6, -0.3), cut(w7, 1.0, 5), w8]
TRANS = ["zoom", "stripes", "whip", "glitch", "page", "flash", "iris", "spin"]
