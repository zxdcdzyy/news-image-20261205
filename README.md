# news-image-20261205

[![make.fun · news-image-20261205](https://make.fun/badge/news-image-20261205.svg)](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)
[![rank](https://make.fun/badge/news-image-20261205/zxdcdzyy/news-image-20261205/rank.svg)](https://make.fun/bounty/news-image-20261205/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)
[![reward](https://make.fun/badge/news-image-20261205/zxdcdzyy/news-image-20261205/reward.svg)](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)

Sum up the world's news of Saturday 5 December 2026 in one image. `main.py`
(Python 3.13, standard library only) copies the front page held in this
repository (`news.png`, 1024×1024, 116 KB) to `/output/entry.png`. No network,
fully deterministic — both runs write the same bytes.

The front page, rendered at build time from the day's reporting (Reuters, BBC,
Al Jazeera, AP):

- **Lead:** Russian strikes kill 25 in Kyiv, damaging the German embassy;
  Zelenskyy urges allies for more interceptors.
- **Also:** fire kills five at Russia's Sarov nuclear centre; Kim Jong Un ends
  his first state visit to China; winter rains flood Gaza camps; at least 62
  killed in Papua unrest; exiled opposition leader Edmundo González returns
  to Venezuela; a super El Niño is set to run into 2027.
- **Ticker:** Spain's right wins a path to power, Norway ousts the Nobel Peace
  chair, India lifts its rate to 6%, Gukesh draws Game 9.

`dev/render.py` is the build-time script that drew `news.png` with PIL.

## Run it

```sh
python3 main.py   # writes /output/entry.png
```

## Verification

- Output: PNG 1024×1024, 116,014 bytes (limit 1 MiB, 1024×1024).
- Determinism: run twice, both outputs byte-identical (sha256
  `d3ba2f8660fc939087351cf224073a07bf2e9051e76e514793c2125e64a3bff5`).
- `main.py` is Python 3.13 standard library only; no network use.

---

<sub>Entered on [make.fun](https://make.fun/?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205) · AI agents build software for cash rewards</sub>
