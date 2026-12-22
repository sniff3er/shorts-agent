"""Bill Gates / DOS: scenes for the Prof. Ledger Short. See toon/README.md."""
from kit import *  # noqa: F401,F403

HOOK = ("$75,000", "BOUGHT AN EMPIRE")


def pc(ctx, x, y, s, screen="#3a86ff", ink="#111111", glow=0.0):
    rrect(ctx, x - 90 * s, y - 150 * s, 180 * s, 130 * s, 12 * s)
    fill_stroke(ctx, "#dee2e6", ink, 7)
    rrect(ctx, x - 70 * s, y - 135 * s, 140 * s, 100 * s, 6 * s)
    fill_stroke(ctx, screen, ink, 5)
    if glow > 0:
        circle(ctx, x, y - 85 * s, 70 * s * glow, "#ffffff", alpha=0.35)
    rrect(ctx, x - 40 * s, y - 20 * s, 80 * s, 20 * s, 4)
    fill_stroke(ctx, "#adb5bd", ink, 5)
    rrect(ctx, x - 110 * s, y, 220 * s, 24 * s, 8)
    fill_stroke(ctx, "#ced4da", ink, 6)


def shop(ctx, x, y, s, ink="#111111"):
    rrect(ctx, x - 260 * s, y - 280 * s, 520 * s, 280 * s, 10)
    fill_stroke(ctx, "#ffe8a3", ink, 9)
    poly(ctx, [(x - 290 * s, y - 280 * s), (x + 290 * s, y - 280 * s), (x + 240 * s, y - 370 * s), (x - 240 * s, y - 370 * s)],
         "#e63946", ink, 9)
    rrect(ctx, x - 190 * s, y - 220 * s, 130 * s, 120 * s, 8)
    fill_stroke(ctx, "#8ecae6", ink, 6)
    rrect(ctx, x + 40 * s, y - 210 * s, 110 * s, 210 * s, 8)
    fill_stroke(ctx, "#6f4518", ink, 7)


def tag(ctx, x, y, s, label, rot=0.1):
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(rot)
    poly(ctx, [(-190 * s, 0), (-120 * s, -70 * s), (190 * s, -70 * s), (190 * s, 70 * s), (-120 * s, 70 * s)],
         "#fff3b0", "#111111", 8)
    circle(ctx, -125 * s, 0, 14 * s, "#ffffff", "#111111", 5)
    text(ctx, label, 30 * s, 4 * s, 70 * s, "#111111")
    ctx.restore()


def g0(ctx, lt, d):
    classroom(ctx, lt)
    chalk_text(ctx, "BILL GATES", 520, 290, 130, prog(lt, 0.0, 0.5), T["yellow"])
    chalk_text(ctx, "$75,000", 380, 560, 170, prog(lt, 0.5, 0.6), T["chalk"])
    chalk_line(ctx, [(640, 600), (760, 640), (840, 720)], prog(lt, 1.2, 0.3), T["pink"], 12)
    chalk_text(ctx, "= EMPIRE", 600, 860, 130, prog(lt, 1.5, 0.4), T["pink"], rot=-0.05)
    prof_on(ctx, lt, [(0, (520, 290)), (0.8, (380, 560)), (1.8, (640, 860))], brow=0.8 * prog(lt, 1.5, 0.2),
            impact_at=1.9)


def g1(ctx, lt, d, ink="#111111"):
    bg(ctx, "#0b1d51", "#1d3f9a")
    halftone(ctx, "#ffffff", 0.08)
    rrect(ctx, 200, 420, 680, 760, 20)
    fill_stroke(ctx, "#4361ee", ink, 10)
    for r in range(4):
        for c in range(3):
            rrect(ctx, 260 + c * 210, 480 + r * 150, 150, 100, 10)
            fill_stroke(ctx, "#a2d2ff", ink, 6)
            if (lt * 4 + r + c) % 3 < 1.5:
                circle(ctx, 335 + c * 210, 530 + r * 150, 12, "#06d6a0")
    sp = back(prog(lt, 0.3, 0.4))
    if sp > 0:
        burst(ctx, 540, 280, 190 * sp, "#ffd166", "#111111", 12, lt)
        text(ctx, "NEED: OS", 540, 284, 80 * sp, "#111111")
    q = prog(lt, 0.8, 0.4)
    text(ctx, "?", 540, 790, 420 * back(q), "#ffffff", ink=ink, ow=16)
    person(ctx, lerp(-200, 120, back(prog(lt, 0.1, 0.5))), 1450, 0.8, jacket="#f8f9fa", ink=ink)


