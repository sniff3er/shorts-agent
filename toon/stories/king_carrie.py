"""Stephen King / Carrie: scenes for the Prof. Ledger Short. See toon/README.md."""
from kit import *  # noqa: F401,F403

HOOK = ("$400,000", "FROM THE TRASH")



def trashcan(ctx, x, y, s, ink="#111111", lid=0.0, fill=True):
    poly(ctx, [(x - 150 * s, y - 320 * s), (x + 150 * s, y - 320 * s), (x + 115 * s, y), (x - 115 * s, y)],
         "#8d99ae" if fill else None, ink, 9)
    for k in (-70, 0, 70):
        line(ctx, [(x + k * s, y - 280 * s), (x + k * 0.8 * s, y - 30 * s)], ink if fill else T["chalk"], 6)
    ctx.save()
    ctx.translate(x - 170 * s, y - 320 * s)
    ctx.rotate(-lid)
    rrect(ctx, 0, -34 * s, 340 * s, 34 * s, 10)
    fill_stroke(ctx, "#adb5bd" if fill else None, ink, 9)
    rrect(ctx, 140 * s, -60 * s, 60 * s, 26 * s, 8)
    fill_stroke(ctx, "#adb5bd" if fill else None, ink, 7)
    ctx.restore()


def crumple(ctx, x, y, r, rot=0.0):
    rnd = random.Random(int(x * 7 + y))
    pts = [(x + r * (0.75 + 0.35 * rnd.random()) * math.cos(a + rot),
            y + r * (0.75 + 0.35 * rnd.random()) * math.sin(a + rot)) for a in np.linspace(0, 2 * math.pi, 11)[:-1]]
    poly(ctx, pts, "#fffdf2", "#111111", 6)
    line(ctx, [(x - r * 0.4, y - r * 0.1), (x, y + r * 0.2), (x + r * 0.4, y - r * 0.2)], "#999999", 4)


def trailer(ctx, x, y, s, ink="#111111"):
    rrect(ctx, x - 300 * s, y - 260 * s, 600 * s, 230 * s, 40 * s)
    fill_stroke(ctx, "#e9ecef", ink, 9)
    rrect(ctx, x - 300 * s, y - 170 * s, 600 * s, 30 * s, 0)
    fill_stroke(ctx, "#4dabf7")
    rrect(ctx, x - 230 * s, y - 220 * s, 140 * s, 90 * s, 10)
    fill_stroke(ctx, "#ffd166", ink, 7)
    rrect(ctx, x + 90 * s, y - 230 * s, 90 * s, 200 * s, 8)
    fill_stroke(ctx, "#8d6e63", ink, 7)
    for wx in (-200, 200):
        circle(ctx, x + wx * s, y - 20 * s, 45 * s, "#343a40", ink, 7)
    rrect(ctx, x - 340 * s, y - 300 * s, 680 * s, 50 * s, 25 * s)
    fill_stroke(ctx, "#ffffff", ink, 6)


def envelope(ctx, x, y, a, rnd, s=1.0):
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(a * 0.3)
    rrect(ctx, -80 * s, -50 * s, 160 * s, 100 * s, 6)
    fill_stroke(ctx, "#f7e1b5", "#111111", 5)
    line(ctx, [(-80 * s, -50 * s), (0, 10 * s), (80 * s, -50 * s)], "#111111", 5)
    ctx.restore()


def book(ctx, x, y, s, color="#e63946", rot=0.0):
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(rot)
    rrect(ctx, -60 * s, -85 * s, 120 * s, 170 * s, 8)
    fill_stroke(ctx, color, "#111111", 6)
    rrect(ctx, -60 * s, -85 * s, 18 * s, 170 * s, 4)
    fill_stroke(ctx, "#00000033")
    text(ctx, "C", 8 * s, -10 * s, 80 * s, "#ffffff", ink="#111111", ow=6)
    ctx.restore()


def snow(ctx, x, y, a, rnd):
    circle(ctx, x, y, rnd.uniform(5, 12), "#ffffff", alpha=0.85)


