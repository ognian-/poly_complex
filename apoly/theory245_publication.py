#!/usr/bin/env python3
"""Append-only Theory245 publication: work, atlas, grammar, coordinates, halo."""
from __future__ import annotations

import argparse
import copy
import hashlib
import json

from atlas_delta_adapter import canonical as atlas_canonical, digest_value
from theory111_closure import reconstruct_grammar
from theory154_atlas import fast_materialize
from theory237_publication import PublicationError, install, json_bytes
from theory241_common import ROOT, digest, file_digest, load, seal, valid_digest


PARENT_ATLAS = "atlas-deltas/theory244/atlas/manifest.json"
PARENT_GRAMMAR = "atlas-deltas/theory244/grammar-manifest.json"
PARENT_BENCHMARK = "benchmark-clients/manifest-v22.json"
DIRECTORY = ROOT / "atlas-deltas/theory245"
ATLAS_DIRECTORY = DIRECTORY / "atlas"
COLLECTIONS = ("nodes", "edges", "higher_cells", "proof_routes", "residual_signatures")
GUARDS = [
    "fixed Fermat transverse surface and smooth ordered split octic only",
    "prelog compatibility is not a converse horizontal Chow lift",
    "coarse root-swap monodromy negates the labelled difference",
    "special-family Chow image is not full Hodge span or nonsplit transport",
    "search and source proximity do not promote claims; automatic_promotions=0",
]


def sealed(value):
    row = copy.deepcopy(value)
    row.pop("digest", None)
    return seal(row)


def work_manifest():
    rows = [{"work": n, "path": f"work-{n}.md", "sha256": file_digest(f"work-{n}.md")}
            for n in range(38268, 38279)]
    return sealed({"schema": "Theory245-work-manifest-v1", "parent_last_work": 38267,
                   "work_range": [38268, 38278], "record_count": len(rows),
                   "records": rows, "automatic_promotions": 0})


def benchmark_bundle(synthesis):
    parent = load(PARENT_BENCHMARK)
    packets, entries = {}, []
    for item in parent["clients"]:
        old = load(item["path"])
        packet = copy.deepcopy(old)
        packet.pop("digest", None)
        hodge = item["client_id"] == "classical-hodge"
        packet.update({"schema": "BenchmarkClientSpec-v23", "spec_version": 23,
                       "previous_packet_digest": old["digest"],
                       "campaign_state": {
                           "campaign": "Theory245",
                           "authority": "native smooth split-octic join Chow theorem; selected-family only" if hodge else "no-change sentinel",
                           "bounded_advances": ([
                               "175 independent rational Chow join differences on selected ordered fixed-Fermat split family",
                               "1225 rational join directions across the seven root augmentations on that special family",
                               "explicit cross-pair direction beyond the old 49, with residual square 84",
                               "weighted semistable specialization of the horizontal class to the cone difference",
                           ] if hodge else ["Theory245 no-change sentinel; no native receiver trigger"]),
                           "conditioned_statuses": (["strict-local-advance", "strict-local-advance", "unchanged-open"]
                                                    if hodge else ["unchanged-open"] * len(old["hard_obligations"])),
                           "remaining_native_inputs": [o["statement"] for o in old["hard_obligations"]],
                           "hard_discharges": [],
                           "next_exact_input": (
                               "same-X_s rational Chow-to-filtered-period square, full target Hodge span residual, then nonsplit replacement cycles"
                               if hodge else old["campaign_state"]["next_exact_input"]),
                       }})
        packet["version_pins"] = {**packet.get("version_pins", {}),
                                  "Theory245_synthesis_digest": synthesis["digest"],
                                  "Theory245_join_sha256": file_digest("theory245-global-join.json"),
                                  "parent_v22_manifest_digest": parent["digest"],
                                  "automatic_promotions": 0}
        packet = sealed(packet)
        path = f"benchmark-clients/{item['client_id']}-v23.json"
        packets[path] = packet
        entries.append({"client_id": item["client_id"], "path": path,
                        "digest": packet["digest"], "spec_version": 23})
    manifest = sealed({"schema": "BenchmarkClientManifest-v23", "registry_version": 23,
                       "previous_manifest_path": PARENT_BENCHMARK,
                       "previous_manifest_digest": parent["digest"], "clients": entries,
                       "policy": parent["policy"], "hard_discharge_count": 0,
                       "local_advance_count": 1, "automatic_promotions": 0})
    return packets, manifest


