"""George Clooney / Casamigos: scenes for the Prof. Ledger Short. See toon/README.md."""
from kit import *  # noqa: F401,F403

HOOK = ("$1,000,000,000", "PARTY TEQUILA")


def bottle(ctx, x, y, s, ink="#111111", glass="#e3f2fd", liquid="#ffd8a8", level=0.7, rot=0.0, label=""):
    """A squat tequila bottle with a cork (no brand marks); (x, y) = bottom centre."""
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(rot)
    ctx.scale(s, s)
    rrect(ctx, -110, -330, 220, 330, 40)
    fill_stroke(ctx, glass, ink, 9, alpha=0.95)
    h = 300 * level
    rrect(ctx, -96, -14 - h, 192, h, 30)
    fill_stroke(ctx, liquid, None)
    rrect(ctx, -40, -420, 80, 100, 14)
    fill_stroke(ctx, glass, ink, 8)
    rrect(ctx, -34, -470, 68, 60, 10)
    fill_stroke(ctx, "#a47148", ink, 7)
    rrect(ctx, -80, -230, 160, 110, 10)
    fill_stroke(ctx, "#f8f9fa", ink, 6)
    if label:
        text(ctx, label, 0, -175, 46, "#111111")
    line(ctx, [(-80, -300), (-80, -250)], "#ffffff", 10, alpha=0.6)
    ctx.restore()


def shot(ctx, x, y, s, ink="#111111", fill="#ffd8a8", rot=0.0):
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(rot)
    ctx.scale(s, s)
    poly(ctx, [(-60, -150), (60, -150), (45, 0), (-45, 0)], "#e3f2fd", ink, 7, alpha=0.95)
    poly(ctx, [(-52, -110), (52, -110), (42, -10), (-42, -10)], fill, None)
    ctx.restore()


def suitcase(ctx, x, y, s, ink="#111111", color="#6f4518", open_=0.0):
    """Briefcase; open_ 0..1 lifts the lid and shows cash."""
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    rrect(ctx, -40, -150, 80, 40, 14)
    fill_stroke(ctx, None, ink, 12)
    if open_ > 0:
        for k in range(4):
            rrect(ctx, -130 + k * 8, -110 - k * 18 * open_, 260, 40, 6)
            fill_stroke(ctx, "#5fb36b", "#1f3d24", 5)
    rrect(ctx, -150, -120, 300, 190, 18)
    fill_stroke(ctx, color, ink, 9)
    rrect(ctx, -150, -120 - 60 * open_, 300, 30, 10)
    fill_stroke(ctx, shade(color, 0.8), ink, 7)
    rrect(ctx, -20, -40, 40, 30, 6)
    fill_stroke(ctx, "#ffd166", ink, 5)
    ctx.restore()


def agave(ctx, x, y, s, ink="#111111", sway=0.0):
    for k in range(7):
        a = -math.pi / 2 + (k - 3) * 0.32 + sway * 0.05
        tip = (x + 260 * s * math.cos(a), y + 260 * s * math.sin(a))
        nrm = (math.cos(a + math.pi / 2) * 34 * s, math.sin(a + math.pi / 2) * 34 * s)
        poly(ctx, [(x - nrm[0], y - nrm[1]), tip, (x + nrm[0], y + nrm[1])], "#52b788", ink, 6)


def c0(ctx, lt, d):
    classroom(ctx, lt)
    chalk_text(ctx, "GEORGE CLOONEY", 540, 270, 110, prog(lt, 0.0, 0.5), T["chalk"])
    # a chalk bottle on the left
    pb = prog(lt, 0.5, 0.5)
    chalk_line(ctx, [(220, 940), (220, 640), (260, 600), (260, 520), (320, 520), (320, 600), (360, 640),
                     (360, 940), (220, 940)], pb, T["chalk"], 9)
    chalk_text(ctx, "PARTY", 290, 790, 50, prog(lt, 0.9, 0.3), T["pink"], rot=-0.1)
    chalk_text(ctx, "$1", 500, 600, 230, prog(lt, 1.2, 0.3), T["yellow"])
    chalk_text(ctx, "BILLION", 790, 650, 110, prog(lt, 1.5, 0.3), T["yellow"], rot=-0.05)
    chalk_line(ctx, [(460, 760), (920, 760)], prog(lt, 1.8, 0.3), T["yellow"], 10)
    chalk_text(ctx, "SOLD!", 690, 890, 130, prog(lt, 2.1, 0.3), T["pink"], rot=0.05)
    prof_on(ctx, lt, [(0, (540, 280)), (0.6, (290, 760)), (1.3, (600, 600)), (2.2, (690, 890))],
            brow=0.9 * prog(lt, 1.2, 0.3), impact_at=1.4)


