#!/usr/bin/env python3
"""Long videos (8-12 min, 16:9): the full story behind a Short that did well.

  python long.py --script examples/long/barings.json     # start (or continue) a long video
  python long.py --resume output/long_barings            # continue / re-render after edits
  python long.py --resume output/long_barings --max-images 0   # render only, no new images

Images are spread over several days of the free Cloudflare quota: each run makes at most
--max-images new ones (default 22, about 3,500 neurons, leaving room for the two daily Shorts).
When some are still missing it stops (exit code 2) and says how many; run it again the next day.

Output: output/long_<slug>/long_<slug>.mp4, thumbnail.jpg, chapters.json and
long_<slug>_upload.txt. publisher.py uploads it (see LONG_SLOTS there).
"""
import argparse
import json
import os
import re
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

import images  # noqa: E402
import montage  # noqa: E402
import sfx  # noqa: E402
import tts  # noqa: E402
from agent import DATE_START  # noqa: E402

SPEED = 1.05  # a bit calmer than Shorts (1.12)
MAX_IMAGES_PER_DAY = 22

# Script schema (examples/long/<slug>.json), written by Claude like the Shorts:
#   kind            "long"
#   slug            snake_case, usually the slug of the Short it extends
#   short_slug      slug of the Short this video extends (for the link in the Short)
#   title           max 70 chars, no #shorts; a number + a promise/mystery
#                   ("How One Trader Secretly Lost £827 Million and Sank a 233-Year-Old Bank")
#   description     2-3 sentences; chapters are added automatically
#   hashtags        3-5 story tags (the first 3 show above the title)
#   first_comment   question for the pinned comment, max 150 chars
#   thumbnail_text  2 lines (\n), max 5 words total, ALL CAPS, with the number ("£827M\nGONE")
#   thumbnail_prompt  16:9 image for the thumbnail: one strong subject on the RIGHT half,
#                   empty dark space on the LEFT for the text, no faces, no text
#   highlight_words key numbers/money words to colour yellow in captions
#   images          35-45 prompts, 16:9 ("horizontal composition"), same style rules as Shorts
#   lines           [{text, img, sfx, chapter?}]; "chapter": "Title" on the first line of each
#                   chapter (the first line must have one; 4-7 chapters)
SYSTEM = """You write long faceless YouTube videos in English (8-12 minutes, 16:9): the full
story behind one of our Shorts about fortunes made and lost, told like a thriller documentary.

Rules:
- 1,250-1,700 words of narration, 120-220 lines, one or two sentences per line.
- First 30 seconds: line 1 is the hook with the shocking number (no date, no "in this video",
  no channel intro); then 2-4 lines that open a question the video will answer ("But the real
  question is how nobody noticed..."). No "welcome back", no "before we start, subscribe".
- 4-7 chapters, each one a turn of the story: origin -> rise -> the secret/the bet -> the
  breaking point -> the fall/the payoff -> what happened after. Each chapter ends on a small
  cliffhanger that pulls into the next. Re-hook every 60-90 seconds with a new number or twist.
- Prefer one person at the centre. Only well-established facts; if unsure, leave it out.
  More detail than the Short (names, places, amounts, quotes that are well documented).
- Numbers as words when spoken ("eight hundred million pounds").
- Ending: the consequence, then one line of reflection, then ONE short line inviting to
  subscribe for more stories like this. No outro longer than 2 lines.
- 35-45 images, change image every 3-6 lines, reuse images when the story returns to a place.
  Each prompt: cinematic, photo-realistic, dark moody lighting, film grain, horizontal 16:9
  composition, "no text, no logos". Never a real person's face: silhouettes, hands, backs,
  places, objects, documents, screens.
- sfx: "impact" on key reveals (about one a minute), "riser" before each chapter's climax,
  "tick" on money figures, otherwise "none".
- title: max 70 chars, no #shorts, a number + a promise or mystery, may name the person.
- thumbnail_text: max 5 words in 2 lines, ALL CAPS, with the number. thumbnail_prompt: one
  strong subject on the right half, empty dark space on the left for the text."""


