#!/usr/bin/env python3
"""Append-only Theory 252 atlas, grammar, coordinates, halo and benchmark."""
from __future__ import annotations

import copy
import hashlib
import json
import subprocess

from atlas_delta_adapter import canonical, digest_value
from theory111_closure import reconstruct_grammar
from theory154_atlas import fast_materialize
from theory237_publication import PublicationError, install, json_bytes
from theory241_common import ROOT, digest, file_digest, load, seal, valid_digest


PARENT_ATLAS = "atlas-deltas/theory251/atlas/manifest.json"
PARENT_GRAMMAR = "atlas-deltas/theory251/grammar-manifest.json"
PARENT_BENCHMARK = "benchmark-clients/manifest-v29.json"
PARENT_HALO = "halo-deltas/theory251/manifest.json"
COLLECTIONS = ("nodes", "edges", "higher_cells", "proof_routes", "residual_signatures")
GUARDS = [
    "finite Sp4(3) apartment-normalizer chain map is not a lattice boundary map",
    "coefficient, orientation, occurrence, action and native receiver are retained",
    "FilteredSPC Hensel client is finite Q[t]/t^A with simple rational root",
    "conditional Lean prefix kernel is not a formal general Hensel theorem",
    "metric descent criterion assumes fixed pushout and original-length retention of chart edges",
    "ETP histories do not inherit an additive grade from leading-term order",
    "search candidates and source proximity do not promote; automatic_promotions=0",
]


def work_manifest():
    rows = [{"work": n, "path": f"work-{n}.md", "sha256": file_digest(f"work-{n}.md")}
            for n in range(38349, 38359)]
    return seal({"schema": "Theory252-work-manifest-v1", "parent_last_work": 38348,
                 "work_range": [38349, 38358], "records": rows,
                 "automatic_promotions": 0})


def coordinates():
    parent = load("theory251-coordinate-delta.json")
    if not valid_digest(parent):
        raise PublicationError("parent coordinate digest invalid")
    data = [
        ("w33-normalizer", "FiniteEquivariantChainProfile",
         "N-stable W(3,3) finite incidence overlap over integral graph chains",
         [32, 8, 4, 8, 20, 24, 5, 3, 0],
         ["normalizer-order", "apartment-image-order", "pointwise-kernel-order",
          "orbit-apartments", "vertices", "edges", "H1-rank", "K-invariant-H1-rank",
          "N-invariant-H1-rank"], "integral graph chain / rational invariants",
         "receiver-local-exact", "theory252-w33-normalizer.json"),
        ("filtered-hensel", "FiniteFilteredQuotientProfile",
         "simple-root frozen-derivative lift in Q[t]/t^A",
         [8, 7, 1, 2, 3],
         ["maximum-tested-target-A", "maximum-depth-A-minus-1", "uniform-gain",
          "positive-polynomial-families", "hostile-families"], "Q finite jets",
         "finite-exact-plus-conditional-Lean", "theory252-filtered-hensel.md"),
        ("metric-shortcut", "NativeGraphMetricDescentProfile",
         "three unit-edge charts and five-vertex native union counterexample",
         [3, 5, 3, 2, 1],
         ["charts", "pushout-vertices", "chart-distance", "union-distance",
          "shortcut-residual"], "integer unit-edge metrics",
         "proved-scoped-and-exact-finite", "theory252-metric-descent.json"),
        ("etp-history", "ProofHistoryDescentGuardProfile",
         "native archived ETP routes and synthetic t-adic endpoint guard",
         [222, 256, 26, 3],
         ["native-fibres", "ordered-complete-paths", "multiroute-fibres",
          "synthetic-target-A"], "ETP routes / Z[t]/t^3 synthetic",
         "exact-synthetic-no-native-grade", "theory252-proof-fibre.json"),
    ]
    rows = []
    for slug, kind, carrier, values, axes, coefficient, authority, path in data:
        typed = {"carrier": carrier, "coefficient": coefficient,
                 "coordinate_type": kind, "values": values, "axes": axes}
        rows.append({"schema": "Theory252-coordinate-object-v1",
                     "id": "coord-t252-" + slug, "coordinate_type": kind,
                     "carrier": carrier, "values": values, "axes": axes,
                     "shape": [len(values)], "coefficient": coefficient,
                     "normalization": "literal named exact counts/distances",
                     "observer": kind, "authority": authority, "guards": GUARDS,
                     "symmetry": [],
                     "provenance": {"extractor": "Theory252TypedCoordinate/v1",
                                    "path": path, "source_sha256": file_digest(path)},
                     "raw_value_hash": digest(values), "shape_hash": digest([len(values)]),
                     "typed_value_hash": digest(typed),
                     "semantic_hash": digest({"typed": typed, "guards": GUARDS,
                                              "authority": authority})})
    raw = "".join(canonical(row) + "\n" for row in rows).encode("ascii")
    meta = seal({"schema": "Theory252-coordinate-delta-v1",
                 "parent_count": parent["target_count"],
                 "parent_delta": "theory251-coordinate-delta.jsonl",
                 "new_count": len(rows), "target_count": parent["target_count"] + len(rows),
                 "jsonl": "theory252-coordinate-delta.jsonl",
                 "jsonl_sha256": hashlib.sha256(raw).hexdigest(),
                 "records": rows, "automatic_promotions": 0})
    return rows, raw, meta


