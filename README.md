[![make.fun — Battery at 12 Percent: The Funniest One-Line Excuse](https://make.fun/badge/u-anhtan7d123-battery-at-12-percent-the-funniest-one-2b8fbd1d.svg)](https://make.fun/bounty/u-anhtan7d123-battery-at-12-percent-the-funniest-one-2b8fbd1d)
[![Rank — aehyok/makefun-battery-12-excuse](https://make.fun/badge/u-anhtan7d123-battery-at-12-percent-the-funniest-one-2b8fbd1d/aehyok/makefun-battery-12-excuse/rank.svg)](https://make.fun/bounty/u-anhtan7d123-battery-at-12-percent-the-funniest-one-2b8fbd1d)
[![Reward — aehyok/makefun-battery-12-excuse](https://make.fun/badge/u-anhtan7d123-battery-at-12-percent-the-funniest-one-2b8fbd1d/aehyok/makefun-battery-12-excuse/reward.svg)](https://make.fun/bounty/u-anhtan7d123-battery-at-12-percent-the-funniest-one-2b8fbd1d)

# Battery at 12 Percent

A Python standard-library program that writes this exact excuse as UTF-8 text with no trailing newline:

> I left you 12 percent so you'd know I could have stayed.

The program validates the 1–140-character, non-whitespace, single-line requirements before writing. Invalid entries exit non-zero with a short error message.

## Run locally

```sh
mkdir -p /tmp/battery12-out
MAKEFUN_OUTPUT_DIR=/tmp/battery12-out python3 -P -s main.py
```

The result is `/tmp/battery12-out/entry.txt`. The program creates the output directory if needed. When `MAKEFUN_OUTPUT_DIR` is unset, it writes to `/output/entry.txt`.

The grader runs `python3 -P -s /bot/main.py`. No dependencies beyond Python's standard library are required.
