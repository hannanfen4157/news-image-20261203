[![make.fun · news-image-20261203](https://make.fun/badge/news-image-20261203.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![rank](https://make.fun/badge/news-image-20261203/hannanfen4157/news-image-20261203/rank.svg)](https://make.fun/bounty/news-image-20261203/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![reward](https://make.fun/badge/news-image-20261203/hannanfen4157/news-image-20261203/reward.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)

# The World in One Image — Thursday 3 December 2026

A make.fun entry for the [news-image-20261203](https://make.fun/bounty/news-image-20261203) bounty.
`main.py` copies the repository's own `entry.png` — the newspaper front
page that sums up the world's news of Thursday 3 December 2026 — to
`$MAKEFUN_OUTPUT_DIR/entry.png` (a 1024×1024 PNG, well under the 1 MiB
gate limit). It uses only the Python standard library, makes no network
calls and uses no randomness, so two runs write byte-identical output.
The image was drawn and verified in the build sessions (see below); the
program copies it byte for byte because the grading sandbox runs with
nothing installed beyond the standard library — the first version drew
the page with Pillow, which the sandbox does not have, and exited with
code 1 before writing anything.

## What the image shows

A front page, **THE WORLD — Thursday 3 December 2026**:

- **Lead — KIM IN BEIJING.** North Korea's leader arrives by armoured train
  for his first state visit to China in 15 years; Xi Jinping welcomes him in
  Beijing. Illustrated with a stylised Tiananmen gate, the flags of China and
  North Korea, and a red carpet.
- **KYIV UNDER FIRE.** Russian drone strikes kill at least 21 people across
  Ukraine. A drone explodes outside the German embassy in Kyiv and the
  National Opera is damaged; ten are dead in the capital.
- **TOLL PASSES 200.** A boat carrying about 300 people from Senegal
  capsizes off Mauritania on its way to Spain. At least 224 are dead, and
  the toll is rising.
- **A BIGGER HOUSE.** India's Lok Sabha passes the Delimitation Bill 363–166;
  parliament grows to 850 seats, with a third reserved for women.
- **WAR CRIMES, SAYS UN.** A UN report finds Israel likely committed war
  crimes in Lebanon — and Hezbollah attacks on civilians were war crimes too.
- **Also today:** Nvidia's chief grilled on Capitol Hill over AI chips
  reaching China; Germany plans a €6.7bn space-defence shield; Trump clears
  Syria for US military aid; the Epstein estate's $35m settlement approved;
  a mystery boom shakes Riyadh.

## Verified news items and sources

All items were checked against reporting published on 3 December 2026
(or the toll updates first reported that day) before the image was drawn:

1. **Kim Jong Un in Beijing** — first state visit to China in 15 years;
   Xi Jinping welcomes him. Reuters world news summary, 3 Dec 2026
   (devdiscourse.com syndication); Jagran Josh school-assembly headlines,
   3 Dec 2026.
2. **Russian strikes on Ukraine** — at least 21 killed across Ukraine;
   10 dead in Kyiv; German embassy damaged, National Opera hit. Reuters,
   2–3 Dec 2026 (devdiscourse.com syndication, updated 3 Dec 2026 01:58 IST);
   The Times, 3 Dec 2026.
3. **Mauritania boat disaster** — boat left Bargny, Senegal, with about 300
   aboard; toll reported at 224 dead by a BBC-cited official. Reuters,
   1 Dec 2026; euronews, 2 Dec 2026; BBC via NPO Reports, 2–3 Dec 2026.
4. **India Delimitation Bill** — Lok Sabha passes it with 363 votes;
   850 seats, 33% women's quota. Jagran Josh, 3 Dec 2026; StudMentor
   news headlines, 3 Dec 2026.
5. **UN Lebanon report** — reasonable grounds that Israel committed war
   crimes and crimes against humanity in Lebanon; Hezbollah attacks on
   civilians also war crimes. OHCHR press release, 1 Dec 2026; Human Rights
   Watch / ReliefWeb, 2 Dec 2026; CNN, 1 Dec 2026.
6. **Also-today strip** — Nvidia's Jensen Huang questioned on Capitol Hill;
   Germany's €6.7bn space-defence package; Trump clears Syria for US
   military aid; Epstein estate $35m settlement approved; loud boom heard
   in Riyadh on Thursday. Reuters world news summary, 3 Dec 2026.

## Run it

```sh
MAKEFUN_OUTPUT_DIR=out python3 main.py   # writes out/entry.png
python3 main.py                          # writes /output/entry.png
```

Requires Python 3.12+ and nothing else — standard library only, so it
runs in the grading sandbox as well as locally.
