"""Prof. Ledger kit: classroom, professor, chalk, captions, hook card, sign-off, rendering.
A story file (toon/stories/<slug>.py) does `from kit import *` and defines SCENES, TRANS, HOOK.
The style stays the same; small details (board colour, walls, outfit, hook colours, music)
change from one Short to the next: see pick_theme()."""
import math
import random
import re

import cairo
import numpy as np
import soundfile as sf

from engine import *  # noqa: F401,F403

TR = 0.32       # transition length between scenes (s)
HOOK_T = 0.75   # number card at the very start (s)
SIGN_OFF = "Class dismissed!"
G = {}          # per-process state: timing, rms, scenes, hook...
T = {}          # current theme: use T["chalk"], T["yellow"], T["pink"] in story files

# ---------------------------------------------------------------- small variations --
BOARDS = [  # top, bottom, chalk, yellow chalk, pink chalk, frame
    ("#2f5d46", "#1d3b2c", "#f1f1e6", "#ffe066", "#ff8fa3", "#7f5539"),
    ("#2b2b2b", "#141414", "#f5f5f5", "#ffd166", "#ff6b6b", "#5c4033"),
    ("#24476b", "#152c45", "#eef6ff", "#ffe066", "#ff9fb2", "#6b4f3a"),
]
WALLS = [("#f2e8cf", "#e9d8a6"), ("#e0f2e9", "#c7e9d6"), ("#fde2e4", "#f8c8cc"), ("#e2ece9", "#cddfe0"),
         ("#f1e3d3", "#e3cbb3")]
FLOORS = ["#a47148", "#6c584c", "#8d6e63", "#7f6a4f"]
OUTFITS = [("#8b5e3c", "#d62828"), ("#2b4162", "#f77f00"), ("#556b2f", "#3a86ff"), ("#7b2d26", "#ffd166"),
           ("#5c5470", "#2a9d8f")]  # jacket, bow tie
CAPTIONS = ["white", "yellow"]
HOOKS = [("#ff2e4d", "#6a040f"), ("#3a0ca3", "#10002b"), ("#f77f00", "#9d0208"), ("#0081a7", "#003049"),
         ("#2b9348", "#004b23")]


def pick_theme(n):
    """n = number of Shorts made so far: consecutive Shorts never look exactly the same."""
    b = BOARDS[n % len(BOARDS)]
    return dict(n=n, board=b, chalk=b[2], yellow=b[3], pink=b[4], wall=WALLS[(n * 3 + 1) % len(WALLS)],
                floor=FLOORS[(n * 3) % len(FLOORS)], outfit=OUTFITS[(n * 2 + 1) % len(OUTFITS)],
                caption=CAPTIONS[n % 2], hook=HOOKS[(n * 2 + 1) % len(HOOKS)],
                bpm=[100, 108, 116, 124][(n * 3) % 4], prog=n % 4)


# ---------------------------------------------------------------- captions (drawn) --
def chunks_of(timing):
    out = []
    for t in timing:
        ch, cur = [], []
        for w in t["text"].split():
            cur.append(w)
            if len(cur) == 3 or re.search(r"[.,!?;:]$", w) or len(" ".join(cur)) > 14:
                ch.append(cur)
                cur = []
        if cur:
            ch.append(cur)
        tot = sum(len(" ".join(c)) + 2 for c in ch)
        s = t["start"]
        for c in ch:
            d = t["dur"] * (len(" ".join(c)) + 2) / tot
            out.append((s, s + d, [w.upper() for w in c]))
            s += d
    return out


def is_hl(w, hl):
    w = w.strip(".,!?;:")
    return bool(re.match(r"^[£$€]?\d", w)) or w in hl


