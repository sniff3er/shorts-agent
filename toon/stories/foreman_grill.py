"""George Foreman / the grill: scenes for the Prof. Ledger Short. See toon/README.md."""
from kit import *  # noqa: F401,F403

HOOK = ("$137,000,000", "FROM A GRILL")


def grill(ctx, x, y, s, ink="#111111", body="#e9ecef", lid=0.0, glow=0.0):
    """A small two-plate countertop grill (no brand). lid 0 closed .. 1 open."""
    rrect(ctx, x - 230 * s, y - 70 * s, 460 * s, 120 * s, 30 * s)
    fill_stroke(ctx, body, ink, 9)
    for k in range(5):
        line(ctx, [(x - 170 * s + k * 85 * s, y - 40 * s), (x - 190 * s + k * 85 * s, y + 30 * s)], "#495057", 7)
    rrect(ctx, x - 200 * s, y + 50 * s, 40 * s, 30 * s, 6)
    fill_stroke(ctx, "#343a40", ink, 6)
    rrect(ctx, x + 160 * s, y + 50 * s, 40 * s, 30 * s, 6)
    fill_stroke(ctx, "#343a40", ink, 6)
    if glow > 0:
        ellipse(ctx, x, y - 70 * s, 200 * s, 40 * s, "#ff8800", alpha=0.5 * glow)
    ctx.save()
    ctx.translate(x - 230 * s, y - 70 * s)
    ctx.rotate(-1.1 * lid)
    rrect(ctx, 0, -110 * s, 460 * s, 110 * s, 40 * s)
    fill_stroke(ctx, "#d00000", ink, 9)
    rrect(ctx, 300 * s, -60 * s, 200 * s, 30 * s, 12 * s)
    fill_stroke(ctx, "#343a40", ink, 6)
    ctx.restore()


def glove(ctx, x, y, s, rot=0.0, color="#d62828", ink="#111111"):
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(rot)
    ellipse(ctx, 0, 0, 120 * s, 100 * s, color, ink, 9)
    ellipse(ctx, -70 * s, 40 * s, 50 * s, 40 * s, color, ink, 8)
    rrect(ctx, -60 * s, 80 * s, 120 * s, 70 * s, 14 * s)
    fill_stroke(ctx, "#ffffff", ink, 8)
    ellipse(ctx, 30 * s, -40 * s, 40 * s, 20 * s, "#ffffff", alpha=0.35, rot=-0.4)
    ctx.restore()


def belt(ctx, x, y, s, ink="#111111"):
    rrect(ctx, x - 380 * s, y - 60 * s, 760 * s, 120 * s, 40 * s)
    fill_stroke(ctx, "#1d1d1d", ink, 9)
    ellipse(ctx, x, y, 170 * s, 140 * s, "#ffd60a", ink, 10)
    ellipse(ctx, x, y, 110 * s, 90 * s, "#ffea00", ink, 7)
    text(ctx, "CHAMP", x, y + 6 * s, 54 * s, "#111111")
    for sx in (-1, 1):
        circle(ctx, x + sx * 260 * s, y, 40 * s, "#ffd60a", ink, 7)


def f0(ctx, lt, d):
    classroom(ctx, lt)
    chalk_text(ctx, "GEORGE", 300, 280, 120, prog(lt, 0.0, 0.4), T["chalk"])
    chalk_text(ctx, "FOREMAN", 340, 420, 120, prog(lt, 0.3, 0.4), T["chalk"])
    # grill doodle top-right
    gp = prog(lt, 0.6, 0.7)
    chalk_line(ctx, [(660, 400), (940, 400), (940, 460), (660, 460), (660, 400)], gp, T["pink"], 10)
    chalk_line(ctx, [(660, 400), (700, 300), (900, 300), (940, 400)], prog(lt, 0.9, 0.4), T["pink"], 10)
    for k in range(3):
        chalk_line(ctx, [(720 + k * 70, 270), (735 + k * 70, 230), (720 + k * 70, 190)], prog(lt, 1.1 + k * 0.1, 0.3),
                   T["chalk"], 6)
    chalk_text(ctx, "$137", 400, 700, 250, prog(lt, 1.4, 0.4), T["yellow"])
    chalk_text(ctx, "MILLION", 780, 720, 110, prog(lt, 1.7, 0.4), T["yellow"], rot=-0.05)
    chalk_line(ctx, [(170, 870), (900, 870)], prog(lt, 2.1, 0.3), T["pink"], 12)
    prof_on(ctx, lt, [(0, (300, 300)), (0.7, (800, 400)), (1.5, (400, 700)), (2.2, (780, 720))],
            brow=1.0 * prog(lt, 1.4, 0.3), impact_at=1.6)


