"""Ryan Reynolds: Aviation Gin (Diageo, up to $610M, 2020) and Mint Mobile (T-Mobile, up to $1.35B, 2023):
scenes for the Prof. Ledger Short. See toon/README.md."""
from kit import *  # noqa: F401,F403

HOOK = ("$1,960,000,000", "GIN + PHONES")


# ---------- props made for this story ----------
def gin_bottle(ctx, x, y, s, ink="#111111", rot=0.0, label="GIN", glass="#cfe8ef"):
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(rot)
    ctx.scale(s, s)
    rrect(ctx, -34, -330, 68, 120, 12)
    fill_stroke(ctx, glass, ink, 7)
    rrect(ctx, -44, -370, 88, 50, 10)
    fill_stroke(ctx, "#343a40", ink, 7)
    rrect(ctx, -110, -220, 220, 340, 40)
    fill_stroke(ctx, glass, ink, 8)
    rrect(ctx, -80, -190, 30, 260, 14)
    fill_stroke(ctx, "#ffffff", alpha=0.5)
    rrect(ctx, -90, -110, 180, 130, 12)
    fill_stroke(ctx, "#fefae0", ink, 6)
    text(ctx, label, 0, -45, 54, "#1d3557")
    ctx.restore()


def smartphone(ctx, x, y, s, ink="#111111", rot=0.0, screen="#48cae4", price=None):
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(rot)
    ctx.scale(s, s)
    rrect(ctx, -130, -250, 260, 500, 40)
    fill_stroke(ctx, "#212529", ink, 8)
    rrect(ctx, -110, -215, 220, 420, 20)
    fill_stroke(ctx, screen)
    rrect(ctx, -30, -238, 60, 12, 6)
    fill_stroke(ctx, "#495057")
    if price:
        text(ctx, price, 0, -20, 120, "#ffffff", ink=ink, ow=10)
        text(ctx, "/MONTH", 0, 80, 44, "#ffffff", ink=ink, ow=6)
    ctx.restore()


def clapper(ctx, x, y, s, snap, ink="#111111"):
    """Clapperboard; snap 0 = open, 1 = closed."""
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    rrect(ctx, -200, -60, 400, 260, 14)
    fill_stroke(ctx, "#212529", ink, 8)
    for k in range(3):
        line(ctx, [(-170, 10 + k * 60), (170, 10 + k * 60)], "#f8f9fa", 5)
    ctx.save()
    ctx.translate(-200, -60)
    ctx.rotate(-0.55 * (1 - snap))
    rrect(ctx, 0, -70, 400, 70, 8)
    fill_stroke(ctx, "#f8f9fa", ink, 7)
    for k in range(5):
        poly(ctx, [(20 + k * 80, -70), (60 + k * 80, -70), (30 + k * 80, 0), (-10 + k * 80, 0)], "#111111")
    ctx.restore()
    ctx.restore()


def tv(ctx, x, y, w, h, ink="#111111", screen="#ffffff"):
    rrect(ctx, x - w / 2, y - h / 2, w, h, 24)
    fill_stroke(ctx, "#343a40", ink, 8)
    rrect(ctx, x - w / 2 + 20, y - h / 2 + 20, w - 40, h - 40, 14)
    fill_stroke(ctx, screen)
    line(ctx, [(x - 40, y + h / 2), (x - 70, y + h / 2 + 50)], ink, 8)
    line(ctx, [(x + 40, y + h / 2), (x + 70, y + h / 2 + 50)], ink, 8)


def mint_leaf(ctx, x, y, s, rot, alpha=1.0):
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(rot)
    ellipse(ctx, 0, 0, 60 * s, 26 * s, "#2d6a4f", "#111111", 5, alpha=alpha)
    line(ctx, [(-50 * s, 0), (50 * s, 0)], "#95d5b2", 4 * s, alpha=alpha)
    ctx.restore()


def heart_icon(ctx, x, y, s, col="#e63946"):
    pts = [(x + 16 * math.sin(t) ** 3 * s, y - (13 * math.cos(t) - 5 * math.cos(2 * t) - 2 * math.cos(3 * t)
            - math.cos(4 * t)) * s) for t in [k * 2 * math.pi / 30 for k in range(31)]]
    poly(ctx, pts, col, "#111111", 5)


