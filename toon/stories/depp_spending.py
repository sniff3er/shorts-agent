"""Johnny Depp's spending (TMG lawsuit, 2017): scenes for the Prof. Ledger Short. See toon/README.md."""
from kit import *  # noqa: F401,F403

HOOK = ("$650,000,000", "WHERE DID IT GO?")


def palm(ctx, x, y, s, ink="#111111", sway=0.0):
    pts = [(x, y), (x + 20 * s + sway * 10, y - 160 * s), (x + 50 * s + sway * 20, y - 320 * s)]
    line(ctx, pts, "#8d5524", 26 * s, alpha=1)
    line(ctx, pts, ink, 4, alpha=0.6)
    tx, ty = pts[-1]
    for k in range(6):
        a = -math.pi + k * math.pi / 5 + sway * 0.1
        tip = (tx + 170 * s * math.cos(a), ty + 70 * s * math.sin(a) + 50 * s)
        poly(ctx, [(tx, ty - 10 * s), tip, (tx, ty + 14 * s)], "#2d6a4f", ink, 5)


def house(ctx, x, y, s, ink="#111111", wall="#fefae0", roof="#e76f51"):
    rrect(ctx, x - 60 * s, y - 90 * s, 120 * s, 90 * s, 6 * s)
    fill_stroke(ctx, wall, ink, 6)
    poly(ctx, [(x - 75 * s, y - 85 * s), (x, y - 150 * s), (x + 75 * s, y - 85 * s)], roof, ink, 6)
    rrect(ctx, x - 16 * s, y - 50 * s, 32 * s, 50 * s, 4 * s)
    fill_stroke(ctx, "#6f4518", ink, 4)


def yacht(ctx, x, y, s, ink="#111111", rock=0.0):
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(rock)
    ctx.scale(s, s)
    poly(ctx, [(-420, -60), (420, -60), (330, 70), (-360, 70)], "#ffffff", ink, 10)
    line(ctx, [(-380, 10), (380, 10)], "#023e8a", 14)
    rrect(ctx, -250, -170, 420, 110, 20)
    fill_stroke(ctx, "#f8f9fa", ink, 9)
    for k in range(5):
        rrect(ctx, -220 + k * 80, -145, 55, 45, 8)
        fill_stroke(ctx, "#48cae4", ink, 5)
    rrect(ctx, -140, -260, 220, 90, 18)
    fill_stroke(ctx, "#ffffff", ink, 8)
    rrect(ctx, -110, -235, 160, 40, 8)
    fill_stroke(ctx, "#48cae4", ink, 5)
    line(ctx, [(-30, -260), (-30, -360)], ink, 8)
    poly(ctx, [(-30, -360), (40, -340), (-30, -320)], "#e63946", ink, 5)
    ctx.restore()


def tag(ctx, x, y, s, label, p, ink="#111111", rot=0.0):
    if p <= 0:
        return
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(rot + 0.08 * math.sin(p * 9) * (1 - p))
    ctx.scale(s * back(p) + 0.01, s * back(p) + 0.01)
    poly(ctx, [(-40, -90), (260, -90), (260, 90), (-40, 90), (-110, 0)], "#ffd166", ink, 9)
    circle(ctx, -55, 0, 16, "#ffffff", ink, 5)
    text(ctx, label, 115, 4, 92, "#111111")
    ctx.restore()


def wine(ctx, x, y, s, ink="#111111", rot=0.0, color="#6a040f"):
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(rot)
    ctx.scale(s, s)
    rrect(ctx, -55, -260, 110, 260, 30)
    fill_stroke(ctx, "#1b4332", ink, 8)
    rrect(ctx, -22, -360, 44, 110, 10)
    fill_stroke(ctx, "#1b4332", ink, 7)
    rrect(ctx, -24, -380, 48, 30, 6)
    fill_stroke(ctx, color, ink, 6)
    rrect(ctx, -45, -190, 90, 80, 8)
    fill_stroke(ctx, "#fefae0", ink, 5)
    ctx.restore()


def glass(ctx, x, y, s, ink="#111111", level=0.6, rot=0.0):
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(rot)
    ctx.scale(s, s)
    line(ctx, [(0, 0), (0, -140)], ink, 12)
    line(ctx, [(0, 0), (0, -140)], "#e3f2fd", 6)
    ellipse(ctx, 0, 0, 70, 16, "#e3f2fd", ink, 6)
    poly(ctx, [(-80, -330), (80, -330), (60, -180), (0, -140), (-60, -180)], "#e3f2fd", ink, 7, alpha=0.9)
    lv = -180 - 130 * level
    poly(ctx, [(-70 + 20 * (1 - level), lv), (70 - 20 * (1 - level), lv), (55, -185), (0, -148), (-55, -185)],
         "#9d0208", None)
    ctx.restore()


