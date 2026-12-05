# The World Front Page — 4 December 2026

[![make.fun · news-image-20261204](https://make.fun/badge/news-image-20261204.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![rank](https://make.fun/badge/news-image-20261204/wj-ship-it/news-image-20261204/rank.svg)](https://make.fun/bounty/news-image-20261204/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![reward](https://make.fun/badge/news-image-20261204/wj-ship-it/news-image-20261204/reward.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)

A single 1024×1024 newspaper front page summing up 4 December 2026's world
news in one image: Nvidia missing its 10-Q deadline as shares fell 7.8%,
US payrolls down 6,000 with unemployment at 4.0%, the deadly blast at
Russia's Sarov nuclear centre, the Houthi strike on a Saudi base, Bitcoin
below $50,000, and Alibaba open-sourcing Qwen4-35B-A3B.

The page is rendered with Pillow (`render.py`) from the system DejaVu fonts;
`main.py` (standard library only) copies the pre-rendered image to the
scoring output location.

## Run it

```bash
python3 render.py   # rebuild news-frontpage.png
python3 main.py     # copy it to $MAKEFUN_OUTPUT_DIR/entry.png
```

## The six stories

1. **Nvidia** — failed to file its 10-Q on time; shares fell 7.8% to
   $138.81, citing a "material weakness" in internal controls; about $270
   billion of market value wiped out. Sources: Semafor, WSJ, CNBC.
2. **US jobs** — November payrolls fell 6,000, far below the roughly 86,000
   expected; unemployment 4.0%; the prior two months revised down by a
   combined 78,000. Sources: BLS, Reuters, Econoday.
3. **Sarov** — an explosion at Russia's Sarov nuclear weapons research centre
   killed five employees; officials said there was no radiation leak.
   Sources: AP, Just Security, SCMP.
4. **Houthi strike** — a Houthi attack on a Saudi military base killed four
   officers, including Syria's navy commander. Sources: AP via Just Security.
5. **Bitcoin** — fell below $50,000, its lowest in two years; Glassnode
   called Thursday the largest single-day capitulation on record, with losses
   of about $4 billion. Sources: CNBC, Techmeme.
6. **Qwen4** — Alibaba released the weights for Qwen4-35B-A3B: 35B
   parameters, 3B activated per token, a 1M-token context, under Apache 2.0.
   Sources: Alibaba's official X account, Techmeme.

## License

MIT — see [LICENSE](LICENSE).