def grammar_bundle():
    parent = reconstruct_grammar(PARENT_GRAMMAR)
    specifications = [
        ("normalizer-stable-incidence-closure", ["FiniteBuildingApartment", "NormalizerAction"],
         "GuardedEquivariantChainComparison", "research-recipe",
         "close an addressed overlap under the full stabilizer, then test integral boundary/action squares",
         "the finite W(3,3) instance is exact; target lattice action still needed",
         "theory252-w33-normalizer.md"),
        ("finite-quotient-filtered-hensel", ["FiniteRationalJetQuotient", "SimpleRootData"],
         "FiniteResidualCertifiedLift", "guarded-instance",
         "solve degree zero and iterate a certified positive-gain return to target A",
         "simple root and quotient effectivity required; no general completion",
         "theory252-filtered-hensel.md"),
        ("history-quotient-return-stability", ["FilteredHistoryModule", "EndpointQuotient"],
         "GuardedDescentOrKernelResidual", "guarded-instance",
         "test whether the return preserves the endpoint-forgetting kernel modulo target",
         "native ETP proof return and grade remain unconstructed",
         "theory252-proof-fibre.md"),
        ("native-graph-metric-union-isometry", ["FiniteGraphChartFamily", "FixedVertexPushout"],
         "NativeIsometricGraphOrShortcutResidual", "guarded-theorem-schema",
         "compute the union graph and check every chart distance; retain shortened pair and path",
         "fixed identifications and original-length edge retention; no generic executor registered",
         "theory252-metric-descent.md"),
    ]
    rows = []
    for slug, inputs, output, capability, move, debt, evidence in specifications:
        rows.append({"id": f"P{len(parent)+len(rows)+1}",
                     "name": "Theory252Mechanism[" + slug + "]",
                     "family": slug, "capability": capability,
                     "arity": len(inputs), "input_sorts": inputs, "output_sort": output,
                     "guards": GUARDS, "lane": "theory252-reviewed-mechanism",
                     "status": "receiver-scoped-guarded-proposal",
                     "semantic_executable": False, "executor": None,
                     "executor_scope": "no arbitrary target theorem transport",
                     "move": {"kind": slug, "description": move},
                     "expansion": [move, "check named receiver and residual"],
                     "evidence": evidence, "residual": debt})
    raw = "".join(canonical({"ordinal": len(parent)+i, "payload": row}) + "\n"
                  for i, row in enumerate(rows)).encode("ascii")
    manifest = {"format_version": 2, "kind": "grammar-delta",
                "parent_manifest": PARENT_GRAMMAR,
                "parent_manifest_sha256": file_digest(PARENT_GRAMMAR),
                "parent_length": len(parent), "parent_target_digest": digest_value(parent),
                "delta_path": "atlas-deltas/theory252/grammar.jsonl",
                "delta_sha256": hashlib.sha256(raw).hexdigest(),
                "delta_length": len(rows), "target_length": len(parent)+len(rows),
                "target_digest": digest_value(parent+rows)}
    return rows, raw, manifest