# ---------- scenes ----------
def g0(ctx, lt, d):
    classroom(ctx, lt)
    chalk_text(ctx, "RYAN REYNOLDS", 540, 270, 112, prog(lt, 0.0, 0.5), T["chalk"])
    v = 1.96e9 * ease_out(prog(lt, 0.7, 1.2))
    chalk_text(ctx, money(v, "$"), 540, 450, 118, prog(lt, 0.7, 0.15), T["yellow"])
    chalk_circle(ctx, 540, 450, 440, 100, prog(lt, 2.0, 0.4), T["pink"], 9)
    # chalk bottle + chalk phone
    gp = prog(lt, 2.1, 0.5)
    chalk_line(ctx, [(300, 620), (300, 680), (250, 720), (250, 940), (350, 940), (350, 720), (300, 680)],
               gp, T["chalk"], 9)
    chalk_text(ctx, "GIN", 300, 840, 56, prog(lt, 2.5, 0.3), T["chalk"])
    chalk_text(ctx, "+", 540, 800, 110, prog(lt, 2.6, 0.2), T["yellow"])
    pp = prog(lt, 2.7, 0.5)
    chalk_line(ctx, [(720, 620), (860, 620), (860, 940), (720, 940), (720, 620)], pp, T["chalk"], 9)
    chalk_text(ctx, "$", 790, 790, 90, prog(lt, 3.1, 0.2), T["yellow"])
    prof_on(ctx, lt, [(0, (540, 280)), (0.8, (540, 450)), (2.2, (300, 800)), (2.8, (790, 780))],
            brow=0.2 + 0.8 * prog(lt, 1.6, 0.4), impact_at=2.05)


def g1(ctx, lt, d):
    classroom(ctx, lt)
    chalk_text(ctx, "STEP 1", 250, 250, 80, prog(lt, 0.0, 0.3), T["pink"], rot=-0.05)
    chalk_text(ctx, "AVIATION GIN", 580, 390, 120, prog(lt, 0.3, 0.6), T["yellow"])
    # buying a slice: chalk bottle with a big "%" in it
    bp = prog(lt, 0.9, 0.8)
    chalk_line(ctx, [(540, 480), (540, 560), (440, 620), (440, 960), (640, 960), (640, 620), (540, 560)],
               bp, T["chalk"], 10)
    chalk_text(ctx, "%", 540, 790, 150, prog(lt, 1.6, 0.3), T["pink"])
    chalk_text(ctx, "he buys in", 830, 700, 64, prog(lt, 1.9, 0.4), T["chalk"], rot=0.06)
    chalk_line(ctx, [(760, 740), (680, 790), (700, 760), (680, 790), (712, 800)], prog(lt, 2.2, 0.3),
               T["chalk"], 8)
    prof_on(ctx, lt, [(0, (250, 250)), (0.5, (580, 390)), (1.5, (540, 790)), (2.0, (830, 700))],
            brow=0.5, impact_at=1.7)


def g2(ctx, lt, d, ink="#111111"):
    bg(ctx, "#3a0ca3", "#7209b7")
    halftone(ctx, "#ffffff", 0.06)
    # DIY studio: clapperboard snaps, a lamp, a tiny film camera
    snap = 1.0 if (lt % 1.1) > 0.15 else 0.0
    if lt < 0.5:
        snap = 0.0
    cp = back(prog(lt, 0.0, 0.4))
    clapper(ctx, 330, 700, 1.0 * cp + 0.01, snap, ink)
    if 0.5 < (lt % 1.1) < 0.75 and lt > 0.5:
        burst(ctx, 330, 560, 110, "#ffd60a", ink, spikes=10, rot=lt)
    # spotlight lamp
    lp = back(prog(lt, 0.3, 0.4))
    if lp > 0:
        line(ctx, [(820, 1380), (820, 900)], ink, 12)
        poly(ctx, [(760, 820), (880, 820), (930, 940), (710, 940)], "#adb5bd", ink, 7)
        ctx.save()
        ctx.move_to(720, 940)
        ctx.line_to(920, 940)
        ctx.line_to(1060, 1420)
        ctx.line_to(560, 1420)
        ctx.close_path()
        rgba(ctx, "#fff3b0", 0.18 * lp + 0.04 * math.sin(lt * 8))
        ctx.fill()
        ctx.restore()
    person(ctx, 520, 1420, 1.05 * back(prog(lt, 0.6, 0.4)) + 0.01, jacket="#e63946")
    text(ctx, "HOMEMADE ADS", 540, 260, 120, "#ffffff", ink=ink, ow=14, scale=back(prog(lt, 0.9, 0.35)))
    text(ctx, "NO BIG AGENCY", 540, 410, 70, "#ffd60a", ink=ink, ow=9, scale=back(prog(lt, 1.5, 0.35)),
         rot=-0.04)


