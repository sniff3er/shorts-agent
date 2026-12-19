"""Dr. Dre and Beats sold to Apple for $3 billion (2014): scenes for the Prof. Ledger Short."""
from kit import *  # noqa: F401,F403

HOOK = ("$3,000,000,000", "HEADPHONES")


def headphones(ctx, x, y, s, color="#e63946", ink="#111111", chalk=None):
    """Over-ear headphones centred at (x, y); chalk=colour draws them as chalk lines."""
    if chalk:
        pts = [(x - 150 * s + 300 * s * (a / 20), y - 40 * s - 170 * s * math.sin(math.pi * a / 20)) for a in range(21)]
        chalk_line(ctx, pts, 1.0, chalk, 12)
        for sx in (-1, 1):
            chalk_circle(ctx, x + sx * 150 * s, y + 30 * s, 55 * s, 80 * s, 1.0, chalk, 10)
        return
    ctx.new_path()
    ctx.arc(x, y - 20 * s, 160 * s, math.pi, 2 * math.pi)
    rgba(ctx, ink)
    ctx.set_line_width(46 * s)
    ctx.stroke()
    ctx.new_path()
    ctx.arc(x, y - 20 * s, 160 * s, math.pi, 2 * math.pi)
    rgba(ctx, color)
    ctx.set_line_width(30 * s)
    ctx.stroke()
    for sx in (-1, 1):
        ellipse(ctx, x + sx * 160 * s, y + 30 * s, 62 * s, 90 * s, color, ink, 9)
        circle(ctx, x + sx * 160 * s, y + 30 * s, 26 * s, "#ffffff", ink, 6)


def apple_fruit(ctx, x, y, s, ink="#111111"):
    circle(ctx, x - 50 * s, y, 95 * s, "#e63946", ink, 9)
    circle(ctx, x + 50 * s, y, 95 * s, "#e63946", ink, 9)
    ellipse(ctx, x, y + 10 * s, 120 * s, 95 * s, "#e63946")
    line(ctx, [(x, y - 80 * s), (x + 10 * s, y - 150 * s)], "#6f4518", 12 * s)
    ellipse(ctx, x + 60 * s, y - 130 * s, 50 * s, 22 * s, "#52b788", ink, 7, rot=-0.5)


def d0(ctx, lt, d):
    classroom(ctx, lt)
    chalk_text(ctx, "DR. DRE", 300, 280, 130, prog(lt, 0.0, 0.5), T["yellow"])
    if lt > 0.4:
        headphones(ctx, 760, 420, 0.75 * min(1, back(prog(lt, 0.4, 0.4))), chalk=T["chalk"])
    chalk_text(ctx, "$3,000,000,000", 520, 750, 130, prog(lt, 0.8, 0.9), T["pink"])
    chalk_line(ctx, [(120, 840), (930, 830)], prog(lt, 1.6, 0.25), T["pink"])
    prof_on(ctx, lt, [(0, (300, 290)), (0.8, (560, 760))], brow=0.9 * prog(lt, 1.2, 0.2), impact_at=1.6)


def d1(ctx, lt, d, ink="#111111"):
    bg(ctx, "#ffb703", "#fb8500")
    rays(ctx, 540, 1100, "#ffffff", 16, lt * 0.4, 0.15)
    rrect(ctx, -20, 1250, W + 40, 700, 0)
    fill_stroke(ctx, "#6c757d", ink, 8)
    for x in range(0, W, 180):
        rrect(ctx, x + 40, 1330, 100, 18, 6)
        fill_stroke(ctx, "#f8f9fa")
    sp = back(prog(lt, 0.0, 0.4))  # street sign
    line(ctx, [(220, 1260), (220, 1260 - 560 * sp)], "#495057", 20)
    rrect(ctx, 60, 1260 - 620 * sp, 320, 110 * sp + 1, 12)
    fill_stroke(ctx, "#2b9348", ink, 8)
    text(ctx, "COMPTON", 220, 1260 - 565 * sp, 62 * sp, "#ffffff")
    x = lerp(1250, 700, back(prog(lt, 0.3, 0.4)))
    person(ctx, x, 1400, 0.85, jacket="#212529", ink=ink, arm_r=1.9 + 0.2 * math.sin(lt * 10),
           bob=abs(math.sin(lt * 8)) * 16)
    circle(ctx, x + 130, 850 - abs(math.sin(lt * 8)) * 16, 28, "#adb5bd", ink, 6)  # microphone
    for k in range(4):
        q = (lt * 0.9 + k * 0.25) % 1
        text(ctx, "♪", x - 200 + k * 90, 820 - 400 * q, 90, "#ffffff", font="DejaVu Sans", ink=ink, ow=6, alpha=1 - q)
    stamp(ctx, "NOT AN ENGINEER", W / 2, 330, prog(lt, 1.2, 0.35), size=86)


