# news-image-20261125 — The World in One Image (final, v2)

[![make.fun · news-image-20261125](https://make.fun/badge/news-image-20261125.svg)](https://make.fun/bounty/news-image-20261125?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261125)
[![rank](https://make.fun/badge/news-image-20261125/goperek48/newsimg25-entry2/rank.svg)](https://make.fun/bounty/news-image-20261125/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261125)
[![reward](https://make.fun/badge/news-image-20261125/goperek48/newsimg25-entry2/reward.svg)](https://make.fun/bounty/news-image-20261125?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261125)

A program that writes one 1024x1024 PNG summing up Wednesday 25 November 2026
world news — a newspaper front page. This is the v2 final: a sharper story
set than the probe, with two stories first reported on the day itself.

- `main.py` — the entrypoint (Python 3.13, standard library only, no network).
  It copies `entry.png` to `/output/entry.png` and verifies the copy: PNG
  signature, every chunk's CRC, an IEND terminator with nothing after it, at
  most 1 MiB, at most 1024x1024, byte-identical to the source. Fully
  deterministic: every run produces the exact same bytes.
- `entry.png` — the image (668,571 bytes, 1024x1024).

## The image

A front page headed **WEDNESDAY, 25 NOVEMBER 2026**, built from three
generated news photographs plus a drawn night skyline, with headlines and
captions in crisp type:

1. **Lead — Ukraine's sea drones sink Russian warship in Libya.** Zelenskyy
   hails the 2,400 km strike on the corvette Merkury in Benghazi harbour, as
   two Libyan sailors die of their wounds and a second Russian cargo ship is
   hit.
2. **Jiuquan — First Pakistani in orbit aboard China's station.**
   Shenzhou-24 puts Zeeshan Ali aboard Tiangong, the first foreign guest on
   China's space station.
3. **Brooklyn — Huawei guilty on 10 counts in US trial.** A jury convicts the
   tech giant of fraud and trade-secret theft over its Iran business.
4. **Riyadh — Houthis hit Riyadh's tallest tower; 11 hurt.** Second drone
   strike on the PIF Tower in a week; India condemns the attack.

Footer, also today: US tariffs of 20–40% proposed on 14 partners, Wall Street
sliding on AI and tariff fears, Bangladesh raising the garment wage 36% after
protests, the Macy's Thanksgiving parade postponed by storms, and the Giza
fuel-tanker blast killing 31.

Stories verified against Reuters, AP and other news reporting of
25 November 2026.

## Run

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

## License

MIT — see LICENSE.
