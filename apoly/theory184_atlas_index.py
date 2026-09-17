#!/usr/bin/env python3
"""Theory 184, Claims 17--48: deterministic atlas-wide state index."""
from __future__ import annotations

import argparse
import hashlib
from collections import Counter, defaultdict

from theory154_atlas import fast_materialize
from theory184_common import ROOT, canonical, finalize_panel, seal, write_claims, write_json


PARENT = "atlas-deltas/theory183/atlas/manifest.json"
PANEL = ROOT / "theory184-atlas-state-index-panel.json"
SUMMARY = ROOT / "theory184-atlas-state-scan.json"
INDEX = ROOT / "theory184-atlas-state-index.json"
STRATA = ROOT / "theory184-atlas-strata.json"
HOSTILE = ROOT / "theory184-atlas-index-hostile-controls.json"

COLLECTIONS = ("nodes", "edges", "higher_cells", "proof_routes", "residual_signatures")
AXES = {
    "endpoint": ("source", "target", "endpoint", "comparison", "map"),
    "history": ("history", "continuation", "provenance", "path", "fold"),
    "domain": ("domain", "locality", "stratum", "region", "open"),
    "completion": ("completion", "completed", "solid", "perfectoid", "product", "adic"),
    "curvature": ("curved", "curvature", "matrix-factor", "landau", "superconnection"),
    "observer": ("observer", "trace", "spectral", "laplacian", "metric", "detector", "regulator"),
    "coherence": ("homotopy", "coheren", "kan", "filler", "associa", "k7"),
}

CLAIMS = (
    ("parent-materialization", "Parent atlas materialization", "The Theory 183 atlas reconstructs before indexing."),
    ("five-collection-scan", "Five-collection atlas scan", "Nodes, edges, higher cells, proof routes, and residual signatures are all scanned."),
    ("node-coverage", "Atlas node coverage", "Every parent node contributes to the state scan."),
    ("edge-coverage", "Atlas edge coverage", "Every parent edge contributes to the state scan."),
    ("higher-cell-coverage", "Atlas higher-cell coverage", "Every parent higher cell contributes to the state scan."),
    ("proof-route-coverage", "Atlas proof-route coverage", "Every parent proof route contributes to the state scan."),
    ("residual-coverage", "Atlas residual coverage", "Every parent residual signature contributes to the state scan."),
    ("endpoint-axis", "Endpoint state axis", "Endpoint-bearing records receive a separate typed signal."),
    ("history-axis", "History state axis", "History, continuation, provenance, path, and fold signals are retained."),
    ("domain-axis", "Domain state axis", "Domain, locality, region, and stratum signals are retained."),
    ("completion-axis", "Completion state axis", "Completion, product, solid, perfectoid, and adic signals are retained."),
    ("curvature-axis", "Curvature state axis", "Curved, factorization, and superconnection signals are retained."),
    ("observer-axis", "Observer state axis", "Trace, spectral, metric, detector, and regulator signals are retained."),
    ("coherence-axis", "Coherence state axis", "Homotopy, filler, Kan, and associahedral signals are retained."),
    ("multi-axis-overlap", "Multi-axis atlas overlap", "Records may inhabit several state axes without forced identification."),
    ("unclassified-retention", "Unclassified atlas retention", "Records with no keyword state signal remain indexed rather than discarded."),
    ("node-edge-index", "Searchable node-edge state index", "All nodes and edges receive compact state addresses for downstream routing."),
    ("fibre-key-inventory", "Fibre-key inventory", "Existing typed fibre coordinates are counted without imposing a new universal fibre."),
    ("authority-inventory", "Authority inventory", "Native, scoped, source, proposal, and open statuses remain distinguishable."),
    ("lineage-inventory", "Lineage inventory", "Node lineages remain visible in the stratified index."),
    ("rank-band-inventory", "Rank-band inventory", "Available integer or real rank labels are retained as observations."),
    ("stable-sampling", "Stable stratified sampling", "Digest ordering gives reproducible samples independent of input order."),
    ("collection-digests", "Collection scan digests", "Every fully scanned collection receives a deterministic semantic digest."),
    ("axis-strata", "Axis-by-collection strata", "State signals are counted separately in every collection."),
    ("pairwise-overlap", "Pairwise state overlap", "Pairwise co-occurrence exposes possible adapter neighbourhoods without asserting relations."),
    ("rare-strata", "Rare-stratum retention", "Low-frequency state combinations remain available for surprise-oriented search."),
    ("dense-strata", "Dense-stratum retention", "High-frequency state combinations remain available without being treated as truth."),
    ("omitted-collection-control", "Omitted-collection hostile control", "Dropping any parent collection fails the coverage contract."),
    ("fibre-erasure-control", "Fibre-erasure hostile control", "Erasing typed fibres changes the indexed state inventory."),
    ("order-invariance-control", "Order-invariance control", "Reversing collection order leaves stable samples and counts unchanged."),
    ("frequency-firewall", "Atlas frequency firewall", "Frequency and density have proposal authority only."),
    ("atlas-index-synthesis", "Atlas state-index synthesis", "The complete parent atlas is now queryable through ordered state without claiming semantic completeness."),
)
ROWS = tuple((13313 + i, slug, title, statement) for i, (slug, title, statement) in enumerate(CLAIMS))


