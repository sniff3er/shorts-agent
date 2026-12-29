"""Kim Basinger buys Braselton, Georgia ($20M, 1989) and loses it: scenes for the Prof. Ledger Short.
See toon/README.md."""
from kit import *  # noqa: F401,F403

HOOK = ("$20,000,000", "FOR A TOWN")


def house(ctx, x, y, s, ink="#111111", wall="#fefae0", roof="#e76f51"):
    rrect(ctx, x - 60 * s, y - 90 * s, 120 * s, 90 * s, 6 * s)
    fill_stroke(ctx, wall, ink, 6)
    poly(ctx, [(x - 75 * s, y - 85 * s), (x, y - 150 * s), (x + 75 * s, y - 85 * s)], roof, ink, 6)
    rrect(ctx, x - 16 * s, y - 50 * s, 32 * s, 50 * s, 4 * s)
    fill_stroke(ctx, "#6f4518", ink, 4)


def water_tower(ctx, x, y, s, ink="#111111", label="TOWN"):
    for dx in (-60, 60):
        line(ctx, [(x + dx * s, y), (x + dx * 0.6 * s, y - 300 * s)], ink, 10 * s)
    line(ctx, [(x - 55 * s, y - 120 * s), (x + 55 * s, y - 200 * s)], ink, 6 * s)
    line(ctx, [(x + 55 * s, y - 120 * s), (x - 55 * s, y - 200 * s)], ink, 6 * s)
    rrect(ctx, x - 110 * s, y - 470 * s, 220 * s, 180 * s, 60 * s)
    fill_stroke(ctx, "#a8dadc", ink, 8)
    poly(ctx, [(x - 115 * s, y - 440 * s), (x, y - 530 * s), (x + 115 * s, y - 440 * s)], "#457b9d", ink, 8)
    text(ctx, label, x, y - 375 * s, 32 * s, "#1d3557")


def reel(ctx, x, y, r, rot, ink="#111111"):
    circle(ctx, x, y, r, "#343a40", ink, 8)
    for k in range(5):
        a = rot + k * 2 * math.pi / 5
        circle(ctx, x + 0.55 * r * math.cos(a), y + 0.55 * r * math.sin(a), 0.22 * r, "#adb5bd", ink, 5)
    circle(ctx, x, y, 0.12 * r, "#adb5bd", ink, 5)


def clapper(ctx, x, y, s, open_=0.0, ink="#111111", rot=0.0):
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(rot)
    ctx.scale(s, s)
    rrect(ctx, -170, -40, 340, 220, 10)
    fill_stroke(ctx, "#212529", ink, 8)
    for k in range(3):
        line(ctx, [(-140, 30 + k * 50), (140, 30 + k * 50)], "#f8f9fa", 5, alpha=0.7)
    ctx.save()
    ctx.translate(-170, -40)
    ctx.rotate(-0.6 * open_)
    rrect(ctx, 0, -60, 340, 60, 8)
    fill_stroke(ctx, "#f8f9fa", ink, 8)
    for k in range(4):
        poly(ctx, [(20 + k * 85, -60), (60 + k * 85, -60), (30 + k * 85, 0), (-10 + k * 85, 0)], "#212529", None)
    ctx.restore()
    ctx.restore()


def gavel(ctx, x, y, s, swing=0.0, ink="#111111"):
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(-0.9 + 0.9 * swing)
    ctx.scale(s, s)
    rrect(ctx, -20, -20, 300, 40, 14)
    fill_stroke(ctx, "#9c6644", ink, 8)
    rrect(ctx, 250, -80, 90, 160, 20)
    fill_stroke(ctx, "#7f5539", ink, 9)
    ctx.restore()


def sold_sign(ctx, x, y, s, p, label, ink="#111111", color="#e63946"):
    if p <= 0:
        return
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(0.12 * math.sin(p * 12) * (1 - p))
    ctx.scale(s * back(p) + 0.01, s * back(p) + 0.01)
    line(ctx, [(0, 0), (0, -260)], "#6f4518", 18)
    rrect(ctx, -190, -420, 380, 170, 14)
    fill_stroke(ctx, "#ffffff", ink, 9)
    text(ctx, label, 0, -335, 90, color)
    ctx.restore()


