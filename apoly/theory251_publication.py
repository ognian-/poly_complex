#!/usr/bin/env python3
"""Publish the guarded Theory251 search baseline as append-only atlas deltas."""
from __future__ import annotations

import copy
import hashlib
import json

from atlas_delta_adapter import canonical, digest_value
from theory111_closure import reconstruct_grammar
from theory154_atlas import fast_materialize
from theory237_publication import PublicationError, install, json_bytes
from theory241_common import ROOT, digest, file_digest, load, seal, valid_digest


PARENT_ATLAS = "atlas-deltas/theory250/atlas/manifest.json"
PARENT_GRAMMAR = "atlas-deltas/theory250/grammar-manifest.json"
PARENT_BENCHMARK = "benchmark-clients/manifest-v28.json"
PARENT_HALO = "halo-deltas/theory250/manifest.json"
COLLECTIONS = ("nodes", "edges", "higher_cells", "proof_routes", "residual_signatures")
GUARDS = [
    "search proposal is not mathematical promotion; automatic_promotions=0",
    "guard, coefficient, object, orientation and native-realization debt remain explicit",
    "the W(3,3) overlap theorem is finite and manually constructed, not search-originated",
    "weighted blowdown nilpotence is a named local chart calculation, not a general theorem",
    "equal source access and caps did not produce equal actual human or machine spend",
]


def sealed(value):
    return seal(value)


def work_manifest():
    rows = [{"work": n, "path": f"work-{n}.md", "sha256": file_digest(f"work-{n}.md")}
            for n in range(38341, 38349)]
    return sealed({"schema": "Theory251-work-manifest-v1", "parent_last_work": 38340,
                   "work_range": [38341, 38348], "records": rows,
                   "automatic_promotions": 0})


def coordinate_bundle():
    parent = load("theory250-coordinate-delta.json")
    if not valid_digest(parent):
        raise PublicationError("invalid parent coordinate delta")
    data = [
        ("coord-t251-contract-families", "TechniqueContractFamilyProfile",
         "reviewed cross-lineage mechanism library, pre-probe v1 to post-probe v2",
         [29, 30, 25, 26], ["v1-contracts", "v2-contracts", "v1-families", "v2-families"],
         "source-reviewed-proposal-only", "theory251-techniques-v2.json", "integer counts"),
        ("coord-t251-w33-overlap", "FiniteEquivariantOverlapHomologyProfile",
         "canonical first k-stable W(3,3) apartment overlap X=A union A' union kA'",
         [14, 16, 1, 3, 1], ["vertices", "edges", "components", "H1-rank", "rank-k-minus-I-on-H1"],
         "receiver-local-finite-exact", "theory251-w33-kernel-slice.json", "integral graph chains"),
        ("coord-t251-weighted-fibre", "LocalWeightedBlowdownNilpotenceProfile",
         "named (2,3) weighted chart with fibre I and exceptional J",
         [2, 3, 3], ["weight-u", "weight-v", "least-n-with-(J/I)^n=0"],
         "receiver-local-exact-on-named-chart", "theory251-weighted-fold.md", "graded Q algebra"),
        ("coord-t251-prospective-search", "ControlledProspectiveSearchProfile",
         "three frozen cross-lineage questions under A/B/C and one probe-feedback D round",
         [3, 7, 0, 15], ["questions", "unique-review-cards", "first-origin-search-families", "open-hard-gates"],
         "measured-proposal-visibility-no-efficacy-claim", "theory251-evaluation.json", "integer counts"),
    ]
    rows = []
    for identifier, kind, carrier, values, axes, authority, evidence, coefficient in data:
        typed = {"carrier": carrier, "coefficient": coefficient,
                 "coordinate_type": kind, "values": values, "axes": axes}
        rows.append({"schema": "Theory251-coordinate-object-v1", "id": identifier,
                     "coordinate_type": kind, "carrier": carrier, "values": values,
                     "axes": axes, "shape": [len(values)], "coefficient": coefficient,
                     "normalization": "literal exact counts or stated nilpotence index",
                     "observer": kind, "authority": authority, "guards": GUARDS,
                     "symmetry": [],
                     "provenance": {"extractor": "Theory251TypedCoordinate/v1",
                                    "path": evidence, "source_sha256": file_digest(evidence)},
                     "raw_value_hash": digest(values), "shape_hash": digest([len(values)]),
                     "typed_value_hash": digest(typed),
                     "semantic_hash": digest({"typed": typed, "guards": GUARDS,
                                              "authority": authority})})
    raw = "".join(canonical(row) + "\n" for row in rows).encode("ascii")
    meta = sealed({"schema": "Theory251-coordinate-delta-v1",
                   "parent_count": parent["target_count"],
                   "parent_delta": "theory250-coordinate-delta.jsonl",
                   "new_count": len(rows), "target_count": parent["target_count"] + len(rows),
                   "jsonl": "theory251-coordinate-delta.jsonl",
                   "jsonl_sha256": hashlib.sha256(raw).hexdigest(), "records": rows,
                   "automatic_promotions": 0})
    return rows, raw, meta


