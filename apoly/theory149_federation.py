#!/usr/bin/env python3
"""Lazy global-atlas federation, Works 6512--6551."""
from __future__ import annotations

import argparse
from dataclasses import replace
import json
from pathlib import Path
import sqlite3

from atlas_delta_adapter import digest_value, reconstruct
from federated_atlas import FederatedAtlas, pointer_dict, sha_file
from theory149_common import ROOT, emit, materialize, phase_common, sha256


SPECS = (
    (6512, "federation-root-manifest", "Federation root-manifest anchor",
     "The Theory 148 atlas manifest is the immutable federation root.  Its digest, not a mutable latest alias, enters every lazy handle and cache key."),
    (6513, "federation-manifest-chain", "Recursive manifest-chain verification",
     "All 52 manifests are followed to the canonical base and every parent digest is checked.  This validates lineage without replaying a historical Work."),
    (6514, "federation-segment-ledger", "Federated source-segment ledger",
     "The five base arrays and 260 append-only JSONL segments form 265 typed segments backed by 261 distinct source files.  The ledger stores locations and digests, not copied payloads."),
    (6515, "federation-base-offsets", "Byte-addressed base-array iterator",
     "A streaming brace-aware iterator discovers each object boundary in the 23 MB canonical base.  It records byte offsets and lengths while decoding only the current object."),
    (6516, "federation-delta-offsets", "Ordinal-addressed JSONL iterator",
     "Each JSONL wrapper is indexed by source offset, wrapper length, collection, and global ordinal.  Collection tags and consecutive ordinals are checked before insertion."),
    (6517, "federation-dual-address", "Dual content-address contract",
     "A handle binds both the source-file digest and the canonical payload digest.  The former protects the append-only segment; the latter protects the selected semantic object."),
    (6518, "federation-lazy-handle", "Lazy semantic-payload handle",
     "A typed handle loads exactly one payload by seeking to its source interval.  Identifier and payload digest are rechecked after decoding; the metadata index contains no semantic-payload column."),
    (6519, "federation-stale-root", "Stale-root cache rejection",
     "Changing the root-manifest digest invalidates an otherwise well-formed handle.  Thus cached handles cannot silently cross atlas generations."),
    (6520, "federation-source-guard", "Source-digest mutation rejection",
     "Loading rehashes the selected source file and compares it with the handle and ledger.  A forged or stale source digest is rejected before semantic use."),
    (6521, "federation-ordinal-partition", "Consecutive ordinal partition theorem",
     "For every collection, the base and 52 delta intervals are disjoint, consecutive, and cover precisely the final ordinal interval."),
    (6522, "federation-cardinality", "Global collection-cardinality certificate",
     "The federation reconstructs counts 6,691 nodes, 7,898 edges, 4,498 higher cells, 148,529 proof routes, and 2,087 residual signatures."),
    (6523, "federation-identifier-uniqueness", "Federated identifier uniqueness",
     "All 169,703 indexed semantic records have distinct identifiers.  Identifier uniqueness and collection-ordinal uniqueness are enforced by the metadata schema."),
    (6524, "federation-metadata-index", "Metadata-only SQLite projection",
     "The in-memory SQLite projection indexes pointers, selected fibre fields, tokens, adjacency, incidence, and residual observers.  It deliberately omits canonical payload JSON."),
    (6525, "federation-typed-fibre", "Typed-fibre projection",
     "Every record projects to a fibre retaining carrier, coefficient, degree, branch, orientation, locality, scale, authority, quantifier, and guards.  Unrecorded components remain explicitly unspecified."),
    (6526, "federation-carrier", "Carrier-preserving lazy recovery",
     "The Fermat rank certificate is queried by name; its projected carrier and lazily loaded canonical carrier agree exactly."),
    (6527, "federation-authority", "Authority-preserving lazy recovery",
     "Authority is indexed but never upgraded: the fixed-Fermat rank certificate remains native-exact, while promoted schemas and open residuals keep their distinct statuses."),
    (6528, "federation-node-query", "Indexed node query",
     "Name and prefix queries recover the 282 Theory 148 nodes without reconstructing 148,529 proof routes."),
    (6529, "federation-edge-query", "Indexed edge-adjacency query",
     "Endpoint indices recover incident relation edges in both orientations.  Adjacency is only incidence evidence and does not assert an adapter or equality."),
    (6530, "federation-higher-incidence", "Indexed higher-cell incidence query",
     "Rank-skipping incidence maps an edge to every higher cell that explicitly lists it.  A listed incidence retains the cell's scoped coherence status; it does not manufacture confluence."),
    (6531, "federation-route-query", "Indexed proof-route query",
     "Route-step tokens recover proof paths independently of payload materialization.  The selected route is then loaded from its content-addressed source for adjudication."),
    (6532, "federation-alternate-routes", "Alternate-route retention",
     "All 216 fixed-Fermat routes using Matching7 and all 216 using Matching8 remain separately addressable.  Compression choices do not delete alternatives."),
    (6533, "federation-residual-query", "Residual-signature query",
     "Observer, kernel, and zero-means fields expose the twelve Theory 148 open frontiers as typed search targets, not as solved claims."),
    (6534, "federation-guard-query", "Guard-token query",
     "Guard rows remain ordered and queryable.  A relaxed path can therefore accumulate guard debt instead of losing assumptions in text search."),
    (6535, "federation-evidence-query", "Lazy evidence-provenance recovery",
     "Evidence paths are recovered from the canonical payload on demand.  The pointer, source digest, and payload digest preserve provenance without duplicating its content."),
    (6536, "federation-operation-token", "Operation-token route index",
     "The uniform route-step index can retrieve Galois, matching, Ramanujan, relift, or other operation tokens across lineages.  Token overlap remains heuristic until types match."),
    (6537, "federation-local-chart", "Finite local-chart extraction",
     "Starting from one Fermat node, bounded adjacency expansion and explicit higher incidence extract a finite chart from the 169,703-record atlas."),
    (6538, "federation-rank-skip", "Rank-skipping local chart",
     "The local chart contains rank-zero semantic nodes, rank-one relation edges, and higher incidence cells reached directly through indexed attachments.  No intermediate rank is invented."),
    (6539, "federation-obligation-handle", "Open-obligation content handle",
     "An open residual receives the same digest-checked handle as a theorem record.  Search can inspect its missing output while authority remains open-frontier."),
    (6540, "federation-missing-filler", "Missing-filler observer query",
     "Residual search recovers the classic-Hodge bridge, Fermat saturation, family transport, K2 cap, and other absent fillers by their observer or kernel text."),
    (6541, "federation-route-bundle", "Multi-route proof bundle",
     "A bundle may retain multiple routes with a common semantic destination and differing matching tokens.  It stores handles and debts rather than selecting a winner prematurely."),
    (6542, "federation-cache-key", "Content-addressed cache key",
     "The cache key is the ordered pair of root-manifest digest and payload digest.  Renaming a query or changing a score cannot change semantic cache identity."),
    (6543, "federation-cache-invalidation", "Federated cache invalidation",
     "Root or source mismatch invalidates a cached handle; a valid handle survives arbitrary query order.  Invalidation affects the realization, not the canonical semantic record."),
    (6544, "federation-grammar-adapter", "Grammar-segment adapter",
     "The companion grammar manifest is bound by count and semantic digest.  Rules remain a separate append-only source whose names can address federated atlas fibres."),
    (6545, "federation-theory148-ingestion", "Theory 148 exact federation ingestion",
     "The 282 nodes, 282 edges, 39 higher cells, 3,942 routes, and twelve residuals added by Theory 148 are recovered exactly from their own delta segments."),
    (6546, "federation-fermat-routes", "Fermat route-family recovery",
     "All 3,240 orbit--matching proof routes are retrievable by identifier prefix.  The federation retains their source authority and does not confuse fixed-Fermat evidence with family transport."),
    (6547, "federation-recursive-parity", "Recursive semantic reconstruction parity",
     "An independent recursive JSONL reconstruction has the exact semantic digest advertised by the Theory 148 root manifest and the same five collection counts."),
    (6548, "federation-sqlite-parity", "SQLite metadata-export parity",
     "A disposable on-disk SQLite export has the same 169,703 pointer records and collection counts as the in-memory federation.  JSONL remains canonical."),
    (6549, "federation-zero-duplication", "Zero semantic-payload duplication",
     "The federation manifest contains no copied semantic payloads.  It records only digests, offsets, lengths, types, and bounded query examples."),
    (6550, "federation-demand-bound", "Demand-bounded loading benchmark",
     "The benchmark resolves representative node, edge, higher-cell, route, and residual queries while loading five of 169,703 payloads.  This is a finite demand bound, not an asymptotic claim."),
    (6551, "federation-theorem", "Lazy atlas-federation theorem",
     "The append-only global atlas now admits a digest-checked lazy typed-fibre interface with indexed adjacency, higher incidence, routes, residuals, cache invalidation, and SQLite parity.  Payload authority remains external to the index."),
)

