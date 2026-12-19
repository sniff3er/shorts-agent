"""Original rhythmic background synthesised from scratch (no samples, no copyright).
Kick, clap, hi-hat, plucked bass and a light arpeggio in A minor; a boom + crash on
every scene change and an optional school bell for the sign-off."""
import numpy as np
import soundfile as sf

SR = 48000
rng = np.random.default_rng(3)


def _env(n, tau, attack=0.002):
    t = np.arange(n) / SR
    return np.minimum(t / attack, 1) * np.exp(-t / tau)


def kick(dur=0.35, f0=140, f1=48):
    n = int(SR * dur)
    t = np.arange(n) / SR
    f = f1 + (f0 - f1) * np.exp(-t * 30)
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * _env(n, 0.12)


def noise_hit(dur, tau, hp=1):
    x = rng.standard_normal(int(SR * dur))
    for _ in range(hp):
        x = np.diff(x, prepend=0)
    return x / np.abs(x).max() * _env(len(x), tau)


def pluck(freq, dur, tau, harm=6):
    n = int(SR * dur)
    t = np.arange(n) / SR
    y = sum(np.sin(2 * np.pi * freq * k * t) * np.exp(-t * k * 3) / k for k in range(1, harm + 1))
    return y * _env(n, tau)


def school_bell(dur=1.1):
    n = int(SR * dur)
    t = np.arange(n) / SR
    y = np.sin(2 * np.pi * 1250 * t) + 0.6 * np.sin(2 * np.pi * 2960 * t) + 0.3 * np.sin(2 * np.pi * 4100 * t)
    return y * (0.55 + 0.45 * np.sign(np.sin(2 * np.pi * 24 * t))) * _env(n, 0.6) * 0.5


def add(track, x, at, gain):
    i = int(at * SR)
    if i >= len(track) or i + len(x) <= 0:
        return
    j = min(len(track), i + len(x))
    track[max(i, 0):j] += gain * x[max(-i, 0):j - i]


PROGRESSIONS = [  # (bass roots, chords) - all minor-ish, different colour per Short
    ([55.0, 43.65, 65.41, 49.0], [[220, 261.6, 329.6], [174.6, 220, 261.6], [261.6, 329.6, 392], [196, 246.9, 293.7]]),
    ([49.0, 58.27, 43.65, 55.0], [[196, 233.1, 293.7], [233.1, 293.7, 349.2], [174.6, 220, 261.6], [220, 261.6, 329.6]]),
    ([41.2, 55.0, 49.0, 61.74], [[164.8, 196, 246.9], [220, 261.6, 329.6], [196, 246.9, 293.7], [246.9, 293.7, 370]]),
    ([46.25, 55.0, 61.74, 41.2], [[185, 220, 277.2], [220, 277.2, 329.6], [246.9, 293.7, 370], [164.8, 207.7, 246.9]]),
]


def make(cuts, total, path, bell=None, bpm=112, prog=0):
    track = np.zeros(int(SR * (total + 1)))
    beat = 60 / bpm
    roots, chords = PROGRESSIONS[prog % len(PROGRESSIONS)]
    k, hh, cl = kick(), noise_hit(0.05, 0.012, 2), noise_hit(0.2, 0.05, 1)
    b, t = 0, 0.0
    while t < total:
        bar, pos = divmod(b, 4)
        add(track, k, t, 0.9)
        if pos in (1, 3):
            add(track, cl, t, 0.35)
        add(track, hh, t + beat / 2, 0.18)
        root = roots[bar % 4]
        add(track, pluck(root, beat * 0.5, 0.12), t, 0.5)
        add(track, pluck(root * 2, beat * 0.4, 0.08), t + beat / 2, 0.3)
        ch = chords[bar % 4]
        add(track, pluck(ch[(pos * 2) % 3] * 2, beat * 0.4, 0.09, 3), t + beat * 0.25, 0.08)
        add(track, pluck(ch[(pos * 2 + 1) % 3] * 2, beat * 0.4, 0.09, 3), t + beat * 0.75, 0.06)
        b += 1
        t += beat
    boom, crash = kick(0.8, 90, 32), noise_hit(0.9, 0.35, 2)
    for c in cuts:
        add(track, boom, c - 0.02, 0.8)
        add(track, crash, c - 0.02, 0.25)
    add(track, boom, 0.0, 1.0)
    if bell is not None:
        add(track, school_bell(), bell, 0.9)
    end = int(SR * total)
    fade = int(SR * 0.4)
    track[end - fade:end] *= np.linspace(1, 0, fade)
    track = track[:end]
    track = track / (np.abs(track).max() + 1e-9) * 0.9
    sf.write(path, track.astype(np.float32), SR)
    return path
