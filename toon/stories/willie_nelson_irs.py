"""Willie Nelson's $32M IRS bill (1990) and The IRS Tapes: scenes for the Prof. Ledger Short.
See toon/README.md."""
from kit import *  # noqa: F401,F403

HOOK = ("$32,000,000", "TAX BILL")


def envelope(ctx, x, y, s, open_=0.0, ink="#111111", label="IRS", rot=0.0):
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(rot)
    ctx.scale(s, s)
    if open_ > 0:
        # letter sliding out of the envelope
        rrect(ctx, -150, -60 - 160 * open_, 300, 200, 8)
        fill_stroke(ctx, "#ffffff", ink, 6)
        for k in range(3):
            line(ctx, [(-110, -20 - 160 * open_ + k * 36), (110, -20 - 160 * open_ + k * 36)], "#adb5bd", 6)
    rrect(ctx, -180, -110, 360, 220, 10)
    fill_stroke(ctx, "#f1e3c6", ink, 8)
    poly(ctx, [(-180, -110), (0, 10), (180, -110)], None, ink, 6)
    text(ctx, label, 0, 60, 54, "#c1121f")
    ctx.restore()


def guitar(ctx, x, y, s, rot=0.0, ink="#111111"):
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(rot)
    ctx.scale(s, s)
    rrect(ctx, -18, -380, 36, 300, 8)
    fill_stroke(ctx, "#6f4518", ink, 6)
    rrect(ctx, -30, -440, 60, 70, 10)
    fill_stroke(ctx, "#432818", ink, 6)
    ellipse(ctx, 0, 40, 120, 130, "#bc6c25", ink, 8)
    ellipse(ctx, 0, -70, 90, 95, "#bc6c25", ink, 8)
    circle(ctx, 0, -20, 34, "#432818", ink, 5)
    rrect(ctx, -40, 80, 80, 18, 4)
    fill_stroke(ctx, "#432818", ink, 4)
    for k in (-8, 0, 8):
        line(ctx, [(k, -420), (k, 85)], "#e9ecef", 2)
    ctx.restore()


def record(ctx, x, y, r, spin, ink="#111111", label="#e63946"):
    circle(ctx, x, y, r, "#1b1b1b", ink, 8)
    for k in (0.85, 0.7, 0.55):
        circle(ctx, x, y, r * k, None, "#3a3a3a", 3)
    circle(ctx, x, y, r * 0.33, label, ink, 5)
    a = spin
    line(ctx, [(x + r * 0.12 * math.cos(a), y + r * 0.12 * math.sin(a)),
               (x + r * 0.3 * math.cos(a), y + r * 0.3 * math.sin(a))], "#ffffff", 6)
    circle(ctx, x, y, 10, "#ffffff")


def phone(ctx, x, y, s, ring=0.0, ink="#111111"):
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(0.12 * math.sin(ring * 40) * (ring > 0))
    ctx.scale(s, s)
    rrect(ctx, -150, -40, 300, 150, 30)
    fill_stroke(ctx, "#e63946", ink, 8)
    rrect(ctx, -170, -110, 340, 70, 34)
    fill_stroke(ctx, "#c1121f", ink, 8)
    circle(ctx, 0, 40, 46, "#ffffff", ink, 6)
    for k in range(8):
        a = k * math.pi / 4
        circle(ctx, 28 * math.cos(a), 40 + 28 * math.sin(a), 6, "#111111")
    ctx.restore()


def golf_flag(ctx, x, y, s, wave, ink="#111111"):
    line(ctx, [(x, y), (x, y - 300 * s)], "#f8f9fa", 10 * s)
    w = 14 * math.sin(wave)
    poly(ctx, [(x, y - 300 * s), (x + 150 * s, y - 260 * s + w), (x, y - 210 * s)], "#ffd60a", ink, 6)
    ellipse(ctx, x, y, 40 * s, 12 * s, "#1b1b1b")


def barn(ctx, x, y, s, ink="#111111"):
    rrect(ctx, x - 140 * s, y - 170 * s, 280 * s, 170 * s, 6)
    fill_stroke(ctx, "#bc4749", ink, 7)
    poly(ctx, [(x - 160 * s, y - 165 * s), (x, y - 280 * s), (x + 160 * s, y - 165 * s)], "#6a040f", ink, 7)
    rrect(ctx, x - 50 * s, y - 110 * s, 100 * s, 110 * s, 4)
    fill_stroke(ctx, "#fefae0", ink, 6)
    line(ctx, [(x - 50 * s, y - 110 * s), (x + 50 * s, y)], ink, 5)
    line(ctx, [(x + 50 * s, y - 110 * s), (x - 50 * s, y)], ink, 5)


