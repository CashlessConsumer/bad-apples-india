# Bad Apples India — Agent Guidance

## What This Is

A public, searchable, verifiable archive of police misconduct in India, inspired by Aaron Swartz's Bad Apple project. Every entry links to evidence — video, documents, official records — with clearly identified officer names.

## Key URLs

- **GitHub:** https://github.com/CashlessConsumer/bad-apples-india
- **Live site:** https://cashlessconsumer.github.io/bad-apples-india/
- **Constitution:** https://cashlessconsumer.github.io/bad-apples-india/constitution.html
- **Zo Space landing:** https://cashlessconsumer.zo.space/bad-apples
- **Origin tweet & replies:** https://x.com/logic/status/2080241134174130386

## Architecture

- **Static site** — single HTML SPA (no framework, no build dependency)
- **Data** — JSON files in `data/incidents/` (one file per incident, single JSON object)
- **Build** — `scripts/build.sh` combines + copies to `_site/`
- **Deploy** — GitHub Actions → GitHub Pages (on push to main)

## How to Add an Incident

1. Create a new JSON file in `data/incidents/<id>.json` following `data/incidents/TEMPLATE.json`
2. Or use: `node scripts/add-incident.js 'Location' 'State' 'District' 'OfficerName' 'BadgeNo' 'Rank' 'Station'`
3. Run `bash scripts/build.sh` to verify
4. Commit and push — GitHub Pages auto-deploys

## Incident Schema

| Field | Required | Description |
|-------|----------|-------------|
| `id` | Yes | Unique ID (e.g., DL-ND-2026-0001) |
| `date` | Yes | ISO 8601 date |
| `location` | Yes | City, district |
| `officers` | Yes | Array: {name, badge, rank, station} |
| `narrative` | Yes | Factual 2-4 sentence description |
| `status` | Yes | Legal status (complaint_filed, fir_registered, etc.) |
| `evidence` | Yes | Object with videos array and other evidence flags |
| `sources` | Yes | Array of {type, url, description} |

## Evidence Tiers

- Tier 1: Court judgment, judicial inquiry
- Tier 2: Verified video (multiple sources), FIR, medical report
- Tier 3: Single-source video, credible news, sworn affidavit
- Tier 4: Unverified (not accepted as sole evidence)

## Case dossiers

- **The Second Case — P. Ramkumar (Puzhal, 18 Sep 2016)** — nine-page public dossier at `https://cashlessconsumer.zo.space/bad-apples/ramkumar`, sourced to the 774-page certified bundle on archive.org. Claim ledger, FIR contradictions, the four medical accounts and the legal chain. Route map, citation policy and corrections log: `research/2026-11-29-swathi-ramkumar/SITE.md`; evidence under `data/evidence/2026-11-29-swathi-ramkumar/`.

## Status

- [x] Constitution drafted (CONSTITUTION.md + constitution.html)
- [x] GitHub repo created under CashlessConsumer org
- [x] GitHub Pages configured at `cashlessconsumer.github.io/bad-apples-india`
- [x] Data schema + sample incident
- [x] Build script produces `_site/` 
- [x] Runtime feed fetcher (serves `_site/data/feed.json`)
- [x] Vercel config
- [x] FOUNDING entry documenting the tweet's context (FOUNDING-2026-07-24.json)
- [x] Published link shared in reply to the origin tweet (https://x.com/CashlessCnsmr/status/2080592046553755694)
- [ ] First real incident submission via PR
- [ ] Onboard community contributors from the tweet thread

## Case dossiers (zo.space)

Long-form case dossiers built from primary documents live on zo.space under `/bad-apples/<slug>` (public). Each is a 9-page set: dossier home, timeline, gaps/contradictions, medical, claim ledger, courts, people, documents, open questions — all cross-linked, with per-route OG metadata (og card `/images/og/badapples.png`).

- **Ramkumar / Puzhal custodial death (18 Sep 2016)** — `https://cashlessconsumer.zo.space/bad-apples/ramkumar`. Sources: `research/2026-11-29-swathi-ramkumar/` (note, timeline, claims, persons, medical conflict, open questions, SERIES, CLAIMS.json) and `data/evidence/2026-11-29-swathi-ramkumar/` (774-page scan, OCR, SOURCE-MAP, external court orders). Site prose is the current, corrected reading; where the site and older notes disagree, the site wins and the note should be updated.

Route source lives in the Space, not this repo. Page numbers cited on the site are printed page numbers; archive.org links use BookReader index `page/n<page-1>`.
The document archive sits at `https://cashlessconsumer.zo.space/bad-apples/ramkumar/archive`: every original document — 25 documents inside the bundle (each linked to its first page), 7 Madras HC orders held outside it (Indian Kanoon link, archived full text, sha256 prefix), 6 press accounts, and the 11 documents still not held with the route to each.

The pilot evidence graph sits at `/bad-apples/ramkumar/graph`: 60 entities and 88 sourced links (persons, institutions, documents, court orders, events), every link carrying its page and tier, with filters and the same record as a table. Sources: `data/graph/ramkumar-nodes.tsv` + `ramkumar-edges.tsv`, rebuilt by `scripts/graph-build.py` into `data/graph/ramkumar-graph.json` and uploaded as the site asset `/data/ramkumar-graph.json` (re-upload after every rebuild).