def caption(ctx, t):
    """Manga narration box bottom-left (the professor or his bubble sits bottom-right)."""
    box, hl = ("#fffdf2", "#e63946") if T["caption"] == "white" else ("#ffd166", "#c1121f")
    for k, (s, e, words) in enumerate(G["caps"]):
        if s <= t < e:
            p = prog(t, s, 0.16)
            size = 78
            ws = [text_w(ctx, w + " ", size) for w in words]
            tw = sum(ws)
            if tw > 560:
                size *= 560 / tw
                ws = [x * 560 / tw for x in ws]
                tw = 560
            ctx.save()
            ctx.translate(330, 1705)
            ctx.rotate(-0.03 if k % 2 else 0.02)
            ctx.scale(lerp(0.6, 1, back(p)), lerp(0.6, 1, back(p)))
            rrect(ctx, -tw / 2 - 24, -size * 0.85 + 12, tw + 52, size * 1.7, 14)
            fill_stroke(ctx, "#111111")
            rrect(ctx, -tw / 2 - 34, -size * 0.85, tw + 52, size * 1.7, 14)
            fill_stroke(ctx, box, "#111111", 9)
            x = -tw / 2 - 8
            for w, wd in zip(words, ws):
                text(ctx, w, x, 0, size, hl if is_hl(w, G["hl"]) else "#111111", align="l")
                x += wd
            ctx.restore()
            return


# ---------------------------------------------------------------- classroom + professor --
BOARD = (40, 150, 1000, 1060)  # x, y, w, h of the writable board area


def camera(ctx, lt, impact):
    if impact:
        k = 1 + 0.1 * (1 - ease_out(prog(lt, 0, 0.3)))
        dx, dy = shake(lt, 26 * (1 - prog(lt, 0, 0.45)))
        ctx.translate(W / 2 + dx, H / 2 + dy)
        ctx.scale(k, k)
        ctx.translate(-W / 2, -H / 2)


def classroom(ctx, lt):
    top, bottom, _, _, _, frame = T["board"]
    bg(ctx, *T["wall"])
    rrect(ctx, -20, 1500, W + 40, 500, 0)
    fill_stroke(ctx, T["floor"])
    x, y, w, h = BOARD
    rrect(ctx, x - 26, y - 26, w + 52, h + 52, 18)
    fill_stroke(ctx, frame, "#3b2a1a", 8)
    g = cairo.LinearGradient(0, y, 0, y + h)
    g.add_color_stop_rgba(0, *hexc(top))
    g.add_color_stop_rgba(1, *hexc(bottom))
    rrect(ctx, x, y, w, h, 8)
    ctx.set_source(g)
    ctx.fill()
    rnd = random.Random(4 + T["n"])
    for _ in range(9):
        ellipse(ctx, rnd.uniform(x + 80, x + w - 80), rnd.uniform(y + 80, y + h - 80),
                rnd.uniform(80, 220), rnd.uniform(30, 70), "#ffffff", alpha=0.035, rot=rnd.uniform(-0.4, 0.4))
    rrect(ctx, x, y + h + 4, w, 26, 6)
    fill_stroke(ctx, shade(frame, 0.8), "#3b2a1a", 6)
    for k, c in enumerate((T["chalk"], T["pink"], T["yellow"])):
        rrect(ctx, x + 60 + k * 70, y + h - 8, 50, 16, 8)
        fill_stroke(ctx, c)
    rrect(ctx, 300, 60, 480, 70, 14)
    fill_stroke(ctx, "#d62828", "#111111", 7)
    text(ctx, "PROF. LEDGER'S CLASS", 540, 96, 40, "#ffffff")


def chalk_text(ctx, s, x, y, size, p, color=None, rot=0.0, font="Caveat Brush"):
    """Hand-written text on the board; p 0..1 = how much of it is written."""
    text(ctx, s, x, y, size, color or T["chalk"], font=font, clip_p=p, rot=rot, alpha=0.95)


def chalk_line(ctx, pts, p, color=None, lw=10):
    if p > 0:
        line(ctx, partial(pts, p)[0], color or T["chalk"], lw, alpha=0.9)


def chalk_circle(ctx, x, y, rx, ry, p, color=None, lw=10, start=4.0):
    if p > 0:
        pts = [(x + rx * math.cos(a), y + ry * math.sin(a)) for a in np.linspace(start, start + 2 * math.pi, 48)]
        chalk_line(ctx, pts, p, color, lw)


def prof(ctx, hx, hy, s, **kw):
    jacket, bow = T["outfit"]
    professor(ctx, hx, hy, s, jacket=jacket, bow=bow, **kw)


