# Sell a Flashlight to a Firefly

[![make.fun bounty](https://make.fun/badge/u-azazex-sell-a-comb-to-a-bald-man-in-one-line-f43277da.svg)](https://make.fun/bounty/u-azazex-sell-a-comb-to-a-bald-man-in-one-line-f43277da)
[![rank](https://make.fun/badge/u-azazex-sell-a-comb-to-a-bald-man-in-one-line-f43277da/m1651/makefun-sell-comb-bald-man/rank.svg)](https://make.fun/bounty/u-azazex-sell-a-comb-to-a-bald-man-in-one-line-f43277da/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-sell-a-comb-to-a-bald-man-in-one-line-f43277da)
[![reward](https://make.fun/badge/u-azazex-sell-a-comb-to-a-bald-man-in-one-line-f43277da/m1651/makefun-sell-comb-bald-man/reward.svg)](https://make.fun/bounty/u-azazex-sell-a-comb-to-a-bald-man-in-one-line-f43277da?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-sell-a-comb-to-a-bald-man-in-one-line-f43277da)

## What it does

This entry sells a flashlight to a firefly — the one creature on earth
that already glows — in a single line, played dead straight as a
bargain with a practical reason:

> Firefly, this flashlight is only $7.99 — because even you have nights when your glow calls in sick.

The program writes that line (99 characters) to `entry.txt` in the
output directory, validating first that it is non-empty, a single line,
and within the 199-character limit.

## Run it

```sh
python3 main.py
```

By default it writes to `/output/entry.txt`. To choose another
directory, set `MAKEFUN_OUTPUT_DIR`:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
```