def studio(ctx, x, y, s, ink="#111111"):
    rrect(ctx, x - 130 * s, y - 200 * s, 260 * s, 200 * s, 10)
    fill_stroke(ctx, "#495057", ink, 7)
    circle(ctx, x, y - 100 * s, 55 * s, "#e9ecef", ink, 6)
    circle(ctx, x, y - 100 * s, 18 * s, "#212529")
    rrect(ctx, x - 90 * s, y - 250 * s, 180 * s, 50 * s, 8)
    fill_stroke(ctx, "#e63946", ink, 6)
    text(ctx, "ON AIR", x, y - 224 * s, 36 * s, "#ffffff")


# ---------- scenes ----------
def w0(ctx, lt, d):
    classroom(ctx, lt)
    chalk_text(ctx, "WILLIE NELSON", 540, 270, 115, prog(lt, 0.0, 0.5), T["chalk"])
    chalk_text(ctx, "got a tax bill:", 540, 410, 80, prog(lt, 0.6, 0.4), T["chalk"])
    # chalk envelope
    chalk_line(ctx, [(330, 500), (750, 500), (750, 700), (330, 700), (330, 500), (540, 610), (750, 500)],
               prog(lt, 0.8, 0.7), T["chalk"], 8)
    v = 3.2e7 * ease_out(prog(lt, 1.4, 1.1))
    chalk_text(ctx, money(v, "$"), 540, 860, 145, prog(lt, 1.4, 0.15), T["yellow"])
    chalk_circle(ctx, 540, 860, 420, 110, prog(lt, 2.5, 0.4), T["pink"], 9)
    prof_on(ctx, lt, [(0, (540, 280)), (0.7, (540, 600)), (1.5, (540, 860))],
            brow=-0.2 + 1.1 * prog(lt, 1.9, 0.4), impact_at=2.55)


def w1(ctx, lt, d):
    classroom(ctx, lt)
    chalk_text(ctx, "HIS ACCOUNTANTS", 540, 260, 95, prog(lt, 0.0, 0.4), T["chalk"])
    # chalk umbrella = "shelter"
    up = prog(lt, 0.5, 0.8)
    arc = [(540 + 300 * math.cos(math.pi + k * math.pi / 20), 560 + 220 * math.sin(math.pi + k * math.pi / 20))
           for k in range(21)]
    chalk_line(ctx, arc + [(240, 560)], up, T["pink"], 10)
    chalk_line(ctx, [(540, 340), (540, 760), (500, 800)], prog(lt, 1.0, 0.4), T["chalk"], 9)
    for i in range(5):
        chalk_text(ctx, "$", 380 + i * 80, 680 + 10 * math.sin(lt * 4 + i), 70, prog(lt, 1.2 + i * 0.1, 0.2),
                   T["yellow"])
    chalk_text(ctx, "TAX SHELTERS", 540, 910, 110, prog(lt, 1.6, 0.5), T["yellow"], rot=-0.03)
    prof_on(ctx, lt, [(0, (540, 260)), (0.6, (540, 450)), (1.3, (540, 680)), (1.8, (540, 910))],
            brow=0.3)


def w2(ctx, lt, d, ink="#111111"):
    bg(ctx, "#1d3557", "#457b9d")
    halftone(ctx, "#ffffff", 0.05)
    # the umbrella of shelters gets blown away
    fly = ease_in(prog(lt, 0.6, 0.9))
    ctx.save()
    ctx.translate(lerp(540, 1300, fly), lerp(760, 200, fly))
    ctx.rotate(fly * 3)
    poly(ctx, [(-260, 0), (-180, -130), (0, -190), (180, -130), (260, 0)], "#e63946", ink, 8)
    line(ctx, [(0, 0), (0, 260)], ink, 10)
    ctx.restore()
    speed_lines(ctx, lt, 0.5 * prog(lt, 0.5, 0.3), "#ffffff")
    ep = back(prog(lt, 0.0, 0.4))
    envelope(ctx, 540, 1150, 1.5 * ep + 0.01, open_=ease_out(prog(lt, 0.4, 0.6)), ink=ink, rot=-0.05)
    stamp(ctx, "DENIED", 540, 360, prog(lt, 0.7, 0.3), color="#ffd60a", rot=0.1, size=150)
    text(ctx, "COMING FOR EVERYTHING", 540, 560, 68, "#ffffff", ink=ink, ow=10,
         scale=back(prog(lt, 1.6, 0.35)))