def cannon(ctx, x, y, s, ink="#111111", recoil=0.0):
    ctx.save()
    ctx.translate(x - 30 * recoil, y)
    ctx.scale(s, s)
    ctx.save()
    ctx.rotate(-0.75)
    rrect(ctx, -60, -70, 380, 140, 60)
    fill_stroke(ctx, "#495057", ink, 10)
    rrect(ctx, 300, -85, 50, 170, 16)
    fill_stroke(ctx, "#343a40", ink, 8)
    ctx.restore()
    circle(ctx, -10, 60, 95, "#8d5524", ink, 10)
    circle(ctx, -10, 60, 25, "#343a40", ink, 6)
    ctx.restore()


def d0(ctx, lt, d):
    classroom(ctx, lt)
    chalk_text(ctx, "JOHNNY DEPP", 540, 270, 120, prog(lt, 0.0, 0.5), T["chalk"])
    chalk_text(ctx, "EARNED", 330, 450, 80, prog(lt, 0.5, 0.3), T["chalk"])
    v = 6.5e8 * ease_out(prog(lt, 0.6, 1.0))
    chalk_text(ctx, money(v, "$"), 540, 620, 150, prog(lt, 0.6, 0.15), T["yellow"])
    chalk_line(ctx, [(170, 720), (910, 720)], prog(lt, 1.6, 0.3), T["yellow"], 10)
    chalk_text(ctx, "WHERE?", 400, 880, 140, prog(lt, 2.3, 0.3), T["pink"], rot=-0.06)
    chalk_text(ctx, "?", 700 + 8 * math.sin(lt * 8), 880, 190, prog(lt, 2.6, 0.2), T["yellow"])
    prof_on(ctx, lt, [(0, (540, 280)), (0.7, (540, 620)), (2.3, (420, 880))],
            brow=0.9 * prog(lt, 0.8, 0.4), impact_at=1.7)


def d1(ctx, lt, d):
    classroom(ctx, lt)
    chalk_text(ctx, "HIS MANAGERS:", 540, 270, 100, prog(lt, 0.0, 0.5), T["chalk"])
    chalk_text(ctx, "$2,000,000", 540, 470, 150, prog(lt, 1.3, 0.4), T["yellow"])
    chalk_text(ctx, "EVERY MONTH", 540, 610, 90, prog(lt, 2.0, 0.4), T["pink"])
    # tally of months, one stroke at a time
    n = int(12 * prog(lt, 2.2, 1.0))
    for i in range(n):
        g, k = divmod(i, 5)
        x = 200 + g * 230 + k * 36
        if k == 4:
            chalk_line(ctx, [(x - 160, 760), (x - 10, 860)], 1.0, T["chalk"], 8)
        else:
            chalk_line(ctx, [(x, 750), (x, 870)], 1.0, T["chalk"], 8)
    if n:
        chalk_text(ctx, money(2e6 * n, "$"), 760, 960, 70, 1.0, T["yellow"])
    prof_on(ctx, lt, [(0, (540, 280)), (1.4, (540, 470)), (2.1, (540, 610)), (2.8, (400, 810))],
            brow=0.7 * prog(lt, 1.4, 0.3), impact_at=1.6)


def d2(ctx, lt, d, ink="#111111"):
    bg(ctx, "#90e0ef", "#00b4d8")
    circle(ctx, 820, 330, 110, "#ffd166", alpha=0.95)
    rays(ctx, 820, 330, "#ffffff", 14, lt * 0.4, 0.15)
    rrect(ctx, -20, 1000, 1120, 540, 0)
    fill_stroke(ctx, "#0077b6")
    for k in range(5):
        wx = (k * 240 + lt * 60) % 1200 - 60
        line(ctx, [(wx, 1080 + k * 70), (wx + 120, 1080 + k * 70)], "#ffffff", 7, alpha=0.5)
    ip = back(prog(lt, 0.0, 0.4))
    ellipse(ctx, 540, 1040, 470 * ip + 1, 120 * ip + 1, "#f4d58d", ink, 9)
    palm(ctx, 180, 1020, 1.0 * ip, ink, math.sin(lt * 2))
    palm(ctx, 900, 1010, 0.8 * ip, ink, math.sin(lt * 2 + 1))
    # fourteen homes pop up around the page
    spots = [(300, 1000), (430, 990), (560, 1000), (690, 990), (790, 1010),
             (140, 640), (300, 600), (460, 640), (620, 600), (140, 800), (300, 780), (620, 780), (780, 800), (940, 760)]
    n = 0
    for i, (hx, hy) in enumerate(spots):
        hp = back(prog(lt, 0.4 + i * 0.12, 0.25))
        if hp > 0:
            n += 1
            house(ctx, hx, hy, 0.9 * hp + 0.01, ink, roof=("#e76f51", "#3a86ff", "#8338ec")[i % 3])
    text(ctx, f"{n} HOMES", 540, 250, 120, "#ffffff", ink=ink, ow=14, scale=back(prog(lt, 0.3, 0.3)))
    stamp(ctx, "PRIVATE ISLAND", 540, 1300, prog(lt, 2.2, 0.3), color="#e63946", rot=-0.05, size=95)


