#!/usr/bin/env python3
"""Append-only Theory244 work, atlas, grammar, coordinate and halo publication."""

from __future__ import annotations

import argparse
import copy
import hashlib
import json
import subprocess

from atlas_delta_adapter import canonical as atlas_canonical, digest_value
from theory111_closure import reconstruct_grammar
from theory154_atlas import fast_materialize
from theory237_publication import PublicationError, install, json_bytes
from theory241_common import ROOT, digest, file_digest, load, seal


PARENT_ATLAS = "atlas-deltas/theory243/atlas/manifest.json"
PARENT_GRAMMAR = "atlas-deltas/theory243/grammar-manifest.json"
PARENT_BENCHMARK = "benchmark-clients/manifest-v21.json"
DIRECTORY = ROOT / "atlas-deltas/theory244"
ATLAS_DIRECTORY = DIRECTORY / "atlas"
COLLECTIONS = ("nodes", "edges", "higher_cells", "proof_routes", "residual_signatures")
GUARDS = [
    "exceptional/local Milnor receiver is not smooth global octic Chow",
    "actual Chow edge pair is not a labelled real-thimble comparison",
    "rational cone Hodge isomorphism does not fix integral Thom-Sebastiani normalization",
    "raw third jet changes under projective gauge",
    "automatic_promotions=0",
]


def sealed(value):
    value = copy.deepcopy(value)
    value.pop("digest", None)
    return seal(value)


def work_manifest():
    rows = [{"work": n, "path": f"work-{n}.md", "sha256": file_digest(f"work-{n}.md")}
            for n in range(38260, 38268)]
    return sealed({"schema": "Theory244-work-manifest-v1", "parent_last_work": 38259,
                   "work_range": [38260, 38267], "record_count": len(rows),
                   "records": rows, "automatic_promotions": 0})


def benchmark_bundle(synthesis):
    parent = load(PARENT_BENCHMARK)
    packets, entries = {}, []
    for item in parent["clients"]:
        old = load(item["path"])
        packet = copy.deepcopy(old)
        packet.pop("digest", None)
        is_hodge = item["client_id"] == "classical-hodge"
        advances = ([
            "native exceptional Chow edge-pair, raw and half-difference integral packets",
            "rational algebraic cone correspondence realizes all 175 local rational Hodge directions",
            "third-jet raw obstruction rejected by projective gauge control",
        ] if is_hodge else ["Theory244 sentinel: no new native receiver for this client"])
        packet.update({
            "schema": "BenchmarkClientSpec-v22", "spec_version": 22,
            "previous_packet_digest": old["digest"],
            "campaign_state": {
                "campaign": "Theory244",
                "authority": "receiver-local algebraic correspondence and componentwise Chow only",
                "bounded_advances": advances,
                "conditioned_statuses": ["strict-local-advance" if is_hodge else "unchanged-open"
                                         for _ in old["hard_obligations"]],
                "remaining_native_inputs": [o["statement"] for o in old["hard_obligations"]],
                "hard_discharges": [],
                "next_exact_input": ("compare cone with canonical labelled ray/Thom-Sebastiani map and test global smooth-octic cycle passage"
                                     if is_hodge else old["campaign_state"]["next_exact_input"]),
            },
        })
        packet["version_pins"] = {
            **packet.get("version_pins", {}),
            "Theory244_synthesis_digest": synthesis["digest"],
            "Theory244_cone_sha256": file_digest("theory244-cone.json"),
            "parent_v21_manifest_digest": parent["digest"],
            "automatic_promotions": 0,
        }
        packet = sealed(packet)
        path = f"benchmark-clients/{item['client_id']}-v22.json"
        packets[path] = packet
        entries.append({"client_id": item["client_id"], "path": path,
                        "digest": packet["digest"], "spec_version": 22})
    manifest = sealed({"schema": "BenchmarkClientManifest-v22", "registry_version": 22,
                       "previous_manifest_path": PARENT_BENCHMARK,
                       "previous_manifest_digest": parent["digest"], "clients": entries,
                       "policy": parent["policy"], "hard_discharge_count": 0,
                       "local_advance_count": 1, "automatic_promotions": 0})
    return packets, manifest