def grammar_bundle(library):
    parent = reconstruct_grammar(PARENT_GRAMMAR)
    wanted = {"fold.nilpotent-fibre-residual.v1", "equivariance.pointwise-kernel-overlap.v1"}
    contracts = [row for row in library["contracts"] if row["id"] in wanted]
    if {row["id"] for row in contracts} != wanted:
        raise PublicationError("missing Theory251 mechanism contract")
    rows = []
    for row in contracts:
        rows.append({"name": "Theory251Technique[" + row["id"] + "]",
                     "id": f"P{len(parent)+len(rows)+1}", "contract_id": row["id"],
                     "family": row["family"], "capability": row["capability"],
                     "arity": len(row["roles"]), "input_sorts": [
                         "Role[" + spec["category"] + "]" for spec in row["roles"].values()],
                     "output_sort": "GuardedResearchQuestion", "role_bindings": row["roles"],
                     "relations": row["relations"], "guards": GUARDS + row["required_guards"],
                     "lane": "theory251-reviewed-technique-contract",
                     "status": "post-probe-source-reviewed-proposal-only",
                     "semantic_executable": False, "executor": None,
                     "executor_scope": "no target theorem transport; named exact instance is evidence only",
                     "move": row["move"], "preserves": row["preserves"],
                     "forgets": row["forgets"], "expansion": row["expansion"],
                     "source": row["source"], "evidence": "theory251-techniques-v2.json",
                     "residual": row["move"]["comparison_debt"]})
    raw = "".join(canonical({"ordinal": len(parent)+i, "payload": row}) + "\n"
                  for i, row in enumerate(rows)).encode("ascii")
    manifest = {"format_version": 2, "kind": "grammar-delta",
                "parent_manifest": PARENT_GRAMMAR,
                "parent_manifest_sha256": file_digest(PARENT_GRAMMAR),
                "parent_length": len(parent), "parent_target_digest": digest_value(parent),
                "delta_path": "atlas-deltas/theory251/grammar.jsonl",
                "delta_sha256": hashlib.sha256(raw).hexdigest(),
                "delta_length": len(rows), "target_length": len(parent)+len(rows),
                "target_digest": digest_value(parent+rows)}
    return rows, raw, manifest