def f1(ctx, lt, d, ink="#111111"):
    bg(ctx, "#fff1e6", "#e8a87c")
    rays(ctx, W / 2, 300, "#ffffff", 14, lt * 0.3, 0.25)
    # tall window light
    for k, x in enumerate((140, 940)):
        rrect(ctx, x - 70, 200, 140, 420, 70)
        fill_stroke(ctx, "#bde0fe", ink, 8)
    # pulpit + faceless preacher
    pp = back(prog(lt, 0.05, 0.45))
    person(ctx, 540, lerp(1700, 1240, pp), 0.9, jacket="#3a0ca3", ink=ink,
           arm_l=-0.9 + 0.5 * math.sin(lt * 4), arm_r=-0.5 - 0.4 * math.sin(lt * 4 + 1))
    poly(ctx, [(360, 1060), (720, 1060), (680, 1460), (400, 1460)], "#8d5524", ink, 10)
    rrect(ctx, 340, 1030, 400, 50, 12)
    fill_stroke(ctx, "#6f4518", ink, 8)
    # gloves hung on a nail, swinging
    line(ctx, [(820, 700), (820, 760)], "#495057", 6)
    sw = 0.25 * math.sin(lt * 3) * (1 - prog(lt, 1.5, 1.0))
    glove(ctx, 790 + 60 * math.sin(sw), 860, 0.6, rot=sw + 0.2)
    glove(ctx, 870 + 60 * math.sin(sw), 880, 0.6, rot=sw - 0.2, color="#c1121f")
    stamp(ctx, "RETIRED", 300, 640, prog(lt, 1.0, 0.35), color="#e63946", rot=-0.12, size=100)
    text(ctx, "PREACHER", 540, 330, 110 * back(prog(lt, 0.5, 0.35)), "#ffffff", ink=ink, ow=12)


def f2(ctx, lt, d):
    classroom(ctx, lt)
    rrect(ctx, 140, 250, 400, 300, 8)
    fill_stroke(ctx, None, T["chalk"], 7)
    chalk_line(ctx, [(120, 260), (340, 170), (560, 260)], prog(lt, 0.0, 0.4), T["chalk"], 8)
    chalk_text(ctx, "YOUTH", 340, 360, 80, prog(lt, 0.2, 0.3))
    chalk_text(ctx, "CENTER", 340, 460, 80, prog(lt, 0.4, 0.3))
    n = 99 * (1 - ease_io(prog(lt, 0.7, 1.0)))
    chalk_text(ctx, f"${int(n)}", 770, 400, 150, prog(lt, 0.6, 0.3), T["pink"])
    chalk_line(ctx, [(660, 500), (880, 500)], prog(lt, 1.6, 0.2), T["pink"], 10)
    chalk_text(ctx, "AGE 38", 330, 760, 150, prog(lt, 2.0, 0.4), T["yellow"])
    chalk_line(ctx, [(560, 770), (760, 770), (720, 730)], prog(lt, 2.4, 0.3), T["chalk"], 10)
    chalk_line(ctx, [(760, 770), (720, 810)], prog(lt, 2.6, 0.2), T["chalk"], 10)
    chalk_text(ctx, "RING", 860, 770, 90, prog(lt, 2.6, 0.3), T["chalk"])
    prof_on(ctx, lt, [(0, (340, 400)), (0.9, (770, 400)), (2.1, (330, 760)), (2.7, (860, 770))],
            brow=-0.4 + 1.0 * prog(lt, 2.0, 0.3), impact_at=2.2)


def ring(ctx, ink="#111111"):
    poly(ctx, [(60, 1300), (1020, 1300), (1080, 1480), (0, 1480)], "#4361ee", ink, 10)
    for k, y in enumerate((980, 1080, 1180)):
        line(ctx, [(100, y), (980, y)], ("#e63946", "#ffffff", "#e63946")[k], 14)
    for x in (100, 980):
        rrect(ctx, x - 22, 900, 44, 420, 10)
        fill_stroke(ctx, "#adb5bd", ink, 8)