def prof_on(ctx, lt, keys, mouth=None, brow=0.0, impact_at=None):
    """Professor bottom-right pointing at the board.
    keys: [(time, (x, y))] pointer targets on the board; impact_at: time of a pointer slam.
    brow: -1 angry .. 0 neutral .. 1 amazed."""
    mouth = G["mouth"] if mouth is None else mouth
    tgt = keys[0][1]
    for (t0, a), (t1, b) in zip(keys, keys[1:]):
        if lt >= t0:
            p = ease_io(prog(lt, t0 + (t1 - t0) * 0.6, (t1 - t0) * 0.4)) if t1 > t0 else 1
            tgt = (lerp(a[0], b[0], p), lerp(a[1], b[1], p))
    if lt >= keys[-1][0]:
        tgt = keys[-1][1]
    hx, hy, s = 850, 1460, 0.78
    sx, sy = hx - 190 * s, hy + 240 * s
    ang = math.atan2(tgt[1] - sy, tgt[0] - sx)
    reach = max(math.dist((sx, sy), tgt) / s - 10, 420)
    bob = 6 * math.sin(lt * 3)
    slam = math.sin(math.pi * prog(lt, impact_at - 0.12, 0.24)) if impact_at is not None else 0.0
    blink = (lt % 3.1) < 0.12
    look = ((tgt[0] - hx) / 900, (tgt[1] - hy) / 900)
    cam = 1 - prog(lt, 0.35, 0.25)  # glances at the viewer at the start of every board scene
    look = (lerp(look[0], 0, cam), lerp(look[1], 0.15, cam))
    gesture = 0.35 * math.sin(lt * 2.1) + 0.6 * mouth * math.sin(lt * 7.3)
    lean = 0.0
    if G.get("line") == 0 and 0.55 < lt < 1.6:  # after the hook: turns to camera, leans in, waves
        gesture = 2.0 + 0.35 * math.sin(lt * 16)
        lean = math.sin(math.pi * prog(lt, 0.55, 1.05))
        look = (0, 0.15)
    tilt = 0.06 * math.sin(lt * 1.7) + 0.04 * mouth * math.sin(lt * 9)
    prof(ctx, hx - 30 * lean, hy + bob + 20 * slam - 40 * lean, s * (1 + 0.08 * lean), mouth=mouth,
         blink=blink, brow=max(brow, 0.6 * lean), arm=ang + 0.12 * slam, look=look, arm2=gesture,
         reach=reach, pside=-1, tilt=tilt)
    if impact_at is not None and impact_at - 0.05 < lt < impact_at + 0.5:  # chalk dust from the slam
        k = prog(lt, impact_at - 0.05, 0.5)
        for i in range(10):
            a = i * 0.63
            circle(ctx, tgt[0] + 120 * k * math.cos(a), tgt[1] + 120 * k * math.sin(a), 10 * (1 - k), T["chalk"])
    return tgt


def pip(ctx, lt, brow=0.0, shake_amp=0.0):
    """Professor reaction bubble bottom-right during cut-aways."""
    cx, cy, r = 880, 1690, 175
    dx, dy = shake(lt, shake_amp)
    circle(ctx, cx + 10, cy + 12, r, "#111111")
    circle(ctx, cx, cy, r, T["wall"][0], "#111111", 10)
    ctx.save()
    ctx.new_path()
    ctx.arc(cx, cy, r - 5, 0, 2 * math.pi)
    ctx.clip()
    prof(ctx, cx + dx, cy + 40 + dy, 0.82, mouth=G["mouth"], blink=(lt % 2.7) < 0.12, brow=brow,
         pointer=False, arm=2.0, look=(-0.6, -0.4), pside=-1)
    ctx.restore()


def cut(scene, brow=0.0, amp=0.0):
    """Full-screen cartoon cut-away with a comic border and the professor reacting in a bubble.
    scene(ctx, lt, d, ink) draws the picture (keep y < 1500: the caption and bubble live below);
    brow: professor's reaction (-1 angry .. 1 amazed); amp: shake of the bubble."""
    def f(ctx, lt, d):
        scene(ctx, lt, d, ink="#111111")
        rrect(ctx, 14, 14, W - 28, H - 28, 30)
        fill_stroke(ctx, None, "#111111", 22)
        pip(ctx, lt, brow, amp)
    return f


