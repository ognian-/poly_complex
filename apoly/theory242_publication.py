#!/usr/bin/env python3
"""Append-only compact Theory 242 atlas, grammar, coordinates, and halo publication."""

import argparse
import copy
import hashlib
import json

from atlas_delta_adapter import canonical as atlas_canonical, digest_value
from theory111_closure import reconstruct_grammar
from theory154_atlas import fast_materialize
from theory237_publication import PublicationError, install, json_bytes
from theory241_common import ROOT, digest, file_digest, load, seal


PARENT_ATLAS = "atlas-deltas/theory241/atlas/manifest.json"
PARENT_GRAMMAR = "atlas-deltas/theory241/grammar-manifest.json"
PARENT_BENCHMARK = "benchmark-clients/manifest-v19.json"
DIRECTORY = ROOT / "atlas-deltas/theory242"
ATLAS_DIRECTORY = DIRECTORY / "atlas"
COLLECTIONS = ("nodes", "edges", "higher_cells", "proof_routes", "residual_signatures")
GUARDS = [
    "selected signed-Fermat fibre, ordered incidence family, and collision germ are distinct bases",
    "rational Chow projector is not a descended generator or integral basis",
    "local Gamma period is not a Fox H contour or global filtered rational comparison",
    "pure-W Hessian is not the mixed-incidence Hessian or full Hodge local scheme",
    "search and sources do not promote; automatic_promotions=0",
]


def sealed(value):
    value = copy.deepcopy(value)
    value.pop("digest", None)
    return seal(value)


def synthesis_bundle():
    raw = sealed(load("theory242-synthesis.json"))
    assert raw["parent_digest"] == load("theory241-synthesis.json")["digest"]
    return raw


def work_manifest():
    rows = []
    for work in range(38241, 38251):
        path = f"work-{work}.md"
        rows.append({"work": work, "path": path, "sha256": file_digest(path)})
    return sealed({"schema": "Theory242-work-manifest-v1", "parent_last_work": 38240,
                   "work_range": [38241, 38250], "records": rows,
                   "record_count": len(rows), "automatic_promotions": 0})


def benchmark_bundle(synthesis):
    parent = load(PARENT_BENCHMARK)
    halo = load("theory242-halo.json")
    packets, entries = {}, []
    for entry in parent["clients"]:
        old = load(entry["path"])
        packet = copy.deepcopy(old)
        packet.pop("digest", None)
        client = halo["clients"][entry["client_id"]]
        if entry["client_id"] == "classical-hodge":
            advances = client["advances"]
            statuses = ["strict-selected-family-advance"] * len(old["hard_obligations"])
            next_input = "compute mixed incidence/complement Hessian, then same-family rational filtered comparison"
        else:
            advances = [client["reason"]] * len(old["hard_obligations"])
            statuses = ["unchanged-open"] * len(old["hard_obligations"])
            next_input = old["campaign_state"]["next_exact_input"]
        packet.update({
            "schema": "BenchmarkClientSpec-v20", "spec_version": 20,
            "previous_packet_digest": old["digest"],
            "campaign_state": {
                "campaign": "Theory242",
                "authority": "append-only selected-family Hodge response and local analytic observer; all hard obligations open",
                "bounded_advances": advances,
                "conditioned_statuses": statuses,
                "remaining_native_inputs": [o["statement"] for o in old["hard_obligations"]],
                "hard_discharges": [], "next_exact_input": next_input,
            },
        })
        packet["version_pins"] = {
            **packet.get("version_pins", {}),
            "Theory242_synthesis_digest": synthesis["digest"],
            "Theory242_search_sha256": file_digest("theory242-search.json"),
            "parent_v19_manifest_digest": parent["digest"],
            "automatic_promotions": 0,
        }
        packet = sealed(packet)
        path = f"benchmark-clients/{entry['client_id']}-v20.json"
        packets[path] = packet
        entries.append({"client_id": entry["client_id"], "path": path,
                        "digest": packet["digest"], "spec_version": 20})
    manifest = sealed({
        "schema": "BenchmarkClientManifest-v20", "registry_version": 20,
        "previous_manifest_path": PARENT_BENCHMARK,
        "previous_manifest_digest": parent["digest"], "clients": entries,
        "policy": parent["policy"], "hard_discharge_count": 0,
        "local_advance_count": 1, "automatic_promotions": 0,
    })
    return packets, manifest


