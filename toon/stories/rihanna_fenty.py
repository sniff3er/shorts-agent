"""Rihanna and Fenty Beauty (40 shades, 2017; Forbes billionaire 2021): scenes for the Prof. Ledger Short.
See toon/README.md."""
from kit import *  # noqa: F401,F403

HOOK = ("$1,400,000,000", "NOT FROM MUSIC")


def shade_col(k, n=40):
    """Skin-tone ramp from very light (0) to very deep (n-1)."""
    stops = [(0.98, 0.88, 0.78), (0.91, 0.72, 0.56), (0.76, 0.52, 0.34), (0.52, 0.32, 0.19), (0.25, 0.14, 0.08)]
    f = k / (n - 1) * (len(stops) - 1)
    i = min(int(f), len(stops) - 2)
    a, b = stops[i], stops[i + 1]
    t = f - i
    return "#%02x%02x%02x" % tuple(int(255 * (a[j] + (b[j] - a[j]) * t)) for j in range(3))


def bottle(ctx, x, y, s, col, ink="#111111", rot=0.0, label=None):
    """Foundation bottle standing with its base at (x, y)."""
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(rot)
    ctx.scale(s, s)
    rrect(ctx, -50, -170, 100, 170, 18)
    fill_stroke(ctx, col, ink, 7)
    rrect(ctx, -22, -230, 44, 62, 8)
    fill_stroke(ctx, "#212529", ink, 6)
    rrect(ctx, -36, -120, 72, 50, 6)
    fill_stroke(ctx, "#ffffff", None, alpha=0.35)
    if label:
        text(ctx, label, 0, -95, 26, "#111111")
    ctx.restore()


def lipstick(ctx, x, y, s, up=1.0, ink="#111111", rot=0.0):
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(rot)
    ctx.scale(s, s)
    h = 120 * up
    poly(ctx, [(-28, -150), (28, -150), (28, -150 - h), (-28, -150 - h - 40)], "#c9184a", ink, 6)
    rrect(ctx, -40, -160, 80, 30, 4)
    fill_stroke(ctx, "#ffd166", ink, 6)
    rrect(ctx, -45, -130, 90, 130, 10)
    fill_stroke(ctx, "#212529", ink, 7)
    ctx.restore()


def magazine(ctx, x, y, s, p, ink="#111111"):
    if p <= 0:
        return
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(-0.08 + 0.3 * (1 - ease_out(p)))
    ctx.scale(s * back(p) + 0.01, s * back(p) + 0.01)
    rrect(ctx, -260, -360, 520, 720, 10)
    fill_stroke(ctx, "#ffffff", ink, 10)
    rrect(ctx, -260, -360, 520, 120, 10)
    fill_stroke(ctx, "#e63946", ink, 10)
    text(ctx, "MAGAZINE", 0, -300, 70, "#ffffff")
    text(ctx, "BEST", 0, -150, 90, "#111111")
    text(ctx, "INVENTIONS", 0, -60, 70, "#111111")
    text(ctx, "2017", 0, 20, 80, "#e63946")
    for i in range(5):
        bottle(ctx, -170 + i * 85, 300, 0.55, shade_col(i * 9 + 2), ink)
    ctx.restore()


def note(ctx, x, y, s, col="#ffffff", ink="#111111", alpha=1.0):
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    ellipse(ctx, 0, 0, 34, 24, col, ink, 6, alpha=alpha, rot=-0.4)
    line(ctx, [(30, -8), (30, -130)], ink, 8, alpha=alpha)
    poly(ctx, [(30, -130), (80, -100), (80, -80), (30, -105)], ink, None, alpha=alpha)
    ctx.restore()


