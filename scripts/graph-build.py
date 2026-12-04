#!/usr/bin/env python3
"""Build the case evidence graph JSON from the two TSV sources.

Usage: python3 scripts/graph-build.py
Output: data/graph/ramkumar-graph.json  (also copied to zo.space as /data/ramkumar-graph.json)

Rules enforced here, so the published graph cannot quietly drift from its sources:
  * every edge endpoint must be a declared node
  * every relation must come from the fixed vocabulary below
  * every edge must carry a page reference and a tier (Constitution Art. III)
  * no duplicate (source, target, relation) triples
"""
import csv
import json
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
GRAPH = ROOT / "data" / "graph"

RELATIONS = {
    "killed_in", "registered_at", "investigated", "questioned_by", "arrested_in",
    "records_arrest", "records_custody", "contradicts", "authored", "treated_at",
    "detained_at", "received",
    "transferred_to", "produced_at", "presided", "records", "omits", "records_answers",
    "alleges", "petitioner", "judge", "orders", "relies_on", "names",
    "employed_by", "adds_party", "modifies", "sought", "withdrawn", "observed",
    "conducted", "certified", "deposed_before", "witnessed", "used_force",
    "attended", "delayed_report", "addressed_to", "requested_by", "excludes",
    "quotes", "complained_to", "issued", "quashes", "cites", "reviews",
    "held_at", "concerns", "died_in", "reconstructs", "approached",
}

STATUS = {"recorded", "adjudicated", "alleged", "contradicted", "missing", "reported"}


def read_tsv(name):
    with open(GRAPH / name, encoding="utf-8") as fh:
        return list(csv.DictReader(fh, delimiter="\t"))


def main():
    nodes = read_tsv("ramkumar-nodes.tsv")
    edges = read_tsv("ramkumar-edges.tsv")

    errors = []
    ids = set()
    for n in nodes:
        if not n["id"] or not n["label"] or not n["kind"]:
            errors.append(f"incomplete node: {n}")
        if n["id"] in ids:
            errors.append(f"duplicate node id: {n['id']}")
        ids.add(n["id"])

    seen = set()
    degree = {i: 0 for i in ids}
    for i, e in enumerate(edges, start=2):
        if e["s"] not in ids:
            errors.append(f"line {i}: unknown source {e['s']}")
        if e["t"] not in ids:
            errors.append(f"line {i}: unknown target {e['t']}")
        if e["rel"] not in RELATIONS:
            errors.append(f"line {i}: relation not in vocabulary: {e['rel']}")
        if e["tier"] not in {"1", "2", "3", "4"}:
            errors.append(f"line {i}: bad tier {e['tier']}")
        if e["status"] not in STATUS:
            errors.append(f"line {i}: bad status {e['status']}")
        if not e["src"].strip():
            errors.append(f"line {i}: edge without a page/source")
        key = (e["s"], e["t"], e["rel"])
        if key in seen:
            errors.append(f"line {i}: duplicate edge {key}")
        seen.add(key)
        for end in (e["s"], e["t"]):
            if end in degree:
                degree[end] += 1

    if errors:
        print("\n".join(errors), file=sys.stderr)
        sys.exit(1)

    out = {
        "meta": {
            "case": "Ramkumar / Swathi (Central Prison-II Puzhal, 18 September 2016)",
            "project": "bad-apples-india",
            "status": "pilot",
            "built_from": ["data/graph/ramkumar-nodes.tsv", "data/graph/ramkumar-edges.tsv"],
            "nodes": len(nodes),
            "edges": len(edges),
            "tier_counts": {
                t: sum(1 for e in edges if e["tier"] == t) for t in ("1", "2", "3", "4")
            },
            "note": (
                "Each edge names the page or order it rests on and its evidence tier. "
                "An edge is a documented link, not a finding of wrongdoing; see CONSTITUTION.md Art. III."
            ),
        },
        "nodes": [
            {
                "id": n["id"],
                "kind": n["kind"],
                "label": n["label"],
                "role": n["role"],
                "src": n["pages"],
                "note": n["note"],
                "degree": degree[n["id"]],
            }
            for n in nodes
        ],
        "edges": [
            {
                "id": f"e{i:03d}",
                "s": e["s"],
                "t": e["t"],
                "rel": e["rel"],
                "label": e["label"],
                "date": e["date"],
                "src": e["src"],
                "tier": int(e["tier"]),
                "status": e["status"],
            }
            for i, e in enumerate(edges, start=1)
        ],
    }

    dest = GRAPH / "ramkumar-graph.json"
    dest.write_text(json.dumps(out, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    print(
        f"{dest.relative_to(ROOT)}: {out['meta']['nodes']} nodes, "
        f"{out['meta']['edges']} edges, tiers {out['meta']['tier_counts']}"
    )


if __name__ == "__main__":
    main()