def grammar_bundle():
    parent = reconstruct_grammar(PARENT_GRAMMAR)
    specs = [
        ("SmoothSplitRootJoin", ["FermatSurfaceDivisor", "OrderedBinaryRoot", "SmoothFixedFermatSplitOctic"],
         "SmoothSplitJoinSurface", "receiver-local-Chow-proof", "theory245-global-join.md", "apoly/theory245_global_join.py", 38269),
        ("OrderedJoinDifference", ["SmoothSplitJoinSurface", "SmoothSplitJoinSurface", "DistinctRootCertificate"],
         "HorizontalJoinDifference", "receiver-local-Chow-proof", "theory245-global-join.md", "apoly/theory245_global_join.py", 38270),
        ("RootSumRefinedPairing", ["RootSumChowLaw", "MixedRootIntersection"],
         "SplitJoinIntersectionLaw", "receiver-local-Chow-proof", "theory245-global-join.md", "apoly/theory245_global_join.py", 38270),
        ("WeightedJoinSpecialization", ["HorizontalJoinDifference", "RegularSemistableModel", "OrderedCover"],
         "LocalConeDifference", "receiver-local-specialization", "theory245-global-join.md", None, 38271),
        ("FullRootAugmentation", ["RootAugmentation7", "SurfacePrimitivePicard175", "SmoothFixedFermatSplitOctic"],
         "SplitAlgebraicImage1225", "receiver-local-rational-proof", "theory245-global-join.md", "apoly/theory245_global_join.py", 38270),
        ("RootCollisionOrbitFold", ["SplitAlgebraicImage1225", "RootTransposition"],
         "SignLocalSystemResidual175", "receiver-local-address-proof", "theory245-orthogonal.md", "apoly/theory245_root_fold.py", 38276),
        ("NonsplitReplacementCycle", ["LocalConeDifference", "NonsplitHodgePersistence", "RelativeChowFamily"],
         "SmoothNonsplitOcticChow", "open-missing-input", "theory245-conditioned-halo.md", None, 38275),
        ("SketchV3TypedComposition", ["AtlasV3RetrievedChart", "TypedConstructionRules", "ExactGuardCertificates"],
         "ConstructionSketchV3", "proposal-engine", "theory245-sketch-v3.md", "apoly/theory245_sketch_v3.py", 38274),
        ("SketchV3AffectedChart", ["ConstructionSketchV3", "AppendOnlyAtlasDelta"],
         "IncrementalSketchChart", "computational-exact", "theory245-sketch-v3.md", "apoly/theory245_sketch_v3.py", 38274),
    ]
    rows = []
    for index, (name, inputs, output, status, evidence, executor, work) in enumerate(specs, 1):
        rows.append({"id": f"P{len(parent)+index}", "name": "Theory245" + name,
                     "arity": len(inputs), "input_sorts": inputs, "output_sort": output,
                     "guards": GUARDS, "lane": "theory245-join-sketch-v3",
                     "status": status,
                     "semantic_executable": status == "computational-exact",
                     "executor": executor, "residual": "receiver-local proof or named native debt",
                     "evidence": evidence, "work": work})
    raw = "".join(atlas_canonical({"ordinal": len(parent)+i, "payload": row}) + "\n"
                  for i, row in enumerate(rows)).encode("ascii")
    manifest = {"format_version": 2, "kind": "grammar-delta",
                "parent_manifest": PARENT_GRAMMAR,
                "parent_manifest_sha256": file_digest(PARENT_GRAMMAR),
                "parent_length": len(parent), "parent_target_digest": digest_value(parent),
                "delta_path": "atlas-deltas/theory245/grammar.jsonl",
                "delta_sha256": hashlib.sha256(raw).hexdigest(),
                "delta_length": len(rows), "target_length": len(parent)+len(rows),
                "target_digest": digest_value(parent+rows)}
    return rows, raw, manifest