# ---------- scenes ----------
def r0(ctx, lt, d):
    classroom(ctx, lt)
    chalk_text(ctx, "RIHANNA", 540, 270, 140, prog(lt, 0.0, 0.5), T["chalk"])
    v = 1.4e9 * ease_out(prog(lt, 0.6, 1.2))
    chalk_text(ctx, money(v, "$"), 540, 470, 120, prog(lt, 0.6, 0.15), T["yellow"])
    chalk_line(ctx, [(140, 560), (940, 560)], prog(lt, 1.8, 0.3), T["yellow"], 10)
    # music note crossed out
    np_ = prog(lt, 1.6, 0.3)
    chalk_circle(ctx, 300, 790, 110, 110, np_, T["chalk"], 9)
    if np_ > 0:
        note(ctx, 285, 830, 0.9, T["chalk"], T["chalk"], alpha=np_)
    chalk_line(ctx, [(210, 880), (390, 700)], prog(lt, 2.0, 0.2), T["pink"], 14)
    chalk_text(ctx, "NOT MUSIC", 680, 790, 95, prog(lt, 2.1, 0.35), T["pink"], rot=-0.05)
    prof_on(ctx, lt, [(0, (540, 280)), (0.8, (540, 470)), (1.7, (300, 790)), (2.2, (680, 790))],
            brow=0.9 * prog(lt, 1.4, 0.4), impact_at=1.9)


def r1(ctx, lt, d, ink="#111111"):
    bg(ctx, "#f8edeb", "#fcd5ce")
    halftone(ctx, "#9d0208", 0.05)
    # a store shelf: only pale bottles, the deep end empty
    for row, sy in enumerate((700, 1150)):
        rrect(ctx, 60, sy, 960, 30, 6)
        fill_stroke(ctx, "#8d6e63", ink, 7)
        for i in range(7):
            bp = back(prog(lt, 0.1 + row * 0.2 + i * 0.07, 0.3))
            if bp > 0:
                bottle(ctx, 140 + i * 115, sy, 0.75 * bp + 0.01, shade_col(i * 2 + row), ink)
        # empty gap with a question mark where the deeper shades should be
        q = prog(lt, 1.2 + row * 0.3, 0.3)
        text(ctx, "?", 940, sy - 90, 140, "#6c757d", ink=ink, ow=10, scale=back(q), rot=0.1 * math.sin(lt * 5))
    text(ctx, "DARKER SKIN?", 540, 300, 120, "#9d0208", ink=ink, ow=14, scale=back(prog(lt, 0.6, 0.35)))
    stamp(ctx, "NOT IN STOCK", 540, 1360, prog(lt, 2.0, 0.3), color="#e63946", rot=-0.07, size=90)


def r2(ctx, lt, d):
    classroom(ctx, lt)
    chalk_text(ctx, "FENTY BEAUTY", 540, 260, 115, prog(lt, 0.0, 0.5), T["chalk"])
    # 40 swatches popping in, light to deep, 8 x 5 grid
    for k in range(40):
        c, r = k % 8, k // 8
        sp = back(prog(lt, 0.5 + k * 0.035, 0.25))
        if sp > 0:
            circle(ctx, 200 + c * 97, 400 + r * 97, 40 * sp, shade_col(k), "#f8f9fa", 4)
    n = int(40 * clamp(prog(lt, 0.5, 1.4)))
    chalk_text(ctx, f"{n} SHADES", 540, 960, 120, prog(lt, 0.5, 0.2), T["yellow"])
    prof_on(ctx, lt, [(0, (540, 270)), (0.6, (250, 420)), (1.4, (700, 640)), (2.1, (540, 950))],
            brow=0.8 * prog(lt, 1.6, 0.3), impact_at=2.0)


