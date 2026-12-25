"""Kanye West / Adidas: scenes for the Prof. Ledger Short. See toon/README.md."""
from kit import *  # noqa: F401,F403

HOOK = ("$1,500,000,000", "GONE IN A DAY")


def sneaker(ctx, x, y, s, ink="#111111", upper="#d9c9a8", sole="#f8f9fa", rot=0.0):
    """A chunky knit sneaker side view (no brand marks)."""
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(rot)
    ctx.scale(s, s)
    poly(ctx, [(-230, 40), (-220, -60), (-120, -120), (-40, -110), (60, -60), (200, -20), (240, 40)], upper, ink, 9)
    rrect(ctx, -245, 30, 500, 60, 30)
    fill_stroke(ctx, sole, ink, 9)
    for k in range(5):
        line(ctx, [(-200 + k * 90, 60), (-170 + k * 90, 60)], "#adb5bd", 6)
    for k in range(3):
        line(ctx, [(-90 + k * 40, -100 + k * 12), (-60 + k * 40, -70 + k * 12)], "#495057", 6)
    for k in range(4):
        line(ctx, [(-180 + k * 90, 0), (-140 + k * 90, -30)], shade(upper, 0.82), 5)
    ctx.restore()


def phone(ctx, x, y, s, ink="#111111", lit=1.0):
    rrect(ctx, x - 150 * s, y - 280 * s, 300 * s, 560 * s, 40 * s)
    fill_stroke(ctx, "#212529", ink, 9)
    rrect(ctx, x - 125 * s, y - 240 * s, 250 * s, 470 * s, 18 * s)
    fill_stroke(ctx, "#e9ecef" if lit else "#343a40", None)


def k0(ctx, lt, d):
    classroom(ctx, lt)
    chalk_text(ctx, "KANYE WEST", 540, 280, 125, prog(lt, 0.0, 0.5), T["chalk"])
    chalk_text(ctx, "-$1.5", 420, 560, 240, prog(lt, 0.7, 0.4), T["pink"])
    chalk_text(ctx, "BILLION", 800, 600, 100, prog(lt, 1.0, 0.4), T["pink"], rot=-0.06)
    chalk_line(ctx, [(150, 720), (930, 720)], prog(lt, 1.4, 0.3), T["chalk"], 10)
    chalk_text(ctx, "OVERNIGHT", 540, 860, 150, prog(lt, 1.8, 0.4), T["yellow"])
    chalk_circle(ctx, 540, 860, 330, 110, prog(lt, 2.2, 0.5), T["yellow"], 10)
    prof_on(ctx, lt, [(0, (540, 290)), (0.8, (420, 560)), (1.8, (540, 860))],
            brow=-0.8 * prog(lt, 0.7, 0.3), impact_at=0.9)


def k1(ctx, lt, d, ink="#111111"):
    bg(ctx, "#240046", "#7b2cbf")
    halftone(ctx, "#ffffff", 0.07)
    # music note crossed out, top-left
    np_ = back(prog(lt, 0.0, 0.35))
    ctx.save()
    ctx.translate(300, 500)
    ctx.scale(max(np_, 0.01), max(np_, 0.01))
    ellipse(ctx, -40, 120, 70, 50, "#ffffff", ink, 9, rot=-0.3)
    rrect(ctx, 20, -160, 26, 290, 6)
    fill_stroke(ctx, "#ffffff", ink, 7)
    poly(ctx, [(46, -160), (150, -110), (150, -60), (46, -100)], "#ffffff", ink, 7)
    ctx.restore()
    xp = prog(lt, 0.5, 0.25)
    line(ctx, partial([(170, 330), (440, 680)], xp)[0], "#ff4d6d", 22)
    line(ctx, partial([(440, 330), (170, 680)], prog(lt, 0.65, 0.25))[0], "#ff4d6d", 22)
    text(ctx, "MUSIC?", 300, 230, 100 * back(prog(lt, 0.1, 0.3)), "#ffffff", ink=ink, ow=12)
    # sneaker slams in, bottom-right of the upper half
    sp = ease_out(prog(lt, 0.9, 0.4))
    burst(ctx, 640, 1050, 360 * back(prog(lt, 1.15, 0.3)), "#ffd60a", ink, 16, lt * 0.5)
    sneaker(ctx, lerp(1400, 600, sp), 1060, 1.35, ink=ink, rot=-0.08 + 0.04 * math.sin(lt * 6))
    stamp(ctx, "SNEAKERS", 560, 1360, prog(lt, 1.3, 0.3), color="#06d6a0", rot=-0.06, size=120)