def coordinate(identifier, kind, carrier, values, axes, authority, evidence, guards=()):
    typed = {"carrier": carrier, "coefficient": "declared per axis",
             "coordinate_type": kind, "values": values, "axes": axes}
    return {"schema": "Theory245-coordinate-object-v1", "id": identifier,
            "coordinate_type": kind, "carrier": carrier, "coefficient": "declared per axis",
            "values": values, "axes": axes, "shape": [len(values)],
            "normalization": "literal exact", "observer": kind, "authority": authority,
            "guards": list(guards), "symmetry": [],
            "provenance": {"extractor": "Theory245TypedCoordinate/v1", "path": evidence,
                           "source_sha256": file_digest(evidence)},
            "raw_value_hash": digest(values), "shape_hash": digest([len(values)]),
            "typed_value_hash": digest(typed),
            "semantic_hash": digest({"typed": typed, "guards": list(guards),
                                     "authority": authority})}


def coordinate_bundle():
    sketch = load("theory245-sketch-v3.json")
    charts = sketch["charts"]
    metrics = {
        "sketch_count": sum(row["candidate_count"] for row in charts.values()),
        "guard_rejections": sum(bool(row["rejected"]) for row in sketch["hostile_controls"]),
        "partial_count": sum(row["partial_count"] for row in charts.values()),
    }
    rows = [
        coordinate("coord-t245-global-join-ranks", "SmoothSplitJoinChowRanks",
                   "fixed-Fermat smooth ordered split octic", [49, 127, 175, 1225],
                   ["old-packet", "line-span", "selected-root-divisor-image", "all-root-augmentation-image"],
                   "receiver-local-rational-proof", "theory245-global-join.json", GUARDS),
        coordinate("coord-t245-global-join-pairing", "SmoothSplitJoinPairing",
                   "same smooth split octic CH2", [43, -6, 98, -14, 2, 84],
                   ["same-root-line", "different-root-line", "difference-self", "meet-once", "disjoint", "cross-pair-residual"],
                   "receiver-local-integral", "theory245-global-join.json"),
        coordinate("coord-t245-root-fold", "RootCollisionFoldProfile",
                   "ordered root augmentation tensor primitive Fermat Picard address",
                   [1225, 1050, 175, 875, 175],
                   ["all-root-image", "transposition-invariant", "sign-residual",
                    "Smith-unit-multiplicity", "Smith-two-multiplicity"],
                   "receiver-local-address-proof", "theory245-root-fold.json",
                   ["not ambient integral saturation", "ordered versus unordered family"]),
        coordinate("coord-t245-sketch-v3", "ConstructionSketchV3Profile",
                   "Theory245 bounded atlas V3 sketch charts",
                   [int(metrics.get("sketch_count", 0)), int(metrics.get("guard_rejections", 0)),
                    int(metrics.get("partial_count", 0))],
                   ["sketches", "hard-guard-rejections", "partial-candidates"],
                   "proposal-computation", "theory245-sketch-v3.json", GUARDS),
        coordinate("coord-t245-benchmark", "Theory245BenchmarkStatus",
                   "benchmark registry v23", [15, 0, 1],
                   ["hard-open", "hard-discharged", "scoped-advance-clients"],
                   "manual-adjudicated", "theory245-conditioned-halo.md"),
    ]
    raw = "".join(atlas_canonical(row)+"\n" for row in rows).encode("ascii")
    parent_count = load("theory244-coordinate-delta.json")["target_count"]
    meta = sealed({"schema": "Theory245-coordinate-delta-v1", "parent_count": parent_count,
                   "parent_delta": "theory244-coordinate-delta.jsonl", "new_count": len(rows),
                   "target_count": parent_count+len(rows),
                   "jsonl": "theory245-coordinate-delta.jsonl",
                   "jsonl_sha256": hashlib.sha256(raw).hexdigest(), "records": rows})
    return rows, raw, meta