def benchmark_bundle():
    parent = load(PARENT_BENCHMARK)
    if not valid_digest(parent):
        raise PublicationError("invalid parent benchmark manifest")
    packets, entries = {}, []
    for item in parent["clients"]:
        old = load(item["path"])
        if not valid_digest(old) or old["digest"] != item["digest"]:
            raise PublicationError("invalid parent benchmark client")
        row = copy.deepcopy(old)
        row.pop("digest")
        lie = item["client_id"] == "discrete-lie"
        row.update({"schema": "BenchmarkClientSpec-v29", "spec_version": 29,
                    "previous_packet_digest": old["digest"]})
        row["campaign_state"] = {
            "campaign": "Theory251",
            "authority": ("exact finite W(3,3) kernel-overlap witness; no global rigidity"
                          if lie else "blind and conditioned no-change sentinel"),
            "bounded_advances": ([
                "canonical k-stable overlap has 14 vertices, 16 edges, H1 rank 3 and rank(k-I)=1",
                "one-apartment pointwise kernel does not imply trivial action on every overlap",
            ] if lie else ["Theory251 no-change sentinel; hard inputs remain open"]),
            "conditioned_statuses": ["open-with-finite-overlap-witness" if lie else "unchanged-open"
                                     for _ in old["hard_obligations"]],
            "remaining_native_inputs": [ob["statement"] for ob in old["hard_obligations"]],
            "hard_discharges": [],
            "next_exact_input": ("extend from one k-stable overlap to an action-compatible chain comparison"
                                 if lie else old["campaign_state"]["next_exact_input"]),
        }
        row["version_pins"] = {**row.get("version_pins", {}),
                               "Theory251_evaluation_digest": load("theory251-evaluation.json")["digest"],
                               "Theory251_overlap_digest": load("theory251-w33-kernel-slice.json")["digest"],
                               "Theory251_library_v2_digest": load("theory251-techniques-v2.json")["digest"],
                               "parent_v28_manifest_digest": parent["digest"],
                               "automatic_promotions": 0}
        row = sealed(row)
        path = f"benchmark-clients/{item['client_id']}-v29.json"
        packets[path] = row
        entries.append({"client_id": item["client_id"], "path": path,
                        "digest": row["digest"], "spec_version": 29})
    manifest = sealed({"schema": "BenchmarkClientManifest-v29", "registry_version": 29,
                       "previous_manifest_path": PARENT_BENCHMARK,
                       "previous_manifest_digest": parent["digest"], "clients": entries,
                       "policy": parent["policy"], "hard_discharge_count": 0,
                       "scoped_completed_instance_count": parent.get("scoped_completed_instance_count", 0),
                       "automatic_promotions": 0})
    return packets, manifest


def fibre(authority, receiver):
    return {"carrier": "typed-complex", "coefficient": "retained", "grading": "retained",
            "orientation": "retained", "occurrence": "retained", "action": "retained",
            "filtration": "retained", "effectivity": "retained", "observer_family": "retained",
            "receiver": receiver, "source_version": "retained", "residual_family": "retained",
            "authority": authority, "registry_version": "Theory251-v1"}


