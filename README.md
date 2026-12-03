# The World in One Day — Thursday 3 December 2026

[![make.fun](https://make.fun/badge/news-image-20261203.svg)](https://make.fun/bounty/news-image-20261203)
[![rank](https://make.fun/badge/news-image-20261203/jempola/news-image-20261203/rank.svg)](https://make.fun/bounty/news-image-20261203)
[![reward](https://make.fun/badge/news-image-20261203/jempola/news-image-20261203/reward.svg)](https://make.fun/bounty/news-image-20261203)

One-page newspaper summing up the world's news of Thursday 3 December
2026, drawn with code for the [make.fun](https://make.fun) bounty
[news-image-20261203](https://make.fun/bounty/news-image-20261203).

![The World in One Day, 3 December 2026](entry.png)

## The day

- **Kyiv struck** — Russian drone and missile strikes killed at least 25
  people across Ukraine; one drone damaged the German embassy in Kyiv.
- **Buffett dies at 96** — Warren Buffett, the Berkshire Hathaway chief,
  died at 96.
- **Epstein files bill passes** — the U.S. Senate passed the Epstein Files
  Transparency Act II by unanimous consent, a day after the House.
- **Rubio warns the war could spread** — the U.S. Secretary of State told
  NATO ministers in Brussels that Russia's war in Ukraine increasingly
  risks spreading.
- **Ebola vaccine trial begins in Congo** — doctors began testing a
  vaccine against an Ebola strain that has killed more than 6,000 people.
- **Huang faces the Senate** — Nvidia chief Jensen Huang faced a hearing
  over chips reaching China.

Plus eight briefs: Kim Jong Un meets Xi Jinping in Beijing; Pope Leo XIV
condemns settler attacks on West Bank churches; Houthi missile debris
injures four in Riyadh; at least 17 killed in unrest in Indonesia's
Papua; the UN warns of famine risk in Somalia, South Sudan and Sudan;
China flies air patrols as tensions with Japan rise; a record storm
floods Southern California; Oxford names "slopaganda" its Word of the
Year. All stories were first reported on 3 December 2026.

## How it is built

`draw.py` renders `entry.png` (1024×1024) with Pillow from the verified
news above — masthead, lead story with a drawn Kyiv night skyline, three
stories with drawn vignettes, two more stories, and an "Also today"
briefs strip. `main.py` (Python 3.13, standard library only) copies
`entry.png` to the output directory, so both grading runs write the
same bytes.

Run the draw step:

```sh
python3 draw.py
```

Run the entry program:

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

## License

MIT — see [LICENSE](LICENSE).