def w3(ctx, lt, d, ink="#111111"):
    bg(ctx, "#ffb703", "#fb8500")
    rays(ctx, 540, 700, "#ffffff", 14, lt * 0.5, 0.14)
    rrect(ctx, -20, 1050, 1120, 500, 0)
    fill_stroke(ctx, "#6a994e")
    items = [(220, 1050, barn, "RANCH"), (540, 1050, studio, "STUDIO"), (860, 1050, None, "GOLF")]
    for i, (x, y, fn, lab) in enumerate(items):
        p = back(prog(lt, 0.05 + i * 0.7, 0.35))
        if p <= 0:
            continue
        if fn:
            fn(ctx, x, y, 0.9 * p + 0.01, ink)
        else:
            golf_flag(ctx, x, y, 1.0 * p + 0.01, lt * 6, ink)
        text(ctx, lab, x, 1180, 62, "#ffffff", ink=ink, ow=9, scale=p)
        stamp(ctx, "SEIZED", x, y - 360, prog(lt, 0.35 + i * 0.7, 0.25), color="#c1121f",
              rot=(-0.15, 0.1, -0.08)[i], size=66)
    text(ctx, "ALL TAKEN", 540, 300, 150, "#c1121f", ink=ink, ow=16, scale=back(prog(lt, 2.2, 0.35)))


def w4(ctx, lt, d):
    classroom(ctx, lt)
    chalk_text(ctx, "AUCTION!", 540, 280, 140, prog(lt, 0.0, 0.4), T["pink"], rot=-0.04)
    # chalk gavel
    sw = abs(math.sin(lt * 5)) * (1 - prog(lt, 1.2, 0.1))
    gx, gy = 540, 560
    ang = -0.5 + 0.5 * sw
    pts = [(gx - 200 * math.cos(ang), gy - 200 * math.sin(ang)), (gx + 120 * math.cos(ang), gy + 120 * math.sin(ang))]
    chalk_line(ctx, pts, prog(lt, 0.3, 0.3), T["chalk"], 14)
    hx, hy = pts[1]
    chalk_line(ctx, [(hx - 50 * math.sin(ang), hy + 50 * math.cos(ang)), (hx + 50 * math.sin(ang), hy - 50 * math.cos(ang))],
               prog(lt, 0.5, 0.2), T["chalk"], 40)
    for i, s in enumerate(["guitars?", "furniture?", "memories..."]):
        chalk_text(ctx, s, 540, 760 + i * 95, 72, prog(lt, 0.6 + i * 0.3, 0.3), T["chalk"])
    prof_on(ctx, lt, [(0, (540, 280)), (0.6, (600, 560)), (0.8, (540, 760)), (1.3, (540, 950))],
            brow=-0.7 * prog(lt, 0.3, 0.3), impact_at=1.25)


def w5(ctx, lt, d, ink="#111111"):
    bg(ctx, "#2b2d42", "#3d405b")
    # spotlight on an empty stage
    ctx.save()
    ctx.move_to(440, 0)
    ctx.line_to(640, 0)
    ctx.line_to(900, 1450)
    ctx.line_to(180, 1450)
    ctx.close_path()
    rgba(ctx, "#fff3b0", 0.16 + 0.04 * math.sin(lt * 7))
    ctx.fill()
    ctx.restore()
    ellipse(ctx, 540, 1450, 360, 60, "#fff3b0", alpha=0.25)
    sp = back(prog(lt, 0.0, 0.4))
    silhouette(ctx, 500, 1450, 1.3 * sp + 0.01, color="#000000")
    guitar(ctx, 700, 1200, 0.9 * sp + 0.01, rot=0.35 + 0.05 * math.sin(lt * 2), ink=ink)
    text(ctx, "BROKE", 540, 300, 170, "#ffd60a", ink=ink, ow=16, scale=back(prog(lt, 0.4, 0.35)))
    qp = prog(lt, 1.0, 0.4)
    text(ctx, "?", 860 + 10 * math.sin(lt * 5), 640, 260, "#ffffff", ink=ink, ow=14, scale=back(qp), rot=0.15)
    text(ctx, "?", 220, 720 + 10 * math.sin(lt * 6), 180, "#ffffff", ink=ink, ow=12,
         scale=back(prog(lt, 1.3, 0.4)), rot=-0.2)


