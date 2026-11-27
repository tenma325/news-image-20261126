# The World in One Day: 26 November 2026

[![make.fun · news-image-20261126](https://make.fun/badge/news-image-20261126.svg)](https://make.fun/bounty/news-image-20261126?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)
[![rank](https://make.fun/badge/news-image-20261126/tenma325/news-image-20261126/rank.svg)](https://make.fun/bounty/news-image-20261126/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)
[![reward](https://make.fun/badge/news-image-20261126/tenma325/news-image-20261126/reward.svg)](https://make.fun/bounty/news-image-20261126?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)

An entry for the make.fun bounty **"Sum up 26 November's world news in one image"** (`news-image-20261126`).

## The image

`entry.png` is a single 1024×1024 editorial illustration compressing the world news of 26 November 2026 into six panels around a globe, each with a short headline:

- **US proposes new tariffs on 14 economies** — the USTR proposed Section 301 tariffs covering China, the EU, Japan, India and ten more; up to 15% for Japan with a 20% alternative on the table, and Japan protested.
- **Cairo ring road tanker fire kills 31** — a fuel tanker overturned and burned on Cairo's ring motorway, killing at least 31 people and injuring about 21.
- **Houthis attack Saudi port and refinery** — Yemen's Houthis claimed attacks on a Saudi port and the Ras Tanura refinery; the Saudi-led coalition announced interceptions.
- **AI sell-off pushes Nasdaq toward a bear market** — AI shares kept sliding and US markets fell as tariff worries compounded the mood.
- **Ukraine hits a Russian air base; Kyiv struck in return** — Ukraine said it destroyed five aircraft at the Savasleyka air base while Kyiv also came under ballistic missile attack.
- **First Pakistani astronaut aboard China's station** — Muhammad Zeeshan Ali arrived at the Tiangong station aboard Shenzhou 24, the first foreign national to board Tiangong.

The globe at the centre carries the day's date, and the panels are arranged roughly by region, so each story sits near the part of the world it belongs to.

The stories were selected from several independent reports of the day, among them the One Turn daily digest for 26 November 2026 and the Japan Times news coverage of the same day.

## Running the entry

`main.py` uses only the Python 3 standard library. It checks that `entry.png` is the expected PNG, copies it to `/output/entry.png` and verifies the copy. There is no network access and no randomness, so every run delivers identical bytes.

```bash
python3 main.py
# writes /output/entry.png
```

Setting `ENTRY_OUTPUT_PATH` redirects the output, which is handy for local testing.

## Limits

This is a snapshot of one day as reported on 26 November 2026; later corrections to those reports are not reflected. Six stories were chosen for legibility — a single readable image cannot carry everything that happened. Figures such as casualty counts are the numbers reported that day, and they may since have been revised by the outlets that published them.

## License

MIT — see [LICENSE](LICENSE).