def benchmark_bundle():
    parent = load(PARENT_BENCHMARK)
    if not valid_digest(parent):
        raise PublicationError("parent benchmark manifest invalid")
    packets, entries = {}, []
    for item in parent["clients"]:
        old = load(item["path"])
        if not valid_digest(old) or old["digest"] != item["digest"]:
            raise PublicationError("parent client digest mismatch")
        row = copy.deepcopy(old)
        row.pop("digest")
        lie = item["client_id"] == "discrete-lie"
        row.update({"schema": "BenchmarkClientSpec-v30", "spec_version": 30,
                    "previous_packet_digest": old["digest"]})
        row["campaign_state"] = {
            "campaign": "Theory252",
            "authority": ("exact finite full-normalizer integral chain comparison, not global lattice action"
                          if lie else "blind and conditioned no-change sentinel"),
            "bounded_advances": ([
                "N of order 32 acts on a 20-vertex, 24-edge W(3,3) overlap",
                "integral inclusion commutes with boundary and every N action; H1 rank 5",
                "pointwise apartment kernel still has nontrivial H1 action",
            ] if lie else ["Theory252 no-change sentinel; native hard inputs remain open"]),
            "conditioned_statuses": (["open-with-scoped-finite-chain-map"] +
                                     ["unchanged-open"] * (len(old["hard_obligations"])-1)
                                     if lie else ["unchanged-open"] * len(old["hard_obligations"])),
            "remaining_native_inputs": [ob["statement"] for ob in old["hard_obligations"]],
            "hard_discharges": [],
            "next_exact_input": ("named lattice-action complex/building chain comparison with stabilizers and panel coherence"
                                 if lie else old["campaign_state"]["next_exact_input"]),
        }
        row["version_pins"] = {**row.get("version_pins", {}),
                               "Theory252_W33_sha256": file_digest("theory252-w33-normalizer.json"),
                               "Theory252_conditioned_sha256": file_digest("theory252-conditioned-halo.md"),
                               "parent_v29_manifest_digest": parent["digest"],
                               "automatic_promotions": 0}
        row = seal(row)
        path = f"benchmark-clients/{item['client_id']}-v30.json"
        packets[path] = row
        entries.append({"client_id": item["client_id"], "path": path,
                        "digest": row["digest"], "spec_version": 30})
    manifest = seal({"schema": "BenchmarkClientManifest-v30", "registry_version": 30,
                     "previous_manifest_path": PARENT_BENCHMARK,
                     "previous_manifest_digest": parent["digest"],
                     "clients": entries, "policy": parent["policy"],
                     "hard_discharge_count": 0,
                     "scoped_completed_instance_count": parent.get("scoped_completed_instance_count", 0) + 1,
                     "automatic_promotions": 0})
    return packets, manifest


def fibre(authority, receiver):
    return {"carrier": "typed-complex", "coefficient": "retained", "grading": "retained",
            "orientation": "retained", "occurrence": "retained", "action": "retained",
            "filtration": "retained", "effectivity": "retained", "observer_family": "retained",
            "receiver": receiver, "source_version": "retained", "residual_family": "retained",
            "authority": authority, "registry_version": "Theory252-v1"}