def c1(ctx, lt, d, ink="#111111"):
    bg(ctx, "#ff9e00", "#ff4d6d")
    circle(ctx, 540, 820, 240 + 10 * math.sin(lt * 2), "#ffd166", alpha=0.9)
    rrect(ctx, -20, 930, 1120, 600, 0)
    fill_stroke(ctx, "#0096c7")
    for k in range(4):
        line(ctx, [(100 + k * 250 + 30 * math.sin(lt * 3 + k), 1000 + k * 30),
                   (240 + k * 250 + 30 * math.sin(lt * 3 + k), 1000 + k * 30)], "#ffffff", 8, alpha=0.6)
    rrect(ctx, -20, 1280, 1120, 260, 0)
    fill_stroke(ctx, "#f4d58d", ink, 8)
    agave(ctx, 130, 1300, 0.9, ink, math.sin(lt * 2))
    clink = math.sin(math.pi * prog(lt, 0.9, 0.5))
    for k, (px, jc) in enumerate(((300, "#3a86ff"), (540, "#ffffff"), (780, "#8338ec"))):
        pp = back(prog(lt, 0.1 + k * 0.2, 0.35))
        person(ctx, px, 1460, 0.95 * pp + 0.01, jacket=jc, ink=ink, arm_l=1.8 if k == 2 else 0.0,
               arm_r=1.8 if k < 2 else 0.0, bob=6 * math.sin(lt * 5 + k))
    for k, sx in enumerate((410 + 40 * clink, 670 - 40 * clink)):
        shot(ctx, sx, 890 - 40 * clink, 0.7 * back(prog(lt, 0.6, 0.3)) + 0.01, ink)
    if clink > 0.5:
        burst(ctx, 540, 820, 90 * clink, "#ffffff", ink, 10, lt)
    text(ctx, "JUST FOR FRIENDS", 540, 300, 105 * back(prog(lt, 0.2, 0.35)), "#ffffff", ink=ink, ow=14, rot=-0.03)


def c2(ctx, lt, d, ink="#111111"):
    bg(ctx, "#1b263b", "#415a77")
    halftone(ctx, "#ffffff", 0.06)
    # left: a shot with flames, crossed out
    fx = prog(lt, 0.0, 0.3)
    shot(ctx, 290, 920, 1.5 * back(fx) + 0.01, ink)
    for k in range(5):
        fh = (80 + 40 * math.sin(lt * 12 + k)) * fx
        poly(ctx, [(220 + k * 35, 690), (238 + k * 35, 690 - fh), (256 + k * 35, 690)], "#ff6d00", ink, 5)
    text(ctx, "BURN", 290, 420, 110 * back(prog(lt, 0.1, 0.3)), "#ff6d00", ink=ink, ow=12)
    xp = prog(lt, 0.6, 0.2)
    line(ctx, partial([(150, 330), (430, 980)], xp)[0], "#e63946", 24)
    line(ctx, partial([(430, 330), (150, 980)], prog(lt, 0.75, 0.2))[0], "#e63946", 24)
    # right: their own smooth bottle rises
    bp = back(prog(lt, 1.1, 0.45))
    rays(ctx, 790, 800, "#ffd166", 14, lt * 0.8, 0.2 * bp)
    bottle(ctx, 790, 1260 + 60 * (1 - bp), 1.25 * bp + 0.01, ink, level=0.8, rot=0.04 * math.sin(lt * 3))
    stamp(ctx, "OUR OWN", 790, 420, prog(lt, 1.5, 0.3), color="#06d6a0", rot=0.08, size=105)