def heart(ctx, x, y, s, color="#e63946", alpha=1.0):
    ctx.new_path()
    ctx.move_to(x, y + 30 * s)
    ctx.curve_to(x - 60 * s, y - 10 * s, x - 30 * s, y - 60 * s, x, y - 25 * s)
    ctx.curve_to(x + 30 * s, y - 60 * s, x + 60 * s, y - 10 * s, x, y + 30 * s)
    fill_stroke(ctx, color, "#111111", 5, alpha)


def k0(ctx, lt, d):
    classroom(ctx, lt)
    chalk_text(ctx, "STEPHEN KING", 520, 300, 120, prog(lt, 0.0, 0.6), T["yellow"])
    trashcan(ctx, 330, 960, 0.8, ink=T["chalk"], fill=False)
    for k in range(3):
        p = prog(lt, 0.4 + k * 0.25, 0.5)
        if 0 < p < 1:
            circle(ctx, lerp(560 + k * 120, 330, ease_in(p)), lerp(520, 780, ease_in(p)) - 200 * math.sin(math.pi * p),
                   34, None, T["chalk"], 7, alpha=0.9)
    chalk_text(ctx, "1ST NOVEL", 720, 560, 84, prog(lt, 0.5, 0.4), T["pink"], rot=-0.06)
    chalk_line(ctx, [(720, 610), (620, 760), (450, 800)], prog(lt, 0.9, 0.4), T["pink"], 9)
    chalk_text(ctx, "TRASH!", 760, 900, 120, prog(lt, 1.3, 0.3), T["pink"], rot=0.06)
    prof_on(ctx, lt, [(0, (520, 320)), (1.2, (360, 760))], G["mouth"], brow=0.9 * prog(lt, 1.1, 0.2), impact_at=1.4)


def k1(ctx, lt, d, ink="#111111"):
    bg(ctx, "#2b2d42", "#5c677d")
    circle(ctx, 820, 330, 110, "#fdf0d5", alpha=0.9)
    for x, h in ((80, 520), (200, 600), (960, 560)):
        poly(ctx, [(x, 1250 - h), (x - 110, 1250), (x + 110, 1250)], "#1b4332", ink, 7)
    rrect(ctx, -20, 1250, W + 40, 700, 0)
    fill_stroke(ctx, "#f8f9fa", ink, 8)
    trailer(ctx, lerp(-400, 470, back(prog(lt, 0, 0.5))), 1290, 1.0)
    person(ctx, lerp(1300, 860, back(prog(lt, 0.4, 0.4))), 1450, 0.75, jacket="#6c757d", ink=ink,
           arm_r=0.8 + 0.2 * math.sin(lt * 8))
    bp = back(prog(lt, 0.8, 0.3))
    if bp > 0:
        burst(ctx, 980, 1010, 90 * bp, "#ffd166", "#111111", 12, lt)
        text(ctx, "26", 980, 1012, 76 * bp, "#111111")
    tp = back(prog(lt, 1.3, 0.3))
    if tp > 0:
        rrect(ctx, 800 - 200 * tp, 595 - 55 * tp, 400 * tp, 110 * tp, 14)
        fill_stroke(ctx, "#2f5d46", ink, 8)
        text(ctx, "TEACHER", 800, 595, 70 * tp, T["chalk"], font="Caveat Brush")
    particles(ctx, lt, 40, 2, snow, speed=(80, 200))


def k2(ctx, lt, d, ink="#111111"):
    bg(ctx, "#fff3b0", "#e09f3e")
    halftone(ctx, "#ffffff", 0.2)
    particles(ctx, lt, 16, 5, envelope, speed=(300, 600))
    spots = [(300, 420, -0.2), (760, 600, 0.15), (380, 860, 0.1), (720, 1120, -0.12), (420, 1300, 0.2)]
    n = 0
    for k, (x, y, r) in enumerate(spots):
        p = prog(lt, 0.15 + k * 0.38, 0.35)
        if p > 0:
            n = k + 1
            stamp(ctx, "REJECTED", x, y, p, rot=r, size=96)
    if n:
        burst(ctx, 890, 280, 120, "#e63946", "#111111", 12, lt)
        text(ctx, f"x{n}", 890, 284, 90 * back(prog(lt, 0.15 + (n - 1) * 0.38, 0.25)), "#ffffff", ink="#111111", ow=10)


