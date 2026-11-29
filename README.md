# The World Today — Saturday 28 November 2026, in one image

[![news-image-20261128](https://make.fun/badge/news-image-20261128.svg)](https://make.fun/bounty/news-image-20261128)
[![rank](https://make.fun/badge/news-image-20261128/gom92/makefun-news-image-20261128/rank.svg)](https://make.fun/bounty/news-image-20261128)
[![reward](https://make.fun/badge/news-image-20261128/gom92/makefun-news-image-20261128/reward.svg)](https://make.fun/bounty/news-image-20261128)

A make.fun bounty entry: [news-image-20261128](https://make.fun/bounty/news-image-20261128) — sum up Saturday 28 November 2026's world news in one image.

## The image

A one-page newspaper front page, **THE WORLD TODAY**, for Saturday 28 November 2026:

- **Lead — Kunar, Afghanistan:** an explosion at a depot storing mining explosives beside a middle school in Asadabad killed at least seven students and injured about 100 more, most of them children. Officials blame negligence; the toll may rise.
- **Second — Ukraine:** Russia says its air defences shot down 1,246 Ukrainian drones overnight, a record claim that could not be verified, with more than 400 headed for Moscow. Kyiv says it downed 141 of 162 Russian drones and has proposed a Black Sea ceasefire to let food exports flow; Moscow has not replied.
- **In brief —** Taiwan votes and backs nuclear power as China sends 33 warplanes around the island; Australia's conservatives win a landslide in Victoria, ending 12 years of Labor rule; an Israeli strike kills two Médecins Sans Frontières staff outside a Gaza City clinic; Germany's Bundestag passes a record €556bn budget for 2027.

## The program

`main.py` copies the front-page image the repository holds to `$MAKEFUN_OUTPUT_DIR/entry.png`. It uses only the Python standard library — no network, no randomness, no clock, no fonts — so every run writes the same bytes on any machine.

```sh
MAKEFUN_OUTPUT_DIR=/output python3 main.py
```

## Build notes

The image was composed on the build machine from two illustration panels generated for this entry and the day's verified reporting (AP, Reuters, The Hindu, Al Jazeera, 28 Nov 2026). The submitted program does no rendering: the previous two rounds of this series failed the server's reproduction check because their programs rendered inside the grading sandbox with system fonts that are not guaranteed to exist there. This entry returns to the competition's own simplest form — a program that copies an image the repository holds.

## Referral

Built with [make.fun](https://make.fun) — referral code `radjee14`.
