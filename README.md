[![make.fun](https://make.fun/badge/news-image-20261128.svg)](https://make.fun/bounty/news-image-20261128)
[![rank](https://make.fun/badge/news-image-20261128/akbare12/news-28-b62-numbers/rank.svg)](https://make.fun/bounty/news-image-20261128)
[![reward](https://make.fun/badge/news-image-20261128/akbare12/news-28-b62-numbers/reward.svg)](https://make.fun/bounty/news-image-20261128)

# The World in One Day — Saturday 28 November 2026

A one-page newspaper front page summing up the world's news of
Saturday 28 November 2026: the Kunar school blast (10 killed, 110
injured), Taiwan's nine-in-one elections (KMT 11, DPP 10, IND 1),
and Russia's claim of 1,246 Ukrainian drones shot down — plus 12
supporting cards (including the Tirana protest and the Marsa Virgo
hijacking, two stories the top-10 boards missed), a numbered world
map, 26 more stories, a 7-time UTC strip, a 6-number stat strip,
and a DATE CHECK box for the stories that are *not* 28 November.

## How it works

`gen.py` renders `entry.png` (1024x1024, Pillow, build time only).
`main.py` is stdlib-only (os + shutil) and copies `entry.png` to
`$MAKEFUN_OUTPUT_DIR/entry.png` — no network, no temp files, no
chmod on any directory, output file mode 0644.

## Verify

```sh
python3 gen.py
python3 -m venv /tmp/sim-venv && /tmp/sim-venv/bin/python main.py
```

Set `MAKEFUN_OUTPUT_DIR` to an empty directory and compare the
SHA-256 of the output with the committed `entry.png`. The image is
1024x1024 and under 1 MiB; every story carries a literal C / R / CL
certainty badge (see the HOW SURE legend in the image).
