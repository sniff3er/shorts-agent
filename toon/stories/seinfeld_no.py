"""Jerry Seinfeld: turned down ~$110M ($5M x 22 episodes) for a tenth season (1997), finale 1998
(~76M viewers), ~$267M in 1998 from syndication (Forbes via Guinness): scenes for the Prof. Ledger
Short. See toon/README.md."""
from kit import *  # noqa: F401,F403

HOOK = ("$110,000,000", "HE SAID NO")


# ---------- props made for this story ----------
def contract(ctx, x, y, s, ink="#111111", rot=0.0, sign=0.0):
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(rot)
    ctx.scale(s, s)
    rrect(ctx, -260, -340, 520, 680, 18)
    fill_stroke(ctx, "#fffdf3", ink, 8)
    text(ctx, "OFFER", 0, -250, 80, "#1d3557")
    for k in range(4):
        line(ctx, [(-200, -160 + k * 42), (200 - (k % 2) * 90, -160 + k * 42)], "#adb5bd", 8)
    line(ctx, [(-200, 230), (200, 230)], ink, 5)
    text(ctx, "sign here", -110, 275, 40, "#6c757d", font="Caveat Brush")
    if sign > 0:
        pts = [(-190 + 380 * i / 20, 205 - 22 * math.sin(i * 1.3)) for i in range(21)]
        line(ctx, partial(pts, sign), "#e63946", 7)
    ctx.restore()


def pen(ctx, x, y, s, rot, ink="#111111"):
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(rot)
    ctx.scale(s, s)
    rrect(ctx, -18, -220, 36, 200, 12)
    fill_stroke(ctx, "#343a40", ink, 6)
    poly(ctx, [(-18, -20), (18, -20), (0, 30)], "#ffd166", ink, 6)
    ctx.restore()


def big_tv(ctx, x, y, w, h, ink="#111111", screen="#caf0f8"):
    rrect(ctx, x - w / 2, y - h / 2, w, h, 30)
    fill_stroke(ctx, "#6f4e37", ink, 9)
    rrect(ctx, x - w / 2 + 30, y - h / 2 + 30, w - 150, h - 60, 22)
    fill_stroke(ctx, screen, ink, 6)
    for k in range(2):
        circle(ctx, x + w / 2 - 60, y - 60 + k * 110, 26, "#ced4da", ink, 5)
    line(ctx, [(x - 60, y - h / 2), (x - 160, y - h / 2 - 130)], ink, 7)
    line(ctx, [(x + 60, y - h / 2), (x + 160, y - h / 2 - 130)], ink, 7)


# ---------- scenes ----------
def n0(ctx, lt, d):
    classroom(ctx, lt)
    chalk_text(ctx, "JERRY SEINFELD", 540, 270, 110, prog(lt, 0.0, 0.5), T["chalk"])
    v = 1.1e8 * ease_out(prog(lt, 0.6, 1.1))
    chalk_text(ctx, money(v, "$"), 540, 480, 130, prog(lt, 0.6, 0.15), T["yellow"])
    chalk_line(ctx, [(150, 540), (930, 420)], prog(lt, 1.9, 0.3), T["pink"], 14)
    chalk_text(ctx, "NO.", 540, 800, 260, prog(lt, 2.1, 0.3), T["pink"], rot=-0.06)
    prof_on(ctx, lt, [(0, (540, 280)), (0.7, (540, 480)), (2.0, (540, 780))],
            brow=0.9 * prog(lt, 1.9, 0.4), impact_at=2.2)


def n1(ctx, lt, d, ink="#111111"):
    bg(ctx, "#1d3557", "#457b9d")
    rays(ctx, 540, 700, "#ffffff", 14, lt * 0.5, 0.12)
    cp = back(prog(lt, 0.0, 0.4))
    contract(ctx, 540, 760, 1.15 * cp + 0.01, ink, rot=-0.04, sign=0.0)
    v = 5e6 * ease_out(prog(lt, 0.5, 1.0))
    text(ctx, money(v, "$"), 540, 650, 96, "#2b9348", ink=ink, ow=9, scale=back(prog(lt, 0.5, 0.3)))
    text(ctx, "PER EPISODE", 540, 770, 64, "#1d3557", scale=back(prog(lt, 1.2, 0.3)))
    text(ctx, "x 22 = ONE MORE SEASON", 540, 880, 52, "#e63946", scale=back(prog(lt, 2.0, 0.3)))
    text(ctx, "THE NETWORK'S OFFER", 540, 200, 92, "#ffffff", ink=ink, ow=12, scale=back(prog(lt, 0.2, 0.35)))
    pp = ease_out(prog(lt, 0.8, 0.6))
    pen(ctx, lerp(1150, 830, pp), lerp(1500, 1150, pp) + 12 * math.sin(lt * 4), 1.2, 0.5)
    for i in range(6):
        p = prog(lt, 1.6 + i * 0.15, 0.6)
        if 0 < p < 1:
            burst(ctx, 180 + i * 150, 1330 - 40 * (i % 2), 40 * (1 - p) + 10, "#ffd166", ink, spikes=8, rot=lt)