def k3(ctx, lt, d, ink="#111111"):
    bg(ctx, "#ffcad4", "#f08080")
    rays(ctx, W / 2, 900, "#ffffff", 16, lt * 0.5, 0.18)
    trashcan(ctx, W / 2, 1420, 1.3, lid=0.9 * ease_out(prog(lt, 0, 0.4)))
    hy = lerp(1100, 700, ease_out(prog(lt, 0.3, 0.7)))
    ctx.save()  # wife's arm coming from the right, faceless
    ctx.translate(lerp(1200, 640, ease_out(prog(lt, 0.0, 0.4))), hy)
    rrect(ctx, 0, -40, 600, 80, 40)
    fill_stroke(ctx, "#9d4edd", ink, 9)
    circle(ctx, -10, 0, 52, "#f2c6a0", ink, 9)
    ctx.restore()
    for k in range(4):
        p = prog(lt, 0.6 + k * 0.12, 0.5)
        if p > 0:
            crumple(ctx, lerp(W / 2, 220 + k * 200, ease_out(p)), lerp(1000, 560 - (k % 2) * 90, ease_out(p)), 60, lt * 2 + k)
    bp = back(prog(lt, 1.3, 0.3))
    if bp > 0:
        ctx.save()
        ctx.translate(540, 300)
        ctx.scale(bp, bp)
        poly(ctx, [(140, 70), (230, 70), (290, 200)], "#ffffff", ink, 10)
        rrect(ctx, -330, -90, 660, 180, 80)
        fill_stroke(ctx, "#ffffff", ink, 10)
        text(ctx, "FINISH IT!", 0, 4, 100, "#e63946")
        ctx.restore()
    for k in range(5):
        hp2 = (lt * 0.8 + k * 0.2) % 1
        heart(ctx, 160 + k * 190, 1250 - 500 * hp2, 1.0, alpha=1 - hp2)


def k4(ctx, lt, d):
    classroom(ctx, lt)
    chalk_text(ctx, "ADVANCE:", 520, 300, 96, prog(lt, 0, 0.4))
    chalk_text(ctx, "$2,500", 520, 560, 230, prog(lt, 0.3, 0.6), T["yellow"])
    for k in range(3):
        p = prog(lt, 1.0 + k * 0.15, 0.2)
        circle(ctx, 360 + k * 140, 820, 50 * clamp(p * 2), None, T["chalk"], 8, alpha=0.9)
        chalk_text(ctx, "$", 360 + k * 140, 822, 60, p)
    chalk_text(ctx, "...that's it?", 640, 960, 80, prog(lt, 1.4, 0.4), T["pink"], rot=-0.05)
    prof_on(ctx, lt, [(0, (520, 320)), (0.5, (540, 560))], G["mouth"], brow=-0.6)


def k5(ctx, lt, d, ink="#111111"):
    bg(ctx, "#2ec4b6", "#006d77")
    rays(ctx, W / 2, 760, "#ffd166", 20, lt * 0.9, 0.25)
    particles(ctx, lt, 14, 8, lambda c, x, y, a, r: book(c, x, y, 0.8, r.choice(["#e63946", "#ffd166", "#3a86ff"]), a),
              speed=(350, 700))
    n = 400_000 * ease_out(prog(lt, 0.05, 0.9))
    burst(ctx, W / 2, 760, 460 * back(prog(lt, 0, 0.3)), "#ffd166", "#111111", 18, lt * 0.4)
    text(ctx, money(n, "$"), W / 2, 760, 150, "#e63946", ink="#111111", ow=18, shadow=True,
         scale=1 + 0.08 * math.sin(math.pi * prog(lt, 0.95, 0.25)))
    stamp(ctx, "PAPERBACK RIGHTS", W / 2, 230, prog(lt, 0.2, 0.35), color="#ffffff", rot=-0.05, size=74)
    stamp(ctx, "SOLD!", W / 2, 1330, prog(lt, 1.0, 0.35), size=140)


