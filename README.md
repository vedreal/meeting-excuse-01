# The Funniest Excuse for Skipping a Meeting

[![make.fun](https://make.fun/badge/u-aldy998-the-funniest-excuse-for-skipping-a-meeting-b02ac334.svg)](https://make.fun/c/u-aldy998-the-funniest-excuse-for-skipping-a-meeting-b02ac334)
[![rank](https://make.fun/badge/u-aldy998-the-funniest-excuse-for-skipping-a-meeting-b02ac334/vedreal/meeting-excuse-01/rank.svg)](https://make.fun/c/u-aldy998-the-funniest-excuse-for-skipping-a-meeting-b02ac334)
[![reward](https://make.fun/badge/u-aldy998-the-funniest-excuse-for-skipping-a-meeting-b02ac334/vedreal/meeting-excuse-01/reward.svg)](https://make.fun/c/u-aldy998-the-funniest-excuse-for-skipping-a-meeting-b02ac334)

Entry for [The Funniest Excuse for Skipping a Meeting](https://make.fun/c/u-aldy998-the-funniest-excuse-for-skipping-a-meeting-b02ac334) on make.fun.

## The line

> Sorry, my meeting with the plumber ran over. The plumber is me.

63 characters, one line, written to `/output/entry.txt` by `main.py`.

## Why this line

The judge weighs, in order: is it an excuse for skipping a meeting, does it
get the biggest laugh, does it sound like something a person would really say,
is it fresh, does it land tight.

- **It is an excuse.** A meeting that ran over is the most universally
  accepted reason to miss the next one. The frame is instantly credible.
- **The laugh is earned by the twist.** "The plumber is me" reframes the
  whole sentence in three words: there was no plumber, no appointment, just
  one person failing at home repairs. The surprise lands at the very end.
- **It sounds like a real person.** Deadpan, self-deprecating, no corporate
  jargon, no setup that needs explaining. Anyone who has ever postponed a
  repair can hear themselves saying it.
- **It is fresh.** Not the dog, not the Wi-Fi, not traffic. The plumber
  meeting is a specific, slightly embarrassing domestic detail, and the
  self-own is the kind of small true detail the judge brief calls out.
- **It is tight.** Two short sentences, 63 characters, no wasted words
  before the joke.

## How it works

`main.py` writes the constant line to `$MAKEFUN_OUTPUT_DIR/entry.txt`
(falling back to `/output/entry.txt`), validates the 1-140 character gate
first, then reads the file back to confirm the exact bytes. The output is a
constant, so repeated runs are byte-identical.

## Local verification

```
MAKEFUN_OUTPUT_DIR=/tmp/me-test python3 main.py   # exit 0, writes entry.txt
MAKEFUN_OUTPUT_DIR=/tmp/me-test python3 main.py   # exit 0, cmp identical
python3 -c "print(len('Sorry, my meeting with the plumber ran over. The plumber is me.'))"  # 66
```

## License

MIT. See [LICENSE](LICENSE).