def k2(ctx, lt, d):
    classroom(ctx, lt)
    chalk_text(ctx, "YEEZY", 300, 280, 130, prog(lt, 0.0, 0.4), T["chalk"])
    chalk_text(ctx, "x ADIDAS", 700, 290, 100, prog(lt, 0.4, 0.4), T["chalk"])
    n = 1.0e9 * ease_out(prog(lt, 0.9, 1.6))
    chalk_text(ctx, "$" + f"{int(n):,}", 540, 560, 135, prog(lt, 0.8, 0.3), T["yellow"])
    chalk_text(ctx, "+ PER YEAR", 540, 690, 110, prog(lt, 2.2, 0.4), T["pink"])
    # rising bars drawn in chalk
    for k in range(4):
        h = (40 + k * 35) * prog(lt, 1.0 + k * 0.3, 0.4)
        chalk_line(ctx, [(220 + k * 90, 980), (220 + k * 90, 980 - h)], prog(lt, 1.0 + k * 0.3, 0.1), T["chalk"], 26)
    prof_on(ctx, lt, [(0, (300, 280)), (0.5, (700, 290)), (1.0, (540, 560)), (2.3, (540, 720))],
            brow=0.4 + 0.6 * prog(lt, 2.0, 0.3), impact_at=2.3)


def k3(ctx, lt, d, ink="#111111"):
    bg(ctx, "#caf0f8", "#48cae4")
    # conveyor belt of shoes; each one drops a coin into a jar
    rrect(ctx, -20, 760, 1120, 70, 35)
    fill_stroke(ctx, "#495057", ink, 9)
    for k in range(8):
        circle(ctx, 60 + k * 140, 795, 22, "#adb5bd", ink, 5)
    off = (lt * 260) % 300
    for k in range(5):
        x = -150 + k * 300 + off
        sneaker(ctx, x, 690, 0.5, ink=ink, upper=("#d9c9a8", "#b5c99a", "#adb5bd")[k % 3])
    # coins fall from the belt end into a jar
    rrect(ctx, 330, 1020, 420, 380, 50)
    fill_stroke(ctx, "#e0fbfc", ink, 10, alpha=0.9)
    fill = ease_out(prog(lt, 0.3, 2.2))
    rrect(ctx, 350, 1380 - 300 * fill, 380, 300 * fill + 1, 30)
    fill_stroke(ctx, "#ffd166", None)
    for k in range(4):
        cy = 840 + ((lt * 700 + k * 160) % 520)
        if cy < 1350:
            coin(ctx, 540 + 30 * math.sin(k * 2), cy, 32, flip=math.sin(lt * 5 + k), label="$")
    text(ctx, "EVERY PAIR", 540, 300, 120 * back(prog(lt, 0.1, 0.35)), "#ffffff", ink=ink, ow=14)
    stamp(ctx, "ROYALTY", 540, 480, prog(lt, 0.8, 0.3), color="#ef476f", rot=0.06, size=110)


def k4(ctx, lt, d, ink="#111111"):
    bg(ctx, "#ffd60a", "#fb8500")
    rays(ctx, 540, 760, "#ffffff", 22, lt * 1.1, 0.28)
    pp = back(prog(lt, 0.0, 0.4))
    silhouette(ctx, 540, 1420, 1.25 * pp + 0.01, color="#1b1b2f")
    cp = back(prog(lt, 0.6, 0.4))
    if cp > 0:
        crown(ctx, 540, lerp(200, 540, ease_out(prog(lt, 0.6, 0.4))), 1.1 * cp, ink=ink)
    particles(ctx, lt, 14, 7, lambda c, x, y, a, r: bill(c, x, y, a, r, 0.9), area=(0, 0, W, 1450), speed=(200, 420))
    text(ctx, "BILLIONAIRE", 540, 300, 130 * back(prog(lt, 1.0, 0.35)), "#ffffff", ink=ink, ow=14, rot=-0.04)


def k5(ctx, lt, d):
    classroom(ctx, lt)
    # a phone drawn in chalk with posts piling up
    chalk_line(ctx, [(200, 230), (520, 230), (520, 960), (200, 960), (200, 230)], prog(lt, 0.0, 0.5), T["chalk"], 10)
    for k in range(5):
        a = prog(lt, 0.5 + k * 0.35, 0.25)
        y = 300 + k * 125
        chalk_line(ctx, [(240, y), (480, y), (480, y + 90), (240, y + 90), (240, y)], a, T["pink"], 7)
        chalk_line(ctx, [(265, y + 45), (450, y + 45)], a, T["chalk"], 6)
    chalk_text(ctx, "POST", 770, 340, 110, prog(lt, 0.4, 0.3), T["chalk"])
    chalk_text(ctx, "AFTER", 770, 480, 110, prog(lt, 0.9, 0.3), T["chalk"])
    chalk_text(ctx, "POST", 770, 620, 110, prog(lt, 1.4, 0.3), T["chalk"])
    chalk_text(ctx, "HATE", 770, 840, 160, prog(lt, 1.9, 0.3), T["yellow"], rot=-0.05)
    chalk_line(ctx, [(640, 920), (900, 920)], prog(lt, 2.2, 0.3), T["yellow"], 12)
    prof_on(ctx, lt, [(0, (360, 400)), (0.9, (360, 700)), (1.5, (770, 620)), (2.0, (770, 840))],
            brow=-1.0 * prog(lt, 0.4, 0.4), impact_at=2.0)