def log(msg):
    print(f"[long] {msg}", flush=True)


def check_rules(script, total):
    warn, lines = [], script["lines"]
    words = sum(len(x["text"].split()) for x in lines)
    n_chap = sum(1 for x in lines if x.get("chapter"))
    if DATE_START.match(lines[0]["text"]):
        warn.append("line 1 starts with a date/context")
    if not lines[0].get("chapter"):
        warn.append("line 1 has no chapter (YouTube needs a chapter at 0:00)")
    if not 4 <= n_chap <= 7:
        warn.append(f"{n_chap} chapters (want 4-7)")
    if not 1250 <= words <= 1700:
        warn.append(f"{words} words (want 1,250-1,700)")
    if not 35 <= len(script["images"]) <= 45:
        warn.append(f"{len(script['images'])} images (want 35-45)")
    if len(script["title"]) > 70 or "#shorts" in script["title"].lower():
        warn.append("title over 70 chars or contains #shorts")
    if len(script.get("thumbnail_text", "").split()) > 5:
        warn.append("thumbnail_text over 5 words")
    if total is not None and not 480 <= total <= 720:
        warn.append(f"length {total / 60:.1f} min is outside 8-12 min")
    for w in warn:
        log(f"WARNING: {w}")
    return warn


def chapters(timing):
    """[(seconds, title)] from the lines that start a chapter; the first is forced to 0:00."""
    out = [(t["start"], t["chapter"]) for t in timing if t.get("chapter")]
    if out:
        out[0] = (0.0, out[0][1])
    return out


def mmss(s):
    s = int(s)
    return f"{s // 3600}:{s % 3600 // 60:02d}:{s % 60:02d}" if s >= 3600 else f"{s // 60}:{s % 60:02d}"