def atlas_bundle(coords, coord_meta):
    parent = fast_materialize(PARENT_ATLAS)
    new = {name: [] for name in COLLECTIONS}
    nodes, edges, cells, routes, residuals = (new[name] for name in COLLECTIONS)
    nodes.append({"id": "t252-theory", "name": "Theory252 equivariant, filtered and metric descent",
                  "rank": 167, "lineage": "theory252", "status": "mixed-guarded",
                  "carrier": "theory252.md", "fiber": fibre("mixed-guarded", "theory")})
    edges.append({"id": "t252-e-parent", "source": "t251-theory", "target": "t252-theory",
                  "kind": "append-only-scoped-successor", "strength": "guarded",
                  "guards": GUARDS, "evidence": "theory252.md"})
    clients = [
        ("w33", "full-normalizer finite integral incidence comparison", "finite-exact",
         "theory252-w33-normalizer.md"),
        ("filtered", "quotient-effective simple-root FilteredSPC", "finite-exact-conditional-Lean",
         "theory252-filtered-hensel.md"),
        ("proof-fibre", "history quotient stability guard", "exact-synthetic-native-open",
         "theory252-proof-fibre.md"),
        ("metric", "native graph-metric descent separator", "proved-scoped-exact",
         "theory252-metric-descent.md"),
        ("search", "prospective Q3 probe and feedback", "proposal-plus-exact-probe",
         "theory252-search.md"),
        ("corpus", "read-only pinned primary-source intake", "source-scoped",
         "theory252-corpus.md"),
        ("policy", "verifier-constrained no-training receipt", "evaluated-no-update",
         "theory252-policy.json"),
        ("halo", "blind and conditioned four-client benchmark", "manual-advisory",
         "theory252-conditioned-halo.md"),
    ]
    for slug, title, authority, path in clients:
        ident = "t252-client-" + slug
        nodes.append({"id": ident, "name": title, "rank": 10,
                      "lineage": "theory252-client", "status": authority,
                      "carrier": path, "fiber": fibre(authority, slug)})
        edges.append({"id": "t252-e-client-" + slug, "source": ident,
                      "target": "t252-theory", "kind": "scoped-client-of-campaign",
                      "strength": authority, "guards": GUARDS, "evidence": path})
    for row in coords:
        slug = row["id"].removeprefix("coord-t252-")
        ident = "t252-coord-" + slug
        nodes.append({"id": ident, "name": row["coordinate_type"], "rank": 11,
                      "lineage": "theory252-coordinate", "status": row["authority"],
                      "carrier": row["provenance"]["path"],
                      "features": [row["semantic_hash"], row["coordinate_type"], row["carrier"]],
                      "fiber": fibre(row["authority"], "coordinate-" + slug)})
        edges.append({"id": "t252-e-coordinate-" + slug, "source": ident,
                      "target": "t252-theory", "kind": "typed-coordinate-of-campaign",
                      "strength": row["authority"], "guards": GUARDS,
                      "evidence": row["provenance"]["path"]})
    for slug, source, target, kind, evidence in [
        ("w33-prev", "t251-client-overlap", "t252-client-w33",
         "full-normalizer-finite-successor", "theory252-w33-normalizer.md"),
        ("filtered-prev", "t249-client-filtered", "t252-client-filtered",
         "explicit-finite-quotient-client", "theory252-filtered-hensel.md"),
        ("etp-prev", "t249-client-search", "t252-client-proof-fibre",
         "lossless-history-guard", "theory252-proof-fibre.md"),
        ("metric-search", "t252-client-search", "t252-client-metric",
         "proposal-to-independent-exact-probe", "theory252-search.md"),
    ]:
        edges.append({"id": "t252-e-" + slug, "source": source,
                      "target": target, "kind": kind,
                      "strength": "receiver-scoped", "guards": GUARDS,
                      "evidence": evidence})
    cells.extend([
        {"id": "t252-cell-finite-action", "name": "native action, chain incidence and kernel character",
         "rank": 31, "status": "finite-exact", "incidence": ["t252-client-w33", "t252-coord-w33-normalizer"],
         "fiber": fibre("finite-exact", "equivariant-chain")},
        {"id": "t252-cell-filtered-history", "name": "effective filtration versus history forgetting",
         "rank": 31, "status": "mixed-exact-open",
         "incidence": ["t252-client-filtered", "t252-client-proof-fibre",
                       "t252-coord-filtered-hensel", "t252-coord-etp-history"],
         "fiber": fibre("mixed-exact-open", "filtered-history")},
        {"id": "t252-cell-metric-feedback", "name": "prospective metric shortcut and guarded feedback",
         "rank": 31, "status": "exact-probe-plus-proposal",
         "incidence": ["t252-client-metric", "t252-client-search",
                       "t252-coord-metric-shortcut"],
         "fiber": fibre("exact-probe-plus-proposal", "metric-search")},
        {"id": "t252-cell-unified", "name": "guarded Theory252 campaign closure",
         "rank": 48, "status": "mixed-guarded",
         "incidence": ["t252-cell-finite-action", "t252-cell-filtered-history",
                       "t252-cell-metric-feedback", "t252-client-halo"],
         "fiber": fibre("mixed-guarded", "unified")},
    ])
    for slug, title, status, evidence in [
        ("W33", "full normalizer orbit and integral equivariant inclusion", "finite-exact",
         "theory252-w33-normalizer.md"),
        ("FILTERED", "explicit rational finite quotient and conditional Lean prefix kernel",
         "finite-exact-conditional-formal", "theory252-filtered-hensel.md"),
        ("HISTORY", "two ordered histories need return-kernel stability to descend",
         "exact-synthetic-native-open", "theory252-proof-fibre.md"),
        ("METRIC", "union-isometry criterion and five-vertex shortcut witness",
         "proved-scoped", "theory252-metric-descent.md"),
        ("SEARCH", "frozen Q3 arms, exact probe and typed feedback; no autonomous origin",
         "proposal-plus-exact-probe", "theory252-search.md"),
    ]:
        routes.append({"id": "T252-ROUTE-" + slug,
                       "role": "retained-proof-or-research-route", "status": status,
                       "evidence": evidence, "route": [title], "authority": status,
                       "residual": GUARDS})
    debts = [
        "transfer finite normalizer chain comparison to a named lattice action with stabilizers",
        "construct measurable boundary map and panel-overlap building globalization",
        "formalize concrete truncated polynomial Hensel gain and inverse-limit transport",
        "construct native path-sensitive ETP grade, quotient and kernel-stable return",
        "challenge graph union-isometry guard on nontrivial overlaps and richer metric charts",
        "reduce generic guard-token retrieval false positives and measure human cost",
    ]
    for i, debt in enumerate(debts, 1):
        residuals.append({"id": f"T252-RESIDUAL-{i:02d}",
                          "carrier": "t252-theory", "observer": "named successor debt",
                          "kernel": debt,
                          "zero_means": "receiver-local discharge of named input",
                          "status": "open", "guards": GUARDS,
                          "fiber": fibre("standing-open", "successor")})
    overlay = copy.deepcopy(load(PARENT_ATLAS)["top_level_overlay"])
    overlay.update({"format_version": 2,
                    "identifier": "Coh_poly/Theory252-equivariant-filtered-metric/v1",
                    "parent": PARENT_ATLAS, "work": 38358,
                    "grammar": "atlas-deltas/theory252/grammar-manifest.json",
                    "halo": "halo-deltas/theory252/manifest.json",
                    "benchmark_registry": "benchmark-clients/manifest-v30.json",
                    "coordinate_registry": {"parent_count": coord_meta["parent_count"],
                                            "delta": coord_meta["jsonl"],
                                            "count": coord_meta["target_count"]},
                    "global_counts": {name: len(parent[name])+len(new[name])
                                      for name in COLLECTIONS},
                    "new_counts": {name: len(new[name]) for name in COLLECTIONS},
                    "global_frontiers": list(parent.get("global_frontiers", [])) +
                                        [row["id"] for row in residuals],
                    "aggregate_theorem": "scoped full-normalizer finite chain inclusion, effective Hensel quotient, and metric descent separator",
                    "authority": "receiver-local exact/proved and conditional formal; no standing hard discharge"})
    target = dict(overlay)
    target.update({name: parent[name]+new[name] for name in COLLECTIONS})
    raw, deltas, collections = {}, {}, {}
    for name in COLLECTIONS:
        start = len(parent[name])
        data = "".join(canonical({"collection": name, "ordinal": start+i,
                                  "payload": row}) + "\n"
                       for i, row in enumerate(new[name])).encode("ascii")
        raw[name] = data
        deltas[name] = {"path": f"atlas-deltas/theory252/atlas/{name}.jsonl",
                        "file_sha256": hashlib.sha256(data).hexdigest(),
                        "record_count": len(new[name])}
        collections[name] = {"parent_length": start, "delta_length": len(new[name]),
                             "target_length": start+len(new[name]),
                             "target_collection_digest": digest_value(parent[name]+new[name])}
    manifest = {"format_version": 2, "parent_manifest": PARENT_ATLAS,
                "parent_manifest_sha256": file_digest(PARENT_ATLAS),
                "parent_semantic_digest": digest_value(parent),
                "collections": collections, "deltas": deltas,
                "top_level_overlay": overlay,
                "target_semantic_digest": digest_value(target)}
    parent_ids = {row["id"] for row in parent["nodes"]}
    node_ids = parent_ids | {row["id"] for row in nodes}
    cell_ids = {row["id"] for row in parent["higher_cells"] + cells}
    if any(row["source"] not in node_ids or row["target"] not in node_ids for row in edges):
        raise PublicationError("bad atlas edge endpoint")
    if any(any(x not in node_ids | cell_ids for x in row["incidence"]) for row in cells):
        raise PublicationError("bad higher-cell incidence")
    for name in COLLECTIONS:
        ids = {row["id"] for row in parent[name]}
        new_ids = [row["id"] for row in new[name]]
        if len(new_ids) != len(set(new_ids)) or ids.intersection(new_ids):
            raise PublicationError("atlas ID collision " + name)
    return target, raw, manifest


