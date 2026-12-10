"""Step 4: sound effects track.

Uses the sound pack in the private repository sniff3er/shorts-sfx (cloned next to this one, or
SHORTS_SFX_DIR): one folder per cue type, a different sound each time. The original synthesised
whoosh/impact/riser/tick stay in the mix as extra options, and are the only ones used when the
pack is missing.
"""
import glob
import os
import random

import numpy as np
import soundfile as sf
from scipy.signal import butter, sosfilt

SR = 48000
rng = np.random.default_rng(7)


def _env(n, a, r):
    t = np.arange(n) / SR
    return np.minimum(t / a, 1) * np.exp(-t / r)


def _sweep(n, fmin, fmax, shape):
    x, out, seg = rng.standard_normal(n), np.zeros(n), 512
    for i in range(0, n, seg):
        f = fmin + (fmax - fmin) * shape(i / n)
        sos = butter(2, [max(f * 0.6, 60), min(f * 1.5, 20000)], btype="band", fs=SR, output="sos")
        out[i:i + seg] = sosfilt(sos, x[i:i + seg])
    return out / np.abs(out).max()


def whoosh(dur=0.55):
    n = int(SR * dur)
    return _sweep(n, 300, 3800, lambda p: np.sin(np.pi * p) ** 2) * np.sin(np.pi * np.arange(n) / n) ** 2 * 0.8


def impact(dur=1.6):
    n = int(SR * dur); t = np.arange(n) / SR
    sub = np.sin(2 * np.pi * np.cumsum(55 * np.exp(-t * 2.5) + 38) / SR) * _env(n, 0.004, 0.45)
    nz = sosfilt(butter(4, 900, fs=SR, output="sos"), rng.standard_normal(n)) * _env(n, 0.001, 0.06) * 0.6
    x = np.tanh(1.8 * (sub + nz))
    return x / np.abs(x).max() * 0.95


def riser(dur=2.6):
    n = int(SR * dur); t = np.arange(n) / SR
    tone = np.sin(2 * np.pi * np.cumsum(110 + 330 * (t / dur) ** 2) / SR) * 0.3
    y = (_sweep(n, 200, 5200, lambda p: p ** 2) + tone) * (t / dur) ** 2.2
    return y / np.abs(y).max() * 0.8


def tick():
    n = int(SR * 0.08)
    return np.sin(2 * np.pi * 2200 * np.arange(n) / SR) * _env(n, 0.0005, 0.012) * 0.7


# ---------- money sounds (synthesised, several variants each) ----------

def _bp(x, lo, hi, order=2):
    return sosfilt(butter(order, [lo, min(hi, SR / 2 - 100)], btype="band", fs=SR, output="sos"), x)


def _ring(n, freqs, amps, taus, t0=0):
    """Metallic ring: inharmonic sine partials with their own exponential decays."""
    t = np.arange(n) / SR
    return sum(a * np.sin(2 * np.pi * f * t + t0) * np.exp(-t / d) for f, a, d in zip(freqs, amps, taus))


def coin(seed=0):
    """A coin dropped on a table: a bright clink, a few bounces, then a short rattle."""
    r = np.random.default_rng(100 + seed)
    n = int(SR * 1.1)
    out = np.zeros(n)
    base = r.uniform(3300, 4300)
    ratios = [1.0, 1.47, 2.09, 2.58, 3.3]
    hits, t, gap, amp = [], 0.0, r.uniform(0.16, 0.22), 1.0
    while amp > 0.06 and t < 0.95:
        hits.append((t, amp))
        t += gap
        gap *= r.uniform(0.55, 0.7)
        amp *= r.uniform(0.55, 0.7)
    for i, (at, a) in enumerate(hits):
        m = n - int(at * SR)
        ring = _ring(m, [base * k * r.uniform(0.99, 1.01) for k in ratios],
                     [1, .7, .5, .35, .2], [0.30, 0.22, 0.15, 0.10, 0.07] if i == 0 else [0.05] * 5)
        click = _bp(r.standard_normal(m), 3000, 12000) * _env(m, 0.0002, 0.003) * 0.6
        out[int(at * SR):] += a * (ring + click)
    return out


def cash(seed=0):
    """Bill counting machine: motor whirr and fast paper flicks speeding up, then slowing down."""
    r = np.random.default_rng(200 + seed)
    dur = r.uniform(1.1, 1.5)
    n = int(SR * dur)
    t = np.arange(n) / SR
    env = np.minimum(t / 0.08, 1) * np.minimum((dur - t) / 0.12, 1)
    hz = r.uniform(95, 125)
    motor = sosfilt(butter(2, 600, fs=SR, output="sos"), ((t * hz) % 1 - 0.5)) * 0.15 * env
    out = motor + _bp(r.standard_normal(n), 200, 1200) * 0.05 * env
    rate, at = r.uniform(24, 32), 0.05
    while at < dur - 0.1:
        k = int(at * SR)
        m = min(int(SR * 0.012), n - k)
        flick = _bp(r.standard_normal(m), 1500, 7000) * _env(m, 0.0004, 0.004) * r.uniform(0.6, 1.0)
        thump = np.sin(2 * np.pi * 180 * np.arange(m) / SR) * _env(m, 0.0005, 0.006) * 0.25
        out[k:k + m] += flick + thump
        slow = 1 if at < dur - 0.3 else 1.6  # the stack runs out
        at += slow / rate * r.uniform(0.9, 1.1)
    return out