def n2(ctx, lt, d, ink="#111111"):
    bg(ctx, "#ffe8d6", "#ddbea9")
    halftone(ctx, "#6b705c", 0.08)
    text(ctx, "TV PAY PER EPISODE", 540, 190, 82, "#ffffff", ink=ink, ow=11, scale=back(prog(lt, 0.0, 0.35)))
    base = 1280
    # his season-nine pay vs the offer
    h1 = 230 * ease_out(prog(lt, 0.3, 0.5))
    rrect(ctx, 200, base - h1, 250, h1 + 1, 14)
    fill_stroke(ctx, "#adb5bd", ink, 8)
    text(ctx, "$1M", 325, base - h1 - 60, 80, "#495057", ink=ink, ow=6, scale=back(prog(lt, 0.5, 0.3)))
    text(ctx, "SEASON 9", 325, base + 60, 50, "#111111", scale=back(prog(lt, 0.5, 0.3)))
    h2 = 860 * ease_out(prog(lt, 0.9, 0.9))
    rrect(ctx, 620, base - h2, 270, h2 + 1, 14)
    fill_stroke(ctx, "#2b9348", ink, 8)
    text(ctx, "$5M", 755, base - h2 - 60, 100, "#ffd60a", ink=ink, ow=10, scale=back(prog(lt, 1.5, 0.3)))
    text(ctx, "OFFER", 755, base + 60, 50, "#111111", scale=back(prog(lt, 1.5, 0.3)))
    line(ctx, [(140, base), (960, base)], ink, 10)
    stamp(ctx, "NEVER BEFORE", 330, 640, prog(lt, 1.3, 0.25), color="#e63946", rot=-0.12, size=60)


def n3(ctx, lt, d):
    classroom(ctx, lt)
    chalk_text(ctx, "he walks away...", 360, 260, 84, prog(lt, 0.0, 0.5), T["chalk"], rot=-0.04)
    # chalk stick figure walking off to the left, leaving a dollar pile
    wp = ease_out(prog(lt, 0.3, 2.2))
    x = lerp(620, 230, wp)
    step = 18 * math.sin(lt * 9)
    fp = prog(lt, 0.2, 0.3)
    chalk_circle(ctx, x, 470, 38, 38, fp, T["chalk"], 8)
    chalk_line(ctx, [(x, 508), (x, 640)], fp, T["chalk"], 8)
    chalk_line(ctx, [(x - 40 - step, 720), (x, 640), (x + 40 + step, 720)], fp, T["chalk"], 8)
    chalk_line(ctx, [(x - 45 + step, 600), (x, 550), (x + 45 - step, 600)], fp, T["chalk"], 8)
    chalk_text(ctx, "$$$", 790, 680, 110, prog(lt, 0.6, 0.3), T["yellow"])
    chalk_line(ctx, [(690, 740), (900, 740)], prog(lt, 0.8, 0.3), T["chalk"], 8)
    # number one crown
    chalk_line(ctx, [(330, 930), (360, 830), (430, 890), (500, 810), (570, 890), (640, 830), (670, 930),
                     (330, 930)], prog(lt, 1.6, 0.5), T["yellow"], 9)
    chalk_text(ctx, "STILL #1", 540, 1000, 96, prog(lt, 2.0, 0.4), T["pink"])
    prof_on(ctx, lt, [(0, (360, 260)), (0.8, (x, 560)), (1.5, (790, 680)), (2.1, (540, 960))],
            brow=-0.3 + 1.2 * prog(lt, 2.0, 0.4), impact_at=2.3)


def n4(ctx, lt, d, ink="#111111"):
    bg(ctx, "#240046", "#5a189a")
    # living rooms lit by one show
    for i in range(18):
        a = 0.3 + 0.2 * math.sin(lt * 3 + i)
        circle(ctx, (i * 173) % 1080, 120 + (i * 97) % 500, 6, "#ffffff", alpha=a)
    tp = back(prog(lt, 0.0, 0.4))
    ctx.save()
    ctx.translate(540, 720)
    ctx.scale(tp + 0.01, tp + 0.01)
    big_tv(ctx, 0, 0, 760, 540, ink, screen="#48cae4")
    text(ctx, "THE FINALE", -60, -90, 80, "#ffffff", ink=ink, ow=9)
    v = 7.6e7 * ease_out(prog(lt, 0.4, 1.4))
    text(ctx, money(v, ""), -60, 40, 96, "#ffd60a", ink=ink, ow=10)
    text(ctx, "VIEWERS", -60, 140, 56, "#ffffff", ink=ink, ow=6)
    ctx.restore()
    for i in range(7):
        sp = back(prog(lt, 0.3 + i * 0.1, 0.35))
        silhouette(ctx, 110 + i * 145, 1420, 0.9 * sp + 0.01, "#10002b")