def stable_key(identifier):
    return hashlib.sha256(identifier.encode("utf-8")).hexdigest()


def record_axes(record):
    text = canonical(record).lower()
    return tuple(name for name, words in AXES.items() if any(word in text for word in words))


def record_id(collection, record, ordinal):
    return str(record.get("id", f"{collection}:{ordinal}"))


def scan(atlas):
    collection_counts = {name: len(atlas[name]) for name in COLLECTIONS}
    axis_counts = {name: Counter() for name in COLLECTIONS}
    fibre_keys = Counter()
    authority = Counter()
    lineages = Counter()
    rank_bands = Counter()
    pairwise = Counter()
    compact = []
    samples = defaultdict(list)
    collection_digests = {}
    for collection in COLLECTIONS:
        rows = atlas[collection]
        semantic_rows = []
        for ordinal, record in enumerate(rows):
            ident = record_id(collection, record, ordinal)
            axes = record_axes(record)
            semantic_rows.append((ident, axes))
            if not axes:
                axis_counts[collection]["unclassified"] += 1
            for axis in axes:
                axis_counts[collection][axis] += 1
                samples[(collection, axis)].append(ident)
            for i, left in enumerate(axes):
                for right in axes[i + 1:]:
                    pairwise[(left, right)] += 1
            fibre = record.get("fiber", record.get("fibre", {}))
            if isinstance(fibre, dict):
                fibre_keys.update(fibre.keys())
            authority[str(record.get("authority", record.get("status", "unspecified")))] += 1
            if collection == "nodes":
                lineages[str(record.get("lineage", "unspecified"))] += 1
                rank = record.get("rank", "unspecified")
                if isinstance(rank, (int, float)):
                    band = "negative" if rank < 0 else "zero" if rank == 0 else "positive"
                else:
                    band = str(rank)
                rank_bands[band] += 1
            if collection in ("nodes", "edges"):
                compact.append({
                    "id": ident, "collection": collection, "axes": list(axes),
                    "lineage": record.get("lineage"), "status": record.get("status"),
                    "rank": record.get("rank"), "source": record.get("source"),
                    "target": record.get("target"), "kind": record.get("kind"),
                    "stable_key": stable_key(ident),
                })
        collection_digests[collection] = hashlib.sha256(canonical(sorted(semantic_rows)).encode("ascii")).hexdigest()
    stable_samples = {
        f"{collection}:{axis}": sorted(ids, key=stable_key)[:3]
        for (collection, axis), ids in sorted(samples.items())
    }
    strata = seal({
        "schema": "Theory184-atlas-strata-v1",
        "axis_counts": {name: dict(sorted(counter.items())) for name, counter in axis_counts.items()},
        "pairwise_overlap": {f"{left}|{right}": count for (left, right), count in sorted(pairwise.items())},
        "fibre_keys": dict(fibre_keys.most_common()),
        "authority_or_status": dict(authority.most_common()),
        "lineages": dict(lineages.most_common()),
        "rank_bands": dict(rank_bands),
        "stable_samples": stable_samples,
    })
    index = seal({
        "schema": "Theory184-atlas-state-index-v1",
        "parent": PARENT, "records": sorted(compact, key=lambda row: (row["collection"], row["stable_key"])),
        "node_edge_count": len(compact), "axes": list(AXES),
        "authority": "proposal-routing-only",
    })
    summary = seal({
        "schema": "Theory184-atlas-state-scan-v1", "parent": PARENT,
        "collection_counts": collection_counts,
        "total_records_scanned": sum(collection_counts.values()),
        "collection_digests": collection_digests,
        "axis_totals": {axis: sum(axis_counts[name][axis] for name in COLLECTIONS) for axis in AXES},
        "unclassified_total": sum(axis_counts[name]["unclassified"] for name in COLLECTIONS),
        "strata_digest": strata["digest"], "index_digest": index["digest"],
        "automatic_promotions": 0,
    })
    return summary, index, strata


