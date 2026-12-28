"""Howard Schultz buys Starbucks (1987, $3.8M): scenes for the Prof. Ledger Short. See toon/README.md."""
from kit import *  # noqa: F401,F403

HOOK = ("$3,800,000", "FOR STARBUCKS")


def cup(ctx, x, y, s, ink="#111111", color="#ffffff", sleeve="#a47148", steam=0.0, t=0.0, rot=0.0):
    """A plain paper coffee cup with lid (no logo); (x, y) = bottom centre."""
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(rot)
    ctx.scale(s, s)
    poly(ctx, [(-70, -230), (70, -230), (52, 0), (-52, 0)], color, ink, 8)
    poly(ctx, [(-64, -160), (64, -160), (58, -80), (-58, -80)], sleeve, ink, 6)
    rrect(ctx, -82, -262, 164, 36, 12)
    fill_stroke(ctx, "#f1f1f1", ink, 7)
    if steam > 0:
        for k in range(3):
            pts = [(-30 + k * 30 + 14 * math.sin(t * 4 + k + j * 0.9), -280 - j * 28) for j in range(6)]
            line(ctx, pts, "#ffffff", 8, alpha=0.6 * steam)
    ctx.restore()


def sack(ctx, x, y, s, ink="#111111", label="BEANS"):
    """A burlap sack of coffee beans; (x, y) = bottom centre."""
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    poly(ctx, [(-130, 0), (130, 0), (115, -230), (60, -270), (-60, -270), (-115, -230)], "#c9a26b", ink, 9)
    line(ctx, [(-60, -255), (60, -255)], "#7f5539", 10)
    for k in range(7):
        circle(ctx, -50 + k * 17, -282 - 8 * math.sin(k), 13, "#5e3023", ink, 4)
    text(ctx, label, 0, -110, 52, "#5e3023")
    ctx.restore()


def bar_front(ctx, x, y, s, ink="#111111", awning="#e63946", lit=1.0):
    """A small espresso bar storefront with a striped awning; (x, y) = bottom centre."""
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    rrect(ctx, -150, -330, 300, 330, 8)
    fill_stroke(ctx, "#fefae0", ink, 8)
    rrect(ctx, -120, -230, 150, 150, 6)
    fill_stroke(ctx, "#ffd166" if lit > 0.5 else "#adb5bd", ink, 6)
    rrect(ctx, 50, -220, 70, 220, 6)
    fill_stroke(ctx, "#6f4518", ink, 6)
    for k in range(5):
        col = awning if k % 2 == 0 else "#ffffff"
        poly(ctx, [(-160 + k * 64, -330), (-96 + k * 64, -330), (-96 + k * 64, -270), (-160 + k * 64, -270)],
             col, ink, 5)
    ctx.restore()


def sale_sign(ctx, x, y, s, p, ink="#111111", rot=0.0):
    if p <= 0:
        return
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(rot + 0.15 * math.sin(p * 10) * (1 - p))
    ctx.scale(s * back(p) + 0.01, s * back(p) + 0.01)
    line(ctx, [(-120, 50), (-120, 230)], ink, 8)
    line(ctx, [(120, 50), (120, 230)], ink, 8)
    rrect(ctx, -200, -120, 400, 170, 14)
    fill_stroke(ctx, "#ffffff", ink, 9)
    text(ctx, "FOR SALE", 0, -30, 88, "#e63946")
    ctx.restore()