def register(seed=0):
    """Cash register "ka-ching": mechanical clunk and drawer, then a bright bell."""
    r = np.random.default_rng(300 + seed)
    n = int(SR * 1.3)
    out = np.zeros(n)
    m = int(SR * 0.09)
    out[:m] += _bp(r.standard_normal(m), 300, 3000) * _env(m, 0.001, 0.025)  # "ka"
    out[:m] += np.sin(2 * np.pi * 110 * np.arange(m) / SR) * _env(m, 0.001, 0.03) * 0.5
    k = int(SR * r.uniform(0.11, 0.15))
    f = r.uniform(1900, 2300)
    out[k:] += _ring(n - k, [f, f * 2.76, f * 5.4, f * 1.5], [1, .45, .2, .3], [0.55, 0.3, 0.12, 0.4])  # "ching"
    d0, dl = int(SR * 0.2), int(SR * 0.35)  # drawer sliding out
    slide = _bp(r.standard_normal(dl), 150, 900) * np.sin(np.pi * np.arange(dl) / dl) * 0.25
    out[d0:d0 + dl] += slide
    return out


GEN = {"whoosh": whoosh, "impact": impact, "riser": riser, "tick": tick}
MONEY = {"coin": coin, "cash": cash, "register": register}
MONEY_VARIANTS = 4
# Cue types and their level in the mix (every sound is first normalised to peak 1).
GAIN = {"whoosh": 0.22, "impact": 0.24, "riser": 0.28, "tick": 0.35,
        "glitch": 0.17, "shutter": 0.22, "typing": 0.12,
        "coin": 0.30, "cash": 0.24, "register": 0.30}
# "peak": the loudest moment lands on the cue time (whoosh on the cut, riser on the line);
# otherwise the sound starts at the cue time.
PEAK_ALIGNED = {"whoosh", "riser"}
FALLBACK = {"glitch": "tick", "shutter": "tick", "typing": None}  # when the pack is missing
CUES = ["none", *GAIN]  # allowed "sfx" values in scripts

HERE = os.path.dirname(os.path.abspath(__file__))
SFX_DIR = os.environ.get("SHORTS_SFX_DIR") or os.path.join(os.path.dirname(HERE), "shorts-sfx")


def _norm(x):
    return x / (np.abs(x).max() or 1)


def _load(path):
    x, sr = sf.read(path, dtype="float32", always_2d=True)
    x = x.mean(axis=1)
    if sr != SR:
        x = np.interp(np.arange(int(len(x) * SR / sr)) * sr / SR, np.arange(len(x)), x)
    return _norm(x)


def load_pools():
    """{cue: [sound arrays]}: the pack's sounds plus the synthesised ones."""
    pools = {k: [_norm(f())] for k, f in GEN.items()}
    pools.update({k: [_norm(f(i)) for i in range(MONEY_VARIANTS)] for k, f in MONEY.items()})
    for cue in GAIN:
        for f in sorted(glob.glob(os.path.join(SFX_DIR, cue, "*.mp3")) + glob.glob(os.path.join(SFX_DIR, cue, "*.wav"))):
            pools.setdefault(cue, []).append(_load(f))
    return pools


def _peak(x):
    env = np.convolve(np.abs(x), np.ones(480) / 480, mode="same")  # 10 ms
    return int(env.argmax())


def build_track(timing: list[dict], total: float, out_dir: str) -> str:
    track = np.zeros(int(SR * (total + 3)))
    pools = load_pools()
    n_pack = sum(len(v) for v in pools.values()) - len(GEN) - len(MONEY) * MONEY_VARIANTS
    print(f"[shorts] sfx: {n_pack} sounds from {SFX_DIR}" if n_pack else
          f"[shorts] sfx: pack not found at {SFX_DIR}, synthesised sounds only", flush=True)
    rng = random.Random(os.path.basename(os.path.abspath(out_dir)))  # same video, same sounds
    last = {}

    def pick(cue):
        while cue and cue not in pools:
            cue = FALLBACK.get(cue)
        if not cue:
            return None, None
        options = [i for i in range(len(pools[cue])) if i != last.get(cue)] or [0]
        last[cue] = rng.choice(options)
        return cue, pools[cue][last[cue]]

    def put(cue, at):
        cue, x = pick(cue)
        if x is None:
            return
        x = x * GAIN[cue]
        if cue in PEAK_ALIGNED:
            at -= _peak(x) / SR
        i = int(at * SR)
        if i < 0:
            x, i = x[-i:], 0
        track[i:i + len(x)] += x[:len(track) - i]

    prev_img = None
    for i, t in enumerate(timing):
        if i > 0 and t["img"] != prev_img:
            put("whoosh", t["start"])
        prev_img = t["img"]
        if t.get("sfx", "none") in GAIN:
            put(t["sfx"], t["start"])
    put("impact", 0.0)  # hit on the opening hook
    path = os.path.join(out_dir, "sfx.wav")
    sf.write(path, np.clip(track, -1, 1).astype(np.float32), SR)
    return path