def n5(ctx, lt, d):
    classroom(ctx, lt)
    chalk_text(ctx, "CO-CREATOR", 540, 250, 110, prog(lt, 0.0, 0.5), T["yellow"])
    chalk_line(ctx, [(540, 320), (540, 420), (510, 390), (540, 420), (570, 390)], prog(lt, 0.6, 0.3), T["chalk"], 8)
    # a row of little rerun TVs, each sending a coin to him
    for i in range(4):
        x = 220 + i * 215
        p = prog(lt, 0.9 + i * 0.2, 0.3)
        chalk_line(ctx, [(x - 80, 470), (x + 80, 470), (x + 80, 580), (x - 80, 580), (x - 80, 470)], p,
                   T["chalk"], 7)
        chalk_text(ctx, "RERUN", x, 525, 40, prog(lt, 1.0 + i * 0.2, 0.2), T["chalk"])
        cp = ease_in(prog(lt, 1.8 + i * 0.15, 0.6))
        if 0 < cp < 1:
            chalk_text(ctx, "$", lerp(x, 540, cp), lerp(620, 760, cp), 70, 1, T["yellow"])
    chalk_circle(ctx, 540, 860, 250, 105, prog(lt, 2.0, 0.4), T["pink"], 9)
    chalk_text(ctx, "HIS SLICE", 540, 870, 90, prog(lt, 2.1, 0.4), T["pink"])
    prof_on(ctx, lt, [(0, (540, 250)), (1.0, (220, 525)), (1.6, (650, 525)), (2.2, (540, 860))],
            brow=0.6, impact_at=2.4)


def n6(ctx, lt, d, ink="#111111"):
    bg(ctx, "#2d6a4f", "#081c15")
    rays(ctx, 540, 650, "#b7e4c7", 18, lt * 0.7, 0.15)
    for i in range(16):
        cp = prog(lt, i * 0.12, 1.3)
        if cp > 0:
            bill(ctx, 60 + (i * 131) % 960, lerp(-100, 1480, ease_in(cp)), lt * 3 + i, random.Random(i), 0.9)
    text(ctx, "IN ONE YEAR", 540, 300, 110, "#ffffff", ink=ink, ow=13, scale=back(prog(lt, 0.0, 0.35)))
    rp = prog(lt, 0.6, 0.3)
    if rp > 0:
        rrect(ctx, 60, 560, 960, 260, 34)
        fill_stroke(ctx, "#ffffff", ink, 10, alpha=rp)
        v = 2.67e8 * ease_out(prog(lt, 0.8, 1.6))
        text(ctx, money(v, "$"), 540, 690, 110, "#2b9348", ink=ink, ow=10, scale=back(rp))
    text(ctx, "FROM RERUNS", 540, 980, 90, "#ffd60a", ink=ink, ow=11, scale=back(prog(lt, 2.0, 0.35)), rot=-0.04)
    text(ctx, "1998", 540, 1180, 80, "#b7e4c7", ink=ink, ow=8, scale=back(prog(lt, 2.4, 0.3)))


def n7(ctx, lt, d):
    classroom(ctx, lt)
    chalk_line(ctx, [(140, 600), (940, 600)], prog(lt, 0.0, 0.8), T["chalk"], 10)
    chalk_line(ctx, [(900, 570), (940, 600), (900, 630)], prog(lt, 0.7, 0.2), T["chalk"], 10)
    chalk_text(ctx, "1998", 200, 690, 80, prog(lt, 0.2, 0.3), T["chalk"])
    chalk_text(ctx, "TODAY", 840, 690, 80, prog(lt, 0.9, 0.3), T["yellow"])
    for i in range(6):
        x = 260 + i * 110
        chalk_text(ctx, "$", x, 520 - 30 * math.sin(lt * 4 + i), 70, prog(lt, 0.5 + i * 0.15, 0.2),
                   (T["yellow"], T["pink"])[i % 2])
    chalk_text(ctx, "reruns -> cable -> streaming", 540, 330, 66, prog(lt, 1.0, 0.8), T["chalk"])
    chalk_text(ctx, "STILL PAYING", 540, 880, 120, prog(lt, 1.9, 0.4), T["pink"], rot=0.03)
    prof_on(ctx, lt, [(0, (200, 690)), (0.9, (840, 690)), (1.3, (540, 330)), (2.0, (540, 880))],
            brow=0.8, impact_at=2.2)


def n8(ctx, lt, d):
    classroom(ctx, lt)
    chalk_text(ctx, "ONE WORD:", 540, 280, 110, prog(lt, 0.0, 0.5), T["chalk"])
    s = 300 + 20 * math.sin(lt * 5) * prog(lt, 1.4, 0.2)
    chalk_text(ctx, "NO", 540, 700, s, prog(lt, 1.0, 0.3), T["yellow"])
    chalk_circle(ctx, 540, 690, 330, 200, prog(lt, 1.4, 0.5), T["pink"], 11)
    prof_on(ctx, lt, [(0, (540, 280)), (1.1, (540, 700))], brow=1.0, impact_at=1.3)


SCENES = [n0, cut(n1, 0.6, 1), cut(n2, 0.9, 2), n3, cut(n4, 0.7, 1), n5, cut(n6, 1.0, 4), n7, n8]
TRANS = ["page", "spin", "whip", "flash", "iris", "glitch", "zoom", "stripes"]