# ---------- scenes ----------
def k0(ctx, lt, d):
    classroom(ctx, lt)
    chalk_text(ctx, "KIM BASINGER", 540, 270, 115, prog(lt, 0.0, 0.5), T["chalk"])
    chalk_text(ctx, "BOUGHT A", 540, 400, 80, prog(lt, 0.5, 0.3), T["chalk"])
    chalk_text(ctx, "WHOLE TOWN", 540, 510, 100, prog(lt, 0.8, 0.4), T["pink"], rot=-0.04)
    # chalk skyline of a little town
    pts = [(170 + 0, 760), (230, 760), (230, 680), (270, 640), (310, 680), (310, 760), (380, 760), (380, 600),
           (440, 600), (440, 760), (500, 760), (500, 700), (560, 650), (620, 700), (620, 760), (700, 760)]
    chalk_line(ctx, [(x + 110, y + 40) for x, y in pts], prog(lt, 1.0, 0.8), T["chalk"], 8)
    v = 2e7 * ease_out(prog(lt, 1.6, 1.0))
    chalk_text(ctx, money(v, "$"), 540, 920, 140, prog(lt, 1.6, 0.15), T["yellow"])
    chalk_line(ctx, [(200, 1000), (880, 1000)], prog(lt, 2.6, 0.3), T["yellow"], 10)
    prof_on(ctx, lt, [(0, (540, 280)), (0.8, (540, 510)), (1.3, (540, 730)), (1.9, (540, 920))],
            brow=0.9 * prog(lt, 1.8, 0.4), impact_at=2.7)


def k1(ctx, lt, d, ink="#111111"):
    bg(ctx, "#8ecae6", "#caf0f8")
    circle(ctx, 180, 300, 90, "#ffd166", alpha=0.95)
    rays(ctx, 180, 300, "#ffffff", 12, lt * 0.3, 0.12)
    rrect(ctx, -20, 900, 1120, 640, 0)
    fill_stroke(ctx, "#95d5b2")
    # fence of acres drawn across the field
    fp = ease_out(prog(lt, 0.2, 1.4))
    line(ctx, partial([(80, 1450), (80, 960), (1000, 960), (1000, 1450)], fp)[0], "#6f4518", 10, dash=[30, 18])
    water_tower(ctx, 910, 1000, 0.8 * back(prog(lt, 0.0, 0.4)) + 0.01, ink, "BRASELTON")
    spots = [(200, 1100), (360, 1080), (520, 1110), (240, 1300), (420, 1290), (600, 1300), (760, 1280), (900, 1310)]
    for i, (hx, hy) in enumerate(spots):
        hp = back(prog(lt, 0.3 + i * 0.12, 0.25))
        if hp > 0:
            house(ctx, hx, hy, 0.9 * hp + 0.01, ink, roof=("#e76f51", "#3a86ff", "#8338ec")[i % 3])
    text(ctx, "1,700 ACRES", 470, 560, 120, "#ffffff", ink=ink, ow=14, scale=back(prog(lt, 1.0, 0.35)))
    text(ctx, "GEORGIA", 400, 700, 80, "#ffd60a", ink=ink, ow=10, scale=back(prog(lt, 0.4, 0.3)))
    stamp(ctx, "PAID $20M", 540, 330, prog(lt, 2.0, 0.3), color="#2d6a4f", rot=0.06, size=90)


def k2(ctx, lt, d):
    classroom(ctx, lt)
    chalk_text(ctx, "THE DREAM", 540, 270, 120, prog(lt, 0.0, 0.4), T["yellow"])
    # chalk studio hangar
    chalk_line(ctx, [(160, 760), (160, 560), (290, 470), (420, 560), (420, 760), (160, 760)],
               prog(lt, 0.3, 0.6), T["chalk"], 9)
    chalk_text(ctx, "STUDIOS", 290, 840, 80, prog(lt, 0.6, 0.4), T["chalk"])
    # chalk star + film strip for the festival
    sp = prog(lt, 1.2, 0.6)
    star = [(760 + 130 * math.cos(-math.pi / 2 + k * 4 * math.pi / 5), 610 + 130 * math.sin(-math.pi / 2 + k * 4 * math.pi / 5))
            for k in range(6)]
    chalk_line(ctx, star, sp, T["pink"], 9)
    chalk_text(ctx, "FESTIVAL", 760, 840, 80, prog(lt, 1.5, 0.4), T["chalk"])
    chalk_text(ctx, "+", 540, 620, 120, prog(lt, 1.0, 0.2), T["yellow"])
    prof_on(ctx, lt, [(0, (540, 280)), (0.5, (290, 620)), (1.3, (760, 610)), (2.0, (760, 840))],
            brow=0.7 * prog(lt, 0.4, 0.3))


