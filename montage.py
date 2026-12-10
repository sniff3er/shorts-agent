"""Step 5: montage with zoom/pan shots, word-chunk captions, drone, voice and SFX.
Shorts: 1080x1920, ~1.7 s shots, hook on top. Long videos: 1920x1080, ~4.5 s shots, smaller
captions at the bottom and a chapter title at each chapter start."""
import os
import re
import subprocess
from concurrent.futures import ThreadPoolExecutor

FPS = 30
SHOT = 1.7  # target seconds per shot: each image segment is cut into several framings
SHOT_LONG = 4.5
# (zoom_start, zoom_end, x_start, x_end, y_start, y_end); x/y = 0..1 position of the crop
# inside the zoomed image (0 = left/top, 0.5 = centre, 1 = right/bottom)
FIRST = (1.10, 1.38, 0.5, 0.5, 0.45, 0.5)  # opening shot: already moving, faster push-in
PRESETS = [
    (1.00, 1.18, 0.5, 0.5, 0.5, 0.5),    # slow push-in, centre
    (1.35, 1.25, 0.15, 0.55, 0.4, 0.4),  # pan left -> right
    (1.45, 1.30, 0.5, 0.5, 0.15, 0.45),  # tilt down from the top
    (1.20, 1.40, 0.85, 0.65, 0.6, 0.5),  # push-in on the right side
    (1.40, 1.15, 0.5, 0.5, 0.5, 0.5),    # pull-out, centre
    (1.30, 1.30, 0.8, 0.2, 0.6, 0.6),    # pan right -> left
    (1.25, 1.45, 0.3, 0.4, 0.8, 0.65),   # push-in low left
]


def _run(args):
    subprocess.run(["ffmpeg", "-y", "-v", "error", *args], check=True)


def _ts(s):
    return f"{int(s // 3600)}:{int(s % 3600 // 60):02d}:{s % 60:05.2f}"


def _segments(timing, total):
    segs = []
    for i, t in enumerate(timing):
        end = timing[i + 1]["start"] if i + 1 < len(timing) else total
        if segs and segs[-1][0] == t["img"]:
            segs[-1][1] += end - t["start"]
        else:
            segs.append([t["img"], end - t["start"]])
    return segs


def _shots(segs, shot=SHOT):
    """Cut each (img, dur) segment into ~SHOT-second framings; frame counts are rounded on the
    running total so the video stays in sync with the voice."""
    shots, t, done, k = [], 0.0, 0, 0
    for img, dur in segs:
        n = max(1, round(dur / shot))
        for j in range(n):
            t += dur / n
            frames = int(round(t * FPS)) - done
            done += frames
            p = FIRST if k == 0 else PRESETS[(k - 1) % len(PRESETS)]
            shots.append((img, frames, p))
            k += 1
    return shots


def _subs(timing, hook, highlights, path):
    hdr = """[Script Info]
PlayResX: 1080
PlayResY: 1920
[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Cap,Inter Display,92,&H00FFFFFF,&H00FFFFFF,&H00000000,&H80000000,-1,0,0,0,100,100,0,0,1,7,3,5,60,60,0,1
Style: Hook,Inter Display,104,&H00FFFFFF,&H00FFFFFF,&H00000000,&H80000000,-1,0,0,0,100,100,0,0,1,9,4,8,50,50,230,1
[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
    hook_end = timing[0]["start"] + timing[0]["dur"] + 0.3  # hook only during line 1
    ev = [f"Dialogue: 1,{_ts(0)},{_ts(hook_end)},Hook,,0,0,0,,"
          f"{{\\fad(0,200)\\fscx120\\fscy120\\t(0,180,\\fscx100\\fscy100)}}"
          f"{hook.upper().replace(chr(10), chr(92) + 'N')}"]
    words = {w.strip(".,!?").upper() for h in highlights for w in h.split()}
    hl = sorted((re.escape(w) for w in words if len(w) > 2), key=len, reverse=True)
    hl_re = re.compile(r"(\b\d[\d,.]*%?|\$[\d,.]+\w*" + ("|" + "|".join(hl) if hl else "") + r")")
    for t in timing:
        chunks, cur = [], []
        for w in t["text"].split():
            cur.append(w)
            if len(cur) == 3 or re.search(r"[.,!?;:]$", w) or len(" ".join(cur)) > 14:
                chunks.append(cur); cur = []
        if cur:
            chunks.append(cur)
        total_len = sum(len(" ".join(c)) + 2 for c in chunks)
        s = t["start"]
        for c in chunks:
            d = t["dur"] * (len(" ".join(c)) + 2) / total_len
            txt = hl_re.sub(r"{\\c&H00D7FF&}\1{\\c&HFFFFFF&}", " ".join(c).upper())
            ev.append(f"Dialogue: 0,{_ts(s)},{_ts(s + d)},Cap,,0,0,0,,"
                      f"{{\\pos(540,1180)\\fscx90\\fscy90\\t(0,80,\\fscx100\\fscy100)}}{txt}")
            s += d
    with open(path, "w") as f:
        f.write(hdr + "\n".join(ev) + "\n")


def _hl_re(highlights):
    words = {w.strip(".,!?").upper() for h in highlights for w in h.split()}
    hl = sorted((re.escape(w) for w in words if len(w) > 2), key=len, reverse=True)
    return re.compile(r"(\b\d[\d,.]*%?|\$[\d,.]+\w*" + ("|" + "|".join(hl) if hl else "") + r")", re.I)


def _subs_long(timing, highlights, path):
    """Bottom captions (up to ~6 words) and a chapter title at the top left of each chapter."""
    hdr = """[Script Info]