def k6(ctx, lt, d, ink="#111111"):
    bg(ctx, "#212529", "#6c757d")
    halftone(ctx, "#ffffff", 0.05)
    names = ["BALENCIAGA", "HIS AGENCY", "GAP"]
    for k, nm in enumerate(names):
        y = 330 + k * 340
        a = back(prog(lt, 0.15 + k * 0.55, 0.35))
        rrect(ctx, 540 - 420 * a, y - 120, 840 * a + 1, 240, 22)
        fill_stroke(ctx, "#f8f9fa", ink, 9)
        text(ctx, nm, 540, y - 45, 95 * a, "#111111")
        
        sp = prog(lt, 0.45 + k * 0.55, 0.25)
        stamp(ctx, "DROPPED", 560 + 60 * (k - 1), y + 65, sp, color="#e63946", rot=-0.08 + k * 0.06, size=72)
    if prog(lt, 0.45, 0.1) > 0:
        speed_lines(ctx, lt, 0.15, cx=540, cy=700)


def k7(ctx, lt, d):
    classroom(ctx, lt)
    chalk_text(ctx, "ADIDAS", 540, 270, 120, prog(lt, 0.0, 0.4), T["chalk"])
    # a contract on the board torn in two
    tp = ease_out(prog(lt, 1.0, 0.5))
    for side in (-1, 1):
        dx = side * 70 * tp
        rot = side * 0.12 * tp
        x0 = 540 + dx + (-270 if side < 0 else 0)
        pts = [(x0, 380), (x0 + 270, 380), (x0 + 270, 880), (x0, 880), (x0, 380)]
        pts = [(540 + (px - 540) * math.cos(rot) - (py - 630) * math.sin(rot),
                630 + (px - 540) * math.sin(rot) + (py - 630) * math.cos(rot)) for px, py in pts]
        chalk_line(ctx, pts, prog(lt, 0.2, 0.5), T["chalk"], 9)
    for k in range(4):
        chalk_line(ctx, [(330 - 70 * tp, 470 + k * 80), (480 - 70 * tp, 470 + k * 80)], prog(lt, 0.5 + k * 0.08, 0.2),
                   T["chalk"], 6)
    chalk_text(ctx, "DEAL", 540, 600, 120, prog(lt, 0.4, 0.3) * (1 - tp), T["yellow"])
    chalk_text(ctx, "ENDED", 540, 960, 140, prog(lt, 1.3, 0.3), T["pink"])
    chalk_text(ctx, "NOW.", 820, 960, 90, prog(lt, 1.8, 0.3), T["yellow"], rot=0.08)
    prof_on(ctx, lt, [(0, (540, 280)), (0.6, (540, 620)), (1.4, (540, 960))],
            brow=-0.5 + 1.2 * prog(lt, 1.2, 0.3), impact_at=1.3)


def k8(ctx, lt, d, ink="#111111"):
    bg(ctx, "#03071e", "#6a040f")
    rays(ctx, 540, 650, "#ff006e", 18, -lt * 0.8, 0.16)
    # calculator counting the fortune down
    rrect(ctx, 200, 260, 680, 1000, 50)
    fill_stroke(ctx, "#343a40", ink, 10)
    rrect(ctx, 250, 320, 580, 200, 20)
    fill_stroke(ctx, "#b7e4c7", ink, 8)
    v = lerp(1.9e9, 4.0e8, ease_io(prog(lt, 0.2, 1.6)))
    text(ctx, "$" + f"{int(v / 1e6):,}M", 540, 432, 105, "#081c15")
    for r in range(4):
        for c in range(4):
            bx, by = 290 + c * 140, 600 + r * 150
            press = 1 if int(lt * 6) % 16 == r * 4 + c and lt < 1.8 else 0
            rrect(ctx, bx - 10 * press, by + 6 * press, 110, 110, 18)
            fill_stroke(ctx, "#ff8fab" if (c == 3) else "#adb5bd", ink, 7)
    stamp(ctx, "NO LONGER A BILLIONAIRE", 540, 1360, prog(lt, 1.9, 0.3), color="#ffbe0b", rot=-0.05, size=62)
    if prog(lt, 1.8, 0.1) > 0:
        burst(ctx, 870, 290, 120 * back(prog(lt, 1.8, 0.3)), "#ffffff", ink, 12, lt)
        text(ctx, "!", 870, 300, 110 * back(prog(lt, 1.8, 0.3)), "#e63946")


SCENES = [k0, cut(k1, 0.2, 3), k2, cut(k3, 0.5), cut(k4, 1.0, 5), k5, cut(k6, -0.8, 4), k7, cut(k8, -1.0, 4)]
TRANS = ["glitch", "zoom", "page", "whip", "stripes", "flash", "spin", "iris"]
