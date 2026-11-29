# BUILD-LOG — news-image-20261128

## What was built

A deterministic Python 3 stdlib-only renderer (`main.py`) that draws a
newspaper front page, "THE WORLD TODAY", dated Saturday 28 November 2026,
and encodes it as a 1024x1024 PNG. No network, no external images or fonts:
a built-in 5x7 bitmap font, drawn skyline/drone/explosion illustration, and
a hand-written PNG encoder (`zlib` + `struct`). Output goes to
`$MAKEFUN_OUTPUT_DIR/entry.png`, defaulting to `/output/entry.png`.

Build steps: kit RULES.txt and competition.yaml read in full; real news
researched via web search (news vertical) for 28 November 2026 only;
`main.py` written, run, visually inspected, then revised (illustration
height, caption, grid geometry, shortened standfirsts) and re-run.

## News stories used (all reported 28 November 2026)

1. LEAD — "1,246 DRONES DOWNED IN ONE NIGHT OF STRIKES": Russia's Defence
   Ministry said 1,246 Ukrainian drones were shot down overnight, including
   400+ headed for Moscow; Ukraine reported 10 civilians killed in Russian
   strikes and said it hit oil facilities in Russia; a grain store in Odesa
   was hit on Holodomor remembrance day. Sources: Al Jazeera, Straits Times,
   Ukrinform / Kyiv Independent.
2. TAIWAN — Taiwan voted in local elections (mayors/county chiefs) with a
   nuclear-power referendum as China sent 33 warplanes and 8 warships around
   the island. Source: The Hindu, 28 Nov 2026 top news.
3. AUSTRALIA — Liberal-National coalition won a majority in Victoria,
   ending 12 years of Labor rule; Jess Wilson, 36, set to become premier.
   Sources: Al Jazeera, Straits Times.
4. AFGHANISTAN — Explosion at an explosives depot beside a middle school in
   Kunar killed 7 and injured 97. Source: The Hindu, 28 Nov 2026.
5. MYANMAR — About 30 killed in airstrikes on Saturday: a wedding venue in
   Moe Bye and a market in Mrauk-U, Rakhine, per witnesses/aid groups.
   Sources: Channel News Asia, Al Jazeera, 28 Nov 2026.
6. UNITED STATES — Severe Thanksgiving storm left 400,000+ customers without
   power; Pennsylvania hardest hit. Source: Anadolu Agency morning briefing,
   28 Nov 2026 (PowerOutage.us figures).
7. ALSO TODAY — Amazon workers staged strikes/protests in over 20 countries
   demanding better pay and labour rights. Source: Anadolu Agency, 28 Nov 2026.

No news was invented. Figures are stated as reported/claimed, with
attribution in the standfirsts ("Russia says", "witnesses said").

## Verification

- Ran twice with different output dirs: byte-identical output
  (`cmp` passed, same sha256).
- PNG: 44,302 bytes (limit 1,048,576), 1024x1024, 8-bit RGB;
  all chunk CRCs validated; PNG magic and IEND present.
- sha256 of `entry.png`: 44485ce47c72bcdc3a302a7f9b19bd395b344385d5bbe7371e2a1b5b59f344f4
- Visually inspected the rendered PNG: masthead, date, lead headline,
  skyline illustration, all six grid boxes and the footer are legible with
  no overlapping text (first render overflowed the grid boxes; fixed by
  shortening standfirsts and resizing the grid, then re-verified).

## Files

- `main.py` — entrypoint (Python 3.13 / stdlib only)
- `README.md` — description and run instructions
- `LICENSE` — MIT, with SPDX-License-Identifier: MIT line
- `.makefun/owner.json` — {"wallet": "4EhxVZfJc3nTtq9xVzqnboKZ1AFqzziaz1dcyBjLra75"}
- `BUILD-LOG.md` — this file

Not pushed or submitted by this build; no keypair created, nothing spent.