def c3(ctx, lt, d):
    classroom(ctx, lt)
    chalk_text(ctx, "ORDERS:", 300, 270, 100, prog(lt, 0.0, 0.4), T["chalk"])
    # chalk bottles pile up, row after row
    n = int(15 * ease_out(prog(lt, 0.3, 1.8)))
    for i in range(n):
        r, c = divmod(i, 5)
        bx, by = 150 + c * 75, 900 - r * 150
        chalk_line(ctx, [(bx, by), (bx, by - 90), (bx + 15, by - 110), (bx + 15, by - 135), (bx + 35, by - 135),
                         (bx + 35, by - 110), (bx + 50, by - 90), (bx + 50, by), (bx, by)], 1.0, T["chalk"], 6)
    chalk_text(ctx, "MORE!", 760, 380, 110, prog(lt, 0.9, 0.3), T["yellow"], rot=0.06)
    chalk_text(ctx, "GET A", 760, 640, 110, prog(lt, 2.0, 0.3), T["pink"])
    chalk_text(ctx, "LICENSE", 760, 790, 120, prog(lt, 2.3, 0.3), T["pink"])
    chalk_circle(ctx, 770, 720, 195, 160, prog(lt, 2.7, 0.5), T["yellow"], 10)
    prof_on(ctx, lt, [(0, (300, 280)), (0.6, (400, 750)), (1.2, (760, 390)), (2.3, (760, 760))],
            brow=1.0 * prog(lt, 2.0, 0.3), impact_at=2.4)


def c4(ctx, lt, d, ink="#111111"):
    bg(ctx, "#d8f3dc", "#74c69d")
    rays(ctx, 540, 820, "#ffffff", 20, -lt * 0.6, 0.25)
    hp = back(prog(lt, 0.0, 0.4))
    ctx.save()
    ctx.translate(540, 1250)
    ctx.scale(hp + 0.01, hp + 0.01)
    rrect(ctx, -300, -360, 600, 420, 16)
    fill_stroke(ctx, "#fefae0", ink, 10)
    poly(ctx, [(-350, -350), (0, -600), (350, -350)], "#bc6c25", ink, 10)
    rrect(ctx, -70, -180, 140, 240, 10)
    fill_stroke(ctx, "#6f4518", ink, 8)
    for sx in (-200, 200):
        rrect(ctx, sx - 60, -290, 120, 110, 8)
        fill_stroke(ctx, "#ffd166", ink, 7)
    ctx.restore()
    text(ctx, "CASA +", 540, 250, 120 * back(prog(lt, 0.5, 0.3)), "#ffffff", ink=ink, ow=14)
    text(ctx, "AMIGOS", 540, 390, 120 * back(prog(lt, 1.0, 0.3)), "#ffffff", ink=ink, ow=14)
    stamp(ctx, "HOUSE OF FRIENDS", 540, 540, prog(lt, 1.6, 0.3), color="#e76f51", rot=-0.05, size=90)
    for k, px in enumerate((300, 780)):
        if prog(lt, 2.0 + k * 0.2, 0.3) > 0:
            bottle(ctx, px, 1430, 0.55 * back(prog(lt, 2.0 + k * 0.2, 0.3)), ink, level=0.7)


def c5(ctx, lt, d):
    classroom(ctx, lt)
    chalk_text(ctx, "DIAGEO PAYS", 540, 270, 110, prog(lt, 0.0, 0.5), T["chalk"])
    chalk_text(ctx, "$700M", 380, 450, 150, prog(lt, 0.6, 0.3), T["yellow"])
    chalk_text(ctx, "NOW", 750, 460, 80, prog(lt, 0.9, 0.3), T["chalk"], rot=0.06)
    chalk_text(ctx, "+ $300M", 540, 610, 140, prog(lt, 2.1, 0.3), T["pink"])
    chalk_text(ctx, "IF SALES GROW", 540, 715, 60, prog(lt, 2.6, 0.4), T["chalk"])
    chalk_line(ctx, [(170, 790), (910, 790)], prog(lt, 3.2, 0.3), T["chalk"], 10)
    v = 7e8 + 3e8 * ease_out(prog(lt, 3.3, 0.9))
    chalk_text(ctx, money(v, "$"), 540, 900, 140, prog(lt, 3.3, 0.2), T["yellow"])
    prof_on(ctx, lt, [(0, (540, 280)), (0.7, (380, 450)), (2.1, (540, 620)), (3.4, (540, 900))],
            brow=0.3 + 0.7 * prog(lt, 3.3, 0.3), impact_at=0.8)


