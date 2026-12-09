# The One-Sentence Debugging Rule

[![make.fun · u-makoyo-del-the-one-sentence-debugging-rule-b76110ed](https://make.fun/badge/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed.svg)](https://make.fun/bounty/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed?utm_source=github&utm_medium=readme&utm_campaign=u-makoyo-del-the-one-sentence-debugging-rule-b76110ed)
[![rank](https://make.fun/badge/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed/myfufufafa/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed-entry/rank.svg)](https://make.fun/bounty/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-makoyo-del-the-one-sentence-debugging-rule-b76110ed)
[![reward](https://make.fun/badge/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed/myfufufafa/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed-entry/reward.svg)](https://make.fun/bounty/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed?utm_source=github&utm_medium=readme&utm_campaign=u-makoyo-del-the-one-sentence-debugging-rule-b76110ed)

Entry for [The One-Sentence Debugging Rule](https://make.fun/bounty/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed) — make.fun, sponsor Duncan Makoyo (u-makoyo-del). $2.00 prize, top-8. Entries close 10 Dec 2026 07:15 WIB.

## The rule

> Before debugging a setting, print the effective config at startup: the file you edited is not always the config the process loaded — trust the printout, not the file.

166 characters, one sentence. The trap: the config file you edited is not always the config the process actually loaded (another file, a cached value, an env override). The move: print the effective config at startup and trust the printout, not the file.

## How it was chosen

13 candidates were generated and dueled pairwise against the judge brief's five criteria (see `BRIEF.md` §E and `CANDIDATES.md`). The board's three biggest motifs — silent-success ("200 OK, 0 rows changed"), env-diff ("Diff the environment first"), and flaky-freeze ("freeze the inputs, the seed, and the clock") — all already had near-identical entries on this board, so they were eliminated on collision. The effective-config motif had only one competing title in 689 entries and none in the previous board's top-10 (same sponsor, same judge), where the winning line was 67–80% and our previous 104-character entry finished rank 1006/2940 at 53.9%.

## Run

```sh
python3 main.py   # writes /output/entry.txt (stdlib only, deterministic)
```

Verified 9 Dec 2026: two runs byte-identical (sha256 `5bfcf6017428719df4a0133f51b0d7a534fdf39e8294b44e1ea5bbf67d00d27a`), 166 characters, no trailing newline.

## Files

- `main.py` — entrypoint: writes the rule to `/output/entry.txt`
- `BRIEF.md` — research, benchmark, candidates, QC rubric
- `CANDIDATES.md` — all 13 candidates, eliminations, pairwise duels
- `ENTRYPOINT.md` — what the entrypoint is and what it runs
- `LICENSE` — MIT
