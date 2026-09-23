#!/usr/bin/env python3
"""Append-only Theory243 atlas/grammar/coordinate/benchmark publication."""

import argparse
import copy
import hashlib
import json

from atlas_delta_adapter import canonical as atlas_canonical, digest_value
from theory111_closure import reconstruct_grammar
from theory154_atlas import fast_materialize
from theory237_publication import PublicationError, install, json_bytes
from theory241_common import ROOT, digest, file_digest, load, seal


PARENT_ATLAS = "atlas-deltas/theory242/atlas/manifest.json"
PARENT_GRAMMAR = "atlas-deltas/theory242/grammar-manifest.json"
PARENT_BENCHMARK = "benchmark-clients/manifest-v20.json"
DIRECTORY = ROOT / "atlas-deltas/theory243"
ATLAS_DIRECTORY = DIRECTORY / "atlas"
COLLECTIONS = ("nodes", "edges", "higher_cells", "proof_routes", "residual_signatures")
GUARDS = [
    "selected smooth Hodge fibre, local collision germ and Fermat surface are distinct receivers",
    "period Hermitian frame is not rational bilinear Chow polarization or a geometric cycle map",
    "root half-phase, orientation, Tate, double-locus and 2-primary guards remain",
    "surface algebraicity does not imply native local/global octic algebraic realization",
    "second-order obstruction is not full Hodge local scheme or arbitrary-class Hodge theorem",
    "automatic_promotions=0",
]


def sealed(value):
    value = copy.deepcopy(value)
    value.pop("digest", None)
    return seal(value)


def work_manifest():
    rows = [{"work": n, "path": f"work-{n}.md", "sha256": file_digest(f"work-{n}.md")}
            for n in range(38251, 38260)]
    return sealed({"schema": "Theory243-work-manifest-v1", "parent_last_work": 38250,
                   "work_range": [38251, 38259], "record_count": len(rows),
                   "records": rows, "automatic_promotions": 0})


def benchmark_bundle(synthesis):
    parent = load(PARENT_BENCHMARK)
    halo = load("theory243-halo.json")
    packets, entries = {}, []
    for entry in parent["clients"]:
        old = load(entry["path"])
        packet = copy.deepcopy(old)
        packet.pop("digest", None)
        client = halo["clients"][entry["client_id"]]
        if entry["client_id"] == "classical-hodge":
            advances = client["advances"]
            statuses = ["strict-selected-family-advance"] * len(old["hard_obligations"])
            next_input = "construct explicit algebraic Thom-Sebastiani and rational ray-to-exceptional Chow maps, then higher incidence jets"
        else:
            advances = [client["reason"]]
            statuses = ["unchanged-open"] * len(old["hard_obligations"])
            next_input = old["campaign_state"]["next_exact_input"]
        packet.update({
            "schema": "BenchmarkClientSpec-v21", "spec_version": 21,
            "previous_packet_digest": old["digest"],
            "campaign_state": {
                "campaign": "Theory243", "authority": "selected-family exact and local surface results; all hard obligations open",
                "bounded_advances": advances, "conditioned_statuses": statuses,
                "remaining_native_inputs": [o["statement"] for o in old["hard_obligations"]],
                "hard_discharges": [], "next_exact_input": next_input,
            },
        })
        packet["version_pins"] = {
            **packet.get("version_pins", {}),
            "Theory243_synthesis_digest": synthesis["digest"],
            "Theory243_search_sha256": file_digest("theory243-search.json"),
            "parent_v20_manifest_digest": parent["digest"],
            "automatic_promotions": 0,
        }
        packet = sealed(packet)
        path = f"benchmark-clients/{entry['client_id']}-v21.json"
        packets[path] = packet
        entries.append({"client_id": entry["client_id"], "path": path,
                        "digest": packet["digest"], "spec_version": 21})
    manifest = sealed({
        "schema": "BenchmarkClientManifest-v21", "registry_version": 21,
        "previous_manifest_path": PARENT_BENCHMARK,
        "previous_manifest_digest": parent["digest"], "clients": entries,
        "policy": parent["policy"], "hard_discharge_count": 0,
        "local_advance_count": 1, "automatic_promotions": 0,
    })
    return packets, manifest