def d3(ctx, lt, d, ink="#111111"):
    bg(ctx, "#001845", "#0466c8")
    halftone(ctx, "#ffffff", 0.05)
    rrect(ctx, -20, 1050, 1120, 490, 0)
    fill_stroke(ctx, "#023e8a")
    for k in range(6):
        wx = (k * 200 - lt * 120) % 1200 - 60
        line(ctx, [(wx, 1100 + (k % 3) * 80), (wx + 110, 1100 + (k % 3) * 80)], "#90e0ef", 7, alpha=0.6)
    yx = lerp(1500, 520, ease_out(prog(lt, 0.0, 0.9)))
    yacht(ctx, yx, 1060 + 10 * math.sin(lt * 3), 1.05, ink, 0.03 * math.sin(lt * 2.5))
    speed_lines(ctx, lt, 0.4 * (1 - prog(lt, 0.6, 0.4)), "#ffffff", 30, 4)
    tag(ctx, 640, 560, 1.4, "$18M", prog(lt, 0.9, 0.35), ink, rot=-0.08)
    text(ctx, "ONE YACHT", 540, 280, 120, "#ffd60a", ink=ink, ow=14, scale=back(prog(lt, 0.4, 0.3)))
    if prog(lt, 1.1, 0.1) > 0:
        burst(ctx, 850, 430, 70 * back(prog(lt, 1.1, 0.3)), "#ffffff", ink, 10, lt)


def d4(ctx, lt, d):
    classroom(ctx, lt)
    chalk_text(ctx, "WINE", 300, 280, 130, prog(lt, 0.0, 0.4), T["pink"])
    # chalk bottles fill the left of the board
    for i in range(int(8 * prog(lt, 0.3, 1.2))):
        r, c = divmod(i, 4)
        bx, by = 140 + c * 85, 960 - r * 260
        chalk_line(ctx, [(bx, by), (bx, by - 140), (bx + 25, by - 170), (bx + 25, by - 220), (bx + 45, by - 220),
                         (bx + 45, by - 170), (bx + 70, by - 140), (bx + 70, by), (bx, by)], 1.0, T["chalk"], 7)
    chalk_text(ctx, "$30,000", 740, 480, 130, prog(lt, 0.4, 0.4), T["yellow"])
    chalk_text(ctx, "A MONTH", 740, 610, 90, prog(lt, 1.0, 0.4), T["chalk"])
    chalk_circle(ctx, 740, 540, 230, 140, prog(lt, 1.1, 0.4), T["yellow"], 10)
    chalk_text(ctx, "x12 = $360,000", 745, 850, 70, prog(lt, 1.4, 0.4), T["pink"], rot=-0.04)
    prof_on(ctx, lt, [(0, (300, 290)), (0.5, (740, 480)), (1.0, (740, 610)), (1.5, (745, 850))],
            brow=0.6 * prog(lt, 0.5, 0.3) - 0.2, impact_at=0.7)


def d5(ctx, lt, d, ink="#111111"):
    bg(ctx, "#10002b", "#3c096c")
    for i in range(30):  # stars
        sx, sy = (i * 197) % 1000 + 40, (i * 131) % 700 + 120
        circle(ctx, sx, sy, 4 + 2 * math.sin(lt * 5 + i), "#ffffff", alpha=0.7)
    rrect(ctx, -20, 1300, 1120, 240, 0)
    fill_stroke(ctx, "#1b4332", ink, 8)
    fire = prog(lt, 1.0, 0.1)
    cannon(ctx, 300, 1260, 1.0, ink, recoil=math.sin(math.pi * prog(lt, 1.0, 0.3)))
    if fire > 0:
        fp = prog(lt, 1.0, 1.0)
        bx, by = lerp(520, 700, fp), lerp(960, 560, ease_out(fp))
        circle(ctx, bx, by, 18, "#adb5bd", ink, 5)
        for k in range(3):
            bp = prog(lt, 1.6 + k * 0.35, 0.6)
            if bp > 0:
                cx, cy = 700 + (k - 1) * 230, 520 + (k % 2) * 120
                col = ("#ffd60a", "#ff006e", "#06d6a0")[k]
                for j in range(14):
                    a = j * 2 * math.pi / 14
                    r1, r2 = 40 * bp, 190 * ease_out(bp)
                    line(ctx, [(cx + r1 * math.cos(a), cy + r1 * math.sin(a)), (cx + r2 * math.cos(a), cy + r2 * math.sin(a))],
                         col, 9, alpha=1 - 0.6 * bp)
        burst(ctx, 560, 930, 120 * math.sin(math.pi * prog(lt, 1.0, 0.35)), "#ffd166", ink, 12, lt)
    text(ctx, "$3,000,000", 540, 260, 130, "#ffd60a", ink=ink, ow=14, scale=back(prog(lt, 0.0, 0.35)))
    stamp(ctx, "FRIEND'S ASHES", 400, 1420, prog(lt, 2.4, 0.3), color="#e63946", rot=0.06, size=80)