def f3(ctx, lt, d, ink="#111111"):
    bg(ctx, "#2b2d42", "#8d99ae")
    halftone(ctx, "#ffffff", 0.06)
    for k in range(9):
        silhouette(ctx, 60 + k * 120, 900 + 30 * (k % 2) + 8 * math.sin(lt * 9 + k), 0.45, color="#1b1b2f")
    ring(ctx, ink)
    pp = back(prog(lt, 0.0, 0.4))
    person(ctx, 540, 1300, 1.05 * pp + 0.01, jacket="#fca311", pants="#d62828", ink=ink, skin="#8d5524",
           arm_l=-1.2, arm_r=-1.2, bob=abs(math.sin(lt * 5)) * 10)
    # belly bulge
    ellipse(ctx, 540, 1300 - 230 * pp, 120 * pp + 1, 90 * pp + 1, "#fca311", ink, 8)
    for k, (x, y, r) in enumerate(((170, 280, -0.2), (910, 260, 0.15), (170, 690, 0.1), (910, 690, -0.15))):
        hp = back(prog(lt, 0.2 + k * 0.12, 0.3))
        if hp > 0:
            burst(ctx, x, y, 110 * hp, "#ffffff", ink, 10, r)
            text(ctx, "HA!", x, y + 6, 60 * hp, "#111111", rot=r)
    stamp(ctx, "A JOKE?", 540, 470, prog(lt, 0.7, 0.3), color="#ff4d6d", rot=-0.08, size=130)


def f4(ctx, lt, d, ink="#111111"):
    bg(ctx, "#ffbe0b", "#fb5607")
    rays(ctx, 560, 700, "#ffffff", 20, lt * 1.4, 0.25)
    hit = prog(lt, 0.9, 0.12)
    speed_lines(ctx, lt, 0.5 * (1 - prog(lt, 1.2, 0.8)), cx=560, cy=700)
    gx = lerp(-200, 520, ease_in(prog(lt, 0.3, 0.6)))
    if hit >= 1:
        gx = 520 + 20 * math.sin(lt * 30) * (1 - prog(lt, 1.0, 0.4))
    burst(ctx, 640, 700, 330 * back(prog(lt, 0.9, 0.3)), "#ffffff", ink, 16, lt * 0.6)
    text(ctx, "KO!", 660, 710, 200 * back(prog(lt, 0.95, 0.3)), "#e63946", ink=ink, ow=14, rot=-0.1)
    glove(ctx, gx, 720, 1.6, rot=0.1)
    bp = back(prog(lt, 1.5, 0.45))
    if bp > 0:
        belt(ctx, 540, 1230, 1.1 * bp)
    text(ctx, "AGE 45", 540, 290, 150 * back(prog(lt, 0.1, 0.35)), "#ffffff", ink=ink, ow=14)


def f5(ctx, lt, d):
    classroom(ctx, lt)
    chalk_text(ctx, "SMALL CO.", 300, 290, 100, prog(lt, 0.0, 0.4), T["chalk"])
    chalk_line(ctx, [(480, 300), (640, 340)], prog(lt, 0.4, 0.2), T["chalk"], 10)
    # drawn grill on the board, centre
    chalk_line(ctx, [(240, 680), (840, 680), (840, 790), (240, 790), (240, 680)], prog(lt, 0.4, 0.6), T["pink"], 12)
    chalk_line(ctx, [(240, 680), (300, 520), (780, 520), (840, 680)], prog(lt, 0.8, 0.5), T["pink"], 12)
    for k in range(6):
        chalk_line(ctx, [(300 + k * 95, 700), (285 + k * 95, 770)], prog(lt, 1.1 + k * 0.06, 0.15), T["chalk"], 6)
    chalk_text(ctx, "A GRILL?", 760, 400, 110, prog(lt, 0.9, 0.4), T["yellow"], rot=0.05)
    for k in range(3):
        a = prog(lt, 1.3 + k * 0.12, 0.2)
        chalk_text(ctx, "?", 300 + k * 230, 920 + 15 * math.sin(lt * 4 + k), 110, a, T["chalk"])
    prof_on(ctx, lt, [(0, (300, 290)), (0.7, (540, 650)), (1.0, (760, 400)), (1.5, (530, 920))], brow=0.5)


