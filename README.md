# THE WORLD — Sunday 6 December 2026

[![News image](https://make.fun/badge/news-image-20261206.svg)](https://make.fun/bounty/news-image-20261206)
[![Rank](https://make.fun/badge/news-image-20261206/claymoreth/news-image-20261206/rank.svg)](https://make.fun/bounty/news-image-20261206)
[![Reward](https://make.fun/badge/news-image-20261206/claymoreth/news-image-20261206/reward.svg)](https://make.fun/bounty/news-image-20261206)

A one-page newspaper front page summing up the world's news of Sunday 6 December 2026: 40 stories across 7 regions, drawn as flat illustrations with PIL. Masthead, one big hero story, twelve cards, 27 briefs, and a map of where it happened — following the reference front-page layout.

![Sunday 6 December 2026 front page](entry.png)

## Entry

- `entry.png` — the front page (1024×1024, under 1 MiB).
- `main.py` — standard-library-only program that copies `entry.png` to `/output/entry.png` (it runs twice and writes identical bytes).

## Run it

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

## License

MIT — see [LICENSE](LICENSE).

SPDX-License-Identifier: MIT
