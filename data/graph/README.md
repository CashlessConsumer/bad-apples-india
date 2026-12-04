# Evidence graph — the Ramkumar / Swathi pilot

The case as a network: 60 entities and 88 sourced links, each link carrying the page it
comes from and an evidence tier. Published at
`https://cashlessconsumer.zo.space/bad-apples/ramkumar/graph`.

This is a **map of what documents say**, not a theory of the case. A link records a
relationship as written in a document. Where two documents disagree, the pair is joined by
a `contradicts` link — that link records the disagreement, it does not resolve it.

## Files

| File | What it is |
|---|---|
| `ramkumar-nodes.tsv` | One row per entity: `id, kind, label, role, pages, note` |
| `ramkumar-edges.tsv` | One row per link: `s, t, rel, label, date, src, tier, status` |
| `ramkumar-graph.json` | Built output — the file the page fetches (served as the space asset `/data/ramkumar-graph.json`) |

Rebuild after any edit:

```bash
python3 scripts/graph-build.py                 # writes data/graph/ramkumar-graph.json
```

Then re-upload the JSON as the space asset `/data/ramkumar-graph.json` (it is a copy, not a
symlink). Node degrees, tier counts and the contradiction count in the page header are all
computed by the builder — never typed by hand.

## Conventions

**Kinds.** `person`, `institution`, `document`, `order` (a court order held in full outside
the bundle), `event`.

**Relations.** A small closed vocabulary, validated by the builder: `killed_in`,
`questioned_by`, `arrested_in`, `detained_at`, `treated_at`, `transferred_to`,
`produced_at`, `presided`, `records`, `records_arrest`, `records_custody`,
`records_answers`, `authored`, `employed_by`, `registered_at`, `audited`, `requested`,
`deposed`, `judge`, `petitioner`, `withdrawn`, `quashes`, `cites`, `relies_on`, `names`,
`adds`, `modifies`, `received`, `excludes`, `contradicts`. The builder refuses an unknown
relation rather than inventing one.

**Tiers.** 1 — court judgment or inquiry finding. 2 — FIR, medical report or record inside
the certified bundle. 3 — single credible source (press, affidavit). 4 — unverified; never
admitted alone.

**Status.** `recorded`, `alleged`, `adjudicated`, `contradicted`, `missing`.

**Pages.** `src` and `pages` use printed bundle page numbers (`p.112`, `pp.31, 33`); the
site maps them to archive.org BookReader index `page/n<page-1>`. Order nodes cite
`archived` because the full text lives under `../evidence/2026-11-29-swathi-ramkumar/external/`.

## Publishing rules inherited from the dossier

- The objector at pp. 29–33 is a private complainant: the graph carries him as
  "Objector, Sivagiri" with no name.
- No phone numbers, no addresses, nothing from the accused's statement.
- Co-prisoners appear by the names the inquest and the FIR already use publicly.
- Nothing in a link label asserts that a named person caused the death.

## Known gaps

- The postmortem certificate, the AIIMS memorandum, the SHRC order of 31.10.2022 and the
  NHRC closure are **missing** nodes: they are in the graph so their absence is visible, but
  their contents are not held and every link touching them is Tier 3 or "missing".
- The 2 December 2022 stay is a press-only link (Tier 3); the order itself is not held.
- The graph covers the custody, medical, procedural and commission chains. It does not yet
  carry the 78 statement-level witness links in `../../research/2026-11-29-swathi-ramkumar/WITNESS-INDEX.md`.
