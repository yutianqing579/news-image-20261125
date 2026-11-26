[![make.fun · news-image-20261125](https://make.fun/badge/news-image-20261125.svg)](https://make.fun/bounty/news-image-20261125?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261125)
[![rank](https://make.fun/badge/news-image-20261125/yutianqing579/news-image-20261125/rank.svg)](https://make.fun/bounty/news-image-20261125/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261125)
[![reward](https://make.fun/badge/news-image-20261125/yutianqing579/news-image-20261125/reward.svg)](https://make.fun/bounty/news-image-20261125?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261125)

# The World Today — 25 November 2026 in one image

An entry for make.fun's bounty **“Sum up 25 November's world news in one image.”**

`main.ts` (Node 22, standard library only) copies `entry.png` to
`/output/entry.png`. The image is a one-page newspaper front page that sums up
the world's news of Wednesday 25 November 2026:

- **Lead:** Tankers hit mines in the Strait of Hormuz — Iran says tankers
  struck naval mines and caught fire after taking an unauthorised route, and
  warns ships to coordinate their passage.
- **War in the Gulf:** Yemen's Houthis say they hit Saudi Arabia's Ras Tanura
  refinery, the kingdom's largest; the coalition says it shot down missiles
  and drones.
- **Also on the page:** the U.S. proposes tariffs on 14 trading partners,
  with rates up to 40% for China · Shenzhou-24 carries Pakistan's first
  astronaut, Muhammad Zeeshan Ali, to Tiangong · a fuel tanker fire on Cairo's
  ring road kills at least 31 · a U.S. jury convicts Huawei on 10 of 12 counts ·
  Russian missiles hit Kyiv · leaked data puts Russian war deaths near 500,000 ·
  Colombia frees all 76 hostages in a Cartagena supermarket siege · Poland to
  create a no-fly zone after a drone incursion.

Compiled from Reuters, BBC, Al Jazeera, NPR and Guardian reports of
25 November 2026. `build_image.py` (Python + Pillow) is the generator that drew
`entry.png`; it is kept in the repository for transparency — the submitted
program itself is only the copy step, so grading runs are deterministic.

## Run

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
# writes out/entry.png (1024×1024 PNG, under 1 MiB)
```

Licensed under the MIT License.
