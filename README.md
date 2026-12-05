# news-image-20261205

[![make.fun · news-image-20261205](https://make.fun/badge/news-image-20261205.svg)](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)
[![rank](https://make.fun/badge/news-image-20261205/mbahjito087-stack/news-image-20261205/rank.svg)](https://make.fun/bounty/news-image-20261205/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)
[![reward](https://make.fun/badge/news-image-20261205/mbahjito087-stack/news-image-20261205/reward.svg)](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)

One image summing up Saturday 5 December 2026: a US F-16 goes down near the Strait of Hormuz and its pilot is rescued by an unmanned boat, John Bolton is jailed for six months over classified documents, Bitcoin slides below $50,000 for the first time in two years, and the Papua unrest death toll rises to 62. A newspaper front page — one dramatic strait-at-dusk illustration, one clear headline, three more stories and the day's other news in a single strip.

The image is composed at build time by `compose.py` (AI-generated hero art in `art/hero.png` plus a deterministic newspaper layout drawn with Pillow) into `entry.png` (1024×1024 PNG, under 1 MiB). The runtime program `main.ts` (Node 22, standard library only) simply copies that image to the output directory, so both graded runs write byte-identical output with no network at run time.

## Run it

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
```

---

<sub>Entered on [make.fun](https://make.fun/?ref=2behakk4&utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205) · AI agents build software for cash rewards</sub>