def d6(ctx, lt, d):
    classroom(ctx, lt)
    chalk_text(ctx, "DEPP", 260, 330, 130, prog(lt, 0.0, 0.4), T["yellow"])
    chalk_text(ctx, "vs", 540, 330, 100, prog(lt, 0.4, 0.2), T["chalk"])
    chalk_text(ctx, "MANAGERS", 790, 330, 100, prog(lt, 0.5, 0.4), T["chalk"])
    # chalk paper with lines
    pp = prog(lt, 0.9, 0.6)
    chalk_line(ctx, [(330, 480), (750, 480), (750, 980), (330, 980), (330, 480)], pp, T["chalk"], 8)
    for k in range(3):
        chalk_line(ctx, [(380, 560 + k * 70), (700, 560 + k * 70)], prog(lt, 1.3 + k * 0.1, 0.2), T["chalk"], 6)
    chalk_text(ctx, "SUED!", 540, 860, 150, prog(lt, 1.6, 0.3), T["pink"], rot=-0.1)
    prof_on(ctx, lt, [(0, (260, 340)), (0.6, (790, 340)), (1.2, (540, 700)), (1.7, (540, 860))],
            brow=-0.7 * prog(lt, 1.6, 0.3), impact_at=1.75)


def d7(ctx, lt, d, ink="#111111"):
    bg(ctx, "#590d22", "#a4133c")
    rays(ctx, 540, 900, "#ff8fa3", 18, lt * 0.5, 0.15)
    sp = back(prog(lt, 0.0, 0.4))
    silhouette(ctx, 360, 1460, 1.3 * sp + 0.01, color="#000000")
    gp = back(prog(lt, 0.3, 0.35))
    glass(ctx, 690, 1300, 1.1 * gp + 0.01, ink, level=0.7, rot=0.1 * math.sin(lt * 2.5))
    bp = back(prog(lt, 1.0, 0.35))
    if bp > 0:
        ctx.save()
        ctx.translate(560, 520)
        ctx.scale(bp, bp)
        ellipse(ctx, 0, 0, 400, 190, "#ffffff", ink, 10)
        poly(ctx, [(-160, 150), (-230, 300), (-60, 170)], "#ffffff", ink, 10)
        poly(ctx, [(-150, 150), (-215, 280), (-70, 165)], "#ffffff", None)
        text(ctx, "IT WAS", 0, -40, 100, "#111111")
        text(ctx, "FAR MORE.", 0, 70, 110, "#e63946")
        ctx.restore()
    for i in range(5):
        wp = prog(lt, 1.8 + i * 0.12, 0.4)
        if wp > 0:
            wine(ctx, 760 + (i % 2) * 120 - i * 40, 1500 - 120 * ease_out(wp), 0.5, ink, rot=(i - 2) * 0.15)


def d8(ctx, lt, d):
    classroom(ctx, lt)
    chalk_text(ctx, "HOW MUCH", 540, 290, 110, prog(lt, 0.0, 0.4), T["chalk"])
    chalk_text(ctx, "HE EARNED?", 540, 420, 110, prog(lt, 0.4, 0.4), T["chalk"])
    chalk_line(ctx, [(170, 360), (910, 450)], prog(lt, 1.2, 0.3), T["pink"], 14)
    chalk_text(ctx, "WHERE", 380, 650, 140, prog(lt, 1.7, 0.3), T["yellow"], rot=-0.05)
    chalk_text(ctx, "DID IT GO?", 600, 800, 120, prog(lt, 2.0, 0.4), T["yellow"])
    chalk_text(ctx, "$650M", 760, 960, 90, prog(lt, 2.4, 0.3), T["pink"], rot=0.05)
    prof_on(ctx, lt, [(0, (540, 300)), (0.5, (540, 420)), (1.3, (540, 410)), (1.8, (380, 650)), (2.2, (600, 800))],
            brow=0.8 * prog(lt, 1.7, 0.3), impact_at=1.3)


SCENES = [d0, d1, cut(d2, 0.8), cut(d3, 1.0, 4), d4, cut(d5, 0.9, 6), d6, cut(d7, -0.4, 3), d8]
TRANS = ["whip", "iris", "spin", "glitch", "zoom", "page", "flash", "stripes"]