def grammar_bundle():
    parent = reconstruct_grammar(PARENT_GRAMMAR)
    specs = [
        ("RelativeRankOneChowProjector", ["OrderedPlaneDifference", "Square98"], "RelativeChowProjector", "theory242-fold-projector.md", "selected-family-proof", "apoly/theory242_fold_projector.py"),
        ("UnorderedProjectorTransfer", ["RelativeChowProjector", "FreePairSwap"], "UnorderedChowProjector", "theory242-fold-projector.md", "selected-family-proof", None),
        ("LocalMellinFourierPeriod", ["Collision49", "DifferenceRayCycles"], "FourierPeriod49", "theory242-mellin-fourier.md", "local-analytic-proof", "apoly/theory242_mellin_fourier.py"),
        ("SelectedPolarizedSecondResponse", ["SignedFermatAntiPlane", "ThreeTangentDirections"], "PureWObstruction", "theory242-second-response.md", "selected-fibre-proof", "theory242-hessian-candidate.py"),
        ("MixedIncidenceHessian", ["PureWObstruction", "PairIncidenceTangent"], "FullHodgeLocalScheme", "theory242-search-adjudication.md", "open-missing-input", None),
        ("SameFamilyFilteredComparison", ["FourierPeriod49", "RelativeChowProjector"], "RationalFilteredComparison", "theory242-search-adjudication.md", "open-missing-input", None),
        ("NativeFoxHContour", ["LocalGammaPacket", "ContourChamber"], "FoxHPacket", "theory242-mellin-fourier.md", "open-missing-input", None),
    ]
    rows = []
    for i, (name, inputs, output, evidence, status, executor) in enumerate(specs, 1):
        rows.append({
            "id": f"P{len(parent)+i}", "name": "Theory242" + name,
            "arity": len(inputs), "input_sorts": inputs, "output_sort": output,
            "guards": GUARDS, "lane": "theory242-selected-Hodge-response",
            "status": status, "semantic_executable": executor is not None,
            "executor": executor, "residual": "manual native receiver comparison required",
            "evidence": evidence, "work": 38250,
        })
    raw = "".join(atlas_canonical({"ordinal": len(parent)+i, "payload": row})+"\n"
                  for i, row in enumerate(rows)).encode("ascii")
    manifest = {
        "format_version": 2, "kind": "grammar-delta",
        "parent_manifest": PARENT_GRAMMAR,
        "parent_manifest_sha256": file_digest(PARENT_GRAMMAR),
        "parent_length": len(parent), "parent_target_digest": digest_value(parent),
        "delta_path": "atlas-deltas/theory242/grammar.jsonl",
        "delta_sha256": hashlib.sha256(raw).hexdigest(),
        "delta_length": len(rows), "target_length": len(parent)+len(rows),
        "target_digest": digest_value(parent+rows),
    }
    return rows, raw, manifest


def coordinate(identifier, kind, carrier, values, axes, authority, evidence, guards=()):
    typed = {"carrier": carrier, "coefficient": "declared per axis",
             "coordinate_type": kind, "values": values, "axes": axes}
    return {
        "schema": "Theory242-coordinate-object-v1", "id": identifier,
        "coordinate_type": kind, "carrier": carrier,
        "coefficient": "declared per axis", "values": values, "axes": axes,
        "shape": [len(values)], "normalization": "literal exact",
        "observer": kind, "authority": authority, "guards": list(guards),
        "symmetry": [],
        "provenance": {"extractor": "Theory242TypedCoordinate/v1", "path": evidence,
                       "source_sha256": file_digest(evidence)},
        "raw_value_hash": digest(values), "shape_hash": digest([len(values)]),
        "typed_value_hash": digest(typed),
        "semantic_hash": digest({"typed": typed, "guards": list(guards), "authority": authority}),
    }