def hook_card(ctx, t):
    """First 0.75 s: the number explodes full screen before the class starts."""
    big, small = G["hook"]
    bg(ctx, *T["hook"])
    rays(ctx, W / 2, 900, "#ffd166", 22, t * 2.5, 0.3)
    halftone(ctx, "#000000", 0.15)
    p = prog(t, 0, 0.3)
    burst(ctx, W / 2, 900, 600 * back(p), "#ffd166", "#111111", 20, t * 1.5, 14)
    dx, dy = shake(t, 22 * prog(t, 0.25, 0.05) * (1 - prog(t, 0.3, 0.3)))
    size = 170 if len(big) < 10 else (120 if len(big) < 14 else 96)
    text(ctx, big, W / 2 + dx, 880 + dy, size, "#ffffff", ink="#111111", ow=22, shadow=True,
         scale=lerp(3.2, 1.0, back(p)))
    stamp(ctx, small, W / 2, 1180, prog(t, 0.22, 0.3), color="#ffffff", rot=-0.06, size=92)


def sign_off(ctx, lt, d):
    """Fixed channel signature: 'Class dismissed!' with a wave and the school bell."""
    classroom(ctx, lt)
    chalk_text(ctx, "CLASS", 520, 380, 170, prog(lt, 0.0, 0.35), T["yellow"], rot=-0.05)
    chalk_text(ctx, "DISMISSED!", 520, 620, 170, prog(lt, 0.25, 0.4), T["yellow"], rot=-0.05)
    ctx.save()
    ctx.translate(860, 860)
    ctx.rotate(0.35 * math.sin(lt * 28) * (1 - prog(lt, 0.6, 0.6)))
    poly(ctx, [(-70, 60), (-50, -40), (0, -80), (50, -40), (70, 60)], "#ffd166", "#111111", 8)
    circle(ctx, 0, 72, 18, "#a87b14", "#111111", 6)
    ctx.restore()
    prof(ctx, 850, 1460 + 6 * math.sin(lt * 3), 0.78, mouth=G["mouth"], blink=(lt % 2.2) < 0.1, brow=0.7,
         arm=1.9, look=(0, 0.15), arm2=2.2 + 0.35 * math.sin(lt * 16), pointer=False, pside=1,
         tilt=0.08 * math.sin(lt * 4))


# ---------------------------------------------------------------- frame rendering --
def scene_surface(i, t):
    tm = G["timing"]
    st = tm[i]["start"]
    end = tm[i + 1]["start"] if i + 1 < len(tm) else G["total"]
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    ctx = cairo.Context(surf)
    lt = max(t - st, 0)
    G["line"] = i
    camera(ctx, lt, tm[i].get("sfx") == "impact" or i == 0)
    G["scenes"][i](ctx, lt, end - st)
    return surf


def render_frame(fi):
    t = fi / FPS
    tm = G["timing"]
    G["mouth"] = float(G["rms"][min(fi, len(G["rms"]) - 1)])
    i = max(k for k in range(len(tm)) if tm[k]["start"] - TR / 2 <= t or k == 0)
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    ctx = cairo.Context(surf)
    b = tm[i]["start"]
    if i > 0 and t < b + TR / 2:
        p = prog(t, b - TR / 2, TR)
        transition(ctx, G["trans"][i - 1], scene_surface(i - 1, t), scene_surface(i, t), p, t, (540, 600))
    elif t < HOOK_T:
        card = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
        hook_card(cairo.Context(card), t)
        if t < HOOK_T - 0.22:
            paint(ctx, card)
        else:
            transition(ctx, "zoom", card, scene_surface(i, t), prog(t, HOOK_T - 0.22, 0.22), t)
    else:
        paint(ctx, scene_surface(i, t))
    vignette(ctx, 0.35)
    caption(ctx, t)
    rrect(ctx, 0, 0, W * t / G["total"], 12, 0)  # progress bar
    fill_stroke(ctx, "#ffd166")
    return bytes(surf.get_data())


def init(state):
    G.update(state)
    T.clear()
    T.update(state["theme"])
    G["caps"] = chunks_of(G["timing"])


def mouth_track(wav, n):
    a, sr = sf.read(wav)
    hop = sr / FPS
    r = np.array([np.sqrt(np.mean(a[int(i * hop):int((i + 1) * hop)] ** 2) + 1e-9) if int(i * hop) < len(a)
                  else 0.0 for i in range(n)])
    r = np.clip(np.nan_to_num(r) / (np.percentile(r, 90) + 1e-9), 0, 1)
    r[r < 0.15] = 0
    return np.convolve(r, [0.25, 0.5, 0.25], mode="same")