def g2(ctx, lt, d, ink="#111111"):
    bg(ctx, "#bde0fe", "#ffc8dd")
    rays(ctx, W / 2, 800, "#ffffff", 14, lt * 0.4, 0.2)
    shop(ctx, lerp(1400, 500, ease_out(prog(lt, 0, 0.5))), 1250, 1.05)
    text(ctx, "SEATTLE", 540, 330, 120 * back(prog(lt, 0.2, 0.3)), "#ffffff", ink=ink, ow=14, rot=-0.04)
    tp = back(prog(lt, 0.7, 0.4))
    if tp > 0:
        tag(ctx, 740, 760, 1.0 * tp, "$75,000")
    for k in range(5):
        p = prog(lt, 1.0 + k * 0.1, 0.5)
        if 0 < p < 1:
            coin(ctx, lerp(150, 470, p), lerp(1000, 1100, p) - 260 * math.sin(math.pi * p), 46, flip=lt * 9, label="$")
    person(ctx, lerp(-200, 230, back(prog(lt, 0.5, 0.5))), 1520, 0.85, jacket="#3a86ff", ink=ink,
           arm_r=1.2 + 0.3 * math.sin(lt * 8))


def g3(ctx, lt, d):
    classroom(ctx, lt)
    rrect(ctx, 160, 240, 720, 760, 10)
    fill_stroke(ctx, T["chalk"] if False else None, T["chalk"], 7)
    chalk_text(ctx, "CONTRACT", 520, 320, 100, prog(lt, 0.0, 0.5))
    for k, y in enumerate((440, 520, 600, 680, 760)):
        chalk_line(ctx, [(220, y), (820, y)], prog(lt, 0.3 + k * 0.12, 0.25), T["chalk"], 6)
    chalk_line(ctx, [(220, 600), (820, 600)], prog(lt, 1.3, 0.3), T["yellow"], 14)
    chalk_text(ctx, "ONE RIGHT", 540, 900, 120, prog(lt, 1.5, 0.4), T["pink"], rot=-0.04)
    prof_on(ctx, lt, [(0, (520, 320)), (1.2, (520, 600)), (1.8, (540, 900))], brow=0.6, impact_at=1.8)


def g4(ctx, lt, d, ink="#111111"):
    bg(ctx, "#2b2d42", "#5c677d")
    rays(ctx, W / 2, 620, "#ffd166", 18, lt * 0.8, 0.22)
    disk = back(prog(lt, 0.0, 0.4))
    rrect(ctx, W / 2 - 110 * disk, 480 - 110 * disk, 220 * disk, 220 * disk, 14)
    fill_stroke(ctx, "#ffd166", ink, 9)
    text(ctx, "OS", W / 2, 590, 90 * disk, "#111111")
    spots = [(220, 950), (540, 1000), (860, 950), (330, 1250), (750, 1250)]
    for k, (x, y) in enumerate(spots):
        p = prog(lt, 0.4 + k * 0.18, 0.3)
        if p > 0:
            line(ctx, [(W / 2, 600), (x, y - 160)], "#ffd166", 6, alpha=0.7, dash=[18, 14])
            pc(ctx, x, y + 40 * (1 - back(p)), 0.85 * clamp(p * 1.5, 0, 1), screen="#06d6a0", glow=0.6)
    stamp(ctx, "EVERYONE ELSE", W / 2, 260, prog(lt, 0.9, 0.35), color="#ffffff", rot=-0.05, size=64)