def grammar_bundle():
    parent = reconstruct_grammar(PARENT_GRAMMAR)
    specs = [
        ("FullMixedIncidenceHessian", ["SignedFermatAntiPlane", "PairIncidenceTangent", "NormalDirection"], "SelectedSecondOrderObstruction", "theory243-mixed.md", "selected-fibre-proof", "theory243-mixed-candidate.py"),
        ("GammaReflectionFrame", ["LocalMellinPeriod64", "BranchOrientation"], "CyclotomicPeriodFrame", "theory243-period-frame.md", "local-analytic-proof", "apoly/theory243_period_frame.py"),
        ("CycleGreenSupport", ["PeriodCycleLaplacian", "C8Incidence"], "ChowGramShape49", "theory243-period-frame.md", "exact-frame-only", "apoly/theory243_period_frame.py"),
        ("ProperFilteredNearby", ["ProperReducedSNC", "MixedHodgeModule"], "ProperFilteredGM", "theory243-corpus.md", "source-scoped", None),
        ("RationalRayToExceptionalChow", ["ProperFilteredGM", "LocalRayCycles", "ExceptionalChow"], "RationalPeriodChowMap", "theory243-search-adjudication.md", "open-missing-input", None),
        ("FermatRationalHodgeOrbits", ["FermatSurface", "GaloisOrbit"], "RationalHodge175", "theory243-orthogonal-candidate.md", "local-cohomological-proof", "theory243-orthogonal-candidate.py"),
        ("FermatThreeLinePairings", ["FermatSurface", "ThreePairings"], "LineSpan127", "theory243-orthogonal-candidate.md", "surface-algebraic-proof", "theory243-orthogonal-candidate.py"),
        ("AlgebraicThomSebastianiLift", ["FermatLines", "LocalMilnor", "SemistableChow"], "GlobalChowComplement", "theory243-search-adjudication.md", "open-missing-input", None),
        ("HigherIncidenceIVHS", ["PairIncidenceTangent", "SelectedSecondOrderObstruction"], "FullHodgeLocalScheme", "theory243-search-adjudication.md", "open-missing-input", None),
    ]
    rows = []
    for i, (name, inputs, output, evidence, status, executor) in enumerate(specs, 1):
        rows.append({
            "id": f"P{len(parent)+i}", "name": "Theory243" + name,
            "arity": len(inputs), "input_sorts": inputs, "output_sort": output,
            "guards": GUARDS, "lane": "theory243-mixed-period-surface-Hodge",
            "status": status, "semantic_executable": executor is not None,
            "executor": executor, "residual": "manual receiver-local adjudication required",
            "evidence": evidence, "work": 38259,
        })
    raw = "".join(atlas_canonical({"ordinal": len(parent)+i, "payload": row}) + "\n"
                  for i, row in enumerate(rows)).encode("ascii")
    manifest = {
        "format_version": 2, "kind": "grammar-delta", "parent_manifest": PARENT_GRAMMAR,
        "parent_manifest_sha256": file_digest(PARENT_GRAMMAR),
        "parent_length": len(parent), "parent_target_digest": digest_value(parent),
        "delta_path": "atlas-deltas/theory243/grammar.jsonl",
        "delta_sha256": hashlib.sha256(raw).hexdigest(),
        "delta_length": len(rows), "target_length": len(parent)+len(rows),
        "target_digest": digest_value(parent+rows),
    }
    return rows, raw, manifest


