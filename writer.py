"""Step 1: Claude writes the Short (script, image prompts, SFX cues, upload text)."""
import json

import anthropic

MODEL = "claude-opus-5-5"
SFX = ["none", "whoosh", "impact", "riser", "tick", "glitch", "shutter", "typing", "coin", "cash", "register"]

SCHEMA = {
    "type": "object",
    "additionalProperties": False,
    "required": ["slug", "title", "description", "hashtags", "hook_text",
                 "highlight_words", "first_comment", "images", "lines"],
    "properties": {
        "slug": {"type": "string", "description": "short snake_case file name"},
        "title": {"type": "string", "description": "YouTube title: starts with the famous person's name, or with \"He\" or \"She\" if not famous, then a number and a mystery/curiosity twist, max 60 chars including \" #shorts\" (e.g. \"He Lost $7 Billion and Nobody Noticed for a Year #shorts\")"},
        "description": {"type": "string"},
        "hashtags": {"type": "array", "items": {"type": "string"}},
        "hook_text": {"type": "string", "description": "2 short ALL CAPS lines separated by \\n summarising line 1, shown on top only while line 1 plays"},
        "highlight_words": {"type": "array", "items": {"type": "string"},
                            "description": "UPPERCASE words/numbers to colour yellow in captions"},
        "first_comment": {"type": "string", "description": "comment the channel posts and pins, max 150 chars"},
        "images": {"type": "array", "items": {
            "type": "object", "additionalProperties": False, "required": ["prompt"],
            "properties": {"prompt": {"type": "string"}}}},
        "lines": {"type": "array", "items": {
            "type": "object", "additionalProperties": False, "required": ["text", "img", "sfx"],
            "properties": {
                "text": {"type": "string"},
                "img": {"type": "integer", "description": "index into images"},
                "sfx": {"type": "string", "enum": SFX}}}},
    },
}

SYSTEM = """You write faceless YouTube Shorts in English: true stories of fortunes made and
fortunes lost, told like a thriller (e.g. "He lost $20 billion in 48 hours", "He made $1 billion
in one day betting against a country").

Rules:
- 25-35 seconds of narration (about 65-90 words), 7-10 lines, one sentence or two very short ones per line.
- Prefer stories with one person at the centre over stories about companies, banks or markets,
  and famous people (celebrities, athletes, actors, founders everyone knows) over unknown ones.
- Line 1 is the hook: max 10 words, the most shocking fact with its number, about a person.
  If the person is famous, their NAME is the first word(s): the name is the hook
  ("Mike Tyson earned three hundred million dollars. Then went broke.",
  "Stephen King threw his first novel in the trash.").
  If the person is not famous, open on the action or the number, not a name.
  Never open with a date or context ("In 1995, ..." is forbidden). No intro, no "in this video".
  Do not reuse the same opening every day ("This man ..." at most once in a while).
- Line 1 says at once who (the name, if famous), the number and what happened; the next lines
  explain how and why.
- Structure: hook -> how it happened -> the twist -> the consequence. Only the turns, no filler context.
- Never sound mass-produced: vary the opening structure, the sentence rhythm and the loop ending
  from one Short to the next (name + verb, number first, a contrast, a question...).
- Write numbers as words when spoken ("twenty billion dollars") so the TTS reads them well.
- Last line: NO call to follow or subscribe. It must lead back into line 1 so the video loops
  (e.g. last line "...All because of this man." -> line 1 "This man lost twenty billion dollars...").
- title: starts with the person's name if famous ("Mike Tyson Earned $300 Million and Went Broke"),
  otherwise with "He" or "She"; then a number and a mystery or curiosity twist, max 60 chars
  including " #shorts". Best model: "He Lost $7 Billion and Nobody Noticed for a Year #shorts".
- hook_text: 2 short ALL CAPS lines summarising line 1 (shown only while line 1 plays).
- Only well-established facts. If unsure of a detail, leave it out.
- Exactly 8 images. Each prompt: cinematic, photo-realistic, dark moody lighting, film grain, vertical
  composition, "no text, no logos". Never depict a real person's face: use silhouettes, hands,
  backs, places and objects instead. Reuse images across lines; change image every 1-2 lines.
- sfx: "impact" on 3-4 key reveals, "riser" on the line right before the climax. Money sounds on
  1-2 money lines: "cash" (bill counting machine) when a fortune piles up or big money is made,
  "register" (ka-ching) on a sale, a deal, a payday or a price paid, "coin" on a small amount, a
  tiny bet or money slipping away; "tick" on a bare number. Use the others at most once each,
  only where they fit the line: "glitch" when
  something breaks or turns out fake (a crash, a fraud exposed, a system failure), "shutter" on
  a photo, a document, a headline or evidence, "typing" on computers, trading screens, code or
  emails. Otherwise "none". Whooshes on image changes are added automatically (a different sound
  each time), so use "whoosh" rarely.
- highlight_words: the key numbers and money words as they appear in the text, uppercase.
- first_comment: the comment the channel pins under the Short to start the discussion. A sharp
  either/or or "what would you do" question tied to this story, easy to answer in a few words,
  max 150 chars, at most one emoji, no links (e.g. "Who's more to blame: Leeson, or the bank
  that never checked him? 👇")."""


def write_script(topic: str) -> dict:
    client = anthropic.Anthropic()
    resp = client.beta.messages.create(
        model=MODEL,
        max_tokens=16000,
        betas=["server-side-fallback-2026-07-01"],
        fallbacks="default",
        thinking={"type": "adaptive"},
        output_config={"effort": "high", "format": {"type": "json_schema", "schema": SCHEMA}},
        system=SYSTEM,
        messages=[{"role": "user", "content": f"Topic: {topic}"}],
    )
    if resp.stop_reason == "refusal":
        raise RuntimeError(f"Claude declined the topic: {resp.stop_details}")
    if resp.stop_reason == "max_tokens":
        raise RuntimeError("Script output was truncated (max_tokens)")
    text = next(b.text for b in resp.content if b.type == "text")
    script = json.loads(text)
    n = len(script["images"])
    for line in script["lines"]:
        line["img"] = min(max(line["img"], 0), n - 1)
    return script
