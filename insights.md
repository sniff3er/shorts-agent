# What works on this channel (updated by the 3-day review)

Read this before writing a Short (CLAUDE.md step 3). Rules here are lessons from our own
numbers (`python analyst.py`); they adjust the rules in `writer.py`, they do not replace them.
Each entry: date, what the data showed (with n), what to do. Keep it short: merge or delete
lessons that later data contradicts.

## Current guidance

- 2026-12-25 RULE, weaker on 2026-12-28: one PERSON at the centre beats a company, product or market.
  Shorts up to 12-19: median 57 (n=37) vs 15 (n=19), p about 0.06; with the stalled 12-22..24 ones
  43 (n=43) vs 15, not significant. Keep it (already in `writer.py`); do not make it stricter.
- 2026-12-28: before picking a topic, check the titles on the channel too, not only `topics.md`: two
  George Clooney tequila Shorts went out 20 hours apart (12-25 and 12-26). On the channel but not in
  `topics.md`, do not reuse: Michael Jordan / Nike, Clooney's 14 friends, 50 Cent / Vitaminwater.
- 2026-12-17: vary hooks and loop endings (not "This man ..." / "... All because of this man."
  every day). Same template every day risks looking mass-produced.
- 2026-12-17 (owner's request): if the protagonist is famous, put the NAME first in line 1 and in
  the title ("Mike Tyson Earned $300 Million and Went Broke").

## Hypotheses / experiments (not rules)

- Secrecy or reversal in the title: the two best Shorts are "He Lost $7 Billion and Nobody Noticed
  for a Year" (1096) and "He Made $100 Million in One Crash, Then Lost It All" (366); "Mr. Copper
  Secretly Controlled..." has 198. But "He Won $315 Million, Then Wished He Hadn't" has 3. Keep trying.
- Famous name first: median 2 (n=8: Musk 71, Cage 57, King 8, five at 0-2) vs "This ..." hooks 49
  (n=10), p about 0.03. NOT a rule: 5 of the 8 are in the 12-22..24 stall, so name, drawn format and
  date cannot be told apart. The three before the stall did about as well as the others.
- Slot, only Shorts <= 35 s: 14:00 NY median 69 (n=9) vs 18:00 NY 19 (n=6), p about 0.3. Over all
  Shorts the slots are equal (34 vs 32.5), so no change.
- STALL since 12-22: the 6 Shorts of 12-22..24 have 0-2 views after 4-6 days, vs median 32 (n=15)
  for 12-09..19; the 5 of 12-25..27 are at 0 (too young). Cause unknown. All are drawn (Prof.
  Ledger), but Musk (12-19, 71 views) is drawn too, so the format alone does not explain it. The
  Shorts of 12-13/14 also sat at 0-1 on 12-17 and then reached 25-78: judge at the next review.

## No difference so far

- Length: <= 35 s median 32 (n=15) vs longer 36 (n=41). Loss vs win stories: 37 vs 30.
- Opening on a date: median 36 (n=23), same as the rest. The ban in `writer.py` is a style choice.

## Notes for the next review

- `analyst.py` reads only the last 50 uploads (`fetch(n=50)`), so its table misses the oldest Shorts,
  including the best one. For all of them:
  `python -c "import analyst as A, publisher as P; print(A.report(A.rows(A.fetch(P.access_token(), 500), 3)))"`
- If the 12-22..27 Shorts are still at 0-2: ask the owner to check Studio (reach, notices) and propose
  a test of a few photo-style Shorts among the drawn ones. The format is the owner's choice.
- 9 Shorts (King, and all from 12-19 to 12-24) have embedding and public like counts off;
  `publisher.py` does not set these. Those from 12-25 are normal but also at 0: probably not the cause.

## Review log

- 2026-12-17: first review, analyst.py created.
- 2026-12-25: second review. Shorts that sat at 0-1 views on 12-17 did move later (Ambani 32), so
  0 views in the first days is not a verdict. Still at 0 after 3 weeks: Dyson, Wirecard.
- 2026-12-28: third review (62 Shorts at least 3 days old, median 28). No rule changed in `writer.py` or
  CLAUDE.md. Main finding: the stall since 12-22. Dyson and Wirecard still at 0.