def s0(ctx, lt, d):
    classroom(ctx, lt)
    chalk_text(ctx, "HOWARD SCHULTZ", 540, 260, 105, prog(lt, 0.0, 0.5), T["chalk"])
    chalk_text(ctx, "BOUGHT", 300, 420, 80, prog(lt, 0.6, 0.3), T["chalk"])
    chalk_text(ctx, "STARBUCKS", 640, 420, 95, prog(lt, 0.9, 0.4), T["pink"])
    v = 3.8e6 * ease_out(prog(lt, 1.6, 1.2))
    chalk_text(ctx, money(v, "$"), 540, 620, 160, prog(lt, 1.6, 0.15), T["yellow"])
    chalk_line(ctx, [(170, 730), (910, 730)], prog(lt, 2.8, 0.3), T["yellow"], 10)
    # a chalk cup under the number
    pc = prog(lt, 3.0, 0.6)
    chalk_line(ctx, [(470, 820), (610, 820), (590, 990), (490, 990), (470, 820)], pc, T["chalk"], 8)
    chalk_line(ctx, [(500, 800), (520, 770), (500, 740)], prog(lt, 3.5, 0.3), T["chalk"], 6)
    chalk_line(ctx, [(560, 800), (580, 770), (560, 740)], prog(lt, 3.6, 0.3), T["chalk"], 6)
    prof_on(ctx, lt, [(0, (540, 270)), (0.9, (640, 420)), (1.7, (540, 620)), (3.1, (540, 900))],
            brow=0.9 * prog(lt, 1.8, 0.4), impact_at=2.9)


def s1(ctx, lt, d, ink="#111111"):
    bg(ctx, "#ede0d4", "#b08968")
    halftone(ctx, "#7f5539", 0.08)
    # wooden shelf with sacks
    rrect(ctx, -20, 1180, 1120, 40, 0)
    fill_stroke(ctx, "#7f5539", ink, 7)
    for k, sx in enumerate((200, 430, 660, 890)):
        sp = back(prog(lt, 0.1 + k * 0.18, 0.35))
        if sp > 0:
            sack(ctx, sx, 1180, 0.85 * sp + 0.01, ink)
    text(ctx, "ONLY BEANS", 540, 300, 125, "#ffffff", ink=ink, ow=14, scale=back(prog(lt, 0.3, 0.3)))
    # a cup appears ... and gets crossed out
    cp = back(prog(lt, 1.6, 0.35))
    cup(ctx, 540, 820, 1.1 * cp + 0.01, ink)
    line(ctx, partial([(380, 500), (700, 860)], prog(lt, 2.1, 0.2))[0], "#e63946", 26)
    line(ctx, partial([(700, 500), (380, 860)], prog(lt, 2.25, 0.2))[0], "#e63946", 26)
    stamp(ctx, "NOT ONE CUP", 540, 1380, prog(lt, 2.4, 0.3), color="#e63946", rot=-0.06, size=100)


def s2(ctx, lt, d, ink="#111111"):
    bg(ctx, "#ffb703", "#fb8500")
    rays(ctx, 540, 500, "#ffffff", 16, lt * 0.5, 0.18)
    px = lerp(-200, 1300, prog(lt, 0.0, 1.4))
    plane(ctx, px, 330 - 60 * prog(lt, 0.0, 1.4), 1.0)
    text(ctx, "MILAN", 540, 250, 150, "#ffffff", ink=ink, ow=16, scale=back(prog(lt, 0.5, 0.35)))
    # espresso bars pop up along the street, one after another
    rrect(ctx, -20, 1300, 1120, 240, 0)
    fill_stroke(ctx, "#6c757d", ink, 7)
    fronts = [(170, 900, "#e63946"), (540, 900, "#2a9d8f"), (910, 900, "#3a86ff"),
              (170, 1300, "#8338ec"), (540, 1300, "#e63946"), (910, 1300, "#2a9d8f")]
    for i, (fx, fy, col) in enumerate(fronts):
        fp = back(prog(lt, 0.9 + i * 0.22, 0.3))
        if fp > 0:
            bar_front(ctx, fx, fy, 1.0 * fp + 0.01, ink, awning=col)
    for k in range(3):
        cp = back(prog(lt, 2.3 + k * 0.15, 0.3))
        if cp > 0:
            cup(ctx, 300 + k * 240, 560, 0.55 * cp + 0.01, ink, color="#ffffff", steam=1.0, t=lt)