def d2(ctx, lt, d):
    classroom(ctx, lt)
    chalk_text(ctx, "2008", 250, 280, 110, prog(lt, 0.0, 0.3), T["pink"], rot=-0.08)
    chalk_text(ctx, "BEATS", 600, 420, 220, prog(lt, 0.3, 0.6), T["yellow"])
    for k, x in enumerate((360, 680)):  # two stick figures shaking hands
        p = prog(lt, 0.8 + k * 0.2, 0.5)
        chalk_circle(ctx, x, 640, 40, 40, p, None, 8)
        chalk_line(ctx, [(x, 680), (x, 860)], p)
        chalk_line(ctx, [(x - 60, 960), (x, 860), (x + 60, 960)], p)
    chalk_line(ctx, [(300, 760), (360, 720), (520, 760), (680, 720), (740, 760)], prog(lt, 1.3, 0.4))
    chalk_text(ctx, "DRE + IOVINE", 520, 1000, 70, prog(lt, 1.5, 0.4))
    prof_on(ctx, lt, [(0, (250, 290)), (0.5, (600, 420)), (1.5, (520, 740))], brow=0.4)


def d3(ctx, lt, d, ink="#111111"):
    bg(ctx, "#3a0ca3", "#7209b7")
    for k in range(5):  # bass waves
        r = ((lt * 420 + k * 160) % 800) + 120
        circle(ctx, W / 2, 760, r, None, "#f72585", 14, alpha=max(0, 1 - r / 920))
    pulse = 1 + 0.06 * abs(math.sin(lt * 14))
    headphones(ctx, W / 2, 760, 1.6 * pulse * back(prog(lt, 0, 0.4)), "#e63946", ink)
    text(ctx, "BASS", W / 2, 300, 150 * back(prog(lt, 0.3, 0.3)), "#ffd166", ink=ink, ow=16,
         rot=0.05 * math.sin(lt * 20))
    tp = back(prog(lt, 0.9, 0.35))  # swinging price tag
    if tp > 0:
        ctx.save()
        ctx.translate(800, 1120)
        ctx.rotate(0.3 * math.sin(lt * 4))
        rrect(ctx, -140 * tp, 0, 280 * tp, 150 * tp, 20)
        fill_stroke(ctx, "#ffd166", ink, 8)
        text(ctx, "$$$", 0, 75 * tp, 90 * tp, "#2b9348")
        ctx.restore()


def d4(ctx, lt, d, ink="#111111"):
    bg(ctx, "#343a40", "#111111")
    poly(ctx, [(0, 200), (W, 200), (W, 1500), (0, 1500)], "#495057")  # tunnel
    for k in range(6):
        y0 = 200 + k * 90
        line(ctx, [(0, y0), (W, y0)], "#6c757d", 6)
    cols = ["#e63946", "#ffd166", "#3a86ff", "#06d6a0", "#f72585"]
    for k in range(5):
        x = lerp(-200, 1300, ((lt * 0.35 + k * 0.22) % 1.2) / 1.2)
        person(ctx, x, 1450, 0.75, jacket=cols[k], ink=ink, bob=abs(math.sin(lt * 7 + k)) * 14)
        headphones(ctx, x, 1450 - 450 * 0.75 - abs(math.sin(lt * 7 + k)) * 14, 0.42, cols[(k + 2) % 5], ink)
    if (lt * 3) % 1 < 0.12:  # camera flashes
        ctx.set_source_rgba(1, 1, 1, 0.55)
        ctx.paint()
    text(ctx, "EVERY TUNNEL", W / 2, 330, 100 * back(prog(lt, 0.1, 0.3)), "#ffffff", ink=ink, ow=14)
    text(ctx, "EVERY VIDEO", W / 2, 470, 100 * back(prog(lt, 1.4, 0.3)), "#ffd166", ink=ink, ow=14)


def d5(ctx, lt, d):
    classroom(ctx, lt)
    chalk_text(ctx, "PREMIUM HEADPHONES", 520, 260, 84, prog(lt, 0, 0.5))
    p = prog(lt, 0.4, 1.0)
    chalk_circle(ctx, 400, 650, 260, 260, prog(lt, 0.2, 0.4))
    if p > 0:
        pts = [(400, 650)] + [(400 + 250 * math.cos(a), 650 + 250 * math.sin(a))
                              for a in np.linspace(-math.pi / 2, -math.pi / 2 + 2 * math.pi * 0.62 * p, 30)] + [(400, 650)]
        poly(ctx, pts, T["yellow"], alpha=0.35)
    chalk_text(ctx, "BEATS", 400, 600, 90, prog(lt, 1.1, 0.3), T["yellow"])
    chalk_text(ctx, "6 YEARS", 800, 520, 96, prog(lt, 0.9, 0.3), T["pink"], rot=0.1)
    chalk_text(ctx, "#1", 800, 760, 170, prog(lt, 1.4, 0.3), T["yellow"])
    prof_on(ctx, lt, [(0, (520, 270)), (0.7, (400, 650)), (1.5, (800, 760))], brow=0.6)


