# The Monday World — 7 December 2026

A program that writes ONE newspaper-style image summing up the world news of
Monday 7 December 2026, for the make.fun bounty "Today's News in One Image".

## The entry

- `main.ts` — the entrypoint. It copies the rendered page `entry.png` to
  `$MAKEFUN_OUTPUT_DIR/entry.png` (default `/output`) and verifies it is a
  valid 1024x1024 PNG under 1 MiB. Node 22 stdlib only.
- `entry.png` — the page itself, 1024x1024, rendered in code (see below).
- `render.py` — the renderer that produced `entry.png` (PIL + DejaVu fonts,
  deterministic, no network). Run `python3 render.py va entry.png` to
  reproduce it. Variants `vb` (bar-chart lead) and `vc` (numbers-strip lead)
  are in the same file; `va` (big-scene lead) scored highest on the local
  rubric and is the shipped page.
- `RESEARCH.md` — every fact on the page with its source and date.

## The page

Masthead "THE MONDAY WORLD", Monday 7 December 2026, as reported by 17:30 UTC.
Lead: Wall Street switches on 23-hour trading (02:00 UTC Monday). Then the
Gambia final count as a bar chart, Schumer's retirement, Eisenkot's midnight
deadline, Bitcoin, chess Game 11, the resumed MH370 search and Pope Leo —
every card sourced and dated on the card, plus an "ALSO — SUNDAY 6 DECEMBER"
box and a DATE CHECK footer explaining which stories closed on Sunday.

## Sources

MarketWatch, Reuters, AP, NYT, CNN, Chess.com, FERZ, Finnhub/Binance, IEC
via The Alkamba Times. Facts and dates are listed in `RESEARCH.md`.