def g3(ctx, lt, d):
    classroom(ctx, lt)
    chalk_text(ctx, "a bike ad goes viral...", 540, 260, 80, prog(lt, 0.0, 0.6), T["chalk"])
    # chalk bicycle
    bp = prog(lt, 0.5, 0.9)
    chalk_circle(ctx, 380, 560, 95, 95, bp, T["chalk"], 9)
    chalk_circle(ctx, 700, 560, 95, 95, bp, T["chalk"], 9)
    chalk_line(ctx, [(380, 560), (500, 440), (640, 440), (700, 560), (540, 560), (380, 560)], bp, T["chalk"], 9)
    chalk_text(ctx, "for the WRONG reasons", 540, 740, 78, prog(lt, 1.3, 0.6), T["pink"], rot=-0.03)
    # thumbs-down arrows
    for i in range(3):
        x = 250 + i * 290
        chalk_line(ctx, [(x, 610), (x, 680), (x - 25, 655), (x, 680), (x + 25, 655)], prog(lt, 1.6 + i * 0.1, 0.2),
                   T["pink"], 8)
    chalk_text(ctx, "HE HIRED HER!", 540, 920, 120, prog(lt, 2.6, 0.5), T["yellow"], rot=0.03)
    prof_on(ctx, lt, [(0, (540, 260)), (0.9, (540, 520)), (1.5, (540, 740)), (2.7, (540, 920))],
            brow=-0.4 + 1.4 * prog(lt, 2.6, 0.3), impact_at=2.95)