def c6(ctx, lt, d, ink="#111111"):
    bg(ctx, "#03045e", "#240046")
    halftone(ctx, "#ffffff", 0.05)
    # calendar pages flying backwards
    for k in range(5):
        a = prog(lt, 0.1 + k * 0.25, 0.5)
        if a <= 0:
            continue
        x = lerp(540, 540 + (k - 2) * 260, ease_out(a))
        y = lerp(800, 380 + 60 * (k % 2), ease_out(a))
        ctx.save()
        ctx.translate(x, y)
        ctx.rotate((k - 2) * 0.25 * a)
        rrect(ctx, -90, -90, 180, 180, 14)
        fill_stroke(ctx, "#f8f9fa", ink, 7, alpha=1 - 0.5 * a)
        rrect(ctx, -90, -90, 180, 45, 10)
        fill_stroke(ctx, "#e63946", ink, 6, alpha=1 - 0.5 * a)
        text(ctx, str(2017 - k), 0, 25, 52, "#111111", alpha=1 - 0.5 * a)
        ctx.restore()
    sp = back(prog(lt, 0.8, 0.4))
    silhouette(ctx, 540, 1460, 1.2 * sp + 0.01, color="#000000")
    qp = back(prog(lt, 1.4, 0.35))
    text(ctx, "?", 540 + 8 * math.sin(lt * 9), 760, 260 * qp, "#ffd60a", ink=ink, ow=16)
    text(ctx, "YEARS BEFORE...", 540, 1050, 95 * back(prog(lt, 0.3, 0.3)), "#ffffff", ink=ink, ow=12)


def c7(ctx, lt, d, ink="#111111"):
    bg(ctx, "#2d6a4f", "#081c15")
    rays(ctx, 540, 700, "#95d5b2", 18, lt * 0.9, 0.18)
    for i in range(14):
        r, c = divmod(i, 4)
        x, y = 175 + c * 245, 470 + r * 230
        if r == 3:
            x += 245
        a = back(prog(lt, 0.15 + i * 0.09, 0.3))
        if a > 0:
            suitcase(ctx, x, y, 0.62 * a + 0.01, ink, color=("#6f4518", "#343a40", "#9c6644")[i % 3],
                     open_=prog(lt, 1.7 + i * 0.03, 0.3))
    v = 1e6 * min(14, int(lt / 0.09 + 1)) if lt > 0.15 else 0
    text(ctx, money(v, "$"), 540, 260, 120, "#ffd60a", ink=ink, ow=14)
    if prog(lt, 1.8, 0.1) > 0:
        particles(ctx, lt, 16, 9, lambda c_, x_, y_, a_, r_: bill(c_, x_, y_, a_, r_, 0.9),
                  area=(0, 0, W, 1450), speed=(250, 450))
    stamp(ctx, "IN CASH", 540, 1360, prog(lt, 2.6, 0.3), color="#e63946", rot=-0.07, size=120)


def c8(ctx, lt, d):
    classroom(ctx, lt)
    chalk_text(ctx, "WHY?", 300, 280, 130, prog(lt, 0.0, 0.3), T["yellow"])
    chalk_text(ctx, "HE WAS BROKE.", 560, 450, 100, prog(lt, 0.4, 0.5), T["chalk"])
    chalk_text(ctx, "THEY HELPED.", 560, 590, 100, prog(lt, 1.0, 0.5), T["pink"])
    # back to the bottle from line 1, with a question mark
    pb = prog(lt, 1.5, 0.5)
    chalk_line(ctx, [(220, 980), (220, 800), (250, 770), (250, 710), (300, 710), (300, 770), (330, 800),
                     (330, 980), (220, 980)], pb, T["chalk"], 9)
    chalk_text(ctx, "?", 500, 880, 200, prog(lt, 1.9, 0.3), T["yellow"])
    chalk_text(ctx, "$1B", 760, 880, 140, prog(lt, 2.2, 0.3), T["yellow"], rot=-0.05)
    prof_on(ctx, lt, [(0, (300, 290)), (0.5, (560, 450)), (1.1, (560, 590)), (1.6, (280, 860)), (2.2, (720, 880))],
            brow=0.6 * prog(lt, 1.9, 0.3), impact_at=2.3)


SCENES = [c0, cut(c1, 0.6), cut(c2, -0.3, 3), c3, cut(c4, 0.7), c5, cut(c6, -0.2, 2), cut(c7, 1.0, 6), c8]
TRANS = ["zoom", "stripes", "page", "iris", "whip", "glitch", "flash", "spin"]