PlayResX: 1920
PlayResY: 1080
[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Cap,Inter Display,62,&H00FFFFFF,&H00FFFFFF,&H00000000,&H80000000,-1,0,0,0,100,100,0,0,1,5,2,2,160,160,70,1
Style: Chap,Inter Display,46,&H00FFFFFF,&H00FFFFFF,&H00000000,&H80000000,-1,0,0,0,100,100,2,0,1,4,2,7,70,70,60,1
[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
    hl_re, ev, n = _hl_re(highlights), [], 0
    for t in timing:
        if t.get("chapter"):
            n += 1
            ev.append(f"Dialogue: 1,{_ts(t['start'])},{_ts(t['start'] + 4)},Chap,,0,0,0,,"
                      f"{{\\fad(300,400)}}{{\\c&H00D7FF&}}CHAPTER {n}{{\\c&HFFFFFF&}}\\N"
                      f"{t['chapter'].upper()}")
        chunks, cur = [], []
        for w in t["text"].split():
            cur.append(w)
            if len(cur) == 6 or re.search(r"[.!?;:]$", w) or len(" ".join(cur)) > 34:
                chunks.append(cur); cur = []
        if cur:
            chunks.append(cur)
        total_len = sum(len(" ".join(c)) + 2 for c in chunks)
        s = t["start"]
        for c in chunks:
            d = t["dur"] * (len(" ".join(c)) + 2) / total_len
            txt = hl_re.sub(r"{\\c&H00D7FF&}\1{\\c&HFFFFFF&}", " ".join(c))
            ev.append(f"Dialogue: 0,{_ts(s)},{_ts(s + d)},Cap,,0,0,0,,{txt}")
            s += d
    with open(path, "w") as f:
        f.write(hdr + "\n".join(ev) + "\n")


def _shot(args):
    i, (img, n, (z0, z1, x0, x1, y0, y1)), w, h = args
    out = f"shot{i:03d}.mp4"
    p = f"(on/{max(n - 1, 1)})"
    z = f"{z0}+({z1 - z0:.3f})*{p}"
    x = f"(iw-iw/zoom)*({x0}+({x1 - x0:.3f})*{p})"
    y = f"(ih-ih/zoom)*({y0}+({y1 - y0:.3f})*{p})"
    vf = (f"scale={2 * w}:{2 * h}:force_original_aspect_ratio=increase,crop={2 * w}:{2 * h},"
          f"zoompan=z='{z}':x='{x}':y='{y}':d={n}:s={w}x{h}:fps={FPS},"
          f"eq=brightness=-0.04:contrast=1.08,vignette=PI/5,format=yuv420p")
    _run(["-loop", "1", "-i", f"img/{img}.jpg", "-vf", vf, "-frames:v", str(n),
          "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", out])
    return out


def render(d, timing, hook, highlights, out_name, long=False):
    os.chdir(d)
    total = timing[-1]["start"] + timing[-1]["dur"] + (2.0 if long else 0.6)
    w, h = (1920, 1080) if long else (1080, 1920)
    shots = _shots(_segments(timing, total), SHOT_LONG if long else SHOT)
    with ThreadPoolExecutor(os.cpu_count() or 2) as ex:
        parts = list(ex.map(_shot, [(i, s, w, h) for i, s in enumerate(shots)]))
    with open("list.txt", "w") as f:
        f.write("".join(f"file '{p}'\n" for p in parts))
    _run(["-f", "concat", "-safe", "0", "-i", "list.txt", "-c", "copy", "video.mp4"])
    if long:
        _subs_long(timing, highlights, "subs.ass")
    else:
        _subs(timing, hook, highlights, "subs.ass")

    # fixed voice gain from measured peak (dynamic loudnorm faded the ending)
    comp = "acompressor=threshold=0.1:ratio=3:attack=5:release=80"
    r = subprocess.run(["ffmpeg", "-i", "voice.wav", "-af", comp + ",volumedetect", "-f", "null", "-"],
                       capture_output=True, text=True).stderr
    gain = -1.5 - float(re.search(r"max_volume: (-?[\d.]+) dB", r).group(1))
    drone = ("aevalsrc='0.5*sin(2*PI*55*t)*(0.6+0.4*sin(2*PI*0.1*t))"
             "+0.3*sin(2*PI*82.4*t)+0.15*sin(2*PI*110*t)':s=48000")
    fc = (f"[2:a]lowpass=f=400,volume=0.05,afade=t=out:st={total - 1.5:.2f}:d=1.5[m];"
          f"[1:a]aresample=48000,{comp},volume={gain:.2f}dB,alimiter=limit=0.89[v];"
          f"[3:a]aresample=48000[s];"
          f"[v][m][s]amix=inputs=3:duration=longest:normalize=0,alimiter=limit=0.89[a];"
          f"[0:v]subtitles=subs.ass[vv]")
    if long:
        fc = fc.replace("volume=0.05,afade", "volume=0.035,afade")  # softer drone for 10 min
    _run(["-i", "video.mp4", "-i", "voice.wav", "-f", "lavfi", "-t", f"{total}", "-i", drone,
          "-i", "sfx.wav", "-filter_complex", fc, "-map", "[vv]", "-map", "[a]",
          "-c:v", "libx264", "-preset", "medium", "-crf", "19", "-c:a", "aac", "-b:a", "192k",
          "-t", f"{total}", "-movflags", "+faststart", out_name])
    for p in parts + ["list.txt", "video.mp4"]:
        os.remove(p)
    return total
