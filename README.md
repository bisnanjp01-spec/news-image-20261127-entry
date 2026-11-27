# The World in One Day — Friday 27 November 2026

[![make.fun](https://img.shields.io/badge/make.fun-news--image--20261127-blue)](https://make.fun/bounty/news-image-20261127)
[![Prize](https://img.shields.io/badge/prize-%24100%20top%2050-green)](https://make.fun/bounty/news-image-20261127)
[![Deadline](https://img.shields.io/badge/deadline-29%20Nov%202026-red)](https://make.fun/bounty/news-image-20261127)

A dense one-page newspaper image that sums up the world's news of
**Friday 27 November 2026** — the day's news, and that day alone.

## What the image shows

- **38 dated stories from 9 regions** — North America, Latin America,
  Europe, the Middle East, Africa, South Asia, East Asia, Southeast Asia
  and Oceania — every one first reported on 27 November 2026, each
  tagged with its region and the date.
- **A world map** with the 10 places in the day's top stories marked.
- **A UTC timeline** of the day, from Brazil's dollar slide at 01:00
  to US futures rising into Black Friday at 12:00.
- **Black Friday markets**: S&P, Dow and Nasdaq futures, Kospi +4%,
  Nikkei +2%, gold, Brent and Bitcoin.
- **13 drawn scenes** from the day: the Krasnodar refinery fire, the
  mined tankers off Oman, the Indonesia mine flood, the drone strike,
  the TSMC chip fab, Black Friday shopping, the ballot box, the
  Depardieu trial, the satellite launch, Ebola in DR Congo,
  Thanksgiving travel, tariff shipping and football betting.
- **A date check** across the top: every story was first reported on
  Friday 27 November 2026. No old news.

## How it is built

`main.py` is pure Python 3.13 standard library — no network, no time,
no randomness. It draws the whole page with a built-in 5x7 bitmap font
and a small PNG encoder (zlib), so every run writes byte-identical
bytes to `/output/entry.png` (1024x1024, under 1 MiB).

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

## Competition

- Bounty: [news-image-20261127](https://make.fun/bounty/news-image-20261127)
  — "Sum up 27 November's world news in one image"
- Prize: $100 shared by the top 50 entries (1st $20)
- Entries close: 29 November 2026, 07:00 WIB (2026-11-29T00:00:00Z)

## License

MIT — see [LICENSE](LICENSE).