def halo_manifest():
    paths = ["theory252-blind-halo.md", "theory252-corpus.md",
             "theory252-w33-normalizer.md", "theory252-filtered-hensel.md",
             "theory252-proof-fibre.md", "theory252-search.md",
             "theory252-metric-descent.md", "theory252-conditioned-halo.md",
             "theory252-policy.md", "theory252-independent-review.md"]
    packets = [{"path": path, "sha256": file_digest(path)} for path in paths]
    return seal({"schema": "Theory252-halo-delta-manifest-v1",
                 "campaign": "Theory252", "parent_manifest": PARENT_HALO,
                 "parent_manifest_sha256": file_digest(PARENT_HALO),
                 "blind_input_manifest": PARENT_BENCHMARK,
                 "published_registry_manifest": "benchmark-clients/manifest-v30.json",
                 "blind_isolation": "fresh v29 blind sentinel before frontier, corpus and prospective Q3",
                 "packet_count": len(packets), "packets": packets,
                 "automatic_promotions": 0})


def build(write=False):
    work = work_manifest()
    coords, coord_raw, coord_meta = coordinates()
    grammar_rows, grammar_raw, grammar = grammar_bundle()
    packets, benchmark = benchmark_bundle()
    target, atlas_raw, atlas = atlas_bundle(coords, coord_meta)
    halo = halo_manifest()
    source_packets = [load(name) for name in [
        "theory252-w33-normalizer.json", "theory252-proof-fibre.json",
        "theory252-search-first.json", "theory252-search-feedback.json",
        "theory252-metric-descent.json", "theory252-policy.json"]]
    checks = {
        "ten_work_records": len(work["records"]) == 10,
        "evidence_digests": all(valid_digest(row) for row in source_packets +
                                [work, coord_meta, benchmark, halo]),
        "exact_normalizer_chain": load("theory252-w33-normalizer.json")["exact"]["checks"]["inclusion_equivariant_all_N"],
        "filtered_no_model_update": not load("theory252-policy.json")["policy_model_update"],
        "prospective_shortcut": bool(load("theory252-metric-descent.json")["exact"]["shortened_pairs"]),
        "all_standing_gates_open": sum(len(p["hard_obligations"]) for p in packets.values()) == 15 and
                                   all(o["status"] == "open" for p in packets.values()
                                       for o in p["hard_obligations"]),
        "four_guarded_grammar_rules": len(grammar_rows) == 4 and
                                      all(not r["semantic_executable"] for r in grammar_rows),
        "grammar_target_exact": digest_value(reconstruct_grammar(PARENT_GRAMMAR)+grammar_rows) == grammar["target_digest"],
        "atlas_target_exact": digest_value(target) == atlas["target_semantic_digest"],
        "zero_automatic_promotions": all(x["automatic_promotions"] == 0 for x in
                                         source_packets + [work, coord_meta, benchmark, halo]),
    }
    closure = seal({"schema": "Theory252-publication-closure-v1", "checks": checks,
                    "check_count": len(checks), "passed": sum(checks.values()),
                    "failures": sum(not x for x in checks.values()),
                    "work_manifest_digest": work["digest"],
                    "halo_manifest_digest": halo["digest"],
                    "benchmark_manifest_digest": benchmark["digest"],
                    "grammar_target_digest": grammar["target_digest"],
                    "atlas_target_digest": atlas["target_semantic_digest"],
                    "coordinate_delta_digest": coord_meta["digest"],
                    "historical_work_replays": 0, "automatic_promotions": 0})
    if closure["failures"]:
        raise PublicationError("closure failures " + str([k for k, v in checks.items() if not v]))
    outputs = {
        ROOT / "theory252-work-manifest.json": json_bytes(work),
        ROOT / "theory252-coordinate-delta.json": json_bytes(coord_meta),
        ROOT / "theory252-coordinate-delta.jsonl": coord_raw,
        ROOT / "theory252-closure-panel.json": json_bytes(closure),
        ROOT / "atlas-deltas/theory252/grammar.jsonl": grammar_raw,
        ROOT / "atlas-deltas/theory252/grammar-manifest.json": json_bytes(grammar),
        ROOT / "atlas-deltas/theory252/atlas/manifest.json": json_bytes(atlas),
        ROOT / "halo-deltas/theory252/manifest.json": json_bytes(halo),
        ROOT / "benchmark-clients/manifest-v30.json": json_bytes(benchmark),
        ROOT / "benchmark-clients/manifest.json": json_bytes(benchmark),
    }
    for path, packet in packets.items():
        outputs[ROOT / path] = json_bytes(packet)
    for name, raw in atlas_raw.items():
        outputs[ROOT / f"atlas-deltas/theory252/atlas/{name}.jsonl"] = raw
    if write:
        # A skeptical-review correction may revise this campaign's *draft*
        # outputs before the closure commit. Refuse to overwrite any file
        # already in git's index; only the established mutable latest pointer
        # and exact untracked draft paths may be regenerated.
        mutable = {"benchmark-clients/manifest.json"}
        for path in outputs:
            relative = str(path.relative_to(ROOT))
            indexed = subprocess.run(
                ["git", "ls-files", "--error-unmatch", relative],
                cwd=ROOT, capture_output=True, check=False).returncode == 0
            if not indexed:
                mutable.add(relative)
        install(outputs, mutable=mutable)
        if digest_value(reconstruct_grammar("atlas-deltas/theory252/grammar-manifest.json")) != grammar["target_digest"]:
            raise PublicationError("installed grammar reconstruction failed")
        if digest_value(fast_materialize("atlas-deltas/theory252/atlas/manifest.json")) != atlas["target_semantic_digest"]:
            raise PublicationError("installed atlas reconstruction failed")
    return closure


if __name__ == "__main__":
    import argparse
    p = argparse.ArgumentParser()
    p.add_argument("--write", action="store_true")
    args = p.parse_args()
    row = build(args.write)
    print(json.dumps({"checks": row["check_count"], "failures": row["failures"],
                      "atlas_target": row["atlas_target_digest"]}, indent=2))
