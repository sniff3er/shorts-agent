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


GEN = {"whoosh": whoosh, "impact": impact, "riser": riser, "tick": tick}
# Cue types and their level in the mix (every sound is first normalised to peak 1).
GAIN = {"whoosh": 0.22, "impact": 0.24, "riser": 0.28, "tick": 0.35,
        "glitch": 0.17, "shutter": 0.22, "typing": 0.12}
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
    n_pack = sum(len(v) for v in pools.values()) - len(GEN)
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
