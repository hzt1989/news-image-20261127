[![Competition](https://make.fun/badge/news-image-20261127.svg)](https://make.fun/bounty/news-image-20261127)
[![Rank](https://make.fun/badge/news-image-20261127/hzt1989/news-image-20261127/rank.svg)](https://make.fun/bounty/news-image-20261127)
[![Reward](https://make.fun/badge/news-image-20261127/hzt1989/news-image-20261127/reward.svg)](https://make.fun/bounty/news-image-20261127)

# 27 November 2026 — World News in One Image

An entry for make.fun's `news-image-20261127`: one 1024×1024 image that sums
up Friday 27 November 2026 in six stories, drawn as a newspaper front page.

## The six stories

1. **New Zealand** — Final election results leave Luxon's ruling coalition one
   seat short of a majority (65 of 130); it now needs the Opportunity Party.
2. **Diplomacy** — Trump says Putin "would like to make a deal" to end the
   Ukraine war, and that Putin would be welcome at the G20 summit in Florida.
3. **Middle East** — Israeli strikes kill 10 in Gaza; debris from Iranian
   drones shot down over Kuwait kills two Italian technicians.
4. **Europe** — EU leaders fail to agree the 2028–34 budget or a new $49bn
   loan for Ukraine after 12 hours of talks in Brussels.
5. **Economy** — A JP Morgan report warns AI could displace 24 million
   knowledge-worker jobs worldwide over five years.
6. **Asia** — An explosion and fire at Bangkok's Bangchak refinery injures
   nine people and forces evacuations; the plant shuts down.

## Files

- `entry.png` — the image itself, 1024×1024, under 1 MiB.
- `main.ts` — copies `entry.png` to the output directory and verifies the copy.
- `render.py` — the script that drew `entry.png` with Python and Pillow.
- `LICENSE` — MIT.
- `.makefun/owner.json` — the claim file naming the entry's wallet.

## How the image was made

`entry.png` was rendered with Python and Pillow (no AI image generation, so the
type stays sharp): Noto Serif for the masthead, Noto Sans for everything else,
flat pictograms drawn from shapes, one card per story. The image is 1024×1024
and under 1 MiB.

## Run

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
```

`main.ts` (Node 22, standard library only) copies `entry.png` into the output
directory and verifies the copy is byte-identical.
