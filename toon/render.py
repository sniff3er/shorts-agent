#!/usr/bin/env python3
"""Render a Prof. Ledger Short: every frame is drawn in Python (no image generation, no quota).

  python toon/render.py examples/<slug>.json             # full render -> output/<slug>/short_<slug>.mp4
  python toon/render.py examples/<slug>.json --at 1 5.2   # preview frames as PNG (needs a first render)

Needs toon/stories/<slug>.py with SCENES (one per script line), TRANS (one per scene change)
and HOOK = ("$400,000", "FROM THE TRASH"): see toon/README.md."""
import argparse
import importlib.util
import json
import os
import re
import shutil
import subprocess
import sys
from multiprocessing import Pool

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(HERE)
sys.path[:0] = [HERE, REPO]

import cairo  # noqa: E402

import kit  # noqa: E402
from engine import FPS, H, W, transition  # noqa: E402,F401


def log(msg):
    print(f"[toon] {msg}", flush=True)


def ensure_fonts():
    """Luckiest Guy + Caveat Brush (SIL OFL, in toon/fonts) must be visible to fontconfig."""
    have = subprocess.run(["fc-list"], capture_output=True, text=True).stdout
    if "Luckiest Guy" in have and "Caveat Brush" in have:
        return
    dst = os.path.expanduser("~/.fonts")
    os.makedirs(dst, exist_ok=True)
    for f in os.listdir(os.path.join(HERE, "fonts")):
        if f.endswith(".ttf"):
            shutil.copy(os.path.join(HERE, "fonts", f), dst)
    subprocess.run(["fc-cache", "-f"], capture_output=True)