def grammar_bundle():
    parent = reconstruct_grammar(PARENT_GRAMMAR)
    specs = [
        ("EdgePairToExceptionalChow", ["C8EdgePair", "ExceptionalRawD"], "ExceptionalEdgeChow49", "receiver-local-exact", "theory244-edgepair.md", "apoly/theory244_edgepair.py"),
        ("ChowHalfDifference", ["ExceptionalRawD", "SplitPlanePullback"], "HalfDifferenceChow49", "receiver-local-integral", "theory244-edgepair.md", "apoly/theory244_cone.py"),
        ("SurfaceConeJoin", ["FermatSurfacePrimitive", "WeightedExceptionalD1"], "ExceptionalOdd301", "source-aided-local-proof", "theory244-cone-correspondence.md", "apoly/theory244_cone.py"),
        ("OddSectorLocalization", ["ExceptionalOdd301", "DeckFixedDoubleLocus"], "MilnorOdd301", "receiver-local-rational-proof", "theory244-cone-correspondence.md", None),
        ("LocalToSmoothOctic", ["MilnorOdd301", "SmoothOcticFamily"], "SmoothOcticChow", "open-missing-input", "theory244-search-adjudication.md", None),
        ("CovariantThirdJet", ["RawThirdJet", "PGLSlice", "GaussManinConnection"], "HodgeArcObstruction", "open-missing-input", "theory244-higher-jet.md", None),
    ]
    rows = []
    for i, (name, inputs, output, status, evidence, executor) in enumerate(specs, 1):
        rows.append({"id": f"P{len(parent)+i}", "name": "Theory244"+name,
                     "arity": len(inputs), "input_sorts": inputs, "output_sort": output,
                     "guards": GUARDS, "lane": "theory244-local-Hodge-cone",
                     "status": status, "semantic_executable": executor is not None,
                     "executor": executor,
                     "residual": "local/native/global authority distinguished",
                     "evidence": evidence, "work": 38267})
    raw = "".join(atlas_canonical({"ordinal": len(parent)+i, "payload": row}) + "\n"
                  for i, row in enumerate(rows)).encode("ascii")
    manifest = {"format_version": 2, "kind": "grammar-delta",
                "parent_manifest": PARENT_GRAMMAR,
                "parent_manifest_sha256": file_digest(PARENT_GRAMMAR),
                "parent_length": len(parent), "parent_target_digest": digest_value(parent),
                "delta_path": "atlas-deltas/theory244/grammar.jsonl",
                "delta_sha256": hashlib.sha256(raw).hexdigest(),
                "delta_length": len(rows), "target_length": len(parent)+len(rows),
                "target_digest": digest_value(parent+rows)}
    return rows, raw, manifest


def coordinate(identifier, kind, carrier, values, axes, authority, evidence, guards=()):
    typed = {"carrier": carrier, "coefficient": "declared per axis",
             "coordinate_type": kind, "values": values, "axes": axes}
    return {"schema": "Theory244-coordinate-object-v1", "id": identifier,
            "coordinate_type": kind, "carrier": carrier,
            "coefficient": "declared per axis", "values": values, "axes": axes,
            "shape": [len(values)], "normalization": "literal exact", "observer": kind,
            "authority": authority, "guards": list(guards), "symmetry": [],
            "provenance": {"extractor": "Theory244TypedCoordinate/v1", "path": evidence,
                           "source_sha256": file_digest(evidence)},
            "raw_value_hash": digest(values), "shape_hash": digest([len(values)]),
            "typed_value_hash": digest(typed),
            "semantic_hash": digest({"typed": typed, "guards": list(guards),
                                     "authority": authority})}


