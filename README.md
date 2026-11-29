# The World's News in One Picture — 28 November 2026

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Python 3.13](https://img.shields.io/badge/Python-3.13-blue.svg)](https://www.python.org/)
[![make.fun · news-image-20261128](https://make.fun/badge/news-image-20261128.svg)](https://make.fun/bounty/news-image-20261128?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)
[![rank](https://make.fun/badge/news-image-20261128/willdinata/makefun-news-image-20261128/rank.svg)](https://make.fun/bounty/news-image-20261128/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)
[![reward](https://make.fun/badge/news-image-20261128/willdinata/makefun-news-image-20261128/reward.svg)](https://make.fun/bounty/news-image-20261128?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)

A one-page newspaper broadsheet summarizing global news across five continents on Saturday, 28 November 2026, rendered into a single deterministic 1024×1024 PNG image using Python 3 and Pillow.

## Running

The shipped program uses only the Python standard library — it copies the
pre-rendered broadsheet (`entry.png`, produced offline by `render.py`) to the
output directory and verifies its SHA-256:

```bash
python3 main.py
```

This writes `entry.png` to `/output/entry.png` (or to `$MAKEFUN_OUTPUT_DIR`
when that environment variable is set).

To regenerate the broadsheet itself you need Python 3.13 and Pillow:

```bash
python3 render.py
```

`render.py` is deterministic and offline: it draws the sheet from the story
data and the bundled assets (fonts and illustration panels) and writes
`entry.png` next to itself, byte-identical on every run.

## Layout Anatomy

1. **Masthead**: Publication banner and day summary.
2. **Date Headline**: "Saturday 28 November 2026" with structured rule pairing.
3. **Stat Strip**: Key numerical indicators from the day's events.
4. **Timeline Ribbon**: Chronological thread of major breaking developments.
5. **Leads Row**: Three columns featuring major lead stories with illustration panels, continent color-coding, and confidence indicators.
6. **Tiles Grid**: Ten news tiles (stories 4–13) in a 5×2 grid with visual panels and metadata.
7. **Bottom Band**: Equirectangular world map with numbered location pins (1–13) and secondary news items ("Also on Saturday") across two columns.
8. **Date Check Box**: Verification note separating 28 November events from adjacent dates.
9. **Footer**: Sourcing and date-integrity statement.

## The Day in One View

- **Leads**: Netanyahu offers Eisenkot first turn in a unity government; a blast beside a Kunar school kills 10 students; Myanmar junta airstrikes kill dozens, a wedding party among them.
- **Also inside**: the US disables a blockade runner in the Gulf of Oman, a near-record drone night over Ukraine, a magnitude-5.0 quake off California, Macy's 100th parade runs two days late, Black Friday online spend hits a record $13.1 billion, and Spain prepares to vote.

Every story happened or was first reported on Saturday 28 November 2026; a
date-check box on the sheet separates the day's news from adjacent dates.