def load_story(slug):
    path = os.path.join(HERE, "stories", f"{slug}.py")
    if not os.path.exists(path):
        sys.exit(f"missing {path}: write the scenes first (see toon/README.md)")
    spec = importlib.util.spec_from_file_location(f"story_{slug}", path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def shorts_made():
    """Number of Shorts in topics.md: picks the look, so consecutive Shorts differ."""
    try:
        return sum(1 for l in open(os.path.join(REPO, "topics.md")) if l.startswith("- ") and "(LONG)" not in l)
    except OSError:
        return 0


def upload_text(s):
    tags = " ".join("#" + h.lstrip("#") for h in s["hashtags"])
    return (f"TITLE:\n{s['title']}\n\nDESCRIPTION:\n{s['description']}\n\n{tags}\n\n"
            + (f"FIRST COMMENT (pin it):\n{s['first_comment']}\n\n" if s.get("first_comment") else ""))


def state_for(script, d, timing, story, theme_n):
    total = timing[-1]["start"] + timing[-1]["dur"] + 0.6
    return dict(timing=timing, total=total, rms=kit.mouth_track(os.path.join(d, "voice.wav"), int(total * FPS) + 1),
                hl={w.upper().strip(".,!?") for h in script.get("highlight_words", []) for w in h.split()},
                theme=kit.pick_theme(theme_n), hook=story.HOOK,
                scenes=list(story.SCENES) + [kit.sign_off], trans=list(story.TRANS) + ["flash"])


def _init(state):
    kit.init(state)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("script")
    ap.add_argument("--at", nargs="*", type=float, help="only write preview PNGs at these seconds")
    ap.add_argument("--theme", type=int, help="force the look (default: number of Shorts in topics.md)")
    ap.add_argument("--voice", default="am_michael")
    a = ap.parse_args()
    ensure_fonts()
    script = json.load(open(a.script))
    slug = script["slug"]
    story = load_story(slug)
    n_lines = len(script["lines"])
    if len(story.SCENES) != n_lines or len(story.TRANS) != n_lines - 1:
        sys.exit(f"story has {len(story.SCENES)} scenes / {len(story.TRANS)} transitions; "
                 f"the script has {n_lines} lines (need {n_lines} / {n_lines - 1})")
    d = os.path.join(REPO, "output", slug)
    os.makedirs(d, exist_ok=True)
    json.dump(script, open(os.path.join(d, "script.json"), "w"), indent=1, ensure_ascii=False)
    theme_n = a.theme if a.theme is not None else shorts_made()
    meta = os.path.join(d, "toon.json")
    if a.theme is None and os.path.exists(meta):  # keep the look of a previous render
        theme_n = json.load(open(meta))["theme"]
    json.dump({"theme": theme_n}, open(meta, "w"))

    os.chdir(REPO)
    import agent
    import music
    import sfx
    import tts
    lines = [dict(l, img=i) for i, l in enumerate(script["lines"])]
    lines.append({"text": kit.SIGN_OFF, "img": 99, "sfx": "none"})
    tj = os.path.join(d, "timing.json")
    if a.at and os.path.exists(tj):
        timing = json.load(open(tj))
    else:
        log("voiceover (Kokoro)")
        timing = tts.synth(lines, d, voice=a.voice)
    state = state_for(script, d, timing, story, theme_n)
    total = state["total"]
    if a.at:
        kit.init(state)
        for t in a.at:
            fr = kit.render_frame(int(t * FPS))
            s = cairo.ImageSurface.create_for_data(bytearray(fr), cairo.FORMAT_ARGB32, W, H)
            s.write_to_png(os.path.join(d, f"preview_{t:05.2f}.png"))
        log(f"previews in {d}")
        return
    agent.check_rules(script, timing[-2]["start"] + timing[-2]["dur"] + 0.6)  # narration, without the sign-off
    log("sound effects + music")
    sfx.build_track(timing, total, d)
    th = state["theme"]
    music.make([x["start"] for x in timing[1:]], total, os.path.join(d, "music.wav"),
               bell=timing[-1]["start"], bpm=th["bpm"], prog=th["prog"])
    log(f"drawing {int(total * FPS)} frames (look #{theme_n})")
    os.chdir(d)
    enc = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "bgra", "-s", f"{W}x{H}",
                            "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "medium", "-crf", "18",
                            "-pix_fmt", "yuv420p", "video.mp4"], stdin=subprocess.PIPE)
    with Pool(os.cpu_count(), initializer=_init, initargs=(state,)) as pool:
        for fr in pool.imap(kit.render_frame, range(int(total * FPS)), chunksize=4):
            enc.stdin.write(fr)
    enc.stdin.close()
    if enc.wait():
        sys.exit("ffmpeg failed while encoding the frames")
    comp = "acompressor=threshold=0.1:ratio=3:attack=5:release=80"
    r = subprocess.run(["ffmpeg", "-i", "voice.wav", "-af", comp + ",volumedetect", "-f", "null", "-"],
                       capture_output=True, text=True).stderr
    gain = -1.5 - float(re.search(r"max_volume: (-?[\d.]+) dB", r).group(1))
    fc = (f"[2:a]volume=0.3,afade=t=out:st={total - 1.0:.2f}:d=1.0[m];"
          f"[1:a]aresample=48000,{comp},volume={gain:.2f}dB,alimiter=limit=0.89[v];"
          f"[3:a]aresample=48000[s];"
          f"[v][m][s]amix=inputs=3:duration=longest:normalize=0,alimiter=limit=0.89[a]")
    name = f"short_{slug}.mp4"
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", "video.mp4", "-i", "voice.wav", "-i", "music.wav",
                    "-i", "sfx.wav", "-filter_complex", fc, "-map", "0:v", "-map", "[a]", "-c:v", "copy",
                    "-c:a", "aac", "-b:a", "192k", "-t", f"{total}", "-movflags", "+faststart", name], check=True)
    os.remove("video.mp4")
    open(f"short_{slug}_upload.txt", "w").write(upload_text(script))
    log(f"done: {os.path.join(d, name)} ({total:.1f}s)")


if __name__ == "__main__":
    if not shutil.which("ffmpeg"):
        sys.exit("ffmpeg not found")
    main()