def g4(ctx, lt, d, ink="#111111"):
    bg(ctx, "#f77f00", "#d62828")
    rays(ctx, 540, 650, "#ffffff", 16, lt * 0.6, 0.16)
    # screens everywhere, hearts flying
    rnd = random.Random(7)
    for i in range(6):
        p = back(prog(lt, i * 0.12, 0.35))
        if p <= 0:
            continue
        x, y = 170 + (i % 3) * 370, 330 + (i // 3) * 330
        smartphone(ctx, x, y, 0.55 * p + 0.01, ink, rot=rnd.uniform(-0.2, 0.2), screen="#caf0f8")
        heart_icon(ctx, x, y - 20 - 30 * ((lt * 1.5 + i * 0.3) % 1), 3.2)
    text(ctx, "EVERYWHERE", 540, 150, 90, "#ffffff", ink=ink, ow=12, scale=back(prog(lt, 0.6, 0.3)))
    # sale
    sp = prog(lt, 1.8, 0.3)
    if sp > 0:
        rrect(ctx, 80, 1000, 920, 220, 30)
        fill_stroke(ctx, "#ffffff", ink, 10, alpha=sp)
        v = 6.1e8 * ease_out(prog(lt, 2.0, 1.4))
        text(ctx, "UP TO " + money(v, "$"), 540, 1110, 92, "#2b9348", ink=ink, ow=10, scale=back(sp))
    stamp(ctx, "SOLD!", 540, 1330, prog(lt, 3.2, 0.3), color="#ffd60a", rot=-0.1, size=130)
    for i in range(10):
        cp = prog(lt, 3.0 + i * 0.07, 1.0)
        if cp > 0:
            bill(ctx, 100 + (i * 97) % 880, lerp(-80, 1450, ease_in(cp)), lt * 3 + i, random.Random(i), 0.8)


def g5(ctx, lt, d, ink="#111111"):
    bg(ctx, "#b7e4c7", "#52b788")
    # mint leaves drifting
    for i in range(12):
        y = (120 + i * 137 + lt * 90) % 1500
        mint_leaf(ctx, 80 + (i * 211) % 920, y, 1.0, lt * 0.8 + i, alpha=0.55)
    pp = back(prog(lt, 0.0, 0.45))
    smartphone(ctx, 540, 760, 1.45 * pp + 0.01, ink, rot=-0.06 + 0.03 * math.sin(lt * 3), screen="#2d6a4f",
               price=money(15 * ease_out(prog(lt, 0.3, 0.8)), "$"))
    text(ctx, "MINT MOBILE", 540, 240, 130, "#ffffff", ink=ink, ow=14, scale=back(prog(lt, 1.1, 0.35)))
    text(ctx, "CHEAP PHONE PLAN", 540, 1290, 76, "#081c15", ink="#ffffff", ow=8,
         scale=back(prog(lt, 0.6, 0.35)), rot=0.03)


def g6(ctx, lt, d):
    classroom(ctx, lt)
    chalk_text(ctx, "SAME TRICK", 540, 260, 120, prog(lt, 0.0, 0.4), T["pink"])
    chalk_text(ctx, "funny ads  =  sales", 540, 420, 78, prog(lt, 0.5, 0.5), T["chalk"])
    chalk_line(ctx, [(200, 500), (880, 500)], prog(lt, 1.1, 0.3), T["chalk"], 6)
    chalk_text(ctx, "T-MOBILE PAYS UP TO", 540, 590, 76, prog(lt, 1.4, 0.5), T["chalk"])
    v = 1.35e9 * ease_out(prog(lt, 2.0, 1.5))
    chalk_text(ctx, money(v, "$"), 540, 770, 130, prog(lt, 2.0, 0.15), T["yellow"])
    # chalk rising arrow
    chalk_line(ctx, [(230, 960), (420, 900), (560, 930), (850, 850)], prog(lt, 2.6, 0.6), T["chalk"], 10)
    chalk_line(ctx, [(800, 840), (850, 850), (820, 895)], prog(lt, 3.1, 0.2), T["chalk"], 10)
    prof_on(ctx, lt, [(0, (540, 260)), (0.6, (540, 420)), (1.5, (540, 590)), (2.2, (540, 770))],
            brow=0.2 + 0.8 * prog(lt, 2.6, 0.5), impact_at=3.4)


def g7(ctx, lt, d, ink="#111111"):
    bg(ctx, "#ffd60a", "#ffc300")
    rays(ctx, 540, 720, "#ffffff", 20, -lt * 0.8, 0.22)
    # pie chart: a quarter slice pops out
    cx, cy, r = 540, 760, 360 * back(prog(lt, 0.0, 0.4)) + 1
    ctx.move_to(cx, cy)
    ctx.arc(cx, cy, r, -math.pi / 2 + math.pi / 2, -math.pi / 2 + 2 * math.pi)
    ctx.close_path()
    fill_stroke(ctx, "#adb5bd", ink, 8)
    pop = ease_out(prog(lt, 0.6, 0.5))
    ox, oy = 90 * pop, -90 * pop
    ctx.move_to(cx + ox, cy + oy)
    ctx.arc(cx + ox, cy + oy, r, -math.pi / 2, 0)
    ctx.close_path()
    fill_stroke(ctx, "#2b9348", ink, 8)
    text(ctx, "~25%", cx + ox + 170, cy + oy - 160, 100, "#ffffff", ink=ink, ow=12, scale=back(prog(lt, 0.9, 0.35)))
    text(ctx, "HIS SHARE", 540, 230, 130, "#ffffff", ink=ink, ow=14, scale=back(prog(lt, 0.2, 0.35)))
    text(ctx, "REPORTEDLY", 360, 1250, 80, "#111111", ink="#ffffff", ow=8, scale=back(prog(lt, 1.4, 0.35)),
         rot=-0.05)
    for i in range(8):
        cp = prog(lt, 1.2 + i * 0.09, 0.9)
        if cp > 0:
            coin(ctx, 140 + (i * 113) % 800, lerp(-60, 1400, ease_in(cp)), 40, flip=lt * 4 + i, label="$")


def g8(ctx, lt, d):
    classroom(ctx, lt)
    chalk_text(ctx, "the face in EVERY ad?", 540, 260, 88, prog(lt, 0.0, 0.6), T["chalk"])
    # three chalk TV frames, each with a question mark
    for i, (x, y) in enumerate([(260, 520), (560, 470), (830, 560)]):
        p = prog(lt, 0.4 + i * 0.2, 0.35)
        chalk_line(ctx, [(x - 120, y - 90), (x + 120, y - 90), (x + 120, y + 90), (x - 120, y + 90),
                         (x - 120, y - 90)], p, T["chalk"], 8)
        chalk_text(ctx, "?", x, y, 120, prog(lt, 0.6 + i * 0.2, 0.2), (T["yellow"], T["pink"], T["yellow"])[i])
    chalk_text(ctx, "?", 540, 840, 230, prog(lt, 1.2, 0.3), T["yellow"])
    prof_on(ctx, lt, [(0, (540, 260)), (0.4, (260, 520)), (0.7, (560, 470)), (1.0, (830, 560)), (1.3, (540, 840))],
            brow=0.9, impact_at=1.45)


SCENES = [g0, g1, cut(g2, 0.4, 1), g3, cut(g4, 1.0, 4), cut(g5, 0.5, 1), g6, cut(g7, 0.9, 3), g8]
TRANS = ["zoom", "flash", "page", "glitch", "whip", "iris", "spin", "stripes"]
