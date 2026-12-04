# The Second Case — public dossier

Live: https://cashlessconsumer.zo.space/bad-apples/ramkumar
Hub: https://cashlessconsumer.zo.space/bad-apples (Case files section)
Platform: zo.space routes, chat style `BadApples` palette (`file Identities/badapples.yaml`, OG `/images/og/badapples.png`).
All eleven routes are public.

## Routes

| Route | Page | Job |
| --- | --- | --- |
| `/bad-apples/ramkumar` | The Second Case | Six established facts, three non-findings, the four medical accounts, the 21:05 gap |
| `…/timeline` | A Sunday, laid out flat | 18 Sep hour by hour (16:30–21:05) plus the 134 days to the inquest report, and the 2016–2026 arc |
| `…/fir` | The blank line | The 4h 35m arithmetic, the form as printed, six things that do not fit |
| `…/medical` | Four doctors, four answers | Khader's certificate and retraction, the postmortem panel, Gupta, the histopathologists |
| `…/claims` | Every claim, and what carries it | All 47 claims, filterable by status and section; client-side fetch of `/data/ramkumar-claims.json` |
| `…/legal` | Ten years, four forums | NHRC → SHRC → HC 2024 → HC 2026; the "unanimous" problem; what the last order does not mention |
| `…/people` | Who was in the room | Prisoner, family, staff, co-prisoners, doctors, judges; what we withhold and why |
| `…/documents` | What the 774 pages are | Page map, the nine missing documents, provenance, OCR/renumbering method |
| `…/archive` | The document archive | Every original document with a link and a hash: 25 documents inside the bundle, 7 court orders held outside it, 6 press accounts, 11 not held (with the route to each) |
| `…/graph` | The case as a network | Pilot evidence graph: 60 entities, 88 sourced links, each with its page and tier; filters by tier/kind/relation, a contradictions-only view, and the same record as a table. Data: `data/graph/*.tsv` → `scripts/graph-build.py` → asset `/data/ramkumar-graph.json` |
| `…/questions` | Twelve things the file cannot answer | Ranked questions with the document that would settle each |

Claims data: `file CLAIMS.json` (generated from `file CLAIMS.md`; 22 C1, 21 C2, 4 C3).
Site asset copy: zo.space `/data/ramkumar-claims.json` — re-upload after editing `file CLAIMS.json`.

## Citation form

Every figure links to the scan: `https://archive.org/details/swathi-ramkumar-combined-final/page/n<page-1>`.
BookReader page `n` is zero-based, so printed page 112 → `/page/n111`. The number shown on the site is always the
printed page, never the image index.

## Not published

Home address, phone numbers, the accused's 2 July 2016 statement, and the objector's name at pp. 29–33. The people
page states each withholding rather than silently omitting it.

## Corrections log (append only)

- **2026-11-30** — p. 104 is CW6 Dr. Venu Anand, not Dr. Andal Palani (p. 103); the histopathology quotation had been
  attributed to the wrong witness. p. 423 records that Khader certified the death *as* electric shock and dates the
  alleged spark at 4:35 PM "in the back", not "consistent with" shock.
- **2026-12-03** — Home subtitle rewritten: the hospital informed the police at about 19:35, so "four hours before
  anyone told a police station" was wrong; the 4h 35m runs to the FIR at 21:05.
- **2026-12-03** — Removed "station fifteen kilometres from the prison" (FIR page, hub card, people page): the station
  is M3 Puzhal, the prison's own station.
- **2026-12-03** — Timeline: "78th day of the remand" replaced by "last month of the maximum 90-day remand period"
  (the 90 days run from the 2 July arrest; the death was 13 days before the limit, an inference, not a record).
- **2026-12-03** — FIR: withdrew the s. 164 CrPC label for the inquest statements (the inquest is under s. 176);
  reframed conflict 01 from a place-field contradiction to the absence of any scene record for the switchboard.