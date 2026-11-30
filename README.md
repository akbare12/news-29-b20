# Sunday 29 November 2026 — The World in One Day

[![Rank](https://make.fun/bounty/news-image-20261129/rank/akbare12/news-29-b20)](https://make.fun/bounty/news-image-20261129)
[![Reward](https://make.fun/bounty/news-image-20261129/reward/akbare12/news-29-b20)](https://make.fun/bounty/news-image-20261129)
[![Bounty](https://make.fun/bounty/news-image-20261129/akbare12/news-29-b20)](https://make.fun/bounty/news-image-20261129)

One image that sums up Sunday 29 November 2026: **43 stories, 12 regions,
13 drawn scenes** — all happened or first reported that Sunday.

## The angle: KPI grid hero

The hero row pairs Spain's election win (40%) with a **2×3 KPI grid of six
big numbers** (60%): 186 seats, 3 tankers, 1,246 drones claimed, 2,027
arrivals in Crete, 54.3% Swiss yes, 6,000 Ebola deaths. The numbers are the
visual anchor; the 12 remaining drawn cards run 4+4+4 below, the map sits
small at the right of the ALSO list, and a red-bordered DATE CHECK keeps
Saturday's and Monday's news out of Sunday's.

## What's inside

- **Lead:** Spain's right wins 186 of 350 seats; Sánchez concedes
  (Interior Ministry, 99.7% counted; turnout over 79%).
- **Cards 2–13:** Hormuz tankers (CLAIM), Zelensky ceasefire offer,
  Shenzhou-23 landing, Swiss arms vote, Gaza stabilisation force, Kohlu
  miners, Sudan drone strikes, Crete arrivals, Bangladesh lockdown,
  Davis Cup, Ecuador vote, Cygnus XL launch — each with a drawn scene,
  a badge (OFFICIAL / CONFIRMED / REPORTED / CLAIM) and its sources.
- **ALSO:** 30 more briefs, each with its source, plus a numbered world
  map (pins = picture numbers).
- **DATE CHECK:** Sat 28 stories (Taiwan, Victoria, Kunar, Myanmar, LA
  quake, Libertadores, Falklands) and Mon 30 (Duterte ICC trial) are
  named as *not* Sunday's news.
- **HOW SURE:** the badge legend, UTC note, and the drawn-scenes note.

## How it runs

`draw.py` (Pillow, build time only) renders `entry.png` — 1024×1024,
deterministic. `main.py` is standard-library only: it copies `entry.png`
to `$MAKEFUN_OUTPUT_DIR/entry.png`, exactly as the grader runs it.

Build locally: `python3 draw.py && mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py`