def w6(ctx, lt, d, ink="#111111"):
    bg(ctx, "#ffafcc", "#cdb4db")
    rays(ctx, 540, 640, "#ffffff", 18, -lt * 0.7, 0.2)
    rp = back(prog(lt, 0.0, 0.4))
    record(ctx, 540, 640, 330 * rp + 1, lt * 6, ink)
    text(ctx, "THE IRS TAPES", 540, 230, 110, "#ffffff", ink=ink, ow=14, scale=back(prog(lt, 0.5, 0.35)))
    pp = prog(lt, 1.4, 0.4)
    phone(ctx, 300, 1250, 1.2 * back(pp) + 0.01, ring=lt if pp >= 1 else 0, ink=ink)
    if pp >= 1:
        for k in range(3):
            a = 0.4 + 0.08 * k
            line(ctx, [(430 + 40 * k, 1110 - 30 * k), (470 + 40 * k, 1070 - 30 * k)], ink, 10,
                 alpha=0.5 + 0.5 * math.sin(lt * 20 + k))
    text(ctx, "CALL NOW!", 740, 1270, 90, "#ffd60a", ink=ink, ow=12, scale=back(prog(lt, 1.8, 0.35)), rot=-0.06)
    for i in range(10):
        cp = prog(lt, 2.0 + i * 0.08, 0.9)
        if cp > 0:
            bill(ctx, 120 + (i * 93) % 840, lerp(-80, 1450, ease_in(cp)), lt * 3 + i, random.Random(i), 0.8)


def w7(ctx, lt, d):
    classroom(ctx, lt)
    chalk_text(ctx, "THE FANS", 540, 270, 120, prog(lt, 0.0, 0.4), T["yellow"])
    chalk_text(ctx, "BOUGHT IT", 300, 470, 80, prog(lt, 0.5, 0.4), T["chalk"])
    chalk_text(ctx, "GAVE IT BACK", 760, 470, 80, prog(lt, 1.4, 0.4), T["pink"])
    # arrow loop: from auction to Willie and back
    arc = [(540 + 260 * math.cos(math.pi - k * math.pi / 16), 720 - 160 * math.sin(math.pi - k * math.pi / 16))
           for k in range(17)]
    chalk_line(ctx, arc, prog(lt, 0.9, 0.7), T["chalk"], 10)
    chalk_line(ctx, [(760, 690), (800, 720), (840, 680)], prog(lt, 1.6, 0.2), T["chalk"], 10)
    # chalk heart
    hp = prog(lt, 2.0, 0.6)
    heart = [(540 + 16 * math.sin(t) ** 3 * 9, 880 - (13 * math.cos(t) - 5 * math.cos(2 * t) - 2 * math.cos(3 * t)
              - math.cos(4 * t)) * 9) for t in [k * 2 * math.pi / 30 for k in range(31)]]
    chalk_line(ctx, heart, hp, T["pink"], 10)
    prof_on(ctx, lt, [(0, (540, 270)), (0.6, (300, 470)), (1.4, (760, 470)), (2.1, (540, 880))],
            brow=0.9 * prog(lt, 1.6, 0.4))


def w8(ctx, lt, d):
    classroom(ctx, lt)
    chalk_text(ctx, "$32,000,000", 540, 280, 120, prog(lt, 0.0, 0.3), T["chalk"])
    chalk_line(ctx, [(190, 300), (890, 260)], prog(lt, 0.5, 0.3), T["pink"], 14)
    chalk_text(ctx, "PAID OFF", 540, 440, 130, prog(lt, 0.8, 0.4), T["yellow"], rot=-0.04)
    chalk_text(ctx, "it all began with...", 540, 620, 75, prog(lt, 1.8, 0.5), T["chalk"])
    # the same chalk envelope as the first scene
    chalk_line(ctx, [(330, 700), (750, 700), (750, 900), (330, 900), (330, 700), (540, 810), (750, 700)],
               prog(lt, 2.3, 0.8), T["chalk"], 8)
    chalk_text(ctx, "ONE LETTER", 540, 980, 90, prog(lt, 2.9, 0.4), T["pink"])
    prof_on(ctx, lt, [(0, (540, 280)), (0.9, (540, 440)), (1.9, (540, 620)), (2.5, (540, 800))],
            brow=0.6 - 0.8 * prog(lt, 2.4, 0.4), impact_at=1.0)


SCENES = [w0, w1, cut(w2, -0.6, 3), cut(w3, -0.8, 4), w4, cut(w5, 0.2), cut(w6, 0.9, 2), w7, w8]
TRANS = ["page", "flash", "stripes", "zoom", "iris", "glitch", "whip", "spin"]
