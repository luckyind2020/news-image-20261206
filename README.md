# news-image-20261206

[![make.fun · news-image-20261206](https://make.fun/badge/news-image-20261206.svg)](https://make.fun/bounty/news-image-20261206?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)
[![rank](https://make.fun/badge/news-image-20261206/luckyind2020/news-image-20261206/rank.svg)](https://make.fun/bounty/news-image-20261206/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)
[![reward](https://make.fun/badge/news-image-20261206/luckyind2020/news-image-20261206/reward.svg)](https://make.fun/bounty/news-image-20261206?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)

A single image that sums up the world news of **Sunday 6 December 2026**,
drawn as a newspaper front page — *THE WORLD TODAY*.

The lead story is the Fujian expressway tunnel fire that killed 26 people
after a truck caught fire inside the Jikeng tunnel on the Shenyang-Haikou
expressway. Around it: the militant attack on Barrick's gold mine in
Balochistan, Pakistan that killed 8 including Australian and South African
nationals; a US F-16 going down near the Strait of Hormuz with its pilot
rescued by an unmanned boat; a Houthi ballistic missile hitting the Farasan
Port pier on Saudi Arabia's Red Sea coast and a projectile striking a tanker
east of Dibba, UAE, with the Saudi-led coalition vowing a response; the Doha
Forum 2026 ending in stalemate over ending the US–Iran war; the MI6 chief
putting Russian troops killed in Ukraine above 600,000; and Fort Hood
shooter Nidal Hasan being executed by firing squad on Saturday. A footer
strip notes Trump's naming of Mike Waltz as White House press secretary from
1 January 2027, Iran's claim that five oil tankers exploded in Hormuz,
China's satellite missile-interception test, Nvidia delaying its 10-Q,
Gukesh drawing Game 8 of the World Chess Championship, and henna being
recognised by UNESCO.

## How it works

- `draw.py` renders the front page with Pillow (DejaVu fonts) into
  `entry.png` — 1024×1024, well under the 1 MiB limit. It is deterministic:
  fixed layout, fixed text, no clock, no network.
- `main.ts` (Node 22, stdlib only) copies `entry.png` beside it into the
  output folder, validates the PNG signature, the IHDR chunk and the
  1024×1024 size, refuses files over 1 MiB, then reads the output back and
  verifies it is byte-for-byte identical to the source. Two runs write
  identical bytes.

## Run it

```sh
# regenerate the image (optional; entry.png is committed)
python3 draw.py

# run the entrypoint (from any directory)
MAKEFUN_OUTPUT_DIR=/tmp/out node main.ts
# -> writes /tmp/out/entry.png
```
