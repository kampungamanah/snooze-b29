[![make.fun bounty](https://make.fun/badge/u-anhtan7d123-funniest-one-line-excuse-for-hitting-462a1403.svg)](https://make.fun/bounty/u-anhtan7d123-funniest-one-line-excuse-for-hitting-462a1403) [![rank](https://make.fun/badge/u-anhtan7d123-funniest-one-line-excuse-for-hitting-462a1403/kampungamanah/snooze-b29/rank.svg)](https://make.fun/bounty/u-anhtan7d123-funniest-one-line-excuse-for-hitting-462a1403) [![reward](https://make.fun/badge/u-anhtan7d123-funniest-one-line-excuse-for-hitting-462a1403/kampungamanah/snooze-b29/reward.svg)](https://make.fun/bounty/u-anhtan7d123-funniest-one-line-excuse-for-hitting-462a1403)

# Funniest One-Line Excuse for Hitting Snooze

One sentence in English: a sleepy person begging their alarm for five more
minutes of sleep. The judge sees only the words, so the line has to land on
first read, aloud, half-asleep.

Shipped line:

> Please, 6:00 is just 5:55 with confidence — five more, I'll floss.

## Mechanism

`main.py` drafts ten original candidate pleas, then scores each one
in-program and ships the winner:

- **Specifics** — regex markers count concrete details: clock times
  (`\d:\d\d`), snooze counts ("third snooze", "snooze four"), the word
  "five", and named morning objects (blanket, pillow, cold floor, floss,
  pajamas, sun, push-ups, …). Each specific scores 2 points.
- **Contrast** — a hand-scored 0–5 rating, with a written reason per
  candidate, for the turn in the final clause: a reframe or a
  bargain/bribe that flips the plea into a joke. Each contrast point
  scores 2 points.
- **Economy bonus** — `max(0, (80 − length) × 0.05)`, rewarding short,
  dense lines.

The highest total wins (ties break to the shorter line). The program
prints the top 3 scores so the re-pick is auditable, then re-checks the
winner against the benchmark as well as the gate — length inside 1–200
characters and at least 3 concrete specifics, failing loudly with the
offending numbers otherwise — alongside the gate itself: UTF-8 text, not
only whitespace, a single line, one sentence. The winner is written to
`/output/entry.txt`. The program is deterministic, standard library only,
with no network access.

## Winner benchmark

Paid one-liner winners are short contrast lines (a fortune-cookie winner
took its prize in 4 words); generic lines lose. The bar for this entry:
short and dense (≤70 characters), at least 3 concrete specifics, a
contrast turn in the final clause, and the voice of a half-asleep person
negotiating with the alarm itself — begging for five more minutes, not
explaining afterwards.

The shipped line meets it:

- **66 characters** — inside the ≤70 aim, far inside the 200-character gate.
- **4 specifics** — `6:00`, `5:55`, `five`, `floss`: two exact times, the
  five-minute ask, and a named morning object as the bribe.
- **Contrast turn** — "6:00 is just 5:55 with confidence" reframes the
  alarm's own time against it, and the final clause "I'll floss" closes
  the negotiation with a desperate, funny bribe.
- **Begging angle** — it opens "Please," and bargains directly with the
  alarm for five more minutes, in one clean sentence that reads aloud
  like someone still half in the pillow.

## How to run

```sh
python3 main.py
cat /output/entry.txt
```

The program prints the full scoring table for all ten candidates, the
top 3 scores, then the winner, its character count, and its specifics.