def fibre(authority, receiver):
    return {"carrier": "typed-complex", "coefficient": "retained", "grading": "retained",
            "orientation": "retained", "occurrence": "retained", "action": "retained",
            "filtration": "retained", "effectivity": "retained", "observer_family": "retained",
            "receiver": receiver, "source_version": "retained", "residual_family": "retained",
            "authority": authority, "registry_version": "Theory245-v1"}


def atlas_bundle(coords, coord_meta, synthesis):
    parent = fast_materialize(PARENT_ATLAS)
    new = {name: [] for name in COLLECTIONS}
    nodes, edges, cells, routes, residuals = (new[name] for name in COLLECTIONS)
    nodes.append({"id": "t245-theory", "name": "Theory245 smooth split Chow return and driven ConstructionSketch V3",
                  "rank": 160, "lineage": "theory245", "status": "guarded-special-family-theorem",
                  "carrier": "theory245-synthesis.json", "fiber": fibre("mixed-authority", "theory")})
    edges.append({"id": "t245-e-parent", "source": "t244-theory", "target": "t245-theory",
                  "kind": "special-family-lift-follow-up", "strength": "append-only", "lossy": False,
                  "open_frontier": True, "reflects": True, "guards": GUARDS,
                  "evidence": "theory245-synthesis.json"})
    clients = [
        ("join", "native smooth split join Chow lift", "receiver-local-Chow-proof", "theory245-global-join.md"),
        ("sketch", "driven incremental ConstructionSketch V3", "proposal-computation", "theory245-sketch-v3.md"),
        ("corpus", "read-only primary-source intake", "source-scoped", "theory245-corpus.md"),
        ("halo", "four-client conditioned benchmark", "manual-advisory", "theory245-conditioned-halo.md"),
        ("policy", "verifier-constrained trajectory policy", "evaluated-no-update", "theory245-policy.json"),
        ("formal", "selective Lean root-incidence kernel", "kernel-checked-algebra", "theory245-formal.md"),
        ("orthogonal", "orthogonal surprise and historical-reopening review", "manual-advisory", "theory245-orthogonal.md"),
        ("fold", "root-collision orbit fold and sign local system", "receiver-local-address-proof", "theory245-root-fold.json"),
    ]
    for slug, name, authority, carrier in clients:
        ident = "t245-client-"+slug
        nodes.append({"id": ident, "name": name, "rank": 9, "lineage": "theory245-client",
                      "status": authority, "carrier": carrier,
                      "fiber": fibre(authority, slug)})
        edges.append({"id": "t245-e-client-"+slug, "source": ident,
                      "target": "t245-theory", "kind": "scoped-client-of-campaign",
                      "strength": authority, "lossy": False, "open_frontier": True,
                      "reflects": True, "guards": GUARDS, "evidence": carrier})
    for slug, source in (("t222-theory", "t245-client-sketch"),
                         ("t155-theory", "t245-client-sketch"),
                         ("t241-theory", "t245-client-join")):
        edges.append({"id": "t245-e-bridge-"+slug, "source": slug,
                      "target": source, "kind": "typed-inheritance",
                      "strength": "guarded", "lossy": False, "open_frontier": True,
                      "reflects": True, "guards": GUARDS,
                      "evidence": "theory245-synthesis.json"})
    for row in coords:
        slug = row["id"].removeprefix("coord-t245-")
        ident = "t245-coord-"+slug
        nodes.append({"id": ident, "name": row["coordinate_type"], "rank": 10,
                      "lineage": "theory245-coordinate", "status": row["authority"],
                      "carrier": row["provenance"]["path"],
                      "features": [row["semantic_hash"]],
                      "fiber": fibre(row["authority"], "coord-"+slug)})
        edges.append({"id": "t245-e-coord-"+slug, "source": ident,
                      "target": "t245-theory", "kind": "typed-coordinate-of-campaign",
                      "strength": row["authority"], "lossy": False,
                      "open_frontier": False, "reflects": True, "guards": GUARDS,
                      "evidence": row["provenance"]["path"]})
    cells.extend([
        {"id": "t245-cell-horizontal", "name": "ordered horizontal join to weighted cone specialization",
         "rank": 26, "status": "receiver-local-Chow-proof",
         "incidence": ["t245-client-join", "t244-client-cone"],
         "fiber": fibre("receiver-local-Chow-proof", "join-specialization")},
        {"id": "t245-cell-sketch", "name": "typed atlas V3 retrieval and guarded construction",
         "rank": 26, "status": "proposal-computation",
         "incidence": ["t245-client-sketch", "t245-client-halo"],
         "fiber": fibre("proposal-computation", "sketch-v3")},
        {"id": "t245-cell-fold", "name": "root-collision invariant/sign decomposition",
         "rank": 26, "status": "receiver-local-address-proof",
         "incidence": ["t245-client-join", "t245-client-fold"],
         "fiber": fibre("receiver-local-address-proof", "root-fold")},
        {"id": "t245-cell-unified", "name": "special-family Chow lift with search/native frontier",
         "rank": 42, "status": "guarded-cross-chart",
         "incidence": ["t245-cell-horizontal", "t245-cell-sketch", "t245-cell-fold", "t245-client-policy"],
         "fiber": fibre("mixed-guarded", "unified")},
    ])
    named_routes = [
        ("JOIN", "smooth root joins and integral root-sum", "receiver-local-Chow-proof", "theory245-global-join.md"),
        ("PAIRING", "mixed refined intersection to 175 and 1225", "receiver-local-Chow-proof", "theory245-global-join.md"),
        ("CROSS", "cross-pair residual square 84 beyond old 49", "receiver-local-exact", "theory245-global-join.json"),
        ("FOLD", "root transposition sign local-system and address Smith profile", "receiver-local-address-proof", "theory245-root-fold.json"),
        ("SPECIALIZE", "ordered horizontal Chow to exceptional cone", "receiver-local-specialization", "theory245-global-join.md"),
        ("SKETCH", "driven V3 sketches and guarded partials", "proposal-computation", "theory245-sketch-v3.json"),
    ]
    for slug, name, authority, evidence in named_routes:
        routes.append({"id": "T245-ROUTE-"+slug, "role": "retained-proof-or-search-route",
                       "status": authority, "evidence": evidence, "route": [name],
                       "authority": authority, "residual": [] if "proof" in authority or "exact" in authority else GUARDS})
    for index, item in enumerate(synthesis["successor_frontier"], 1):
        residuals.append({"id": f"T245-RESIDUAL-{index:02d}", "carrier": "t245-theory",
                          "observer": "named native successor debt", "kernel": item,
                          "zero_means": "receiver-local discharge of the exact named input",
                          "status": "open", "guards": GUARDS,
                          "fiber": fibre("standing-open", "successor")})
    overlay = copy.deepcopy(load(PARENT_ATLAS)["top_level_overlay"])
    overlay.update({"format_version": 2, "identifier": "Coh_poly/Theory245-split-join-sketch-v3/v1",
                    "parent": PARENT_ATLAS, "work": 38278,
                    "grammar": "atlas-deltas/theory245/grammar-manifest.json",
                    "halo": "halo-deltas/theory245/manifest.json",
                    "benchmark_registry": "benchmark-clients/manifest-v23.json",
                    "coordinate_registry": {"parent_count": coord_meta["parent_count"],
                                            "delta": coord_meta["jsonl"],
                                            "count": coord_meta["target_count"]},
                    "global_counts": {name: len(parent[name])+len(new[name]) for name in COLLECTIONS},
                    "new_counts": {name: len(new[name]) for name in COLLECTIONS},
                    "global_frontiers": list(parent.get("global_frontiers", []))+
                                        [row["id"] for row in residuals],
                    "aggregate_theorem": synthesis["headline_discoveries"][0],
                    "authority": "native special-family Chow proof plus guarded proposal search; no automatic promotion"})
    target = dict(overlay)
    target.update({name: parent[name]+new[name] for name in COLLECTIONS})
    raws, collections, deltas = {}, {}, {}
    for name in COLLECTIONS:
        start, rows = len(parent[name]), new[name]
        raw = "".join(atlas_canonical({"collection": name, "ordinal": start+i,
                                       "payload": row})+"\n" for i,row in enumerate(rows)).encode("ascii")
        raws[name] = raw
        collections[name] = {"parent_length": start, "delta_length": len(rows),
                             "target_length": start+len(rows),
                             "target_collection_digest": digest_value(parent[name]+rows)}
        deltas[name] = {"path": f"atlas-deltas/theory245/atlas/{name}.jsonl",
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
    if any(row["source"] not in node_ids or row["target"] not in node_ids for row in edges):
        raise PublicationError("bad edge endpoint")
    if any(any(x not in node_ids | cell_ids for x in row["incidence"]) for row in cells):
        raise PublicationError("bad higher-cell incidence")
    for name in COLLECTIONS:
        ids = [row["id"] for row in new[name]]
        if len(ids) != len(set(ids)) or set(ids) & {row["id"] for row in parent[name]}:
            raise PublicationError(f"atlas ID collision: {name}")
    return new, target, raws, manifest


def halo_manifest():
    paths = ["theory245-blind-halo.md", "theory245-corpus.md",
             "theory245-conditioned-halo.md", "theory245-sketch-adjudication.md",
             "theory245-orthogonal.md"]
    packets = [{"path": path, "sha256": file_digest(path)} for path in paths]
    return sealed({"schema": "Theory245-halo-delta-manifest-v1", "campaign": "Theory245",
                   "parent_manifest": "halo-deltas/theory244/manifest.json",
                   "parent_manifest_sha256": file_digest("halo-deltas/theory244/manifest.json"),
                   "blind_input_manifest": PARENT_BENCHMARK,
                   "published_registry_manifest": "benchmark-clients/manifest-v23.json",
                   "blind_isolation": "fresh blind sentinel before source/candidate exposure",
                   "packet_count": len(packets), "packets": packets,
                   "automatic_promotions": 0})


def build(write=False):
    synthesis = load("theory245-synthesis.json")
    if not valid_digest(synthesis):
        raise PublicationError("synthesis digest invalid")
    if synthesis["parent_digest"] != load("theory244-synthesis.json")["digest"]:
        raise PublicationError("synthesis parent mismatch")
    works = work_manifest()
    packets, benchmark = benchmark_bundle(synthesis)
    grammar_rows, grammar_raw, grammar = grammar_bundle()
    coords, coord_raw, coord_meta = coordinate_bundle()
    new, target, atlas_raw, atlas = atlas_bundle(coords, coord_meta, synthesis)
    halo = halo_manifest()
    math = load("theory245-global-join.json")
    fold = load("theory245-root-fold.json")
    sketch = load("theory245-sketch-v3.json")
    policy = load("theory245-policy.json")
    checks = {
        "eleven_work_records": works["record_count"] == 11,
        "all_hard_obligations_open": len(packets) == 4 and all(
            ob["status"] == "open" for p in packets.values() for ob in p["hard_obligations"]),
        "join_exact_controls": all(math["checks"].values()) and math["known_rational_ranks"]["all_root_augmentation_times_divisors"] == 1225,
        "explicit_beyond_49": math["cross_pair_witness"]["orthogonal_residual_square"] == "84",
        "fold_exact_controls": all(fold["checks"].values()) and fold["parent_join_digest"] == math["digest"],
        "sketch_zero_promotion": sketch["automatic_promotions"] == 0,
        "policy_zero_promotion": policy["automatic_promotions"] == 0,
        "grammar_reconstructs": digest_value(reconstruct_grammar(PARENT_GRAMMAR)+grammar_rows) == grammar["target_digest"],
        "atlas_target_exact": digest_value(target) == atlas["target_semantic_digest"],
        "five_coordinates": len(coords) == 5 and coord_meta["parent_count"] == 421,
        "zero_hard_discharge": synthesis["benchmark_results"]["hard_discharges"] == 0,
        "zero_automatic_promotions": synthesis["automatic_promotions"] == 0,
    }
    closure = sealed({"schema": "Theory245-publication-closure-v1", "checks": checks,
                      "check_count": len(checks), "passed": sum(checks.values()),
                      "failures": sum(not x for x in checks.values()),
                      "synthesis_digest": synthesis["digest"],
                      "work_manifest_digest": works["digest"],
                      "halo_manifest_digest": halo["digest"],
                      "benchmark_manifest_digest": benchmark["digest"],
                      "grammar_target_digest": grammar["target_digest"],
                      "atlas_target_digest": atlas["target_semantic_digest"],
                      "coordinate_delta_digest": coord_meta["digest"],
                      "join_sha256": file_digest("theory245-global-join.json"),
                      "fold_sha256": file_digest("theory245-root-fold.json"),
                      "sketch_sha256": file_digest("theory245-sketch-v3.json"),
                      "historical_work_replays": 0, "automatic_promotions": 0})
    if closure["failures"]:
        raise PublicationError(f"closure failures: {[k for k,v in checks.items() if not v]}")
    outputs = {
        ROOT / "theory245-work-manifest.json": json_bytes(works),
        ROOT / "theory245-coordinate-delta.json": json_bytes(coord_meta),
        ROOT / "theory245-coordinate-delta.jsonl": coord_raw,
        ROOT / "theory245-closure-panel.json": json_bytes(closure),
        DIRECTORY / "grammar.jsonl": grammar_raw,
        DIRECTORY / "grammar-manifest.json": json_bytes(grammar),
        ATLAS_DIRECTORY / "manifest.json": json_bytes(atlas),
        ROOT / "halo-deltas/theory245/manifest.json": json_bytes(halo),
        ROOT / "benchmark-clients/manifest-v23.json": json_bytes(benchmark),
        ROOT / "benchmark-clients/manifest.json": json_bytes(benchmark),
    }
    for path, packet in packets.items():
        outputs[ROOT/path] = json_bytes(packet)
    for name, raw in atlas_raw.items():
        outputs[ATLAS_DIRECTORY/f"{name}.jsonl"] = raw
    if write:
        install(outputs, mutable=("benchmark-clients/manifest.json",))
        if digest_value(reconstruct_grammar("atlas-deltas/theory245/grammar-manifest.json")) != grammar["target_digest"]:
            raise PublicationError("installed grammar reconstruction failed")
        if digest_value(fast_materialize("atlas-deltas/theory245/atlas/manifest.json")) != atlas["target_semantic_digest"]:
            raise PublicationError("installed atlas reconstruction failed")
    return closure


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    panel = build(args.write)
    print(json.dumps({"failures": panel["failures"], "checks": panel["check_count"],
                      "atlas_target": panel["atlas_target_digest"]}, indent=2))