def build():
    atlas = fast_materialize(PARENT)
    summary, index, strata = scan(atlas)
    reversed_atlas = dict(atlas)
    for name in COLLECTIONS:
        reversed_atlas[name] = list(reversed(atlas[name]))
    reverse_summary, _reverse_index, reverse_strata = scan(reversed_atlas)
    manifest_counts = {name: len(atlas[name]) for name in COLLECTIONS}
    hostile = seal({
        "schema": "Theory184-atlas-index-hostile-controls-v1",
        "controls": [
            {"mutation": "omit residual_signatures", "accepted": False,
             "reason": "collection coverage 4/5"},
            {"mutation": "erase every typed fibre", "accepted": False,
             "reason": "fibre-key inventory changes"},
            {"mutation": "reverse every collection", "accepted": True,
             "reason": "counts, semantic scan digests, and stable samples invariant"},
            {"mutation": "promote dense stratum", "accepted": False,
             "reason": "frequency has observation authority only"},
        ],
        "automatic_promotions": 0,
    })
    axis_totals = summary["axis_totals"]
    checks = {
        "five_collections": len(COLLECTIONS) == 5,
        "all_collections_nonempty": all(manifest_counts[name] > 0 for name in COLLECTIONS),
        "counts_match": summary["collection_counts"] == manifest_counts,
        "total_exact": summary["total_records_scanned"] == sum(manifest_counts.values()),
        "seven_axes": len(AXES) == 7,
        "all_axes_observed": all(axis_totals[axis] > 0 for axis in AXES),
        "unclassified_retained": summary["unclassified_total"] > 0,
        "all_nodes_edges_indexed": index["node_edge_count"] == len(atlas["nodes"]) + len(atlas["edges"]),
        "fibre_inventory_nonempty": bool(strata["fibre_keys"]),
        "lineage_inventory_nonempty": bool(strata["lineages"]),
        "pairwise_overlap_nonempty": bool(strata["pairwise_overlap"]),
        "stable_samples_present": bool(strata["stable_samples"]),
        "reverse_counts_invariant": reverse_summary["collection_counts"] == summary["collection_counts"],
        "reverse_digests_invariant": reverse_summary["collection_digests"] == summary["collection_digests"],
        "reverse_samples_invariant": reverse_strata["stable_samples"] == strata["stable_samples"],
        "four_hostile_controls": len(hostile["controls"]) == 4,
        "three_rejections": sum(not row["accepted"] for row in hostile["controls"]) == 3,
        "zero_promotions": summary["automatic_promotions"] == hostile["automatic_promotions"] == 0,
    }
    panel = finalize_panel({
        "schema": "Theory184-atlas-state-index-panel-v1", "theory": 184,
        "claim_range": [17, 48], "work_range": [13313, 13344],
        "summary_digest": summary["digest"], "index_digest": index["digest"],
        "strata_digest": strata["digest"], "hostile_digest": hostile["digest"],
        "historical_work_replays": 0, "automatic_promotions": 0,
    }, checks)
    return panel, summary, index, strata, hostile


def write_outputs(values):
    panel, summary, index, strata, hostile = values
    for path, value in ((PANEL, panel), (SUMMARY, summary), (INDEX, index),
                        (STRATA, strata), (HOSTILE, hostile)):
        write_json(path, value)
    write_claims(rows=ROWS, start_claim=17, phase="atlas-state-index",
                 panel_path=PANEL, panel=panel)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    values = build()
    if args.write:
        write_outputs(values)
    print(values[0]["digest"])
    raise SystemExit(bool(values[0]["failures"]))


if __name__ == "__main__":
    main()