def coordinate_bundle():
    rows = [
        coordinate("coord-t244-edge-integral", "EdgePairIntegralChowProfile",
                   "D1 exceptional Chow", [64, 49, 15, 42, 48, 90, 205],
                   ["occurrences", "rank", "relations", "raw-over-edge-index-v2",
                    "half-over-raw-index-v2", "known-over-edge-index-v2", "known-det-v2"],
                   "receiver-local-integral", "theory244-edgepair.json",
                   ["not ambient nearby/global saturation"]),
        coordinate("coord-t244-cone-hodge", "ConeHodgeLocalProfile",
                   "primitive Fermat surface to D1/F odd", [301, 175, 127, 48, -16],
                   ["primitive-rank", "rational-Hodge-rank", "line-rank",
                    "nonline-existential-rank", "pairing-factor"],
                   "source-aided-local-proof", "theory244-cone.json",
                   ["rational local Hodge receiver", "not global smooth-octic Chow"]),
        coordinate("coord-t244-cone-line-gram", "ConeLineIntersectionProfile",
                   "actual D1 cone line differences", [98, -14, 2],
                   ["same-line", "one-shared-root", "none-shared"],
                   "receiver-local-exact", "theory244-cone.json"),
        coordinate("coord-t244-search", "GuardedSearchProfile",
                   "Theory244 typed slice", [12, 12, 7, 5],
                   ["rules", "routes", "receiver-local", "conditional"],
                   "manual-adjudicated", "theory244-search.json"),
    ]
    raw = "".join(atlas_canonical(row) + "\n" for row in rows).encode("ascii")
    parent_count = load("theory243-coordinate-delta.json")["target_count"]
    meta = sealed({"schema": "Theory244-coordinate-delta-v1",
                   "parent_count": parent_count,
                   "parent_delta": "theory243-coordinate-delta.jsonl",
                   "new_count": len(rows), "target_count": parent_count+len(rows),
                   "jsonl": "theory244-coordinate-delta.jsonl",
                   "jsonl_sha256": hashlib.sha256(raw).hexdigest(), "records": rows})
    return rows, raw, meta


def fibre(authority, receiver):
    return {"carrier": "typed-complex", "coefficient": "retained",
            "grading": "retained", "orientation": "retained", "occurrence": "retained",
            "action": "retained", "filtration": "retained", "effectivity": "retained",
            "observer_family": "retained", "receiver": receiver,
            "source_version": "retained", "residual_family": "retained",
            "authority": authority, "registry_version": "Theory244-v1"}