def k3(ctx, lt, d, ink="#111111"):
    bg(ctx, "#14213d", "#3d405b")
    halftone(ctx, "#ffffff", 0.05)
    rays(ctx, 540, 700, "#fca311", 16, lt * 0.6, 0.12)
    reel(ctx, 330, 560, 150, lt * 2.5, ink)
    reel(ctx, 750, 560, 150, lt * 2.5 + 1, ink)
    line(ctx, [(330, 410), (750, 410)], "#6c757d", 14)
    cp = prog(lt, 0.4, 0.4)
    clapper(ctx, 540, 1040, 1.4 * back(cp) + 0.01, open_=abs(math.sin(lt * 3)) * (1 - prog(lt, 2.0, 0.2)), ink=ink)
    text(ctx, "BOXING HELENA", 540, 230, 105, "#ffffff", ink=ink, ow=14, scale=back(prog(lt, 1.0, 0.35)))
    # she walks away: faceless figure leaves to the left
    wx = lerp(820, -150, ease_in(prog(lt, 1.6, 1.4)))
    person(ctx, wx, 1460, 0.7, jacket="#e63946", hair="#f1d38a", ink=ink, bob=8 * abs(math.sin(lt * 8)))
    stamp(ctx, "SHE'S OUT", 600, 1340, prog(lt, 2.2, 0.3), color="#ffd60a", rot=-0.08, size=90)


def k4(ctx, lt, d, ink="#111111"):
    bg(ctx, "#f4f1de", "#e0e1dd")
    halftone(ctx, "#000000", 0.05)
    bank(ctx, 540, 1180, 1.25 * ease_out(prog(lt, 0.0, 0.4)) + 0.01, ink, name="COURT")
    for i in range(10):
        pp = prog(lt, 0.6 + i * 0.08, 1.2)
        if pp > 0:
            paper(ctx, 120 + (i * 97) % 860, lerp(-100, 1350, pp), lt * 2 + i, random.Random(i), 0.8)
    text(ctx, "SUED!", 540, 300, 170, "#e63946", ink=ink, ow=16, scale=back(prog(lt, 0.3, 0.3)))
    bp = back(prog(lt, 1.6, 0.35))
    if bp > 0:
        ctx.save()
        ctx.translate(540, 1400)
        ctx.scale(bp, bp)
        rrect(ctx, -330, -70, 660, 140, 30)
        fill_stroke(ctx, "#ffffff", ink, 9)
        text(ctx, "DEAL? ONLY VERBAL", 0, 4, 66, "#111111")
        ctx.restore()


def k5(ctx, lt, d):
    classroom(ctx, lt)
    chalk_text(ctx, "THE JURY:", 540, 280, 110, prog(lt, 0.0, 0.4), T["chalk"])
    chalk_text(ctx, "PAY", 540, 440, 100, prog(lt, 0.5, 0.3), T["pink"])
    v = 8.1e6 * ease_out(prog(lt, 0.8, 1.0))
    chalk_text(ctx, money(v, "$"), 540, 620, 150, prog(lt, 0.8, 0.15), T["yellow"])
    chalk_line(ctx, [(170, 720), (910, 720)], prog(lt, 1.8, 0.3), T["yellow"], 10)
    chalk_text(ctx, "for a film she never made", 540, 860, 70, prog(lt, 2.0, 0.5), T["chalk"], rot=-0.03)
    prof_on(ctx, lt, [(0, (540, 290)), (0.6, (540, 440)), (1.0, (540, 620)), (2.1, (540, 860))],
            brow=-0.6 * prog(lt, 1.0, 0.3), impact_at=1.85)