def atlas_bundle(coords, coord_meta, grammar, benchmark):
    parent = fast_materialize(PARENT_ATLAS)
    new = {name: [] for name in COLLECTIONS}
    nodes, edges, cells, routes, residuals = (new[name] for name in COLLECTIONS)
    nodes.append({"id": "t251-theory", "name": "Theory251 guarded mechanism search baseline",
                  "rank": 166, "lineage": "theory251", "status": "mixed-guarded",
                  "carrier": "theory251.md", "fiber": fibre("mixed-guarded", "theory")})
    edges.append({"id": "t251-e-parent", "source": "t250-theory", "target": "t251-theory",
                  "kind": "append-only-scoped-successor", "strength": "guarded", "guards": GUARDS,
                  "evidence": "theory251.md"})
    client_rows = [
        ("search", "controlled search and review", "proposal-only", "theory251-evaluation.json"),
        ("overlap", "finite W(3,3) kernel overlap", "finite-exact", "theory251-w33-kernel-overlap.md"),
        ("weighted", "weighted blowdown fibre residual", "local-exact", "theory251-weighted-fold.md"),
        ("source", "multiple mechanisms per source", "source-scoped", "theory251-source-handoff-receipt.json"),
        ("policy", "verifier-constrained no-training receipt", "evaluated-no-update", "theory251-policy.json"),
        ("halo", "four-client benchmark halo", "manual-advisory", "theory251-conditioned-halo.md"),
    ]
    for slug, title, authority, evidence in client_rows:
        ident = "t251-client-" + slug
        nodes.append({"id": ident, "name": title, "rank": 10, "lineage": "theory251-client",
                      "status": authority, "carrier": evidence, "fiber": fibre(authority, slug)})
        edges.append({"id": "t251-e-client-" + slug, "source": ident,
                      "target": "t251-theory", "kind": "scoped-client-of-campaign",
                      "strength": authority, "guards": GUARDS, "evidence": evidence})
    for row in coords:
        slug = row["id"].removeprefix("coord-t251-")
        ident = "t251-coord-" + slug
        nodes.append({"id": ident, "name": row["coordinate_type"], "rank": 11,
                      "lineage": "theory251-coordinate", "status": row["authority"],
                      "carrier": row["provenance"]["path"],
                      "features": [row["semantic_hash"], row["coordinate_type"], row["carrier"]],
                      "fiber": fibre(row["authority"], "coordinate-"+slug)})
        edges.append({"id": "t251-e-coordinate-"+slug, "source": ident,
                      "target": "t251-theory", "kind": "typed-coordinate-of-campaign",
                      "strength": row["authority"], "guards": GUARDS,
                      "evidence": row["provenance"]["path"]})
    for suffix, title, evidence in [
        ("weighted-fibre", "retain nilpotent weighted fold fibre", "theory251-weighted-fold.md"),
        ("kernel-overlap", "test pointwise isotropy on a k-stable overlap", "theory251-w33-kernel-overlap.md"),
    ]:
        ident = "t251-tech-" + suffix
        nodes.append({"id": ident, "name": title, "rank": 12,
                      "lineage": "theory251-technique-contract", "status": "research-recipe-only",
                      "carrier": "theory251-techniques-v2.json", "fiber": fibre("proposal-only", suffix)})
        edges.append({"id": "t251-e-tech-"+suffix, "source": ident,
                      "target": "t251-theory", "kind": "post-probe-technique-proposal",
                      "strength": "proposal-only", "guards": GUARDS, "evidence": evidence})
    for parent_id in ("t227-client-building-overlap", "t227-coordinate-buildinghomologyranks"):
        edges.append({"id": "t251-e-w33-source-"+parent_id,
                      "source": parent_id, "target": "t251-tech-kernel-overlap",
                      "kind": "source-mechanism-anchor-not-theorem-transfer",
                      "strength": "source-scoped", "guards": GUARDS,
                      "evidence": "theory251-w33-kernel-overlap.md"})
    cells.append({"id": "t251-cell-controlled-search", "name": "frozen proposal, independent review and typed feedback",
                  "rank": 31, "status": "proposal-only-no-efficacy-claim",
                  "incidence": ["t251-client-search", "t251-client-source", "t251-client-policy",
                                "t251-coord-prospective-search"],
                  "fiber": fibre("proposal-only", "controlled-search")})
    cells.append({"id": "t251-cell-exact-probes", "name": "separate exact local receivers",
                  "rank": 31, "status": "local-exact-not-global",
                  "incidence": ["t251-client-overlap", "t251-client-weighted",
                                "t251-coord-w33-overlap", "t251-coord-weighted-fibre"],
                  "fiber": fibre("local-exact", "probe")})
    cells.append({"id": "t251-cell-unified", "name": "guarded Theory251 campaign closure",
                  "rank": 47, "status": "mixed-guarded", "incidence": [
                      "t251-cell-controlled-search", "t251-cell-exact-probes", "t251-client-halo"],
                  "fiber": fibre("mixed-guarded", "unified")})
    for slug, title, authority, evidence in [
        ("SEARCH", "three prospective cases, seven unique cards, zero first-origin search families",
         "measured-not-matched-cost", "theory251-evaluation.json"),
        ("W33", "first canonical k-stable overlap has H1 rank three and nontrivial kernel action",
         "finite-exact-manual", "theory251-w33-kernel-overlap.md"),
        ("WEIGHTED", "same reduced support hides nilpotent weighted fibre residual",
         "local-exact", "theory251-weighted-fold.md"),
        ("SOURCE", "one source yields separately typed mechanisms with subject-checked anchors",
         "source-scoped", "theory251-corpus.md"),
    ]:
        routes.append({"id": "T251-ROUTE-"+slug, "role": "retained-proof-or-research-route",
                       "status": authority, "evidence": evidence, "route": [title],
                       "authority": authority, "residual": GUARDS})
    for i, debt in enumerate([
        "construct a condensed base-change square for B and certify both arrows",
        "extend finite W(3,3) overlap action to a full action-compatible chain comparison",
        "find any new Work2 native generator before claiming a native filler",
        "perform equal-actual-effort multi-case search evaluation; first-origin yield remains unshown",
    ], 1):
        residuals.append({"id": f"T251-RESIDUAL-{i:02d}", "carrier": "t251-theory",
                          "observer": "named successor debt", "kernel": debt,
                          "zero_means": "receiver-local discharge of the named input",
                          "status": "open", "guards": GUARDS,
                          "fiber": fibre("standing-open", "successor")})
    overlay = copy.deepcopy(load(PARENT_ATLAS)["top_level_overlay"])
    overlay.update({"format_version": 2,
                    "identifier": "Coh_poly/Theory251-guarded-search-baseline/v1",
                    "parent": PARENT_ATLAS, "work": 38348,
                    "grammar": "atlas-deltas/theory251/grammar-manifest.json",
                    "halo": "halo-deltas/theory251/manifest.json",
                    "benchmark_registry": "benchmark-clients/manifest-v29.json",
                    "coordinate_registry": {"parent_count": coord_meta["parent_count"],
                                            "delta": coord_meta["jsonl"],
                                            "count": coord_meta["target_count"]},
                    "global_counts": {name: len(parent[name])+len(new[name]) for name in COLLECTIONS},
                    "new_counts": {name: len(new[name]) for name in COLLECTIONS},
                    "global_frontiers": list(parent.get("global_frontiers", [])) +
                                        [row["id"] for row in residuals],
                    "aggregate_theorem": "finite W(3,3) overlap and weighted-fibre local residuals, with no search-originated theorem",
                    "authority": "two scoped exact local probes; controlled search baseline, no benchmark hard discharge"})
    target = dict(overlay)
    target.update({name: parent[name]+new[name] for name in COLLECTIONS})
    raw, deltas, collections = {}, {}, {}
    for name in COLLECTIONS:
        start = len(parent[name])
        data = "".join(canonical({"collection": name, "ordinal": start+i,
                                  "payload": row}) + "\n"
                       for i, row in enumerate(new[name])).encode("ascii")
        raw[name] = data
        deltas[name] = {"path": f"atlas-deltas/theory251/atlas/{name}.jsonl",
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
        raise PublicationError("bad edge endpoint")
    if any(any(x not in node_ids | cell_ids for x in row["incidence"]) for row in cells):
        raise PublicationError("bad cell incidence")
    for name in COLLECTIONS:
        ids = {row["id"] for row in parent[name]}
        new_ids = [row["id"] for row in new[name]]
        if len(new_ids) != len(set(new_ids)) or ids.intersection(new_ids):
            raise PublicationError("atlas ID collision: " + name)
    return target, raw, manifest


def halo_manifest():
    paths = ["theory251-blind-halo.md", "theory251-corpus.md",
             "theory251-controlled-review.json", "theory251-evaluation.json",
             "theory251-w33-kernel-overlap.md", "theory251-weighted-fold.md",
             "theory251-conditioned-halo.md", "theory251-policy.md"]
    packets = [{"path": path, "sha256": file_digest(path)} for path in paths]
    return sealed({"schema": "Theory251-halo-delta-manifest-v1", "campaign": "Theory251",
                   "parent_manifest": PARENT_HALO,
                   "parent_manifest_sha256": file_digest(PARENT_HALO),
                   "blind_input_manifest": PARENT_BENCHMARK,
                   "published_registry_manifest": "benchmark-clients/manifest-v29.json",
                   "blind_isolation": "fresh four-client blind sentinel before source and prospective arm results",
                   "packet_count": len(packets), "packets": packets,
                   "automatic_promotions": 0})


def build(write=False):
    library = load("theory251-techniques-v2.json")
    review = load("theory251-controlled-review.json")
    evaluation = load("theory251-evaluation.json")
    overlap = load("theory251-w33-kernel-slice.json")
    weighted = load("theory251-weighted-calibration.json")
    policy = load("theory251-policy.json")
    work = work_manifest()
    coords, coord_raw, coord_meta = coordinate_bundle()
    grammar_rows, grammar_raw, grammar = grammar_bundle(library)
    packets, benchmark = benchmark_bundle()
    target, atlas_raw, atlas = atlas_bundle(coords, coord_meta, grammar, benchmark)
    halo = halo_manifest()
    checks = {
        "eight_work_records": len(work["records"]) == 8,
        "validated_evidence": all(valid_digest(x) for x in (library, review, evaluation, overlap,
                                                               weighted, policy, work, coord_meta, benchmark, halo)),
        "library_thirty_and_two_new_contracts": len(library["contracts"]) == 30 and len(grammar_rows) == 2,
        "all_hard_gates_open": sum(len(p["hard_obligations"]) for p in packets.values()) == 15 and
                               all(x["status"] == "open" for p in packets.values() for x in p["hard_obligations"]),
        "no_search_originated_theorem": evaluation["aggregate_efficacy_claim_allowed"] is False and
                                        all(x["case_level_first_origin_search_gain"] == 0 for x in evaluation["cases"]),
        "exact_local_overlap_and_weighted_hostile": overlap["exact"] is not None and
                                                    weighted["ordinary_weight_hostile"] is not None,
        "no_model_update": policy["policy_model_update"] is False,
        "grammar_target_exact": digest_value(reconstruct_grammar(PARENT_GRAMMAR)+grammar_rows) == grammar["target_digest"],
        "atlas_target_exact": digest_value(target) == atlas["target_semantic_digest"],
        "zero_automatic_promotions": all(x["automatic_promotions"] == 0 for x in
                                         (library, review, evaluation, overlap, weighted, policy, work,
                                          coord_meta, benchmark, halo)),
    }
    closure = sealed({"schema": "Theory251-publication-closure-v1", "checks": checks,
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
        raise PublicationError("closure failures: " + str([k for k, v in checks.items() if not v]))
    outputs = {
        ROOT / "theory251-work-manifest.json": json_bytes(work),
        ROOT / "theory251-coordinate-delta.json": json_bytes(coord_meta),
        ROOT / "theory251-coordinate-delta.jsonl": coord_raw,
        ROOT / "theory251-closure-panel.json": json_bytes(closure),
        ROOT / "atlas-deltas/theory251/grammar.jsonl": grammar_raw,
        ROOT / "atlas-deltas/theory251/grammar-manifest.json": json_bytes(grammar),
        ROOT / "atlas-deltas/theory251/atlas/manifest.json": json_bytes(atlas),
        ROOT / "halo-deltas/theory251/manifest.json": json_bytes(halo),
        ROOT / "benchmark-clients/manifest-v29.json": json_bytes(benchmark),
        ROOT / "benchmark-clients/manifest.json": json_bytes(benchmark),
    }
    for path, packet in packets.items():
        outputs[ROOT / path] = json_bytes(packet)
    for name, raw in atlas_raw.items():
        outputs[ROOT / f"atlas-deltas/theory251/atlas/{name}.jsonl"] = raw
    if write:
        install(outputs, mutable={"benchmark-clients/manifest.json"})
        if digest_value(reconstruct_grammar("atlas-deltas/theory251/grammar-manifest.json")) != grammar["target_digest"]:
            raise PublicationError("installed grammar reconstruction failed")
        if digest_value(fast_materialize("atlas-deltas/theory251/atlas/manifest.json")) != atlas["target_semantic_digest"]:
            raise PublicationError("installed atlas reconstruction failed")
    return closure


if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    result = build(args.write)
    print(json.dumps({"failures": result["failures"], "checks": result["check_count"],
                      "atlas_target": result["atlas_target_digest"]}, indent=2))