def s3(ctx, lt, d):
    classroom(ctx, lt)
    chalk_text(ctx, "THE OWNERS:", 540, 260, 100, prog(lt, 0.0, 0.4), T["chalk"])
    chalk_text(ctx, "COFFEE BARS?", 540, 440, 120, prog(lt, 0.4, 0.5), T["chalk"])
    chalk_line(ctx, [(180, 470), (900, 410)], prog(lt, 1.1, 0.3), T["pink"], 14)
    chalk_text(ctx, "NO.", 540, 590, 120, prog(lt, 1.3, 0.2), T["pink"])
    chalk_text(ctx, "HE QUIT!", 540, 840, 190, prog(lt, 1.9, 0.3), T["yellow"], rot=-0.06)
    prof_on(ctx, lt, [(0, (540, 270)), (0.5, (540, 440)), (1.3, (540, 590)), (1.9, (540, 840))],
            brow=-0.5 + 1.4 * prog(lt, 1.9, 0.3), impact_at=2.0)


def s4(ctx, lt, d):
    classroom(ctx, lt)
    n = int(242 * ease_out(prog(lt, 0.2, 1.4)))
    chalk_text(ctx, f"{n} PITCHES", 540, 260, 110, prog(lt, 0.0, 0.2), T["chalk"])
    # a grid of dots: 217 turn into pink crosses
    no = int(217 * ease_out(prog(lt, 2.2, 1.6)))
    for i in range(242):
        r, c = divmod(i, 22)
        x, y = 150 + c * 37, 380 + r * 46
        if i >= n:
            break
        if i < no:
            chalk_line(ctx, [(x - 11, y - 11), (x + 11, y + 11)], 1.0, T["pink"], 5)
            chalk_line(ctx, [(x + 11, y - 11), (x - 11, y + 11)], 1.0, T["pink"], 5)
        else:
            chalk_circle(ctx, x, y, 8, 8, 1.0, T["chalk"], 4)
    chalk_text(ctx, f"{no} SAID NO", 540, 950, 110, prog(lt, 2.2, 0.2), T["yellow"])
    prof_on(ctx, lt, [(0, (540, 270)), (0.6, (540, 560)), (2.3, (540, 700)), (3.6, (540, 950))],
            brow=0.4 - 1.2 * prog(lt, 2.4, 0.6), impact_at=3.8)


def s5(ctx, lt, d, ink="#111111"):
    bg(ctx, "#1d3557", "#457b9d")
    halftone(ctx, "#ffffff", 0.05)
    rrect(ctx, -20, 1340, 1120, 200, 0)
    fill_stroke(ctx, "#6c757d", ink, 7)
    bp = back(prog(lt, 0.0, 0.4))
    bar_front(ctx, 300, 1340, 1.5 * bp + 0.01, ink, awning="#2a9d8f")
    # a queue forms outside
    for k in range(4):
        pp = back(prog(lt, 0.3 + k * 0.15, 0.3))
        if pp > 0:
            person(ctx, 590 + k * 110, 1460, 0.6 * pp + 0.01, jacket=("#e76f51", "#ffd166", "#8338ec", "#06d6a0")[k],
                   ink=ink, bob=5 * math.sin(lt * 6 + k))
    text(ctx, "IT WORKED", 540, 280, 125, "#ffd60a", ink=ink, ow=14, scale=back(prog(lt, 0.4, 0.3)))
    sale_sign(ctx, 760, 760, 1.2, prog(lt, 1.8, 0.4), ink, rot=0.06)
    if prog(lt, 1.8, 0.1) > 0:
        burst(ctx, 900, 560, 70 * back(prog(lt, 1.8, 0.3)), "#ffffff", ink, 10, lt)