def coordinate_bundle():
    rows = [
        coordinate("coord-t242-hessian", "SelectedSecondResponseProfile",
                   "signed-Fermat anti-plane pure W", [3, 5, 5],
                   ["pure-tangent-dimension", "polarized-rank", "pure-quadratic-length"],
                   "selected-fibre-proof", "theory242-second-response.json",
                   ["mixed incidence Hessian open"]),
        coordinate("coord-t242-relative-projector", "RelativeChowProjectorProfile",
                   "ordered pair-plane incidence", [98, 1, 2],
                   ["difference-square", "projector-rank", "ordering-degree"],
                   "rational-relative-proof", "theory242-fold-projector.json",
                   ["generator does not descend without sign local system"]),
        coordinate("coord-t242-sign-fold", "NestedSignFoldProfile",
                   "selected split-octic collision", [8, 4, 2, 49, 301, 252],
                   ["deck-order", "kernel-order", "sign-order", "selected-rank", "minus-one-rank", "complement-rank"],
                   "finite-exact", "theory242-fold-projector.json"),
        coordinate("coord-t242-mellin", "LocalMellinFourierProfile",
                   "Brieskorn-Pham collision germ", [64, 49, 0, "3/2"],
                   ["phase-cycles", "Fourier-rank", "phase-average-rank", "t-valuation"],
                   "local-analytic-proof", "theory242-mellin-fourier.json",
                   ["not a global period or Fox H contour"]),
        coordinate("coord-t242-search", "GuardedSearchProfile",
                   "Theory242 typed slice", [16, 14, 7, 7],
                   ["rules", "routes", "checked-selected", "conditional"],
                   "manual-adjudicated", "theory242-search.json"),
    ]
    raw = "".join(atlas_canonical(row)+"\n" for row in rows).encode("ascii")
    parent_count = load("theory241-coordinate-delta.json")["target_count"]
    meta = sealed({
        "schema": "Theory242-coordinate-delta-v1", "parent_count": parent_count,
        "parent_delta": "theory241-coordinate-delta.jsonl",
        "new_count": len(rows), "target_count": parent_count + len(rows),
        "jsonl": "theory242-coordinate-delta.jsonl",
        "jsonl_sha256": hashlib.sha256(raw).hexdigest(), "records": rows,
    })
    return rows, raw, meta


def fibre(authority, receiver):
    return {
        "carrier": "typed-complex", "coefficient": "retained", "grading": "retained",
        "orientation": "retained", "occurrence": "retained", "action": "retained",
        "filtration": "retained", "effectivity": "retained",
        "observer_family": "retained", "receiver": receiver,
        "source_version": "retained", "residual_family": "retained",
        "authority": authority, "registry_version": "Theory242-v1",
    }


