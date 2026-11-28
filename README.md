# The World Line — 28 November 2026

[![make.fun bounty](https://img.shields.io/badge/make.fun-bounty-blue)](https://make.fun/bounty/news-image-20261128)

**Bounty:** [Sum up 28 November's world news in one image](https://make.fun/bounty/news-image-20261128) — make.fun `news-image-20261128`

## What this is

One dense 1024×1024 page that sums up Saturday 28 November 2026 in a
transit-map design: each of the world's 8 regions is a coloured metro line
crossing the page, every story is a station on its region's line, and the
day's five biggest stories are gold-ring interchange hubs.

- **40 stories**, every one reported on 28 November 2026, across 8 regions:
  Asia, Middle East, Europe, Africa, North America, South America, Oceania,
  Global.
- **Top stories:** the Kunar school blast, the record drone war over
  Russia–Ukraine, the Houthi missile aimed at Riyadh, Labor's loss in
  Victoria, and Taiwan's elections under Chinese warplane pressure.
- Every station is dated 28 NOV 2026; sources: AP, Reuters, AFP, WHO, UN,
  ESA, national courts and wires.

## How it works

- `gen_image.py` — PIL renderer that draws `entry.png` deterministically
  (two runs are byte-identical). Never executed by the grader.
- `main.py` — standard-library-only entrypoint: it verifies `entry.png`
  is a whole 1024×1024 PNG under 1 MiB and copies it to
  `$MAKEFUN_OUTPUT_DIR`. The grader runs it in a bare Python 3.13 image
  with no third-party packages.

## Run it

```sh
python3 gen_image.py            # re-render entry.png
MAKEFUN_OUTPUT_DIR=out python3 main.py
```

## Topics

make-fun, news-image, world-news, data-visualization, transit-map,
infographic, 28-november-2026