def s6(ctx, lt, d):
    classroom(ctx, lt)
    chalk_text(ctx, "HE BUYS IT ALL", 540, 260, 105, prog(lt, 0.0, 0.5), T["chalk"])
    for i in range(6):  # six chalk shopfronts
        x = 200 + i * 136
        sp = prog(lt, 0.8 + i * 0.1, 0.3)
        chalk_line(ctx, [(x - 50, 560), (x - 50, 440), (x + 50, 440), (x + 50, 560), (x - 50, 560)], sp, T["chalk"], 6)
        chalk_line(ctx, [(x - 58, 440), (x, 395), (x + 58, 440)], sp, T["pink"], 6)
    chalk_text(ctx, "6 STORES", 540, 650, 100, prog(lt, 1.1, 0.4), T["yellow"])
    chalk_text(ctx, "+ THE NAME", 540, 770, 90, prog(lt, 1.9, 0.4), T["pink"], rot=0.04)
    chalk_line(ctx, [(170, 840), (910, 840)], prog(lt, 2.3, 0.3), T["chalk"], 10)
    chalk_text(ctx, "$3.8M", 540, 950, 150, prog(lt, 2.4, 0.3), T["yellow"])
    prof_on(ctx, lt, [(0, (540, 270)), (0.9, (540, 500)), (1.2, (540, 650)), (1.9, (540, 770)), (2.4, (540, 950))],
            brow=0.8 * prog(lt, 1.1, 0.4), impact_at=2.5)


def s7(ctx, lt, d, ink="#111111"):
    bg(ctx, "#081c15", "#2d6a4f")
    rays(ctx, 540, 760, "#95d5b2", 20, -lt * 0.7, 0.2)
    # a globe filling with dots
    gp = back(prog(lt, 0.0, 0.45))
    circle(ctx, 540, 820, 380 * gp + 1, "#48cae4", ink, 10)
    ellipse(ctx, 540, 820, 380 * gp + 1, 130 * gp + 1, None, ink, 5)
    ellipse(ctx, 540, 820, 130 * gp + 1, 380 * gp + 1, None, ink, 5)
    rnd = random.Random(7)
    pts = []
    while len(pts) < 160:
        a, r = rnd.uniform(0, 2 * math.pi), 350 * math.sqrt(rnd.random())
        pts.append((540 + r * math.cos(a), 820 + r * math.sin(a)))
    shown = int(160 * ease_out(prog(lt, 0.4, 1.8)))
    for i in range(shown):
        circle(ctx, pts[i][0], pts[i][1], 9, "#ffd166", ink, 3)
    v = int(40000 * ease_out(prog(lt, 0.4, 1.8)))
    text(ctx, f"{v:,}+", 540, 290, 150, "#ffd60a", ink=ink, ow=16)
    text(ctx, "STORES", 540, 1310, 120, "#ffffff", ink=ink, ow=14, scale=back(prog(lt, 0.6, 0.3)))
    if prog(lt, 2.2, 0.1) > 0:
        particles(ctx, lt, 14, 5, lambda c_, x_, y_, a_, r_: bill(c_, x_, y_, a_, r_, 0.9),
                  area=(0, 0, W, 1450), speed=(250, 450))


def s8(ctx, lt, d):
    classroom(ctx, lt)
    chalk_text(ctx, "40,000 STORES", 540, 280, 110, prog(lt, 0.0, 0.4), T["chalk"])
    chalk_text(ctx, "THE PRICE?", 540, 470, 140, prog(lt, 0.6, 0.4), T["pink"], rot=-0.04)
    chalk_text(ctx, "?", 540 + 8 * math.sin(lt * 8), 760, 260, prog(lt, 1.1, 0.3), T["yellow"])
    chalk_circle(ctx, 540, 740, 170, 170, prog(lt, 1.4, 0.5), T["yellow"], 10)
    prof_on(ctx, lt, [(0, (540, 290)), (0.7, (540, 470)), (1.2, (540, 760))],
            brow=0.9 * prog(lt, 1.0, 0.3), impact_at=1.2)


SCENES = [s0, cut(s1, -0.3, 2), cut(s2, 0.9), s3, s4, cut(s5, 0.7, 3), s6, cut(s7, 1.0, 6), s8]
TRANS = ["iris", "page", "stripes", "whip", "zoom", "flash", "spin", "glitch"]