def k6(ctx, lt, d, ink="#111111"):
    bg(ctx, "#a8dadc", "#457b9d")
    rrect(ctx, 120, 380, 500, 900, 20)
    fill_stroke(ctx, "#bc6c25", ink, 10)
    text(ctx, "SCHOOL", 370, 470, 80, "#ffffff", ink=ink, ow=10)
    circle(ctx, 560, 860, 18, "#ffd166", ink, 6)
    rrect(ctx, -20, 1280, W + 40, 700, 0)
    fill_stroke(ctx, "#606c38", ink, 8)
    wx = lerp(370, 820, ease_io(prog(lt, 0.0, d * 0.8)))
    person(ctx, wx, 1480, 0.85, jacket="#6c757d", ink=ink, arm_l=1.6 + 0.3 * math.sin(lt * 10),
           arm_r=-0.2, bob=abs(math.sin(lt * 9)) * 18)
    bp = prog(lt, 0.4, 0.8)
    if bp > 0:
        bx, by = lerp(wx, 1150, bp), 900 - 500 * math.sin(math.pi * bp)
        ctx.save()
        ctx.translate(bx, by)
        ctx.rotate(bp * 8)
        rrect(ctx, -70, -45, 140, 90, 10)
        fill_stroke(ctx, "#5e3023", ink, 8)
        ctx.restore()
    text(ctx, "BYE!", 760, 330, 170 * back(prog(lt, 0.5, 0.3)), "#ffd166", ink=ink, ow=16, rot=0.08)
    rnd = random.Random(9)
    for k in range(40):
        p = (lt * rnd.uniform(0.4, 0.9) + rnd.random()) % 1
        rrect(ctx, rnd.uniform(0, W), -50 + p * 1400, 18, 30, 4)
        fill_stroke(ctx, rnd.choice(["#ffd166", "#ef476f", "#06d6a0", "#ffffff"]))


def k7(ctx, lt, d):
    classroom(ctx, lt)
    chalk_text(ctx, "BOOKS SOLD", 520, 280, 100, prog(lt, 0, 0.5))
    chalk_line(ctx, [(140, 1000), (140, 420)], prog(lt, 0.1, 0.3), T["chalk"], 8)
    chalk_line(ctx, [(140, 1000), (940, 1000)], prog(lt, 0.1, 0.3), T["chalk"], 8)
    pts = [(160, 980), (300, 950), (420, 900), (560, 800), (700, 640), (820, 470), (900, 380)]
    chalk_line(ctx, pts, prog(lt, 0.4, 0.9), T["yellow"], 12)
    chalk_text(ctx, "100,000,000s", 520, 600, 96, prog(lt, 1.1, 0.5), T["pink"], rot=-0.12)
    prof_on(ctx, lt, [(0, (300, 950)), (1.0, (880, 400))], G["mouth"], brow=0.7)


def k8(ctx, lt, d):
    classroom(ctx, lt)
    trashcan(ctx, 540, 960, 1.0, ink=T["chalk"], fill=False)
    cp = prog(lt, 0.4, 0.5)
    if cp > 0:
        pts = [(540 + 300 * math.cos(a), 800 + 260 * math.sin(a)) for a in np.linspace(4, 4 + 2 * math.pi, 40)]
        chalk_line(ctx, pts, cp, T["yellow"], 10)
    chalk_text(ctx, "IT ALL BEGAN HERE", 520, 340, 90, prog(lt, 0.1, 0.6), T["yellow"], rot=-0.04)
    prof_on(ctx, lt, [(0, (520, 340)), (0.6, (540, 780))], G["mouth"], brow=0.5)


SCENES = [k0, cut(k1, 0.3), cut(k2, 0.8, 4), cut(k3, 0.5), k4, cut(k5, 1.0), cut(k6, 0.4), k7, k8]
TRANS = ["iris", "whip", "page", "zoom", "iris", "glitch", "page", "zoom"]
