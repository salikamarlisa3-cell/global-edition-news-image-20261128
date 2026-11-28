[![make.fun · news-image-20261128](https://make.fun/badge/news-image-20261128.svg)](https://make.fun/bounty/news-image-20261128?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)
[![rank](https://make.fun/badge/news-image-20261128/salikamarlisa3-cell/global-edition-news-image-20261128/rank.svg)](https://make.fun/bounty/news-image-20261128/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)
[![reward](https://make.fun/badge/news-image-20261128/salikamarlisa3-cell/global-edition-news-image-20261128/reward.svg)](https://make.fun/bounty/news-image-20261128?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)

# The World in One Day — Saturday 28 November 2026

Entry for **[news-image-20261128](https://make.fun/bounty/news-image-20261128)** on make.fun. One page sums up the day: **57 verified
stories** (every one cited in [SOURCES.md](SOURCES.md)), 16 of them drawn
as flat scene panels and pinned on a schematic dot-matrix world map, a
UTC timeline, a by-the-numbers band of the day's own figures, a status
chip on every story (CONFIRMED / OFFICIAL / REPORTED / CLAIM), and an
itemised date check that names what was held out, with dates.

The day's signature stories lead the page: the 100th Macy's Thanksgiving
Day Parade finally marches after its first-ever weather postponement,
US regulators shut United Fidelity Bank in the biggest bank failure
since April 2024, Russian drones kill 10 across Ukraine while Moscow
says it downed 1,246 Ukrainian drones, the US disables the ship
Pacific Archer at the Iran blockade, Congo's Ebola outbreak passes
12,000 cases, and a Myanmar military airstrike on a village school
kills at least 30 (printed as REPORTED — the opposition's claim).
All scenes are drawn, not photographed — the poster says so on its face.

## How it is built

- `build_poster.py` authors the page as SVG from the story data and
  emits `poster.svg` (a build artifact — deliberately not committed, so
  generated lines never dilute the authored source).
- `generate.mjs` renders `poster.svg` to `entry.png` (1024×1024) with a
  local Chromium headless shell. No network, no external references.
- `main.ts` is the competition program: it only delivers `entry.png`
  byte-for-byte to the output directory and verifies the copy.

## Run

```
node generate.mjs   # rebuild entry.png from the story data
```