def atlas_bundle(coords, coord_meta, synthesis):
    parent = fast_materialize(PARENT_ATLAS)
    new = {name: [] for name in COLLECTIONS}
    nodes, edges, cells, routes, residuals = (new[name] for name in COLLECTIONS)
    nodes.append({"id": "t244-theory", "name": "Theory244 edge-pair and local cone Hodge theorem",
                  "rank": 159, "lineage": "theory244", "status": "guarded-local-theorem",
                  "carrier": "theory244-synthesis.json", "fiber": fibre("mixed-authority", "theory")})
    edges.append({"id": "t244-e-parent", "source": "t243-theory", "target": "t244-theory",
                  "kind": "local-Hodge-follow-up", "strength": "append-only", "lossy": False,
                  "open_frontier": True, "reflects": True, "guards": GUARDS,
                  "evidence": "theory244-synthesis.json"})
    clients = [
        ("edge", "actual edge-pair Chow and half lattice", "receiver-local-integral", "theory244-edgepair.md"),
        ("cone", "surface cone correspondence and odd localization", "source-aided-local-proof", "theory244-cone-correspondence.md"),
        ("jet", "higher-jet gauge separator", "exact-bounded-negative", "theory244-higher-jet.md"),
        ("source", "primary-source intake", "source-scoped", "theory244-corpus.md"),
        ("search", "bounded typed route search", "manual-adjudicated", "theory244-search.json"),
        ("policy", "verifier-constrained route policy", "evaluated-no-update", "theory244-policy.json"),
        ("halo", "four-client conditioned halo", "manual-advisory", "theory244-conditioned-halo.md"),
        ("formal", "selective Lean additive kernel", "kernel-checked-algebra", "theory244-formal.md"),
    ]
    for slug, name, authority, carrier in clients:
        ident = "t244-client-"+slug
        nodes.append({"id": ident, "name": name, "rank": 8,
                      "lineage": "theory244-client", "status": authority,
                      "carrier": carrier, "fiber": fibre(authority, slug)})
        edges.append({"id": "t244-e-client-"+slug, "source": ident,
                      "target": "t244-theory", "kind": "scoped-client-of-campaign",
                      "strength": authority, "lossy": False,
                      "open_frontier": True, "reflects": True, "guards": GUARDS,
                      "evidence": carrier})
    for row in coords:
        slug = row["id"].removeprefix("coord-t244-")
        ident = "t244-coord-"+slug
        nodes.append({"id": ident, "name": row["coordinate_type"], "rank": 9,
                      "lineage": "theory244-coordinate", "status": row["authority"],
                      "carrier": row["provenance"]["path"],
                      "features": [row["semantic_hash"]],
                      "fiber": fibre(row["authority"], "coord-"+slug)})
        edges.append({"id": "t244-e-coord-"+slug, "source": ident,
                      "target": "t244-theory", "kind": "typed-coordinate-of-campaign",
                      "strength": row["authority"], "lossy": False,
                      "open_frontier": False, "reflects": True, "guards": GUARDS,
                      "evidence": row["provenance"]["path"]})
    cells.extend([
        {"id": "t244-cell-edge", "name": "edge-pair integral Chow incidence",
         "rank": 24, "status": "receiver-local-integral",
         "incidence": ["t244-client-edge", "t244-client-formal"],
         "fiber": fibre("receiver-local-integral", "edge")},
        {"id": "t244-cell-cone", "name": "surface-to-exceptional-to-Milnor odd cone",
         "rank": 24, "status": "source-aided-local-proof",
         "incidence": ["t244-client-cone", "t244-client-source"],
         "fiber": fibre("source-aided-local-proof", "cone")},
        {"id": "t244-cell-jet", "name": "gauge-sensitive third-jet boundary",
         "rank": 24, "status": "exact-bounded-negative",
         "incidence": ["t244-client-jet", "t244-client-search"],
         "fiber": fibre("exact-bounded-negative", "jet")},
        {"id": "t244-cell-unified", "name": "Theory244 guarded local Hodge synthesis",
         "rank": 40, "status": "guarded-cross-chart",
         "incidence": ["t244-cell-edge", "t244-cell-cone", "t244-cell-jet",
                       "t244-client-policy", "t244-client-halo"],
         "fiber": fibre("mixed-guarded", "unified")},
    ])
    for route in load("theory244-search.json")["routes"]:
        routes.append({"id": route["id"], "role": "guarded-adapter-search",
                       "status": route["status"],
                       "evidence": "theory244-search-adjudication.md",
                       "route": route["rules"], "authority": "manual-scoped",
                       "residual": route["guard_debt"]})
    for i, item in enumerate(synthesis["successor_frontier"], 1):
        rid = f"T244-SUCCESSOR-{i:02d}"
        routes.append({"id": rid, "role": "ranked-successor", "status": "open",
                       "evidence": "theory244-synthesis.json", "route": [item],
                       "authority": "manual-scoped", "residual": [item]})
        residuals.append({"id": f"T244-RESIDUAL-{i:02d}",
                          "carrier": "t244-theory", "observer": "successor native debt",
                          "kernel": item, "zero_means": "native discharge of named input",
                          "status": "open", "guards": GUARDS,
                          "fiber": fibre("standing-open", "successor")})
    overlay = copy.deepcopy(load(PARENT_ATLAS)["top_level_overlay"])
    overlay.update({
        "format_version": 2, "identifier": "Coh_poly/Theory244-edgepair-cone-Hodge/v1",
        "parent": PARENT_ATLAS, "work": 38267,
        "grammar": "atlas-deltas/theory244/grammar-manifest.json",
        "halo": "halo-deltas/theory244/manifest.json",
        "benchmark_registry": "benchmark-clients/manifest-v22.json",
        "coordinate_registry": {"parent_count": coord_meta["parent_count"],
                                "delta": coord_meta["jsonl"],
                                "count": coord_meta["target_count"]},
        "global_counts": {name: len(parent[name])+len(new[name]) for name in COLLECTIONS},
        "new_counts": {name: len(new[name]) for name in COLLECTIONS},
        "global_frontiers": list(parent.get("global_frontiers", [])) +
                            [row["id"] for row in residuals],
        "aggregate_theorem": synthesis["headline_discoveries"][1],
        "authority": "local algebraic Hodge isomorphism with global/native guards; no automatic promotion",
    })
    target = dict(overlay)
    target.update({name: parent[name]+new[name] for name in COLLECTIONS})
    raws, collections, deltas = {}, {}, {}
    for name in COLLECTIONS:
        start, rows = len(parent[name]), new[name]
        raw = "".join(atlas_canonical({"collection": name, "ordinal": start+i,
                                       "payload": row}) + "\n"
                      for i, row in enumerate(rows)).encode("ascii")
        raws[name] = raw
        collections[name] = {"parent_length": start, "delta_length": len(rows),
                             "target_length": start+len(rows),
                             "target_collection_digest": digest_value(parent[name]+rows)}
        deltas[name] = {"path": f"atlas-deltas/theory244/atlas/{name}.jsonl",
                        "file_sha256": hashlib.sha256(raw).hexdigest(),
                        "record_count": len(rows)}
    manifest = {"format_version": 2, "parent_manifest": PARENT_ATLAS,
                "parent_manifest_sha256": file_digest(PARENT_ATLAS),
                "parent_semantic_digest": digest_value(parent),
                "collections": collections, "deltas": deltas,
                "top_level_overlay": overlay,
                "target_semantic_digest": digest_value(target)}
    node_ids = {row["id"] for row in target["nodes"]}
    cell_ids = {row["id"] for row in target["higher_cells"]}
    if any(row["source"] not in node_ids or row["target"] not in node_ids
           for row in edges):
        raise PublicationError("bad edge endpoint")
    if any(any(ident not in node_ids | cell_ids for ident in row["incidence"])
           for row in cells):
        raise PublicationError("bad higher-cell incidence")
    for name in COLLECTIONS:
        ids = [row["id"] for row in new[name]]
        if len(ids) != len(set(ids)) or set(ids) & {row["id"] for row in parent[name]}:
            raise PublicationError(f"atlas ID collision: {name}")
    return new, target, raws, manifest


