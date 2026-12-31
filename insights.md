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
  `topics.md`, do not reuse: Michael Jordan / Nike, Clooney's 14 friends, 50 Cent / Vitaminwater,
  Michael Jackson / Beatles songs (12-29).
- 2026-12-17: vary hooks and loop endings (not "This man ..." / "... All because of this man."
  every day). Same template every day risks looking mass-produced.
- 2026-12-17 (owner's request): if the protagonist is famous, put the NAME first in line 1 and in
  the title ("Mike Tyson Earned $300 Million and Went Broke").

## Hypotheses / experiments (not rules)

- Secrecy or reversal in the title: the two best Shorts are "He Lost $7 Billion and Nobody Noticed
  for a Year" (1096) and "He Made $100 Million in One Crash, Then Lost It All" (366); "Mr. Copper
  Secretly Controlled..." has 198. But "He Won $315 Million, Then Wished He Hadn't" has 3. Keep trying.
- Famous name first (2026-12-31): no sign that it hurts. Outside the stall: median 57 (n=7: Rihanna 104,
  Basinger 85, Musk 71, Cage 57, Schultz 50, King 8, Jackson 1; four are under 3 days old) vs 49
  (n=10) for "This ..." hooks. The low median of the last review came from the stall.
- Slot, only Shorts <= 35 s, stall excluded: 14:00 NY median 70 (n=12) vs 18:00 NY 13 (n=7), p about
  0.07 (counts Shorts under 3 days old; without them 69 vs 19, p about 0.27). Over all lengths the
  slots are equal (34 vs 32.5). Not a rule; watch it.
- STALL 12-22..27, over since 12-28: those 11 Shorts have 0-4 views after 3-9 days, then Schultz 50,
  Basinger 85, Rihanna 104 within 3 days (Jackson, 18:00 NY, 1). Same drawn format and famous-name
  hooks before and after, so neither explains it alone. Cause unknown. Leave these 11 out of any
  comparison: they make short length and non-"He" titles look bad (p < 0.01) when they are not.

## No difference so far

- Length (<= 35 s vs longer), loss vs win stories, opening on a date (the ban is a style choice).
- 2026-12-31, stall excluded: length 32 (n=15) vs 36 (n=41); "He/She" titles 36 (n=29) vs 27 (n=27), p about 0.12.

## Notes for the next review

- `analyst.py` reads only the last 50 uploads (`fetch(n=50)`), so its table misses the oldest Shorts,
  including the best one. For all of them:
  `python -c "import analyst as A, publisher as P; print(A.report(A.rows(A.fetch(P.access_token(), 500), 3)))"`
- Check whether the 12-22..27 Shorts woke up, and whether those from 12-28 keep growing. No format test
  is needed while new Shorts get views.
- 8 Shorts (King, and all from 12-19 to 12-24) have embedding and public like counts off;
  `publisher.py` does not set these. Those from 12-25 are normal but also at 0: probably not the cause.

## Review log

- 2026-12-17: first review, analyst.py created.
- 2026-12-25: second review. Shorts that sat at 0-1 views on 12-17 did move later (Ambani 32), so
  0 views in the first days is not a verdict. Still at 0 after 3 weeks: Dyson, Wirecard.
- 2026-12-28: third review (62 Shorts at least 3 days old, median 28). No rule changed in `writer.py` or
  CLAUDE.md. Main finding: the stall since 12-22. Dyson and Wirecard still at 0.
- 2026-12-31: fourth review (67 Shorts at least 3 days old, median 20; 34 without the stall). No rule changed
  in `writer.py` or CLAUDE.md. Main finding: new Shorts get views again. Dyson and Wirecard still at 0.