def coordinate(identifier, kind, carrier, values, axes, authority, evidence, guards=()):
    typed = {"carrier": carrier, "coefficient": "declared per axis",
             "coordinate_type": kind, "values": values, "axes": axes}
    return {
        "schema": "Theory243-coordinate-object-v1", "id": identifier,
        "coordinate_type": kind, "carrier": carrier,
        "coefficient": "declared per axis", "values": values, "axes": axes,
        "shape": [len(values)], "normalization": "literal exact", "observer": kind,
        "authority": authority, "guards": list(guards), "symmetry": [],
        "provenance": {"extractor": "Theory243TypedCoordinate/v1", "path": evidence,
                       "source_sha256": file_digest(evidence)},
        "raw_value_hash": digest(values), "shape_hash": digest([len(values)]),
        "typed_value_hash": digest(typed),
        "semantic_hash": digest({"typed": typed, "guards": list(guards), "authority": authority}),
    }


def coordinate_bundle():
    rows = [
        coordinate("coord-t243-mixed", "FullMixedResponseProfile",
                   "selected signed-Fermat anti-plane Hodge tangent", [14, 3, 5, 0, 19305],
                   ["plane-motion-dimension", "normal-dimension", "observers", "mixed-block-rank", "exact-monomial-checks"],
                   "selected-fibre-proof", "theory243-mixed-candidate-check.json",
                   ["full higher-order Hodge scheme open"]),
        coordinate("coord-t243-period-metric", "PeriodCycleLaplacianProfile",
                   "local collision period frame", [8, 7, 49, 98, -14, 2, 25, 24],
                   ["cycle-vertices", "cycle-Laplacian-rank", "frame-rank", "Chow-diagonal", "Chow-one-shared", "Chow-none-shared", "bilinear-positive", "bilinear-negative"],
                   "local-analytic-frame-proof", "theory243-period-frame.json",
                   ["Hermitian is not rational bilinear polarization", "root half-phase and Tate guards"]),
        coordinate("coord-t243-surface-hodge", "FermatSurfaceSignHodgeProfile",
                   "primitive Fermat octic surface with Tate twist", [301, 35, 231, 35, 175, 126],
                   ["sign-rank", "H31", "H22", "H13", "rational-Hodge-rank", "non-Hodge-rank"],
                   "local-cohomological-proof", "theory243-orthogonal.json",
                   ["cohomological Thom-Sebastiani is not algebraic lift"]),
        coordinate("coord-t243-lines", "FermatLineSpanProfile",
                   "Fermat octic surface", [192, 49, 127, 78, 48],
                   ["line-count", "one-pairing-rank", "three-pairing-rank", "extra-line-directions", "nonline-Hodge-directions"],
                   "surface-algebraic-proof", "theory243-orthogonal.json",
                   ["line classes not yet global octic Chow complement"]),
        coordinate("coord-t243-search", "GuardedSearchProfile",
                   "Theory243 typed slice", [18, 21, 10, 11],
                   ["rules", "routes", "guard-free", "guarded"],
                   "manual-adjudicated", "theory243-search.json"),
    ]
    raw = "".join(atlas_canonical(row) + "\n" for row in rows).encode("ascii")
    parent_count = load("theory242-coordinate-delta.json")["target_count"]
    meta = sealed({
        "schema": "Theory243-coordinate-delta-v1", "parent_count": parent_count,
        "parent_delta": "theory242-coordinate-delta.jsonl", "new_count": len(rows),
        "target_count": parent_count+len(rows),
        "jsonl": "theory243-coordinate-delta.jsonl",
        "jsonl_sha256": hashlib.sha256(raw).hexdigest(), "records": rows,
    })
    return rows, raw, meta


def fibre(authority, receiver):
    return {
        "carrier": "typed-complex", "coefficient": "retained", "grading": "retained",
        "orientation": "retained", "occurrence": "retained", "action": "retained",
        "filtration": "retained", "effectivity": "retained", "observer_family": "retained",
        "receiver": receiver, "source_version": "retained", "residual_family": "retained",
        "authority": authority, "registry_version": "Theory243-v1",
    }