def r3(ctx, lt, d, ink="#111111"):
    bg(ctx, "#1b263b", "#415a77")
    rays(ctx, 540, 760, "#e0e1dd", 18, lt * 0.4, 0.08)
    # a pie split in two halves that slide apart
    gp = ease_out(prog(lt, 0.8, 0.6)) * 60
    r = 300 * back(prog(lt, 0.0, 0.4)) + 1
    for side, col, lab in ((-1, "#e5989b", "RIHANNA"), (1, "#ffd166", "LVMH")):
        ctx.save()
        ctx.translate(540 + side * gp, 800)
        ctx.move_to(0, 0)
        if side < 0:
            ctx.arc(0, 0, r, math.pi / 2, 3 * math.pi / 2)
        else:
            ctx.arc(0, 0, r, -math.pi / 2, math.pi / 2)
        ctx.close_path()
        fill_stroke(ctx, col, ink, 10)
        ctx.restore()
        text(ctx, "50%", 540 + side * (150 + gp), 800, 90, "#ffffff", ink=ink, ow=10, scale=back(prog(lt, 1.1, 0.3)))
        text(ctx, lab, 540 + side * (200 + gp), 1210, 70, col, ink=ink, ow=10, scale=back(prog(lt, 1.4 + 0.2 * (side > 0), 0.3)))
    text(ctx, "LUXURY GIANT", 540, 300, 110, "#ffd166", ink=ink, ow=14, scale=back(prog(lt, 0.3, 0.35)))
    crown(ctx, 820 + gp, 470, 0.9 * back(prog(lt, 0.6, 0.3)) + 0.01, ink)


def r4(ctx, lt, d, ink="#111111"):
    bg(ctx, "#ffb703", "#fb8500")
    speed_lines(ctx, lt, 0.25, "#ffffff")
    rrect(ctx, 60, 1100, 960, 30, 6)
    fill_stroke(ctx, "#6f4518", ink, 7)
    # deep shades on the right vanish one by one, grabbed away
    for i in range(8):
        k = 4 + i * 5
        gone = prog(lt, 0.6 + (7 - i) * 0.15, 0.25) if i >= 4 else 0
        bx = 130 + i * 117
        by = 1100 - 900 * ease_in(gone)
        if gone < 1:
            bottle(ctx, bx, by, 0.85, shade_col(k), ink, rot=0.4 * gone)
    for j in range(4):
        hp = prog(lt, 0.6 + (3 - j) * 0.15, 0.4)
        if 0 < hp < 1:
            bx = 130 + (4 + j) * 117
            line(ctx, [(bx + 30, -50), (bx, 1100 - 900 * ease_in(hp) - 150)], "#5c3d2e", 34)
    text(ctx, "SOLD OUT", 540, 330, 170, "#ffffff", ink=ink, ow=16, scale=back(prog(lt, 1.4, 0.35)))
    text(ctx, "THE DARKEST FIRST", 540, 520, 80, "#111111", scale=back(prog(lt, 1.8, 0.3)))


def r5(ctx, lt, d):
    classroom(ctx, lt)
    chalk_text(ctx, "TIME:", 300, 280, 120, prog(lt, 0.0, 0.4), T["chalk"])
    chalk_text(ctx, "BEST", 640, 280, 120, prog(lt, 0.4, 0.3), T["yellow"])
    chalk_text(ctx, "INVENTION", 540, 430, 130, prog(lt, 0.6, 0.4), T["yellow"])
    chalk_text(ctx, "of the year", 540, 560, 80, prog(lt, 1.0, 0.4), T["chalk"])
    # chalk bottle next to a chalk lightbulb
    chalk_line(ctx, [(280, 900), (280, 740), (330, 720), (330, 680), (370, 680), (370, 720), (420, 740), (420, 900), (280, 900)],
               prog(lt, 1.1, 0.4), T["chalk"], 9)
    chalk_text(ctx, "=", 540, 810, 120, prog(lt, 1.4, 0.2), T["chalk"])
    chalk_circle(ctx, 750, 780, 90, 90, prog(lt, 1.5, 0.4), T["pink"], 9)
    chalk_line(ctx, [(710, 880), (790, 880), (790, 930), (710, 930)], prog(lt, 1.8, 0.3), T["pink"], 9)
    prof_on(ctx, lt, [(0, (300, 290)), (0.5, (640, 290)), (0.8, (540, 430)), (1.2, (350, 800)), (1.6, (750, 780))],
            brow=0.9 * prog(lt, 0.6, 0.3), impact_at=0.9)