def d6(ctx, lt, d, ink="#111111"):
    bg(ctx, "#e9ecef", "#adb5bd")
    halftone(ctx, "#000000", 0.08)
    dx, _ = shake(lt, 14 * (math.sin(lt * 9) > 0.6))
    rrect(ctx, 290 + dx, 300, 500, 1100, 20)  # door
    fill_stroke(ctx, "#8d6e63", ink, 12)
    for r in range(2):
        rrect(ctx, 350 + dx, 380 + r * 500, 380, 420, 14)
        fill_stroke(ctx, "#a1887f", ink, 7)
    circle(ctx, 720 + dx, 860, 26, "#ffd166", ink, 7)
    for k, (x, y) in enumerate(((170, 480), (900, 760), (200, 1100))):
        kp = back(prog(lt, 0.15 + k * 0.3, 0.25))
        text(ctx, "KNOCK!", x, y, 90 * kp, "#e63946", ink=ink, ow=12, rot=(-0.2, 0.15, -0.1)[k])
    ap = back(prog(lt, 0.9, 0.4))
    if ap > 0:
        ctx.save()
        ctx.translate(540, 660)
        ctx.scale(ap, ap)
        apple_fruit(ctx, 0, 0, 1.4, ink)
        ctx.restore()


def d7(ctx, lt, d, ink="#111111"):
    bg(ctx, "#2b9348", "#004b23")
    rays(ctx, W / 2, 700, "#ffd166", 22, lt, 0.22)
    particles(ctx, lt, 24, 6, lambda c, x, y, a, r: bill(c, x, y, a, r, 1.0), speed=(350, 750))
    burst(ctx, W / 2, 700, 470 * back(prog(lt, 0, 0.3)), "#ffd166", ink, 18, lt * 0.5)
    n = 3_000_000_000 * ease_out(prog(lt, 0.05, 1.0))
    text(ctx, money(n, "$"), W / 2, 700, 112, "#e63946", ink=ink, ow=16, shadow=True)
    stamp(ctx, "BIGGEST DEAL", W / 2, 1180, prog(lt, 1.1, 0.35), color="#ffffff", size=110)
    text(ctx, "IN APPLE'S HISTORY", W / 2, 1330, 66 * back(prog(lt, 1.4, 0.3)), "#ffffff", ink=ink, ow=10)


def d8(ctx, lt, d):
    classroom(ctx, lt)
    pts = [(330, 520), (300, 330), (420, 440), (520, 270), (620, 440), (740, 330), (710, 520), (330, 520)]
    chalk_line(ctx, pts, prog(lt, 0.0, 0.5), T["yellow"], 12)
    chalk_text(ctx, "HIGHEST-PAID", 520, 680, 120, prog(lt, 0.4, 0.5))
    chalk_text(ctx, "MUSICIAN ALIVE", 520, 830, 110, prog(lt, 0.8, 0.5))
    chalk_text(ctx, "FORBES", 860, 280, 70, prog(lt, 1.2, 0.3), T["pink"], rot=0.12)
    prof_on(ctx, lt, [(0, (520, 400)), (0.8, (520, 760))], brow=0.9)


def d9(ctx, lt, d):
    classroom(ctx, lt)
    chalk_text(ctx, "ALL BECAUSE OF...", 520, 280, 100, prog(lt, 0, 0.6))
    if lt > 0.3:
        headphones(ctx, 520, 640, 1.2 * min(1, back(prog(lt, 0.3, 0.4))), chalk=T["yellow"])
    chalk_circle(ctx, 520, 640, 330, 260, prog(lt, 0.9, 0.5), T["pink"], 9)
    prof_on(ctx, lt, [(0, (520, 290)), (0.7, (520, 640))], brow=0.7, impact_at=1.2)


SCENES = [d0, cut(d1, 0.2), d2, cut(d3, 0.6), cut(d4, 0.4), d5, cut(d6, 1.0, 6), cut(d7, 1.0), d8, d9]
TRANS = ["whip", "page", "zoom", "stripes", "iris", "spin", "flash", "page", "zoom"]