def k6(ctx, lt, d, ink="#111111"):
    bg(ctx, "#370617", "#6a040f")
    rays(ctx, 540, 650, "#9d0208", 20, -lt * 0.4, 0.2)
    sp = back(prog(lt, 0.0, 0.4))
    silhouette(ctx, 540, 1350, 1.4 * sp + 0.01, color="#000000")
    # the gold trophy shape floats above, out of reach (future award)
    tp = ease_out(prog(lt, 0.3, 0.6))
    ty = 420 + 12 * math.sin(lt * 3)
    poly(ctx, [(480, ty - 120), (600, ty - 120), (580, ty), (560, ty + 40), (520, ty + 40), (500, ty)],
         "#ffd166", ink, 7, alpha=tp)
    rrect(ctx, 495, ty + 40, 90, 40, 6)
    fill_stroke(ctx, "#ffd166", ink, 6, alpha=tp)
    text(ctx, "FUTURE OSCAR WINNER", 540, 250, 70, "#ffd60a", ink=ink, ow=10, scale=back(prog(lt, 0.2, 0.3)))
    for i in range(12):
        cp = prog(lt, 1.2 + i * 0.07, 1.0)
        if cp > 0:
            coin(ctx, 200 + (i * 71) % 700, lerp(700, 1500, ease_in(cp)), 34, lt * 3 + i, "$")
    stamp(ctx, "BANKRUPT", 540, 820, prog(lt, 1.0, 0.3), color="#ffffff", rot=-0.12, size=130)


def k7(ctx, lt, d):
    classroom(ctx, lt)
    chalk_text(ctx, "APPEAL", 540, 270, 120, prog(lt, 0.0, 0.4), T["chalk"])
    chalk_text(ctx, "$8,100,000", 540, 450, 120, prog(lt, 0.3, 0.4), T["chalk"])
    chalk_line(ctx, [(200, 470), (880, 430)], prog(lt, 0.9, 0.3), T["pink"], 14)
    chalk_text(ctx, "OVERTURNED", 540, 580, 80, prog(lt, 1.1, 0.4), T["pink"], rot=-0.05)
    chalk_text(ctx, "STILL PAID", 330, 790, 80, prog(lt, 1.9, 0.4), T["chalk"])
    chalk_text(ctx, "$3.8M", 720, 790, 140, prog(lt, 2.4, 0.3), T["yellow"])
    chalk_circle(ctx, 720, 790, 190, 100, prog(lt, 2.8, 0.4), T["yellow"], 9)
    prof_on(ctx, lt, [(0, (540, 280)), (0.4, (540, 450)), (1.2, (540, 580)), (2.0, (330, 790)), (2.5, (720, 790))],
            brow=0.5 * prog(lt, 1.0, 0.3) - 0.3 * prog(lt, 2.4, 0.3), impact_at=0.95)


def k8(ctx, lt, d, ink="#111111"):
    bg(ctx, "#6c757d", "#adb5bd")
    rrect(ctx, -20, 900, 1120, 640, 0)
    fill_stroke(ctx, "#b5c99a")
    water_tower(ctx, 920, 1000, 0.8, ink, "BRASELTON")
    for i, (hx, hy) in enumerate([(220, 1100), (420, 1090), (260, 1300), (520, 1290)]):
        house(ctx, hx, hy, 0.9, ink, wall="#dee2e6", roof="#6c757d")
    sold_sign(ctx, 760, 1450, 1.0, prog(lt, 0.5, 0.4), "SOLD", ink)
    text(ctx, "AT A LOSS", 540, 330, 130, "#e63946", ink=ink, ow=14, scale=back(prog(lt, 1.0, 0.35)))
    # rewind arrow back to the start
    rp = prog(lt, 2.0, 0.8)
    if rp > 0:
        ctx.save()
        ctx.translate(540, 620)
        ctx.rotate(-lt * 4)
        line(ctx, [(160 * math.cos(a / 10), 160 * math.sin(a / 10)) for a in range(0, 50)], "#ffffff", 16, alpha=rp)
        ctx.restore()
        text(ctx, "HOW IT BEGAN...", 470, 860, 80, "#ffd60a", ink=ink, ow=10, alpha=rp)


SCENES = [k0, cut(k1, 0.8), k2, cut(k3, -0.3, 2), cut(k4, -0.6, 4), k5, cut(k6, -0.8, 5), k7, cut(k8, 0.2)]
TRANS = ["zoom", "stripes", "whip", "page", "glitch", "iris", "flash", "spin"]
