# Prof. Ledger Shorts (drawn in Python)

Every Short is a lesson by **Prof. Ledger**, an original cartoon professor (bald, white side hair,
round glasses, big moustache, bow tie). He writes on the board and points with his stick; cartoon
cut-aways show the events while he reacts in a bubble bottom-right. Every frame is drawn with
cairo: no image generation, no quota. A render takes about 1 minute.

```
python toon/render.py examples/<slug>.json              # -> output/<slug>/short_<slug>.mp4 + _upload.txt
python toon/render.py examples/<slug>.json --at 0.3 2 9  # preview PNGs in output/<slug>/ (after a render)
```

Fixed parts (in `kit.py`, do not rewrite per story): the 0.75 s **hook card** (big number + stamp),
the professor's opening wave, drawn **captions** (narration box bottom-left), progress bar, music,
transitions, and the **sign-off** "Class dismissed!" (added automatically as the last line: do not
put it in the script). The look (board colour, walls, outfit, hook colours, music) changes by itself
from one Short to the next; the style stays the same.

## What you write for each Short: `toon/stories/<slug>.py`

```python
"""<Story>: scenes for the Prof. Ledger Short."""
from kit import *

HOOK = ("$400,000", "FROM THE TRASH")   # big number as text + 1-3 word stamp, shown 0-0.75 s

def s0(ctx, lt, d):                     # board scene: lt = seconds since the line started, d = its length
    classroom(ctx, lt)
    chalk_text(ctx, "STEPHEN KING", 520, 300, 120, prog(lt, 0.0, 0.6), T["yellow"])
    ...
    prof_on(ctx, lt, [(0, (520, 320)), (1.2, (360, 760))], brow=0.9, impact_at=1.4)

def s1(ctx, lt, d, ink="#111111"):      # cut-away scene: full-screen cartoon
    bg(ctx, "#2b2d42", "#5c677d")
    ...

SCENES = [s0, cut(s1, 0.3), ...]        # exactly one per script line
TRANS = ["iris", "whip", ...]           # exactly one per scene change (lines - 1)
```

Rules:
- **One scene per line**: mix board scenes and cut-aways (about 4 + 5); never more than two
  cut-aways or two board scenes in a row. Line 1 is a board scene with the name and the number
  written on it; the last scene should lead back to the first (loop).
- **Something moves at least every half second**: things enter with `prog(lt, start, dur)` and
  `back()` / `ease_out()`, counters (`money(n, "$")`), stamps, bursts, particles, camera shake.
  Time the key reveal to the word that says it (`output/<slug>/timing.json` after a render).
- **Layout** (1080x1920): board text between x 100-980, y 220-1000; the professor stands
  bottom-right; the caption box is bottom-left around y 1705. In cut-aways keep important things
  above y 1500 and out of the bottom-right circle.
- **Board scenes**: `classroom`, `chalk_text(ctx, text, x, y, size, p, color)`, `chalk_line`,
  `chalk_circle`; colours `T["chalk"]`, `T["yellow"]`, `T["pink"]`; `prof_on(ctx, lt, keys, brow=,
  impact_at=)` with pointer targets `[(time, (x, y)), ...]` on what is being said; `brow` -1 angry ..
  1 amazed; `impact_at` = pointer slam (shake + chalk dust) on the big reveal.
- **Cut-aways**: `cut(scene, brow, amp)`; draw with the `engine.py` props: `person` (faceless),
  `silhouette`, `bank`, `crown`, `coin`, `bill`, `paper`, `safe`, `city`, `chart`, `stamp`, `bars`,
  `plane`, `chips`, `burst`, `rays`, `halftone`, `particles`, `speed_lines`, `text`. Props made for a
  story (trash can, trailer, book...) live in its story file: copy them into a new story when useful.
- **Transitions**: `whip`, `zoom`, `iris`, `stripes`, `flash`, `glitch`, `spin`, `page`; never the same
  twice in a row.
- **Real people are never drawn with a face or a likeness**: faceless figures, silhouettes, objects,
  places. No logos.
- **No two Shorts alike**: reuse props, but do not copy the scene list or layouts of recent Shorts;
  open the last two story files and change the order of board/cut-aways, the transitions, the
  cut-away colours and the props.

Examples: `stories/barings.py` (a loss), `stories/king_carrie.py` (a win).
Fonts in `fonts/`: Luckiest Guy and Caveat Brush (SIL Open Font License 1.1), installed for
fontconfig automatically by `render.py`.