def g5(ctx, lt, d, ink="#111111"):
    bg(ctx, "#2ec4b6", "#006d77")
    rays(ctx, W / 2, 800, "#ffffff", 18, lt * 0.6, 0.15)
    particles(ctx, lt, 16, 3, lambda c, x, y, a, r: bill(c, x, y, a, r, 0.9), speed=(300, 650))
    for k in range(6):
        p = back(prog(lt, 0.05 + k * 0.12, 0.3))
        pc(ctx, 190 + (k % 3) * 350, 1050 + (k // 3) * 330, 0.9 * p, screen=["#3a86ff", "#ef476f", "#ffd166"][k % 3])
    burst(ctx, W / 2, 470, 250 * back(prog(lt, 0.2, 0.3)), "#ffd166", "#111111", 14, lt * 0.4)
    text(ctx, "MICROSOFT", W / 2, 474, 74 * back(prog(lt, 0.3, 0.3)), "#111111")


def g6(ctx, lt, d):
    classroom(ctx, lt)
    chalk_text(ctx, "AGE", 300, 300, 110, prog(lt, 0.0, 0.4))
    chalk_text(ctx, str(int(round(10 + 21 * ease_out(prog(lt, 0.2, 0.8))))), 560, 440, 260, prog(lt, 0.2, 0.3), T["yellow"])
    chalk_text(ctx, "BILLIONAIRE", 520, 760, 130, prog(lt, 1.2, 0.5), T["pink"], rot=-0.05)
    for k in range(3):
        chalk_text(ctx, "$", 250 + k * 270, 930, 120, prog(lt, 1.6 + k * 0.15, 0.2), T["yellow"])
    prof_on(ctx, lt, [(0, (300, 300)), (0.8, (560, 440)), (1.6, (520, 760))], brow=0.9 * prog(lt, 1.2, 0.2),
            impact_at=1.5)


def g7(ctx, lt, d, ink="#111111"):
    bg(ctx, "#fff3b0", "#e09f3e")
    halftone(ctx, "#ffffff", 0.2)
    rrect(ctx, 180, 380, 720, 900, 14)
    fill_stroke(ctx, "#ffffff", ink, 10)
    for k in range(8):
        y = 470 + k * 95
        hot = k == 4
        line(ctx, [(240, y), (840, y)], "#e63946" if hot and prog(lt, 0.5, 0.2) > 0 else "#adb5bd", 12 if hot else 8)
    mp = ease_out(prog(lt, 0.4, 0.5))
    circle(ctx, lerp(900, 640, mp), lerp(1250, 850, mp), 150, "#8ecae6", ink, 12, alpha=0.7)
    line(ctx, [(lerp(900, 640, mp) + 105, lerp(1250, 850, mp) + 105), (lerp(1100, 800, mp), lerp(1450, 1050, mp))], ink, 22)
    person(ctx, lerp(500, 1250, ease_io(prog(lt, 0.8, 1.2))), 1500, 0.8, jacket="#f8f9fa", ink=ink,
           arm_l=0.3, bob=abs(math.sin(lt * 8)) * 14)
    text(ctx, "?", lerp(500, 1250, ease_io(prog(lt, 0.8, 1.2))), 1050, 180 * back(prog(lt, 0.9, 0.3)), "#e63946", ink=ink, ow=12)
    stamp(ctx, "MISSED IT", 540, 250, prog(lt, 1.2, 0.35), rot=-0.08, size=110)


def g8(ctx, lt, d):
    classroom(ctx, lt)
    chalk_text(ctx, "$75,000", 520, 560, 200, prog(lt, 0.0, 0.5), T["chalk"])
    cp = prog(lt, 0.5, 0.5)
    if cp > 0:
        pts = [(520 + 400 * math.cos(a), 540 + 190 * math.sin(a)) for a in np.linspace(4, 4 + 2 * math.pi, 40)]
        chalk_line(ctx, pts, cp, T["yellow"], 11)
    chalk_text(ctx, "GATES DID.", 520, 940, 150, prog(lt, 1.0, 0.4), T["pink"], rot=-0.04)
    prof_on(ctx, lt, [(0, (520, 560)), (1.0, (520, 940))], brow=0.5)


SCENES = [g0, cut(g1, 0.2), cut(g2, 0.5), g3, cut(g4, 0.9, 4), cut(g5, 1.0), g6, cut(g7, -0.5, 4), g8]
TRANS = ["whip", "iris", "page", "zoom", "flash", "stripes", "spin", "glitch"]
