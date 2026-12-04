# Evidence graph — Ramkumar / Swathi (pilot)

A typed network of the case: who, what document, which order, which event, and how they touch. Every
link carries the page it comes from, an evidence tier, and a status (recorded / adjudicated / alleged /
contradicted / missing / reported). The published view is
`https://cashlessconsumer.zo.space/bad-apples/ramkumar/graph`.

## Files

| File | What it is |
| --- | --- |
| `ramkumar-nodes.tsv` | Entities: `id`, `kind`, `label`, `role`, `pages`, `note` |
| `ramkumar-edges.tsv` | Links: `s`, `t`, `rel`, `label`, `date`, `src`, `tier`, `status` |
| `ramkumar-graph.json` | Built artefact — nodes with computed degree, edges, meta counts |
| `../../scripts/graph-build.py` | Builder; validates vocabulary, endpoints, tiers, page references, duplicates |

Rebuild:

```bash
python3 scripts/graph-build.py        # writes data/graph/ramkumar-graph.json
```

Then upload `ramkumar-graph.json` to zo.space as the asset `/data/ramkumar-graph.json`, which is what
the page fetches. The asset is a copy: an edit to the TSVs that is not rebuilt and re-uploaded does
not reach the site.

## Vocabulary

Kinds: `person`, `institution`, `document`, `order`, `event`.

Relations are a closed set declared in the builder. They read left to right: `d-arrestmemo →
records_arrest → p-ramkumar` means the memo records the arrest. `contradicts` is deliberately
symmetric in meaning — it records a disagreement between two documents (or between a document and a
witness), not an accusation against a person.

Status: `recorded` (a document states it), `adjudicated` (a court or commission found it),
`alleged` (asserted by a party), `contradicted` (in conflict with another record in the graph),
`missing` (the document is known to exist but is not held), `reported` (press only).

## Provenance rules

1. **Every edge needs a source.** `src` is a bundle page (`p.112`), a page range (`pp.31, 33`), or
   `order` for a judgment held in full under `data/evidence/.../external/`. An edge that cannot name
   its page does not go in.
2. **Tier follows the Constitution, not the confidence.** Tier 1 = court or commission finding; Tier 2
   = FIR, medical record, or a statement in the certified bundle; Tier 3 = single credible source
   (press, affidavit); Tier 4 = unverified and never admitted alone. A court order's *recitation* of a
   fact is Tier 1 for what the order says and not automatically Tier 1 for the underlying fact.
3. **No addresses, no phone numbers, no withheld names.** Nodes carry role and region only. The
   objector at pp. 29–33 stays unnamed, as on the site. The accused's recorded statement is not
   reproduced.
4. **Nothing here assigns cause of death.** The graph maps what the record contains. The medical
   conflict is represented as contradiction edges, not as a verdict.

## Pilot scope

60 entities and 88 links, covering the custody chain (arrest → production → remand → prison), the
18 September event, the postmortem panel, the two commissions, and seven Madras High Court orders.
Not yet mapped: the 78 witness statements as individual nodes, the call-detail annexures (pp. 425–774),
and the murder-case investigation beyond what bears on the arrest.
