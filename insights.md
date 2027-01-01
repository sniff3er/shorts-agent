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
  Michael Jackson / Beatles songs (12-29), Bruce Willis / Sixth Sense (12-31).
- 2026-12-17: vary hooks and loop endings (not "This man ..." / "... All because of this man."
  every day). Same template every day risks looking mass-produced.
- 2026-12-17 (owner's request): if the protagonist is famous, put the NAME first in line 1 and in
  the title ("Mike Tyson Earned $300 Million and Went Broke").

## Hypotheses / experiments (not rules)

- Twist in the title, after the number (2027-01-01): three of the four Shorts that took off since 12-29 have
  one: Willie Nelson "...He Sang It Off" 1228, Bruce Willis "...From a Punishment" 936, Rihanna "...and Not From
  Music" 879 (Jackson / Beatles songs, 632, has none). Older: "...Nobody Noticed for a Year" 1096, "...Then Lost
  It All" 366; against: "...Then Wished He Hadn't" 3. Try it often; all three are under 3 days old.
- Famous name first (2027-01-01), stall excluded: median 102 (n=9) vs 32 (n=53) for all the others, p about 0.01;
  but only 53.5 (n=4) vs 32 among Shorts at least 3 days old, p about 0.8. The gap comes from the last 4 days,
  when the channel as a whole may be getting more reach. Already the owner's rule: keep it.
- Entertainers (music, film) rather than business people: all four that took off. Same confound; watch it.
- Slot, only Shorts <= 35 s, stall excluded: the 14:00 NY lead is fading: median 71 (n=13) vs 27 (n=8), p about
  0.5 (on 12-31 p was 0.07). The two latest 18:00 NY Shorts have 632 and 936. Over all lengths: equal.
- STALL 12-22..27, over since 12-28: those 11 Shorts still have 0-3 views after 4-10 days. Same drawn format and
  famous-name hooks before and after, so neither explains it alone. Cause unknown. Leave these 11 out of any
  comparison: they make short length and non-"He" titles look bad when they are not.

## No difference so far

- Length (<= 35 s vs longer), loss vs win stories, opening on a date (the ban is a style choice).
- 2027-01-01, stall excluded, at least 3 days old: length 41 (n=16) vs 36 (n=41); "He/She" titles 36 (n=29) vs
  31.5 (n=28), p about 0.14.

## Notes for the next review

- `analyst.py` reads only the last 50 uploads (`fetch(n=50)`), so its table misses the oldest Shorts,
  including the best one. For all of them:
  `python -c "import analyst as A, publisher as P; print(A.report(A.rows(A.fetch(P.access_token(), 500), 3)))"`
- Recheck Willie Nelson, Bruce Willis, Rihanna, Jackson once they are 3+ days old, and whether the next Shorts
  also pass 500: that separates "better topics/titles" from "more reach for the whole channel".
- Five Shorts have no script in `examples/` and no `topics.md` line, on any branch: Jordan (12-24), Clooney's 14
  friends (12-25), 50 Cent (12-27), Jackson (12-29), Willis (12-31). Read title and description on the channel.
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
- 2027-01-01: fifth review (68 Shorts at least 3 days old, median 22.5; 57 without the stall, median 36). No rule
  changed in `writer.py` or CLAUDE.md. Main finding: the four Shorts from 12-29 18:00 NY on got 632-1228 views
  in 0.4-2.4 days, the channel's best run. Dyson and Wirecard still at 0.