def atlas_bundle(coords, coord_meta, synthesis):
    parent = fast_materialize(PARENT_ATLAS)
    new = {name: [] for name in COLLECTIONS}
    nodes, edges, cells, routes, residuals = (new[n] for n in COLLECTIONS)
    nodes.append({"id": "t242-theory", "name": "Theory242 second response and sign-period geometry",
                  "rank": 157, "lineage": "theory242", "status": "mixed-authority",
                  "carrier": "theory242-synthesis.json", "fiber": fibre("mixed-authority", "theory")})
    edges.append({"id": "t242-e-parent", "source": "t241-theory", "target": "t242-theory",
                  "kind": "selected-Hodge-follow-up", "strength": "append-only", "lossy": False,
                  "open_frontier": True, "reflects": True, "guards": GUARDS,
                  "evidence": "theory242-synthesis.json"})
    clients = [
        ("hessian", "selected second IVHS response", "selected-fibre-proof", "theory242-second-response.json"),
        ("fold", "relative projector and nested fold", "mixed-exact", "theory242-fold-projector.json"),
        ("mellin", "local Mellin-Fourier period", "local-analytic-proof", "theory242-mellin-fourier.json"),
        ("rdic", "psRDIC response chart", "typed-chart", "theory242-psrdic-response-chart.md"),
        ("search", "guarded adapter search", "manual-adjudicated", "theory242-search.json"),
        ("corpus", "pinned mirrored sources", "source-scoped", "theory242-corpus.md"),
        ("halo", "four-client conditioned halo", "manual-advisory", "theory242-halo.json"),
        ("formal", "selective Lean kernels", "kernel-checked-algebra", "theory242-formal.md"),
    ]
    for slug, name, authority, carrier in clients:
        identifier = "t242-client-" + slug
        nodes.append({"id": identifier, "name": name, "rank": 8,
                      "lineage": "theory242-client", "status": authority,
                      "carrier": carrier, "fiber": fibre(authority, slug)})
        edges.append({"id": "t242-e-client-"+slug, "source": identifier,
                      "target": "t242-theory", "kind": "scoped-client-of-campaign",
                      "strength": authority, "lossy": False, "open_frontier": True,
                      "reflects": True, "guards": GUARDS, "evidence": carrier})
    for row in coords:
        slug = row["id"].removeprefix("coord-t242-")
        identifier = "t242-coord-"+slug
        nodes.append({"id": identifier, "name": row["coordinate_type"],
                      "rank": 9, "lineage": "theory242-coordinate",
                      "status": row["authority"], "carrier": row["provenance"]["path"],
                      "features": [row["semantic_hash"]],
                      "fiber": fibre(row["authority"], "coord-"+slug)})
        edges.append({"id": "t242-e-coord-"+slug, "source": identifier,
                      "target": "t242-theory", "kind": "typed-coordinate-of-campaign",
                      "strength": row["authority"], "lossy": False,
                      "open_frontier": False, "reflects": True,
                      "guards": GUARDS, "evidence": row["provenance"]["path"]})
    cells.extend([
        {"id": "t242-cell-sign-response", "name": "sign and response chart",
         "rank": 24, "status": "guarded-cross-chart",
         "incidence": ["t242-client-fold", "t242-client-mellin", "t242-client-rdic"],
         "fiber": fibre("mixed-guarded", "sign-response")},
        {"id": "t242-cell-Hodge-fork", "name": "selected Hodge fork",
         "rank": 25, "status": "guarded-cross-chart",
         "incidence": ["t242-client-hessian", "t242-client-search", "t242-client-corpus"],
         "fiber": fibre("mixed-guarded", "Hodge-fork")},
    ])
    cells.append({"id": "t242-cell-unified", "name": "Theory242 guarded synthesis",
                  "rank": 40, "status": "guarded-cross-chart",
                  "incidence": ["t242-cell-sign-response", "t242-cell-Hodge-fork",
                                "t242-client-halo", "t242-client-formal"],
                  "fiber": fibre("mixed-guarded", "unified")})
    for route in load("theory242-search.json")["routes"]:
        routes.append({"id": route["id"], "role": "guarded-adapter-search",
                       "status": route["status"], "evidence": "theory242-search-adjudication.md",
                       "route": route["rules"], "authority": "manual-scoped",
                       "residual": route["guard_debt"]})
    for i, text in enumerate(synthesis["successor_frontier"], 1):
        rid = f"T242-SUCCESSOR-{i:02d}"
        routes.append({"id": rid, "role": "ranked-successor", "status": "open",
                       "evidence": "theory242-synthesis.json", "route": [text],
                       "authority": "manual-scoped", "residual": [text]})
        residuals.append({"id": f"T242-RESIDUAL-{i:02d}",
                          "carrier": "t242-theory", "observer": "successor native debt",
                          "kernel": text, "zero_means": "native discharge of the named input",
                          "status": "open", "guards": GUARDS,
                          "fiber": fibre("standing-open", "successor")})
    overlay = copy.deepcopy(load(PARENT_ATLAS)["top_level_overlay"])
    overlay.update({
        "format_version": 2, "identifier": "Coh_poly/Theory242-response-sign-period/v1",
        "parent": PARENT_ATLAS, "work": 38250,
        "grammar": "atlas-deltas/theory242/grammar-manifest.json",
        "halo": "halo-deltas/theory242/manifest.json",
        "benchmark_registry": "benchmark-clients/manifest-v20.json",
        "coordinate_registry": {"parent_count": coord_meta["parent_count"],
                                "delta": coord_meta["jsonl"],
                                "count": coord_meta["target_count"]},
        "global_counts": {n: len(parent[n])+len(new[n]) for n in COLLECTIONS},
        "new_counts": {n: len(new[n]) for n in COLLECTIONS},
        "global_frontiers": list(parent.get("global_frontiers", []))
                            + [r["id"] for r in residuals],
        "aggregate_theorem": synthesis["headline_discoveries"][0],
        "authority": "selected-family exact mathematics and guards; no automatic promotion",
    })
    target = dict(overlay)
    target.update({n: parent[n]+new[n] for n in COLLECTIONS})
    raws, collections, deltas = {}, {}, {}
    for name in COLLECTIONS:
        start, rows = len(parent[name]), new[name]
        raw = "".join(atlas_canonical({"collection": name, "ordinal": start+i,
                                       "payload": row})+"\n"
                      for i, row in enumerate(rows)).encode("ascii")
        raws[name] = raw
        collections[name] = {"parent_length": start, "delta_length": len(rows),
                             "target_length": start+len(rows),
                             "target_collection_digest": digest_value(parent[name]+rows)}
        deltas[name] = {"path": f"atlas-deltas/theory242/atlas/{name}.jsonl",
                        "file_sha256": hashlib.sha256(raw).hexdigest(),
                        "record_count": len(rows)}
    manifest = {
        "format_version": 2, "parent_manifest": PARENT_ATLAS,
        "parent_manifest_sha256": file_digest(PARENT_ATLAS),
        "parent_semantic_digest": digest_value(parent),
        "collections": collections, "deltas": deltas,
        "top_level_overlay": overlay,
        "target_semantic_digest": digest_value(target),
    }
    node_ids = {row["id"] for row in target["nodes"]}
    all_ids = node_ids | {row["id"] for row in target["higher_cells"]}
    for row in edges:
        if row["source"] not in node_ids or row["target"] not in node_ids:
            raise PublicationError(f"bad edge endpoint: {row['id']}")
    for row in cells:
        if any(identifier not in all_ids for identifier in row["incidence"]):
            raise PublicationError(f"bad incidence: {row['id']}")
    for name in COLLECTIONS:
        ids = [row["id"] for row in new[name]]
        if len(ids) != len(set(ids)) or set(ids) & {row["id"] for row in parent[name]}:
            raise PublicationError(f"atlas ID collision: {name}")
    return parent, new, target, raws, manifest