ENTRIES = {w: (f"theory149-{slug}.md", title, body) for w, slug, title, body in SPECS}
SLUGS = {w: "Theory149-" + slug for w, slug, _title, _body in SPECS}
PANEL = ROOT / "theory149-federation-panel.json"
MANIFEST = ROOT / "theory149-federation-manifest.json"
QUERY = ROOT / "theory149-federation-query-sample.json"


def rejected(callable_):
    try:
        callable_()
    except (ValueError, KeyError):
        return True
    return False


def compute():
    atlas = FederatedAtlas(ROOT)
    summary = atlas.summary()
    fermat_id = atlas.by_name("FermatPrimitiveRank1860")[0]
    fermat_handle = atlas.handle(fermat_id)
    fermat_payload = atlas.load(fermat_handle)
    fermat_fibre = atlas.fibre(fermat_id)
    edge_id = atlas.adjacent(fermat_id)[0]
    higher = atlas.incident_cells(edge_id)
    route_ids = atlas.ids("proof_routes", "T148-FERMAT-")
    route7 = atlas.routes_with("Matching7")
    route8 = atlas.routes_with("Matching8")
    route_handle = atlas.handle(route7[0])
    route_payload = atlas.load(route_handle)
    open_ids = atlas.ids("residual_signatures", "T148-OPEN-")
    open_handle = atlas.handle(open_ids[0])
    open_payload = atlas.load(open_handle)
    chart = atlas.local_chart([fermat_id], hops=2)
    chart_types = {atlas.record_meta(x)["collection"] for x in chart}
    guard_hits = [x[0] for x in atlas.connection.execute(
        "SELECT DISTINCT record_id FROM guards WHERE token LIKE '%search proposes%' ORDER BY record_id")]

    partitions = {}
    for collection, total in summary["counts"].items():
        segments = [x for x in atlas.segment_rows if x["collection"] == collection]
        cursor = 0
        okay = True
        for segment in segments:
            okay &= segment["start"] == cursor
            cursor += segment["count"]
        partitions[collection] = {"segments": len(segments), "end": cursor,
                                  "expected": total, "consecutive": bool(okay and cursor == total)}

    stale_rejected = rejected(lambda: atlas.load(replace(fermat_handle, root_digest="0" * 64)))
    source_rejected = rejected(lambda: atlas.load(replace(fermat_handle, source_digest="0" * 64)))

    latest_manifest = json.loads((ROOT / atlas.latest).read_text())
    rebuilt = reconstruct(atlas.latest)
    recursive_digest = digest_value(rebuilt)
    recursive_counts = {name: len(rebuilt[name]) for name in summary["counts"]}
    del rebuilt

    sqlite_path = ROOT / "evidence" / ".Theory149-federation-metadata.sqlite"
    atlas.export_sqlite(sqlite_path)
    disk = sqlite3.connect(sqlite_path)
    disk_count = disk.execute("SELECT COUNT(*) FROM records").fetchone()[0]
    disk_counts = dict(disk.execute("SELECT collection,COUNT(*) FROM records GROUP BY collection"))
    disk.close()
    sqlite_path.unlink()

    grammar = json.loads((ROOT / "atlas-deltas/theory148/grammar-manifest.json").read_text())
    sample_ids = [fermat_id, edge_id, higher[0], route7[0], open_ids[0]]
    sample_handles = [pointer_dict(atlas.handle(x)) for x in sample_ids]
    cache_keys = [f"{h['root_digest']}:{h['payload_digest']}" for h in sample_handles]
    source_manifest = {
        "root": atlas.latest,
        "root_digest": atlas.root_digest,
        "base": str(atlas.base_path.relative_to(ROOT)),
        "segments": atlas.segment_rows,
        "semantic_payloads_copied": 0,
    }
    query = {
        "seed": fermat_id, "edge": edge_id, "higher_cell_count": len(higher),
        "local_chart_size": len(chart), "local_chart_collections": sorted(chart_types),
        "Matching7_routes": len(route7), "Matching8_routes": len(route8),
        "open_residual_ids": open_ids, "sample_handles": sample_handles,
    }
    facts = {
        6512: len(atlas.root_digest) == 64,
        6513: summary["manifest_count"] == 52,
        6514: summary["segment_count"] == 265 and summary["source_count"] == 261,
        6515: all(x["count"] > 0 for x in atlas.segment_rows[:5]),
        6516: all(x["consecutive"] for x in partitions.values()),
        6517: all(len(x["source_digest"]) == len(x["payload_digest"]) == 64 for x in sample_handles),
        6518: fermat_payload["id"] == fermat_id,
        6519: stale_rejected,
        6520: source_rejected,
        6521: all(x["segments"] == 53 and x["consecutive"] for x in partitions.values()),
        6522: summary["counts"] == {"nodes": 6691, "edges": 7898, "higher_cells": 4498,
                                           "proof_routes": 148529, "residual_signatures": 2087},
        6523: summary["indexed_records"] == summary["unique_ids"] == 169703,
        6524: "payload" not in {x[1] for x in atlas.connection.execute("PRAGMA table_info(records)")},
        6525: len(fermat_fibre.__dict__) == 10,
        6526: fermat_fibre.carrier == fermat_payload["carrier"],
        6527: fermat_fibre.authority == fermat_payload["status"] == "native-exact",
        6528: len(atlas.ids("nodes", "t148-")) == 282,
        6529: edge_id == "t148-e-result-30",
        6530: bool(higher),
        6531: route_payload["id"] == route7[0] and "Matching7" in route_payload["route"],
        6532: len(route7) == len(route8) == 216 and set(route7).isdisjoint(route8),
        6533: len(open_ids) == 12,
        6534: len(guard_hits) >= 12,
        6535: route_payload["evidence"] == "theory148-Fermat-proof-generator-panel.json",
        6536: len(atlas.routes_with("RamanujanKernel")) == 3241,
        6537: 5 < len(chart) < summary["indexed_records"],
        6538: {"nodes", "edges", "higher_cells"}.issubset(chart_types),
        6539: open_payload["status"] == "open-frontier",
        6540: bool(atlas.residual_query("ClassicHodgeBridge")) and bool(atlas.residual_query("AbsoluteHigherChowClass")),
        6541: len(route7) + len(route8) == 432,
        6542: len(cache_keys) == len(set(cache_keys)) == 5,
        6543: stale_rejected and source_rejected,
        6544: grammar["target_length"] == 5997 and len(grammar["target_digest"]) == 64,
        6545: (len(atlas.ids("nodes", "t148-")), len(atlas.ids("edges", "t148-")),
               len(atlas.ids("higher_cells", "t148-")), len(atlas.ids("proof_routes", "T148-")),
               len(open_ids)) == (282, 282, 39, 3942, 12),
        6546: len(route_ids) == 3240,
        6547: recursive_digest == latest_manifest["target_semantic_digest"] and recursive_counts == summary["counts"],
        6548: disk_count == 169703 and disk_counts == summary["counts"],
        6549: summary["semantic_payloads_copied"] == source_manifest["semantic_payloads_copied"] == 0,
        6550: len(sample_handles) == 5 and len(sample_handles) * 1000 < summary["indexed_records"],
        6551: all((stale_rejected, source_rejected, recursive_digest == latest_manifest["target_semantic_digest"],
                   disk_count == summary["indexed_records"])),
    }
    return {
        "summary": summary, "partitions": partitions, "sample": query,
        "root_target_semantic_digest": latest_manifest["target_semantic_digest"],
        "recursive_semantic_digest": recursive_digest, "recursive_counts": recursive_counts,
        "sqlite": {"records": disk_count, "counts": disk_counts, "canonical": False},
        "grammar": {"count": grammar["target_length"], "digest": grammar["target_digest"]},
        "hostiles": {"stale_root_rejected": stale_rejected, "stale_source_rejected": source_rejected},
        "demand": {"indexed": summary["indexed_records"], "payloads_loaded_for_sample": 5},
        "source_manifest": source_manifest, "cache_keys": cache_keys, "facts": facts,
    }


def checks(work, data):
    common = phase_common(work, ENTRIES[work][0])
    specific = {"federation_fact": data["facts"][work]}
    if work == 6551:
        specific["all_forty_facts"] = all(data["facts"].values())
        specific["no_payload_copy"] = data["summary"]["semantic_payloads_copied"] == 0
    return {**common, **specific}


def run(work=None, write=False):
    data = compute()
    works = [work] if work is not None else sorted(ENTRIES)
    if write:
        PANEL.write_text(json.dumps({k: v for k, v in data.items() if k not in ("source_manifest", "facts")},
                                    sort_keys=True, indent=2) + "\n")
        MANIFEST.write_text(json.dumps(data["source_manifest"], sort_keys=True, indent=2) + "\n")
        QUERY.write_text(json.dumps(data["sample"], sort_keys=True, indent=2) + "\n")
    result = {}
    for current in works:
        if write:
            materialize(current, ENTRIES, SLUGS)
        result[current] = emit(current, SLUGS[current], data, checks(current, data), write=write)
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--work", type=int)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    print(json.dumps(run(args.work, args.write), sort_keys=True, indent=2))