def halo_manifest():
    paths = ["theory244-blind-halo.md", "theory244-corpus.md",
             "theory244-conditioned-halo.md", "theory244-search-adjudication.md"]
    packets = [{"path": path, "sha256": file_digest(path)} for path in paths]
    return sealed({"schema": "Theory244-halo-delta-manifest-v1",
                   "campaign": "Theory244",
                   "parent_manifest": "halo-deltas/theory243/manifest.json",
                   "parent_manifest_sha256": file_digest("halo-deltas/theory243/manifest.json"),
                   "blind_input_manifest": PARENT_BENCHMARK,
                   "published_registry_manifest": "benchmark-clients/manifest-v22.json",
                   "blind_isolation": "fresh blind sentinel before source/candidate exposure",
                   "packet_count": len(packets), "packets": packets,
                   "automatic_promotions": 0})


def build(write=False, refresh_uncommitted=False):
    synthesis = sealed(load("theory244-synthesis.json"))
    assert synthesis["parent_digest"] == load("theory243-synthesis.json")["digest"]
    works = work_manifest()
    packets, benchmark = benchmark_bundle(synthesis)
    grammar_rows, grammar_raw, grammar = grammar_bundle()
    coords, coord_raw, coord_meta = coordinate_bundle()
    new, target, atlas_raw, atlas = atlas_bundle(coords, coord_meta, synthesis)
    halo = halo_manifest()
    search = load("theory244-search.json")
    checks = {
        "eight_work_records": works["record_count"] == 8,
        "all_hard_obligations_open": len(packets) == 4 and all(
            ob["status"] == "open" for p in packets.values() for ob in p["hard_obligations"]),
        "edgepair_exact": all(load("theory244-edgepair.json")["checks"].values()),
        "cone_finite_controls": all(load("theory244-cone.json")["checks"].values()),
        "cone_rank_301": synthesis["exact_invariants"]["surface_primitive_rank"] == 301,
        "known_index_2_90": synthesis["exact_invariants"]["known_componentwise_over_displayed_index_exponent_two"] == 90,
        "third_jet_gauge_retained": load("theory244-higher-jet.json")["anti_raw_cubic_over_C"] == -768
                                    and load("theory244-higher-jet.json")["anti_fixed_plane_gauge_cubic_over_C"] == 0,
        "independent_sage_lattice": load("theory244-independent.json")["all_checks_pass"]
                                    and load("theory244-independent.json")["edge_to_half_index_v2"] == 90,
        "twelve_typed_routes": len(search["routes"]) == 12,
        "policy_zero_promotion": load("theory244-policy.json")["automatic_promotions"] == 0,
        "grammar_reconstructs": digest_value(reconstruct_grammar(PARENT_GRAMMAR)+grammar_rows)
                                == grammar["target_digest"],
        "atlas_target_exact": digest_value(target) == atlas["target_semantic_digest"],
        "four_coordinates": len(coords) == 4 and coord_meta["parent_count"] == 417,
        "zero_hard_discharge": synthesis["benchmark_results"]["hard_discharges"] == 0,
        "zero_automatic_promotions": synthesis["automatic_promotions"] == 0,
    }
    closure = sealed({"schema": "Theory244-publication-closure-v1",
                      "checks": checks, "check_count": len(checks),
                      "passed": sum(checks.values()),
                      "failures": sum(not value for value in checks.values()),
                      "synthesis_digest": synthesis["digest"],
                      "work_manifest_digest": works["digest"],
                      "halo_manifest_digest": halo["digest"],
                      "benchmark_manifest_digest": benchmark["digest"],
                      "grammar_target_digest": grammar["target_digest"],
                      "atlas_target_digest": atlas["target_semantic_digest"],
                      "coordinate_delta_digest": coord_meta["digest"],
                      "independent_sage_sha256": file_digest("theory244-independent.json"),
                      "higher_jet_receipt_sha256": file_digest("theory244-higher-jet.json"),
                      "historical_work_replays": 0, "automatic_promotions": 0})
    if closure["failures"]:
        raise PublicationError(f"closure failures: {[k for k,v in checks.items() if not v]}")
    outputs = {
        ROOT / "theory244-synthesis.json": json_bytes(synthesis),
        ROOT / "theory244-work-manifest.json": json_bytes(works),
        ROOT / "theory244-coordinate-delta.json": json_bytes(coord_meta),
        ROOT / "theory244-coordinate-delta.jsonl": coord_raw,
        ROOT / "theory244-closure-panel.json": json_bytes(closure),
        DIRECTORY / "grammar.jsonl": grammar_raw,
        DIRECTORY / "grammar-manifest.json": json_bytes(grammar),
        ATLAS_DIRECTORY / "manifest.json": json_bytes(atlas),
        ROOT / "halo-deltas/theory244/manifest.json": json_bytes(halo),
        ROOT / "benchmark-clients/manifest-v22.json": json_bytes(benchmark),
        ROOT / "benchmark-clients/manifest.json": json_bytes(benchmark),
    }
    for path, packet in packets.items():
        outputs[ROOT / path] = json_bytes(packet)
    for name, raw in atlas_raw.items():
        outputs[ATLAS_DIRECTORY / f"{name}.jsonl"] = raw
    if write:
        mutable = {"benchmark-clients/manifest.json", "theory244-synthesis.json"}
        if refresh_uncommitted:
            for path in outputs:
                relative = str(path.relative_to(ROOT))
                if relative == "benchmark-clients/manifest.json":
                    continue
                tracked = subprocess.run(
                    ["git", "ls-files", "--error-unmatch", relative], cwd=ROOT,
                    stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
                    check=False).returncode == 0
                if tracked:
                    raise PublicationError(f"cannot refresh tracked evidence: {relative}")
                mutable.add(relative)
        install(outputs, mutable=mutable)
        assert digest_value(reconstruct_grammar("atlas-deltas/theory244/grammar-manifest.json")) == grammar["target_digest"]
        assert digest_value(fast_materialize("atlas-deltas/theory244/atlas/manifest.json")) == atlas["target_semantic_digest"]
    return closure


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    parser.add_argument("--refresh-uncommitted", action="store_true")
    args = parser.parse_args()
    result = build(args.write, args.refresh_uncommitted)
    print(json.dumps({"failures": result["failures"],
                      "checks": result["check_count"],
                      "atlas_target": result["atlas_target_digest"]}, indent=2))