def halo_manifest():
    paths = ["theory242-blind-halo.md", "theory242-corpus.md",
             "theory242-conditioned-halo.md", "theory242-halo.json",
             "theory242-search-adjudication.md"]
    packets = [{"path": path, "sha256": file_digest(path)} for path in paths]
    return sealed({
        "schema": "Theory242-halo-delta-manifest-v1", "campaign": "Theory242",
        "parent_manifest": "halo-deltas/theory241/manifest.json",
        "parent_manifest_sha256": file_digest("halo-deltas/theory241/manifest.json"),
        "blind_input_manifest": PARENT_BENCHMARK,
        "published_registry_manifest": "benchmark-clients/manifest-v20.json",
        "blind_isolation": "fresh blind sentinel before candidate and source exposure",
        "packet_count": len(packets), "packets": packets,
        "automatic_promotions": 0,
    })


def build(write=False):
    synthesis = synthesis_bundle()
    works = work_manifest()
    benchmark_packets, benchmark_manifest = benchmark_bundle(synthesis)
    grammar_rows, grammar_raw, grammar_manifest = grammar_bundle()
    coords, coord_raw, coord_meta = coordinate_bundle()
    parent, new, target, atlas_raw, atlas_manifest = atlas_bundle(coords, coord_meta, synthesis)
    halo = halo_manifest()
    search = load("theory242-search.json")
    checks = {
        "ten_work_records": works["record_count"] == 10,
        "all_hard_obligations_open": all(o["status"] == "open" for p in benchmark_packets.values()
                                         for o in p["hard_obligations"]),
        "four_benchmark_clients": len(benchmark_packets) == 4,
        "one_deep_three_nochange": load("theory242-halo.json")["deep_client_count"] == 1
                                   and load("theory242-halo.json")["no_change_count"] == 3,
        "fourteen_routes_manually_adjudicated": len(search["routes"]) == 14,
        "Hessian_exact": load("theory242-second-response-check.json")["rank_five"] is True,
        "fold_exact": load("theory242-fold-projector-check.json")["failures"] == 0,
        "Mellin_exact": load("theory242-mellin-fourier-check.json")["failures"] == 0,
        "independent_exact": load("theory242-independent.json")["failures"] == 0,
        "policy_zero_promotion": load("theory242-policy.json")["automatic_promotions"] == 0,
        "grammar_reconstructs": digest_value(reconstruct_grammar(PARENT_GRAMMAR)+grammar_rows)
                                == grammar_manifest["target_digest"],
        "atlas_target_exact": digest_value(target) == atlas_manifest["target_semantic_digest"],
        "five_coordinates": len(coords) == 5 and coord_meta["parent_count"] == 407,
        "no_hard_discharge": synthesis["benchmark_results"]["hard_discharges"] == 0,
        "zero_automatic_promotions": synthesis["automatic_promotions"] == 0,
    }
    closure = sealed({
        "schema": "Theory242-publication-closure-v1", "checks": checks,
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
        ROOT / "theory242-synthesis.json": json_bytes(synthesis),
        ROOT / "theory242-work-manifest.json": json_bytes(works),
        ROOT / "theory242-coordinate-delta.json": json_bytes(coord_meta),
        ROOT / "theory242-coordinate-delta.jsonl": coord_raw,
        ROOT / "theory242-closure-panel.json": json_bytes(closure),
        DIRECTORY / "grammar.jsonl": grammar_raw,
        DIRECTORY / "grammar-manifest.json": json_bytes(grammar_manifest),
        ATLAS_DIRECTORY / "manifest.json": json_bytes(atlas_manifest),
        ROOT / "halo-deltas/theory242/manifest.json": json_bytes(halo),
        ROOT / "benchmark-clients/manifest-v20.json": json_bytes(benchmark_manifest),
        ROOT / "benchmark-clients/manifest.json": json_bytes(benchmark_manifest),
    }
    for path, packet in benchmark_packets.items():
        outputs[ROOT / path] = json_bytes(packet)
    for name, raw in atlas_raw.items():
        outputs[ATLAS_DIRECTORY / f"{name}.jsonl"] = raw
    if write:
        install(outputs, mutable=("benchmark-clients/manifest.json",
                                  "theory242-synthesis.json"))
        assert digest_value(reconstruct_grammar("atlas-deltas/theory242/grammar-manifest.json")) == grammar_manifest["target_digest"]
        assert digest_value(fast_materialize("atlas-deltas/theory242/atlas/manifest.json")) == atlas_manifest["target_semantic_digest"]
    return closure


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    closure = build(args.write)
    print(json.dumps({"failures": closure["failures"],
                      "checks": closure["check_count"],
                      "atlas_target": closure["atlas_target_digest"]}, indent=2))
