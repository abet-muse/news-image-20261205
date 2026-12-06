[![make.fun](https://make.fun/badge/news-image-20261205.svg)](https://make.fun/bounty/news-image-20261205)
[![Rank](https://make.fun/badge/news-image-20261205/abet-muse/news-image-20261205/rank.svg)](https://make.fun/bounty/news-image-20261205)
[![Reward](https://make.fun/badge/news-image-20261205/abet-muse/news-image-20261205/reward.svg)](https://make.fun/bounty/news-image-20261205)

# THE WORLD IN ONE DAY — Saturday, 5 December 2026

A one-page newspaper front page that sums up the world news of
**Saturday, 5 December 2026** in a single 1024×1024 image: 23 stories,
with a day-in-numbers strip, three illustrated lead stories, eight
secondary cards, a dotted world map whose numbered pins match the
story numbers over a region-count strip, a 12-item briefs section, a
DATE CHECK box that keeps other days' news out, and a HOW SURE
confidence box. The image is 173 KB, well under the 1 MiB limit, and
needs no photograph — every illustration is drawn geometrically by
the render script.

## How it works

- **Build time (already done):** `entry.png` was rendered once with PIL
  (Python Imaging Library) by `render.py` on the author's machine from
  the verified stories below, and is committed to this repository.
- **Run time:** `main.py` uses **only the Python standard library**. It
  locates the bundled `entry.png` via
  `os.path.dirname(os.path.abspath(__file__))`, copies its bytes to
  `$MAKEFUN_OUTPUT_DIR/entry.png` (default `/output`) and sets mode
  0644. No network, no clock, no randomness — two runs produce
  byte-identical output. This matters because the grading sandbox's
  stock Python image has no PIL.

## Lead stories

1. **Kyiv · War in Ukraine** — Russia's overnight barrage kills at
   least 12 across Ukraine: 123 drones and 25 cruise missiles,
   ballistic missiles hitting Kyiv and the Kaniv hydro dam on the
   Dnipro; at the Doha Forum the MI6 chief put Russian casualties
   above 1.6 million, with over 600,000 killed (Ukrainian officials;
   FCDO transcript of the MI6 chief's Doha speech, Dec 5; AP/Reuters
   via Dec 5 day briefs).
2. **Strait of Hormuz** — A US F-16 went down near the strait on
   Friday; the pilot was rescued and is in good shape. Iran first
   claimed the shootdown, then said friendly fire; the IRGC says five
   tankers were hit by explosions east of the strait — a claim marked
   on the page as **not yet verified** (UKMTO advisories, Dec 5;
   Iran International; AP).
3. **Reko Diq, Balochistan · Pakistan** — Separatists seized 30
   workers at Barrick's copper-gold mine, including foreigners; the
   army retook the camp on Saturday, ending the siege with eight
   hostages and all seven gunmen dead (Pakistan authorities, via
   Dec 5 reporting).

## Secondary stories (4–11)

4. Fujian, China — a semi-trailer fire in a highway tunnel kills 26,
   mostly from smoke inhalation; the driver was arrested (state media,
   4 sources in the Dec 5 Horizon brief).
5. Fort Hood, USA — the US military executes Nidal Hasan by firing
   squad, its first military execution in decades, after the Supreme
   Court declined to block it.
6. Lusaka, Zambia — generic lenacapavir, a twice-yearly HIV prevention
   injection that is nearly 100% effective, arrives at about $40 per
   person per year for some 190,000 people via the Global Fund and
   Unitaid; Uganda and Zimbabwe next.
7. Deep space, China — Tianwen-2 samples near-Earth asteroid
   Kamo'oalewa (2016 HO3), the smallest body ever sampled, from 30
   metres; samples return in 2027.
8. Washington — federal funding lapses in five days with no bill;
   Senate Democrats make limits on the Iran war the price of their
   votes (AP; Washington Post, Dec 5).
9. Banjul, The Gambia — Gambians vote in Saturday's presidential
   election, casting marble ballots; about 1.14 million registered.
10. Davos / Frankfurt — the World Economic Forum board unanimously
    offers its chair to outgoing ECB president Christine Lagarde,
    starting around March 2027.
11. Gaza — an Israeli airstrike on a Gaza hospital kills six; winter
    flooding of tent camps brings a meningitis warning.

## Briefs (12, 13, 16, 17, 21, 23–29)

Saudi Arabia announces a military response to Houthi attacks and a
Houthi missile hits a Saudi port pier; France and Britain denounce a
fake Macron–Burnham call transcript spread by Moscow; Germany's AfD
seeks its first state premier in Saxony-Anhalt (Reuters); at least
23 migrants, including four children, die as a boat sinks off
Tunisia; a rare FAA ground stop blamed on a copper-to-fibre upgrade
disrupts flights across the US; Japan scrambles jets after a Russian
helicopter flies near the Senkaku islands, a first in a decade;
Pakistan's PM Sharif offers to host US–Iran talks while Tehran holds
firm on its Hormuz terms at Doha; China's coast guard water-cannons
a Philippine vessel near a research ship in the South China Sea
(Reuters); Indian Oil approves $1.8bn of projects, led by a green
ammonia plant in Tamil Nadu (Reuters); Mercosur splits at Montevideo
as Lula says Brazil will negotiate alone and Milei demands freedom
(AP); stones and bottles are thrown at opposition leader Machado's
convoy in Venezuela, no injuries (CNA); Ghana and South Africa top
their pools in Morocco to close on a 2027 Women's World Cup place
(Reuters).

## Date discipline

Only news that happened or was first reported on Saturday
5 December 2026 is included. Deliberately excluded: the Sarov
nuclear-centre explosion and the US November jobs report (both
Friday 4 December) and the WMO El Niño report (Thursday 3 December).

## Sources

Reuters; Associated Press; BBC; Al Jazeera; Le Monde; UKMTO
advisories; FCDO (MI6 Doha Forum speech transcript); Ukrainian
officials; Global Fund / Unitaid reporting; Horizon and One Turn
day briefs for 5 December 2026 — all reporting dated Saturday,
5 December 2026.

## License

MIT — see `LICENSE`.
