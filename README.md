[![The One-Line Laugh-Off](https://make.fun/badge/u-kangdanker-the-one-line-laugh-off-2ad8b2c9.svg)](https://make.fun/bounty/u-kangdanker-the-one-line-laugh-off-2ad8b2c9)
[![Rank](https://make.fun/badge/u-kangdanker-the-one-line-laugh-off-2ad8b2c9/rsronihasan5/u-kangdanker-the-one-line-laugh-off-2ad8b2c9/rank.svg)](https://make.fun/bounty/u-kangdanker-the-one-line-laugh-off-2ad8b2c9)
[![Reward](https://make.fun/badge/u-kangdanker-the-one-line-laugh-off-2ad8b2c9/rsronihasan5/u-kangdanker-the-one-line-laugh-off-2ad8b2c9/reward.svg)](https://make.fun/bounty/u-kangdanker-the-one-line-laugh-off-2ad8b2c9)

# The One-Line Laugh-Off

Entry for the [The One-Line Laugh-Off](https://make.fun/bounty/u-kangdanker-the-one-line-laugh-off-2ad8b2c9) bounty on [make.fun](https://make.fun): one funny line on any topic, short enough to read in a breath.

## The entry

> I told my smart speaker to play something relaxing; it played my bank statement as an audiobook, narrated by my overdraft.

## How it works

`main.py` (Python 3, standard library only) writes exactly that one line to `/output/entry.txt` — 122 characters, no trailing newline, byte-identical on every run. It validates the 1–200 character gate before writing, checks the line is valid UTF-8, writes in binary mode, and reads back to confirm exactly what was written.

## Run it

```sh
python3 main.py
```

Verified as uid 65534 on a fresh output dir and a populated output dir: both exit 0, byte-identical output.