def atlas_bundle(coords, coord_meta, synthesis):
    parent = fast_materialize(PARENT_ATLAS)
    new = {name: [] for name in COLLECTIONS}
    nodes, edges, cells, routes, residuals = (new[n] for n in COLLECTIONS)
    nodes.append({"id": "t243-theory", "name": "Theory243 mixed response, period metric and surface complement",
                  "rank": 158, "lineage": "theory243", "status": "mixed-authority",
                  "carrier": "theory243-synthesis.json", "fiber": fibre("mixed-authority", "theory")})
    edges.append({"id": "t243-e-parent", "source": "t242-theory", "target": "t243-theory",
                  "kind": "selected-Hodge-follow-up", "strength": "append-only", "lossy": False,
                  "open_frontier": True, "reflects": True, "guards": GUARDS,
                  "evidence": "theory243-synthesis.json"})
    clients = [
        ("mixed", "full mixed incidence response", "selected-fibre-proof", "theory243-mixed.md"),
        ("period", "period cycle-Laplacian frame", "local-analytic-frame-proof", "theory243-period-frame.md"),
        ("surface", "Fermat surface sign complement", "local-cohomological-proof", "theory243-orthogonal.json"),
        ("source", "proper/local Gauss-Manin source guard", "source-scoped", "theory243-corpus.md"),
        ("search", "guarded route search", "manual-adjudicated", "theory243-search.json"),
        ("policy", "verifier-constrained route policy", "evaluated-no-update", "theory243-policy.json"),
        ("halo", "four-client conditioned halo", "manual-advisory", "theory243-halo.json"),
        ("formal", "selective Lean finite kernel", "kernel-checked-algebra", "theory243-formal.md"),
    ]
    for slug, name, authority, carrier in clients:
        ident = "t243-client-" + slug
        nodes.append({"id": ident, "name": name, "rank": 8,
                      "lineage": "theory243-client", "status": authority,
                      "carrier": carrier, "fiber": fibre(authority, slug)})
        edges.append({"id": "t243-e-client-"+slug, "source": ident,
                      "target": "t243-theory", "kind": "scoped-client-of-campaign",
                      "strength": authority, "lossy": False, "open_frontier": True,
                      "reflects": True, "guards": GUARDS, "evidence": carrier})
    for row in coords:
        slug = row["id"].removeprefix("coord-t243-")
        ident = "t243-coord-" + slug
        nodes.append({"id": ident, "name": row["coordinate_type"], "rank": 9,
                      "lineage": "theory243-coordinate", "status": row["authority"],
                      "carrier": row["provenance"]["path"],
                      "features": [row["semantic_hash"]],
                      "fiber": fibre(row["authority"], "coord-"+slug)})
        edges.append({"id": "t243-e-coord-"+slug, "source": ident,
                      "target": "t243-theory", "kind": "typed-coordinate-of-campaign",
                      "strength": row["authority"], "lossy": False,
                      "open_frontier": False, "reflects": True, "guards": GUARDS,
                      "evidence": row["provenance"]["path"]})
    cells.extend([
        {"id": "t243-cell-second-response", "name": "mixed Hodge second-response chart",
         "rank": 24, "status": "selected-exact", "incidence": ["t243-client-mixed", "t243-client-halo"],
         "fiber": fibre("selected-exact", "second-response")},
        {"id": "t243-cell-period-metric", "name": "period spectral/Chow shape chart",
         "rank": 24, "status": "guarded-frame", "incidence": ["t243-client-period", "t243-client-source", "t243-client-formal"],
         "fiber": fibre("guarded-frame", "period-metric")},
        {"id": "t243-cell-surface-complement", "name": "Fermat surface Hodge/line chart",
         "rank": 24, "status": "guarded-cohomological", "incidence": ["t243-client-surface", "t243-client-search"],
         "fiber": fibre("guarded-cohomological", "surface-complement")},
    ])
    cells.append({"id": "t243-cell-unified", "name": "Theory243 guarded synthesis",
                  "rank": 40, "status": "guarded-cross-chart",
                  "incidence": ["t243-cell-second-response", "t243-cell-period-metric",
                                "t243-cell-surface-complement", "t243-client-policy"],
                  "fiber": fibre("mixed-guarded", "unified")})
    for route in load("theory243-search.json")["routes"]:
        routes.append({"id": route["id"], "role": "guarded-adapter-search",
                       "status": "conditional" if route["guard_debt"] else "checked-in-native-receiver",
                       "evidence": "theory243-search-adjudication.md", "route": route["rules"],
                       "authority": "manual-scoped", "residual": route["guard_debt"]})
    for i, item in enumerate(synthesis["successor_frontier"], 1):
        rid = f"T243-SUCCESSOR-{i:02d}"
        routes.append({"id": rid, "role": "ranked-successor", "status": "open",
                       "evidence": "theory243-synthesis.json", "route": [item],
                       "authority": "manual-scoped", "residual": [item]})
        residuals.append({"id": f"T243-RESIDUAL-{i:02d}",
                          "carrier": "t243-theory", "observer": "successor native debt",
                          "kernel": item, "zero_means": "native discharge of named input",
                          "status": "open", "guards": GUARDS,
                          "fiber": fibre("standing-open", "successor")})
    overlay = copy.deepcopy(load(PARENT_ATLAS)["top_level_overlay"])
    overlay.update({
        "format_version": 2, "identifier": "Coh_poly/Theory243-mixed-period-surface/v1",
        "parent": PARENT_ATLAS, "work": 38259,
        "grammar": "atlas-deltas/theory243/grammar-manifest.json",
        "halo": "halo-deltas/theory243/manifest.json",
        "benchmark_registry": "benchmark-clients/manifest-v21.json",
        "coordinate_registry": {"parent_count": coord_meta["parent_count"],
                                "delta": coord_meta["jsonl"], "count": coord_meta["target_count"]},
        "global_counts": {n: len(parent[n])+len(new[n]) for n in COLLECTIONS},
        "new_counts": {n: len(new[n]) for n in COLLECTIONS},
        "global_frontiers": list(parent.get("global_frontiers", [])) + [r["id"] for r in residuals],
        "aggregate_theorem": synthesis["headline_discoveries"][0],
        "authority": "selected-family and surface exact mathematics with native guards; no automatic promotion",
    })
    target = dict(overlay)
    target.update({n: parent[n]+new[n] for n in COLLECTIONS})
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
        deltas[name] = {"path": f"atlas-deltas/theory243/atlas/{name}.jsonl",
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
    if any(any(ident not in node_ids | cell_ids for ident in row["incidence"]) for row in cells):
        raise PublicationError("bad higher-cell incidence")
    for name in COLLECTIONS:
        ids = [row["id"] for row in new[name]]
        if len(ids) != len(set(ids)) or set(ids) & {row["id"] for row in parent[name]}:
            raise PublicationError(f"atlas ID collision: {name}")
    return new, target, raws, manifest


def halo_manifest():
    paths = ["theory243-blind-halo.md", "theory243-corpus.md",
             "theory243-conditioned-halo.md", "theory243-halo.json",
             "theory243-search-adjudication.md"]
    packets = [{"path": path, "sha256": file_digest(path)} for path in paths]
    return sealed({
        "schema": "Theory243-halo-delta-manifest-v1", "campaign": "Theory243",
        "parent_manifest": "halo-deltas/theory242/manifest.json",
        "parent_manifest_sha256": file_digest("halo-deltas/theory242/manifest.json"),
        "blind_input_manifest": PARENT_BENCHMARK,
        "published_registry_manifest": "benchmark-clients/manifest-v21.json",
        "blind_isolation": "fresh blind sentinel before candidate and source exposure",
        "packet_count": len(packets), "packets": packets,
        "automatic_promotions": 0,
    })


def build(write=False):
    synthesis = sealed(load("theory243-synthesis.json"))
    assert synthesis["parent_digest"] == load("theory242-synthesis.json")["digest"]
    works = work_manifest()
    benchmark_packets, benchmark_manifest = benchmark_bundle(synthesis)
    grammar_rows, grammar_raw, grammar_manifest = grammar_bundle()
    coords, coord_raw, coord_meta = coordinate_bundle()
    new, target, atlas_raw, atlas_manifest = atlas_bundle(coords, coord_meta, synthesis)
    halo = halo_manifest()
    checks = {
        "nine_work_records": works["record_count"] == 9,
        "four_clients_all_hard_open": len(benchmark_packets) == 4 and all(
            o["status"] == "open" for packet in benchmark_packets.values()
            for o in packet["hard_obligations"]),
        "one_deep_three_nochange": load("theory243-halo.json")["deep_client_count"] == 1
                                   and load("theory243-halo.json")["no_change_count"] == 3,
        "mixed_exact": load("theory243-mixed-candidate-check.json")["all_octic_monomial_formula_entries"] == 19305,
        "period_exact": load("theory243-period-frame.json")["failures"] == 0,
        "surface_exact": load("theory243-orthogonal.json")["failures"] == 0,
        "twentyone_routes": len(load("theory243-search.json")["routes"]) == 21,
        "policy_zero_promotion": load("theory243-policy.json")["automatic_promotions"] == 0,
        "grammar_reconstructs": digest_value(reconstruct_grammar(PARENT_GRAMMAR)+grammar_rows)
                                == grammar_manifest["target_digest"],
        "atlas_target_exact": digest_value(target) == atlas_manifest["target_semantic_digest"],
        "five_coordinates": len(coords) == 5 and coord_meta["parent_count"] == 412,
        "zero_hard_discharge": synthesis["benchmark_results"]["hard_discharges"] == 0,
        "zero_automatic_promotions": synthesis["automatic_promotions"] == 0,
    }
    closure = sealed({
        "schema": "Theory243-publication-closure-v1", "checks": checks,
        "check_count": len(checks), "passed": sum(checks.values()),
        "failures": sum(not value for value in checks.values()),
        "synthesis_digest": synthesis["digest"], "work_manifest_digest": works["digest"],
        "halo_manifest_digest": halo["digest"],
        "benchmark_manifest_digest": benchmark_manifest["digest"],
        "grammar_target_digest": grammar_manifest["target_digest"],
        "atlas_target_digest": atlas_manifest["target_semantic_digest"],
        "coordinate_delta_digest": coord_meta["digest"],
        "historical_work_replays": 0, "automatic_promotions": 0,
    })
    if closure["failures"]:
        raise PublicationError(f"closure failures: {[k for k,v in checks.items() if not v]}")
    outputs = {
        ROOT / "theory243-synthesis.json": json_bytes(synthesis),
        ROOT / "theory243-work-manifest.json": json_bytes(works),
        ROOT / "theory243-coordinate-delta.json": json_bytes(coord_meta),
        ROOT / "theory243-coordinate-delta.jsonl": coord_raw,
        ROOT / "theory243-closure-panel.json": json_bytes(closure),
        DIRECTORY / "grammar.jsonl": grammar_raw,
        DIRECTORY / "grammar-manifest.json": json_bytes(grammar_manifest),
        ATLAS_DIRECTORY / "manifest.json": json_bytes(atlas_manifest),
        ROOT / "halo-deltas/theory243/manifest.json": json_bytes(halo),
        ROOT / "benchmark-clients/manifest-v21.json": json_bytes(benchmark_manifest),
        ROOT / "benchmark-clients/manifest.json": json_bytes(benchmark_manifest),
    }
    for path, packet in benchmark_packets.items():
        outputs[ROOT / path] = json_bytes(packet)
    for name, raw in atlas_raw.items():
        outputs[ATLAS_DIRECTORY / f"{name}.jsonl"] = raw
    if write:
        install(outputs, mutable=("benchmark-clients/manifest.json", "theory243-synthesis.json"))
        assert digest_value(reconstruct_grammar("atlas-deltas/theory243/grammar-manifest.json")) == grammar_manifest["target_digest"]
        assert digest_value(fast_materialize("atlas-deltas/theory243/atlas/manifest.json")) == atlas_manifest["target_semantic_digest"]
    return closure


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    closure = build(args.write)
    print(json.dumps({"failures": closure["failures"], "checks": closure["check_count"],
                      "atlas_target": closure["atlas_target_digest"]}, indent=2))