def thumbnail(d, script):
    """1280x720 JPG: the thumbnail image, darkened on the left, with big outlined text."""
    from PIL import Image, ImageDraw, ImageEnhance, ImageFont
    im = Image.open(os.path.join(d, "img", "thumb.jpg")).convert("RGB")
    W, H = 1280, 720
    r = max(W / im.width, H / im.height)
    im = im.resize((round(im.width * r), round(im.height * r)), Image.LANCZOS)
    im = im.crop(((im.width - W) // 2, (im.height - H) // 2,
                  (im.width - W) // 2 + W, (im.height - H) // 2 + H))
    im = ImageEnhance.Contrast(ImageEnhance.Color(im).enhance(1.25)).enhance(1.15)
    # mask: 255 (black) on the far left fading to 0 (image) past the middle
    mask = Image.linear_gradient("L").rotate(-90).resize((W, H)).point(lambda v: int(max(0, v - 60) * 0.9))
    im = Image.composite(Image.new("RGB", (W, H)), im, mask)
    draw = ImageDraw.Draw(im)
    font_path = "/usr/share/fonts/opentype/inter/InterDisplay-Black.otf"
    rows = script["thumbnail_text"].upper().split("\n")
    size = 160
    while size > 60:
        font = ImageFont.truetype(font_path, size)
        if max(draw.textlength(t, font=font) for t in rows) <= W * 0.55 and len(rows) * size * 1.05 < H * 0.8:
            break
        size -= 6
    y = (H - len(rows) * size * 1.05) / 2 - size * 0.1
    for row in rows:
        color = (255, 215, 0) if re.search(r"[\d$£€]", row) else (255, 255, 255)
        draw.text((60, y), row, font=font, fill=color, stroke_width=max(size // 14, 6),
                  stroke_fill=(0, 0, 0))
        y += size * 1.05
    out = os.path.join(d, "thumbnail.jpg")
    im.save(out, quality=92)
    return out


def upload_text(s, chaps):
    tags = " ".join("#" + h.lstrip("#") for h in s["hashtags"])
    ch = "\n".join(f"{mmss(t)} {name}" for t, name in chaps)
    return (f"TITLE:\n{s['title']}\n\nDESCRIPTION:\n{s['description']}\n\nCHAPTERS:\n{ch}\n\n{tags}\n\n"
            + (f"FIRST COMMENT (pin it):\n{s['first_comment']}\n\n" if s.get("first_comment") else "")
            + "THUMBNAIL: thumbnail.jpg\n"
            + (f"SHORT: in YouTube Studio open the Short '{s['short_slug']}' and set this video "
               f"as its \"Related video\".\n" if s.get("short_slug") else "")
            + "NOTE: YouTube Studio -> \"Altered or synthetic content\" = Yes (realistic AI images).\n")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--script", help="examples/long/<slug>.json")
    ap.add_argument("--resume", help="existing output/long_<slug> folder")
    ap.add_argument("--max-images", type=int, default=MAX_IMAGES_PER_DAY,
                    help="new images to generate in this run (free quota is shared with Shorts)")
    ap.add_argument("--voice", default="am_michael")
    ap.add_argument("--out", default=os.path.join(HERE, "output"))
    a = ap.parse_args()

    if a.resume:
        d = os.path.abspath(a.resume)
        script = json.load(open(os.path.join(d, "script.json")))
    elif a.script:
        script = json.load(open(a.script))
        d = os.path.join(os.path.abspath(a.out), f"long_{script['slug']}")
        os.makedirs(d, exist_ok=True)
        if os.path.exists(os.path.join(d, "script.json")):
            log("folder exists: keeping its script.json (edit that one, or delete it to restart)")
            script = json.load(open(os.path.join(d, "script.json")))
        else:
            json.dump(script, open(os.path.join(d, "script.json"), "w"), indent=1)
    else:
        ap.error("give --script or --resume")
    script["kind"] = "long"
    check_rules(script, None)

    # thumbnail image first, then the video images, within today's budget
    img_dir = os.path.join(d, "img")
    os.makedirs(img_dir, exist_ok=True)
    thumb = os.path.join(img_dir, "thumb.jpg")
    budget = max(a.max_images, 0)
    if not os.path.exists(thumb) and budget > 0:
        log("thumbnail image")
        images._gen(script["thumbnail_prompt"], thumb, size=images.HORIZONTAL)
        budget -= 1
    prompts = [i["prompt"] for i in script["images"]]
    log(f"{len(prompts)} images ({images.MODEL}), up to {budget} new in this run")
    missing = images.generate_images(prompts, img_dir, size=images.HORIZONTAL, limit=budget)
    missing += 0 if os.path.exists(thumb) else 1
    if missing:
        log(f"images: {len(prompts) + 1 - missing}/{len(prompts) + 1} ready, {missing} still missing. "
            f"Run again tomorrow: python long.py --resume {os.path.relpath(d, HERE)}")
        return 2

    log("voiceover (Kokoro)")
    timing = tts.synth(script["lines"], d, voice=a.voice, speed=SPEED)
    total = timing[-1]["start"] + timing[-1]["dur"] + 2.0
    check_rules(script, total)
    log("sound effects")
    sfx.build_track(timing, total, d)
    log(f"montage (ffmpeg, {total / 60:.1f} min of video: this takes a while)")
    name = f"long_{script['slug']}.mp4"
    montage.render(d, timing, "", script.get("highlight_words", []), name, long=True)
    chaps = chapters(timing)
    json.dump(chaps, open(os.path.join(d, "chapters.json"), "w"), indent=1)
    thumbnail(d, script)
    open(os.path.join(d, f"long_{script['slug']}_upload.txt"), "w").write(upload_text(script, chaps))
    log(f"done: {os.path.join(d, name)} ({total / 60:.1f} min), thumbnail.jpg")
    return 0


if __name__ == "__main__":
    if not shutil.which("ffmpeg"):
        sys.exit("ffmpeg not found")
    sys.exit(main())
