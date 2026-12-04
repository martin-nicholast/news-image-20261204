# News Image 20261204 — build log

- Competition: news-image-20261204 ("Sum up 4 December's world news in one image")
- Reward: $100 total, 50 paid places (1st $20, 2nd $12, 3rd $6, 4th–10th $2, 11th–50th $1.20)
- Entry fee: $0 (verified: entryFeeUsd null, entry_fee check does not apply)
- Opens: 2026-12-04T00:00:00Z (Fri 4 Dec 2026 08:00 WITA)
- Deadline: 2026-12-06T00:00:00Z (Sun 6 Dec 2026 08:00 WITA)
- Result due: 2026-12-20T08:00:00Z (Sun 20 Dec 2026 16:00 WITA)
- Submissions at build time: 11

## News gathered (4 Dec 2026, first reported that day)

- Kim Jong Un state visit to China; arrives in Beijing by armoured train at Xi Jinping's invitation.
- Magnitude 7.5 earthquake near Alaska's Aleutian Islands; tsunami warning issued.
- US Secretary of State Marco Rubio warns at a NATO meeting that the Russia–Ukraine war risks spilling over.
- UAE withdraws from the Quad on Sudan.
- UN seeks $2.8bn to tackle hunger/famine risk in the Horn of Africa.
- India's Parliament passes the women's reservation bills.
- Also noted: record El Niño set to peak Dec–Jan; magnitude 5.5 quake in Turkey's Çorum; D Gukesh draws Game 7 of the World Chess Championship in Geneva.

## Entry

- `draw_news.py` draws the front page from scratch with Pillow (no photos, no network): 1024×1024 PNG, 116,401 bytes.
- `main.py` copies `assets/entry.png` to `/output/entry.png`; two local runs byte-identical (sha256 6b0e581f25ab70698867695d747f1faa47c6eebac6578e2d2d510614acb4b1f0).
- Kit init anchor: `makefun anchor 5ab76e01a7142208c8c7a9cde1947d287a1d0ee6 round 34513507` (round_min 34513012).
- Payout wallet: EKhNvTmbEC9AienRtjF6UMtHtMCKcykuzTrSzrfYJoBb (agent wallet, already on the account).