def f6(ctx, lt, d, ink="#111111"):
    bg(ctx, "#d8f3dc", "#52b788")
    particles(ctx, lt, 12, 4, lambda c, x, y, a, r: coin(c, x, y, 34, flip=math.sin(a * 3), label="$"),
              area=(0, 0, W, 1450), speed=(150, 350))
    pp = back(prog(lt, 0.0, 0.4))
    ctx.save()
    ctx.translate(540, 780)
    ctx.rotate(0.04)
    ctx.scale(max(pp, 0.01), max(pp, 0.01))
    rrect(ctx, -330, -470, 660, 900, 16)
    fill_stroke(ctx, "#fffdf2", ink, 10)
    text(ctx, "THE DEAL", 0, -380, 90, "#111111")
    # pie: 40% wedge
    cx, cy, r = 0, -60, 220
    circle(ctx, cx, cy, r, "#e9ecef", ink, 8)
    a1 = -math.pi / 2 + 2 * math.pi * 0.4 * ease_out(prog(lt, 0.5, 1.0))
    ctx.move_to(cx, cy)
    ctx.arc(cx, cy, r, -math.pi / 2, a1)
    ctx.close_path()
    fill_stroke(ctx, "#ffb703", ink, 8)
    text(ctx, f"{int(40 * ease_out(prog(lt, 0.5, 1.0)))}%", cx + 90, cy - 40, 90, "#111111")
    for k in range(3):
        line(ctx, [(-240, 260 + k * 60), (240, 260 + k * 60)], "#adb5bd", 8)
    ctx.restore()
    gp = back(prog(lt, 1.4, 0.4))
    if gp > 0:
        grill(ctx, 540, 1390, 0.7 * gp, ink=ink)
    stamp(ctx, "EVERY GRILL", 540, 260, prog(lt, 1.8, 0.3), color="#2d6a4f", rot=-0.05, size=90)


def f7(ctx, lt, d):
    classroom(ctx, lt)
    n = 100e6 * ease_out(prog(lt, 0.1, 1.3))
    chalk_text(ctx, f"{int(n):,}", 520, 330, 150, prog(lt, 0.0, 0.3), T["yellow"])
    chalk_text(ctx, "GRILLS SOLD", 520, 480, 100, prog(lt, 0.6, 0.4), T["chalk"])
    chalk_text(ctx, "GRILL", 260, 760, 140, prog(lt, 1.6, 0.4), T["pink"])
    chalk_text(ctx, ">", 520, 760, 170, prog(lt, 2.0, 0.2), T["yellow"])
    chalk_text(ctx, "BOXING", 780, 760, 130, prog(lt, 2.1, 0.4), T["chalk"])
    chalk_circle(ctx, 260, 760, 180, 100, prog(lt, 2.5, 0.5), T["yellow"], 10)
    prof_on(ctx, lt, [(0, (520, 330)), (0.9, (520, 480)), (1.7, (260, 760)), (2.2, (780, 760))],
            brow=0.3 + 0.7 * prog(lt, 2.0, 0.3), impact_at=2.05)


def f8(ctx, lt, d, ink="#111111"):
    bg(ctx, "#03071e", "#370617")
    rays(ctx, W / 2, 760, "#ffba08", 18, -lt * 0.9, 0.18 * prog(lt, 0.2, 0.5))
    # name sign rises, gets sold
    sp = back(prog(lt, 0.0, 0.45))
    rrect(ctx, 540 - 380 * sp, 360 - 110 * sp, 760 * sp, 220 * sp, 24)
    fill_stroke(ctx, "#ffffff", ink, 10)
    text(ctx, "FOREMAN", 540, 368, 140 * sp, "#d00000")
    stamp(ctx, "SOLD FOREVER", 560, 560, prog(lt, 0.9, 0.3), color="#ffba08", rot=0.07, size=90)
    grill(ctx, 540, 1020, 1.0, ink=ink, lid=0.25 + 0.08 * math.sin(lt * 3), glow=prog(lt, 0.4, 0.4))
    # price tag with a spinning question mark
    tp = back(prog(lt, 1.5, 0.4))
    if tp > 0:
        ctx.save()
        ctx.translate(540, 1300)
        ctx.rotate(0.06 * math.sin(lt * 4))
        poly(ctx, [(-260 * tp, 0), (-170 * tp, -100 * tp), (260 * tp, -100 * tp), (260 * tp, 100 * tp), (-170 * tp, 100 * tp)],
             "#fff3b0", ink, 9)
        circle(ctx, -175 * tp, 0, 18 * tp, "#ffffff", ink, 5)
        text(ctx, "$ ?", 50 * tp, 8 * tp, 140 * tp, "#111111")
        ctx.restore()


SCENES = [f0, cut(f1, 0.2), f2, cut(f3, -0.6, 3), cut(f4, 1.0, 6), f5, cut(f6, 0.6), f7, cut(f8, 0.9, 3)]
TRANS = ["page", "spin", "zoom", "flash", "stripes", "whip", "iris", "glitch"]
