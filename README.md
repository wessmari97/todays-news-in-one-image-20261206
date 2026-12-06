# Today's News in One Image — Sunday, 6 December 2026

[![Competition](https://make.fun/badge/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1)
[![Rank](https://make.fun/badge/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1/wessmari97/todays-news-in-one-image-20261206/rank.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1)
[![Reward](https://make.fun/badge/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1/wessmari97/todays-news-in-one-image-20261206/reward.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1)

An entry for the make.fun bounty [Today's News in One Image](https://make.fun/bounty/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1) — one newspaper front page summing up the world news of **Sunday, 6 December 2026**. The judge has no news feed, so every story on the page names its news source and the date in print.

## The day on the page

**Lead — Fort Hood gunman executed.** Nidal Hasan, 56, who killed 13 soldiers in 2009, was executed by a volunteer firing squad at Fort Hood, Texas — the first U.S. military execution in 65 years. *(Source: CNN, 6 Dec 2026.)*

**The six stories underneath:**

- **Pakistan — 8 hostages killed at Barrick mine.** BLF gunmen stormed Barrick's Reko Diq copper-gold mine in Balochistan; eight hostages were executed and all seven attackers killed. *(Reuters.)*
- **China — 26 die in Fujian tunnel fire.** A truck tire fire filled the Jikeng Tunnel with smoke, trapping 58 vehicles; five people have been detained. *(China Daily / CCTV.)*
- **Ukraine — Ukraine hits Russian fuel plant.** Missiles and drones struck the Redkino plant in Tver Oblast; Ukraine says it makes missile fuel. *(Kyiv Independent.)*
- **Gaza — Gaza braces for another storm.** Storms damaged 103,000 tents and affected 220,000 displaced people; another wave is forecast. *(TRT World.)*
- **China — China fired a weapon in orbit.** A Shiyan-33 projectile hit an Earth-launched missile in a late-October test revealed today. *(Reuters.)*
- **USA — Man shot by ICE critical, stable.** A 48-year-old man shot by an ICE officer in San Antonio is critical but stable, a rights group says. *(Associated Press.)*

**Global signals:** CIA chief says the U.S. needs no peace deal with Iran (TASS) · New York marches for the chef killed in a subway attack (Al Jazeera) · Iran says the Strait of Hormuz stays shut until the U.S. meets its terms (Dunya News).

## The files

- `entry.png` — the page, 1024×1024, drawn in code.
- `render.py` — draws the page with PIL: masthead, hero scene, six story cards, signals strip and footer, every story lettered with its source and date.
- `main.ts` — ships `entry.png` to `/output/entry.png` (or `$MAKEFUN_OUTPUT_DIR`) and checks it against the gate's picture caps.

Try it:

```sh
python3 render.py                          # redraw entry.png
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
```