def r6(ctx, lt, d, ink="#111111"):
    bg(ctx, "#3c096c", "#7b2cbf")
    halftone(ctx, "#ffffff", 0.06)
    magazine(ctx, 540, 820, 1.0, prog(lt, 0.0, 0.5), ink)
    # rival bottles rushing in from both sides
    for i in range(10):
        ep = ease_out(prog(lt, 0.6 + i * 0.12, 0.5))
        if ep > 0:
            side = -1 if i % 2 == 0 else 1
            tx = 540 + side * (330 + (i // 2) * 30)
            ty = 560 + (i // 2) * 180
            bottle(ctx, lerp(540 + side * 800, tx, ep), ty, 0.6, shade_col(i * 4 + 1), ink, rot=side * 0.2 * (1 - ep))
    text(ctx, "THE FENTY EFFECT", 540, 270, 100, "#ffd60a", ink=ink, ow=14, scale=back(prog(lt, 1.6, 0.35)))
    speed_lines(ctx, lt, 0.2 * prog(lt, 0.6, 0.3))


def r7(ctx, lt, d):
    classroom(ctx, lt)
    chalk_text(ctx, "FORBES, 2021", 540, 260, 110, prog(lt, 0.0, 0.5), T["chalk"])
    chalk_text(ctx, "BILLIONAIRE", 540, 440, 140, prog(lt, 0.9, 0.4), T["yellow"], rot=-0.03)
    chalk_line(ctx, [(140, 530), (940, 530)], prog(lt, 1.3, 0.3), T["yellow"], 10)
    # chalk bar: the fortune, with the Fenty slice filled in
    chalk_line(ctx, [(160, 700), (920, 700), (920, 840), (160, 840), (160, 700)], prog(lt, 1.3, 0.4), T["chalk"], 9)
    fp = ease_out(prog(lt, 1.5, 0.6))
    if fp > 0:
        rrect(ctx, 175, 715, 590 * fp, 110, 8)
        fill_stroke(ctx, T["pink"], None, alpha=0.75)
    chalk_text(ctx, "FENTY", 450, 770, 80, prog(lt, 1.7, 0.3), T["chalk"])
    chalk_text(ctx, "$1.7B in all", 540, 950, 80, prog(lt, 2.0, 0.3), T["chalk"])
    prof_on(ctx, lt, [(0, (540, 270)), (1.0, (540, 440)), (1.6, (450, 770)), (2.1, (540, 950))],
            brow=1.0 * prog(lt, 0.9, 0.3), impact_at=1.35)


def r8(ctx, lt, d, ink="#111111"):
    bg(ctx, "#0b090a", "#3d0e1e")
    rays(ctx, 640, 820, "#e5989b", 16, -lt * 0.5, 0.12)
    # one huge bottle beside a few tiny music notes
    bp = back(prog(lt, 0.0, 0.4))
    bottle(ctx, 680, 1380, 3.0 * bp + 0.01, shade_col(30), ink, label="FENTY")
    lipstick(ctx, 280, 1400, 1.2 * back(prog(lt, 0.3, 0.3)) + 0.01, up=ease_out(prog(lt, 0.5, 0.6)), ink=ink, rot=-0.1)
    for i in range(3):
        np_ = prog(lt, 0.6 + i * 0.2, 0.3)
        if np_ > 0:
            note(ctx, 150 + i * 90, 560 + 20 * math.sin(lt * 4 + i), 0.45, "#ffffff", ink, alpha=np_)
    text(ctx, "THE SONGS?", 330, 380, 80, "#ffffff", ink=ink, ow=10, scale=back(prog(lt, 0.4, 0.3)))
    stamp(ctx, "SMALL PART", 300, 760, prog(lt, 1.4, 0.3), color="#ffd60a", rot=-0.1, size=80)
    rp = prog(lt, 2.0, 0.6)
    if rp > 0:
        text(ctx, "$1,400,000,000", 540, 200, 100, "#ffd60a", ink=ink, ow=12, alpha=rp, scale=0.8 + 0.2 * rp)


SCENES = [r0, cut(r1, -0.4, 2), r2, cut(r3, 0.6), cut(r4, 0.9, 4), r5, cut(r6, 0.8, 3), r7, cut(r8, 1.0, 5)]
TRANS = ["spin", "page", "whip", "glitch", "iris", "stripes", "zoom", "flash"]
