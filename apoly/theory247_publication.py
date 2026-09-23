#!/usr/bin/env python3
"""Deterministic append-only Theory247 publication after local adjudication."""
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


PARENT_ATLAS = "atlas-deltas/theory246/atlas/manifest.json"
PARENT_GRAMMAR = "atlas-deltas/theory246/grammar-manifest.json"
PARENT_BENCHMARK = "benchmark-clients/manifest-v24.json"
DIRECTORY = ROOT / "atlas-deltas/theory247"
ATLAS_DIRECTORY = DIRECTORY / "atlas"
COLLECTIONS = ("nodes", "edges", "higher_cells", "proof_routes", "residual_signatures")
GUARDS = [
    "same fixed Fermat fibre is not an arbitrary nonsplit octic",
    "rational Hodge rank is not complex h22; source and target Chow grading retained",
    "branch, deck character, orientation, Tate twist and integral 2-primary data retained",
    "source theorem, finite calculation, receiver-local proof and open native map separated",
    "search and policy propose only; automatic_promotions=0",
]


def sealed(value):
    row = copy.deepcopy(value)
    row.pop("digest", None)
    return seal(row)


def work_manifest():
    rows = [{"work": n, "path": f"work-{n}.md", "sha256": file_digest(f"work-{n}.md")}
            for n in range(38293, 38305)]
    return sealed({"schema": "Theory247-work-manifest-v1", "parent_last_work": 38292,
                   "work_range": [38293, 38304], "record_count": len(rows),
                   "records": rows, "automatic_promotions": 0})


def benchmark_bundle(synthesis):
    parent = load(PARENT_BENCHMARK)
    packets, entries = {}, []
    for item in parent["clients"]:
        old = load(item["path"])
        packet = copy.deepcopy(old)
        packet.pop("digest", None)
        hodge = item["client_id"] == "classical-hodge"
        packet.update({"schema": "BenchmarkClientSpec-v25", "spec_version": 25,
                       "previous_packet_digest": old["digest"],
                       "campaign_state": {
                           "campaign": "Theory247",
                           "authority": ("receiver-local fixed-Fermat Hodge/regulator advances; all unrestricted gates open"
                                         if hodge else "blind and conditioned no-change sentinel"),
                           "bounded_advances": ([
                               "explicit genus-three quotient graph and rational projector realize all 45 residual divisor orbits on fixed Fermat X",
                               "residual 180-character dual-join span alone detects all 1251 Fermat tangent monomials",
                               "nine rational residual orbit spaces give an exact greedy tangent-detection certificate",
                               "decomposable CH3(X,1) regulator calibrates all 5882 special-fibre algebraic Hodge directions",
                               "ordinary J2(X) is zero, so normal-function shortcut cannot detect primitive H4",
                           ] if hodge else ["Theory247 no-change sentinel; no native receiver trigger"]),
                           "conditioned_statuses": (["open-with-scoped-advance"] * len(old["hard_obligations"])
                                                    if hodge else ["unchanged-open"] * len(old["hard_obligations"])),
                           "remaining_native_inputs": [o["statement"] for o in old["hard_obligations"]],
                           "hard_discharges": [],
                           "next_exact_input": (
                               "explicit residual correspondence and native relative Chow/period cycle on a nonsplit fibre"
                               if hodge else old["campaign_state"]["next_exact_input"]),
                       }})
        packet["version_pins"] = {**packet.get("version_pins", {}),
                                  "Theory247_synthesis_digest": synthesis["digest"],
                                  "Theory247_response_sha256": file_digest("theory247-hodge-response.json"),
                                  "parent_v24_manifest_digest": parent["digest"],
                                  "automatic_promotions": 0}
        packet = sealed(packet)
        path = f"benchmark-clients/{item['client_id']}-v25.json"
        packets[path] = packet
        entries.append({"client_id": item["client_id"], "path": path,
                        "digest": packet["digest"], "spec_version": 25})
    manifest = sealed({"schema": "BenchmarkClientManifest-v25", "registry_version": 25,
                       "previous_manifest_path": PARENT_BENCHMARK,
                       "previous_manifest_digest": parent["digest"], "clients": entries,
                       "policy": parent["policy"], "hard_discharge_count": 0,
                       "scoped_completed_instance_count": 1, "automatic_promotions": 0})
    return packets, manifest


def grammar_bundle():
    parent = reconstruct_grammar(PARENT_GRAMMAR)
    specs = [
        ("ExplicitResidualQuotientGraphJoin", ["FermatCurveQuotientGenus3", "GraphAutomorphism", "RationalOrbitProjector", "RanJoinMap"],
         "ExplicitResidualCH2Orbits45", "receiver-local-proof-plus-finite-audit", "theory247-explicit-correspondence.md", "apoly/theory247_explicit_residual.py", 38295),
        ("ResidualOrbitIVHSDetection", ["ResidualCurveJoinHodgeSpace180", "FermatOcticTangentR8", "JacobianMultiplication"],
         "TrivialSimultaneousResidualAnnihilator", "receiver-local-plus-exact", "theory247-residual-response.md", "apoly/theory247_hodge_response.py", 38295),
        ("WeightedSpectrumCoarsening", ["WeightedCollisionGerm", "SpectralConvolution"],
         "LocalSignSector301WithSelected49", "finite-exact-and-source-guarded", "theory247-local-spectrum.md", "apoly/theory247_local_spectrum.py", 38296),
        ("DBDoubleProductTheta3Detection", ["NonzeroDoubleDBProduct", "SourceTheta3Evaluation"],
         "NonzeroFirstFormalityObstruction", "source-scoped-receiver-local", "theory247-db-formality.md", None, 38297),
        ("HigherChowConstantUnitCalibration", ["FermatAlgebraicHodgeCycle", "ConstantUnitTwo", "KLMRegulator"],
         "NonzeroDecomposableDeligneRegulator", "receiver-local-proof", "theory247-higher-chow-and-loci.md", None, 38299),
        ("DeckRetainedUnipotentComparison", ["SignMonodromyPacket", "EightfoldBaseChange", "DeckCharacter"],
         "EquivariantUnipotentTarget", "conditional-typed", "theory247-semistable-coordinate.md", None, 38298),
        ("Wave33TypedIntake", ["PinnedWave33Mining532", "TwelveDeepPackets", "CurrentReceiverGuards"],
         "IndexedSourceHypotheses", "candidate-only", "theory247-wave33-inventory.json", "apoly/theory247_wave33_inventory.py", 38294),
        ("NativeRayToChowCoordinate", ["OrientationFixedRayPacket", "SemistableBoundaryMap", "ExceptionalChowLattice", "DeckAndTateTransport"],
         "NativeRelativeChowPeriodMap", "open-missing-input", "theory247-semistable-coordinate.md", None, 38298),
        ("DrivenTheory247Sketch", ["PublishedTheory246Atlas", "Wave33GuardedOverlay", "ReceiverLocalChecker"],
         "GuardedHodgeConstructionPlan", "proposal-computation", "theory247-search.json", "apoly/theory247_search.py", 38301),
    ]
    rows = []
    for index, (name, inputs, output, status, evidence, executor, work) in enumerate(specs, 1):
        rows.append({"id": f"P{len(parent)+index}", "name": "Theory247"+name,
                     "arity": len(inputs), "input_sorts": inputs, "output_sort": output,
                     "guards": GUARDS, "lane": "theory247-Hodge-wave33-hybrid",
                     "status": status, "semantic_executable": executor is not None,
                     "executor": executor, "residual": "receiver-local proof or named native map",
                     "evidence": evidence, "work": work})
    raw = "".join(atlas_canonical({"ordinal": len(parent)+i, "payload": row})+"\n"
                  for i, row in enumerate(rows)).encode("ascii")
    manifest = {"format_version": 2, "kind": "grammar-delta",
                "parent_manifest": PARENT_GRAMMAR,
                "parent_manifest_sha256": file_digest(PARENT_GRAMMAR),
                "parent_length": len(parent), "parent_target_digest": digest_value(parent),
                "delta_path": "atlas-deltas/theory247/grammar.jsonl",
                "delta_sha256": hashlib.sha256(raw).hexdigest(),
                "delta_length": len(rows), "target_length": len(parent)+len(rows),
                "target_digest": digest_value(parent+rows)}
    return rows, raw, manifest


def coordinate(identifier, kind, carrier, values, axes, authority, evidence):
    typed = {"carrier": carrier, "coefficient": "declared per axis",
             "coordinate_type": kind, "values": values, "axes": axes}
    return {"schema": "Theory247-coordinate-object-v1", "id": identifier,
            "coordinate_type": kind, "carrier": carrier, "coefficient": "declared per axis",
            "values": values, "axes": axes, "shape": [len(values)],
            "normalization": "literal exact", "observer": kind, "authority": authority,
            "guards": GUARDS, "symmetry": [],
            "provenance": {"extractor": "Theory247TypedCoordinate/v1", "path": evidence,
                           "source_sha256": file_digest(evidence)},
            "raw_value_hash": digest(values), "shape_hash": digest([len(values)]),
            "typed_value_hash": digest(typed),
            "semantic_hash": digest({"typed": typed, "guards": GUARDS, "authority": authority})}


def coordinate_bundle():
    response = load("theory247-hodge-response.json")
    explicit = load("theory247-explicit-residual.json")
    spectrum = load("theory247-local-spectrum.json")
    inventory = load("theory247-wave33-inventory.json")
    search = load("theory247-search.json")
    rows = [
        coordinate("coord-t247-explicit-orbits", "ExplicitResidualCorrespondenceProfile",
                   "fixed Fermat octic genus-three quotient graph joined surfaces",
                   [8, 3, explicit["rational_orbit_count"], explicit["Galois_permutation_closure_count"]],
                   ["curve-fold-degree", "quotient-genus", "rational-divisor-orbits", "complex-character-lines"],
                   "receiver-local-proof-plus-finite-audit", "theory247-explicit-residual.json"),
        coordinate("coord-t247-residual-response", "ResidualDualJoinIVHSProfile",
                   "fixed Fermat octic rational Hodge subspace versus R8",
                   [response["degree8_Jacobian_monomial_count"], response["address_counts"]["residual_curve_join"],
                    45, response["greedy_residual_orbit_cover"]["orbit_count"]],
                   ["tangent-rank", "residual-character-rank", "rational-orbits", "greedy-detecting-orbits"],
                   "finite-exact-plus-receiver-proof", "theory247-hodge-response.json"),
        coordinate("coord-t247-spectrum", "LocalCollisionSpectrumProfile",
                   "weighted collision germ x2+sum y_i8", [49, 231, 301],
                   ["selected-ray-characters", "spectral-middle-band", "negative-monodromy-total"],
                   "finite-exact-source-guarded", "theory247-local-spectrum.json"),
        coordinate("coord-t247-wave-intake", "Wave33HypothesisIntakeProfile",
                   "pinned poly-assist Wave33 read-only mining", [inventory["mined_opportunity_count"],
                    inventory["deep_packet_count"], 0],
                   ["mined-rows-indexed", "deep-packets", "automatic-promotions"],
                   "candidate-only", "theory247-wave33-inventory.json"),
        coordinate("coord-t247-benchmark", "Theory247BenchmarkStatus",
                   "benchmark registry v25", [15, 0, 1],
                   ["standing-hard-open", "hard-discharged", "scoped-completed-instances"],
                   "manual-adjudicated", "theory247-conditioned-halo.md"),
        coordinate("coord-t247-search", "DrivenWave33ConstructionProfile",
                   "Theory246 atlas plus Theory247 preview overlay",
                   [search["check_count"], search["automatic_promotions"]],
                   ["exact-checks", "automatic-promotions"],
                   "proposal-computation", "theory247-search.json"),
    ]
    raw = "".join(atlas_canonical(row)+"\n" for row in rows).encode("ascii")
    parent_count = load("theory246-coordinate-delta.json")["target_count"]
    meta = sealed({"schema": "Theory247-coordinate-delta-v1",
                   "parent_count": parent_count, "parent_delta": "theory246-coordinate-delta.jsonl",
                   "new_count": len(rows), "target_count": parent_count+len(rows),
                   "jsonl": "theory247-coordinate-delta.jsonl",
                   "jsonl_sha256": hashlib.sha256(raw).hexdigest(), "records": rows})
    return rows, raw, meta


def fibre(authority, receiver):
    return {"carrier": "typed-complex", "coefficient": "retained", "grading": "retained",
            "orientation": "retained", "occurrence": "retained", "action": "retained",
            "filtration": "retained", "effectivity": "retained", "observer_family": "retained",
            "receiver": receiver, "source_version": "retained", "residual_family": "retained",
            "authority": authority, "registry_version": "Theory247-v1"}


def atlas_bundle(coords, coord_meta, synthesis):
    parent = fast_materialize(PARENT_ATLAS)
    new = {name: [] for name in COLLECTIONS}
    nodes, edges, cells, routes, residuals = (new[name] for name in COLLECTIONS)
    nodes.append({"id": "t247-theory", "name": "Theory247 Wave33 Hodge hybrid intake and exact receiver tests",
                  "rank": 162, "lineage": "theory247", "status": "scoped-proof-plus-source-adjudication",
                  "carrier": "theory247-synthesis.json", "fiber": fibre("mixed-authority", "theory")})
    edges.append({"id": "t247-e-parent", "source": "t246-theory", "target": "t247-theory",
                  "kind": "wave33-post246-hodge-extension", "strength": "append-only", "lossy": False,
                  "open_frontier": True, "reflects": True, "guards": GUARDS,
                  "evidence": "theory247-synthesis.json"})
    clients = [
        ("intake", "Wave33 all-row indexed disposition", "candidate-only", "theory247-wave33-inventory.json"),
        ("explicit", "genus-three quotient graph gives all 45 residual orbits", "receiver-local-proof-plus-finite-audit", "theory247-explicit-correspondence.md"),
        ("hodge", "residual dual-join first-order tangent detector", "receiver-local-plus-exact", "theory247-residual-response.md"),
        ("spectrum", "local weighted spectrum and 49/231/301 separator", "finite-exact-source-guarded", "theory247-local-spectrum.md"),
        ("db", "double DB product and first formality obstruction", "source-guarded-receiver-proof", "theory247-db-formality.md"),
        ("semistable", "deck-retained semistable coordinate cospan", "conditional-with-exact-obstructions", "theory247-semistable-coordinate.md"),
        ("regulator", "fixed-Fermat decomposable higher-Chow regulator", "receiver-local-proof", "theory247-higher-chow-and-loci.md"),
        ("search", "driven V3 blind/conditioned construction plans", "proposal-computation", "theory247-search.json"),
        ("policy", "verifier-constrained trajectory-policy evaluation", "evaluated-no-promotion", "theory247-policy.json"),
        ("halo", "four-client blind/conditioned benchmark halo", "manual-advisory", "theory247-conditioned-halo.md"),
        ("orthogonal", "cross-lineage surprise and reopening", "manual-advisory", "theory247-orthogonal.md"),
    ]
    for slug, name, authority, carrier in clients:
        ident = "t247-client-"+slug
        nodes.append({"id": ident, "name": name, "rank": 10, "lineage": "theory247-client",
                      "status": authority, "carrier": carrier, "fiber": fibre(authority, slug)})
        edges.append({"id": "t247-e-client-"+slug, "source": ident, "target": "t247-theory",
                      "kind": "scoped-client-of-campaign", "strength": authority, "lossy": False,
                      "open_frontier": True, "reflects": True, "guards": GUARDS, "evidence": carrier})
    for slug, target in (("t246-client-hodge", "t247-client-hodge"),
                         ("t230-theory", "t247-client-db"),
                         ("t243-theory", "t247-client-semistable")):
        # Some older theory IDs may be absent from the published atlas.
        if slug in {row["id"] for row in parent["nodes"]}:
            edges.append({"id": "t247-e-bridge-"+slug, "source": slug, "target": target,
                          "kind": "typed-inheritance-not-identification", "strength": "guarded",
                          "lossy": False, "open_frontier": True, "reflects": True,
                          "guards": GUARDS, "evidence": "theory247-wave33-adjudication.md"})
    for row in coords:
        slug = row["id"].removeprefix("coord-t247-")
        ident = "t247-coord-"+slug
        nodes.append({"id": ident, "name": row["coordinate_type"], "rank": 11,
                      "lineage": "theory247-coordinate", "status": row["authority"],
                      "carrier": row["provenance"]["path"], "features": [row["semantic_hash"]],
                      "fiber": fibre(row["authority"], "coord-"+slug)})
        edges.append({"id": "t247-e-coord-"+slug, "source": ident,
                      "target": "t247-theory", "kind": "typed-coordinate-of-campaign",
                      "strength": row["authority"], "lossy": False, "open_frontier": False,
                      "reflects": True, "guards": GUARDS, "evidence": row["provenance"]["path"]})
    cells.extend([
        {"id": "t247-cell-residual", "name": "same-X residual joins versus deformation tangent",
         "rank": 27, "status": "receiver-local-plus-exact",
         "incidence": ["t246-client-hodge", "t247-client-explicit", "t247-client-hodge", "t247-client-regulator"],
         "fiber": fibre("receiver-local-plus-exact", "Hodge-IVHS")},
        {"id": "t247-cell-local-global", "name": "local spectrum and semistable Chow-coordinate hole",
         "rank": 27, "status": "open-native-comparison",
         "incidence": ["t247-client-spectrum", "t247-client-semistable", "t247-client-intake"],
         "fiber": fibre("conditional", "local-global")},
        {"id": "t247-cell-db", "name": "DB obstruction with missing cyclic mixed map",
         "rank": 27, "status": "source-guarded",
         "incidence": ["t247-client-db", "t247-client-regulator", "t247-client-intake"],
         "fiber": fibre("source-guarded", "DB")},
        {"id": "t247-cell-search", "name": "Wave33 search plans versus native mathematics",
         "rank": 27, "status": "proposal-only",
         "incidence": ["t247-client-search", "t247-client-policy", "t247-client-halo"],
         "fiber": fibre("proposal-only", "search")},
        {"id": "t247-cell-unified", "name": "Theory247 guarded Hodge interaction",
         "rank": 43, "status": "mixed-guarded",
         "incidence": ["t247-cell-residual", "t247-cell-local-global", "t247-cell-db", "t247-cell-search"],
         "fiber": fibre("mixed-guarded", "unified")},
    ])
    for slug, name, authority, evidence in [
        ("EXPLICIT-GRAPH", "quotient graph and projector realize 45 residual CH2 orbits", "receiver-local-proof-plus-finite-audit", "theory247-explicit-correspondence.md"),
        ("RESIDUAL", "residual join detects all Fermat tangents", "receiver-local-plus-exact", "theory247-hodge-response.json"),
        ("GREEDY", "nine rational residual orbit tangent detector", "finite-exact", "theory247-hodge-response.json"),
        ("REGULATOR", "decomposable higher-Chow nonzero Deligne regulator", "receiver-local-proof", "theory247-higher-chow-and-loci.md"),
        ("SPECTRUM", "weighted spectrum local 49/231/301 guard", "finite-exact", "theory247-local-spectrum.json"),
        ("DECK", "anti-invariant sign packet needs retained deck character", "receiver-local-proof", "theory247-semistable-coordinate.md"),
        ("FORMALITY", "DB double product detects first obstruction", "source-guarded", "theory247-db-formality.md"),
        ("INTAKE", "all 532 Wave33 hypotheses indexed without promotion", "candidate-only", "theory247-wave33-inventory.json"),
        ("SEARCH", "driven V3 alternative construction routes", "proposal-computation", "theory247-search.json"),
    ]:
        routes.append({"id": "T247-ROUTE-"+slug, "role": "retained-proof-or-search-route",
                       "status": authority, "evidence": evidence, "route": [name],
                       "authority": authority, "residual": [] if authority.endswith("exact") else GUARDS})
    for index, item in enumerate(synthesis["successor_frontier"], 1):
        residuals.append({"id": f"T247-RESIDUAL-{index:02d}", "carrier": "t247-theory",
                          "observer": "named native successor debt", "kernel": item,
                          "zero_means": "receiver-local discharge of the exact named input",
                          "status": "open", "guards": GUARDS,
                          "fiber": fibre("standing-open", "successor")})
    overlay = copy.deepcopy(load(PARENT_ATLAS)["top_level_overlay"])
    overlay.update({"format_version": 2,
                    "identifier": "Coh_poly/Theory247-Wave33-Hodge-hybrid/v1",
                    "parent": PARENT_ATLAS, "work": 38304,
                    "grammar": "atlas-deltas/theory247/grammar-manifest.json",
                    "halo": "halo-deltas/theory247/manifest.json",
                    "benchmark_registry": "benchmark-clients/manifest-v25.json",
                    "coordinate_registry": {"parent_count": coord_meta["parent_count"],
                                            "delta": coord_meta["jsonl"],
                                            "count": coord_meta["target_count"]},
                    "global_counts": {name: len(parent[name])+len(new[name]) for name in COLLECTIONS},
                    "new_counts": {name: len(new[name]) for name in COLLECTIONS},
                    "global_frontiers": list(parent.get("global_frontiers", []))+
                                        [row["id"] for row in residuals],
                    "aggregate_theorem": synthesis["headline_discoveries"][0],
                    "authority": "scoped Hodge proof and source corrections, open native coordinates; no automatic promotion"})
    target = dict(overlay)
    target.update({name: parent[name]+new[name] for name in COLLECTIONS})
    raws, collections, deltas = {}, {}, {}
    for name in COLLECTIONS:
        start, rows = len(parent[name]), new[name]
        raw = "".join(atlas_canonical({"collection": name, "ordinal": start+i,
                                       "payload": row})+"\n" for i, row in enumerate(rows)).encode("ascii")
        raws[name] = raw
        collections[name] = {"parent_length": start, "delta_length": len(rows),
                             "target_length": start+len(rows),
                             "target_collection_digest": digest_value(parent[name]+rows)}
        deltas[name] = {"path": f"atlas-deltas/theory247/atlas/{name}.jsonl",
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
    paths = ["theory247-blind-halo.md", "theory247-corpus.md",
             "theory247-conditioned-halo.md", "theory247-orthogonal.md",
             "theory247-search.md", "theory247-formal.md"]
    packets = [{"path": path, "sha256": file_digest(path)} for path in paths]
    return sealed({"schema": "Theory247-halo-delta-manifest-v1", "campaign": "Theory247",
                   "parent_manifest": "halo-deltas/theory246/manifest.json",
                   "parent_manifest_sha256": file_digest("halo-deltas/theory246/manifest.json"),
                   "blind_input_manifest": PARENT_BENCHMARK,
                   "published_registry_manifest": "benchmark-clients/manifest-v25.json",
                   "blind_isolation": "fresh blind sentinel before Wave33 source/candidate exposure",
                   "packet_count": len(packets), "packets": packets,
                   "automatic_promotions": 0})


def build(write=False):
    synthesis = load("theory247-synthesis.json")
    if not valid_digest(synthesis) or synthesis["failures"]:
        raise PublicationError("synthesis invalid")
    if synthesis["parent_digest"] != load("theory246-synthesis.json")["digest"]:
        raise PublicationError("synthesis parent mismatch")
    works = work_manifest()
    packets, benchmark = benchmark_bundle(synthesis)
    grammar_rows, grammar_raw, grammar = grammar_bundle()
    coords, coord_raw, coord_meta = coordinate_bundle()
    _, target, atlas_raw, atlas = atlas_bundle(coords, coord_meta, synthesis)
    halo = halo_manifest()
    response = load("theory247-hodge-response.json")
    explicit = load("theory247-explicit-residual.json")
    spectrum = load("theory247-local-spectrum.json")
    inventory = load("theory247-wave33-inventory.json")
    search = load("theory247-search.json")
    policy = load("theory247-policy.json")
    checks = {
        "twelve_work_records": works["record_count"] == 12,
        "all_hard_obligations_open": len(packets) == 4 and sum(
            len(p["hard_obligations"]) for p in packets.values()) == 15 and all(
                ob["status"] == "open" for p in packets.values() for ob in p["hard_obligations"]),
        "residual_response_exact": valid_digest(response) and response["failures"] == 0 and
                                   response["degree8_Jacobian_monomial_count"] == 1251 and
                                   response["annihilator_profiles"]["residual_curve_join"]["uncovered"] == 0,
        "explicit_orbits_exact": valid_digest(explicit) and explicit["failures"] == 0 and
                                 explicit["rational_orbit_count"] == 45 and
                                 explicit["Galois_permutation_closure_count"] == 180,
        "local_spectrum_exact": valid_digest(spectrum) and spectrum["failures"] == 0 and
                                spectrum["minus_one_total_rank"] == 301,
        "all_wave_rows_indexed": valid_digest(inventory) and inventory["failures"] == 0 and
                                 inventory["mined_opportunity_count"] == 532 and
                                 inventory["deep_packet_count"] == 12,
        "driven_V3_zero_promotion": valid_digest(search) and search["failures"] == 0 and
                                    search["automatic_promotions"] == 0,
        "policy_zero_promotion": valid_digest(policy) and policy["automatic_promotions"] == 0,
        "grammar_reconstructs": digest_value(reconstruct_grammar(PARENT_GRAMMAR)+grammar_rows) == grammar["target_digest"],
        "atlas_target_exact": digest_value(target) == atlas["target_semantic_digest"],
        "six_coordinates": len(coords) == 6 and coord_meta["parent_count"] == 433,
        "zero_hard_discharge": synthesis["benchmark_results"]["hard_discharges"] == 0,
        "zero_automatic_promotions": synthesis["automatic_promotions"] == 0,
    }
    closure = sealed({"schema": "Theory247-publication-closure-v1", "checks": checks,
                      "check_count": len(checks), "passed": sum(checks.values()),
                      "failures": sum(not x for x in checks.values()),
                      "synthesis_digest": synthesis["digest"],
                      "work_manifest_digest": works["digest"],
                      "halo_manifest_digest": halo["digest"],
                      "benchmark_manifest_digest": benchmark["digest"],
                      "grammar_target_digest": grammar["target_digest"],
                      "atlas_target_digest": atlas["target_semantic_digest"],
                      "coordinate_delta_digest": coord_meta["digest"],
                      "wave33_inventory_sha256": file_digest("theory247-wave33-inventory.json"),
                      "response_sha256": file_digest("theory247-hodge-response.json"),
                      "explicit_sha256": file_digest("theory247-explicit-residual.json"),
                      "spectrum_sha256": file_digest("theory247-local-spectrum.json"),
                      "search_sha256": file_digest("theory247-search.json"),
                      "historical_work_replays": 0, "automatic_promotions": 0})
    if closure["failures"]:
        raise PublicationError(f"closure failures: {[k for k, v in checks.items() if not v]}")
    outputs = {
        ROOT / "theory247-work-manifest.json": json_bytes(works),
        ROOT / "theory247-coordinate-delta.json": json_bytes(coord_meta),
        ROOT / "theory247-coordinate-delta.jsonl": coord_raw,
        ROOT / "theory247-closure-panel.json": json_bytes(closure),
        DIRECTORY / "grammar.jsonl": grammar_raw,
        DIRECTORY / "grammar-manifest.json": json_bytes(grammar),
        ATLAS_DIRECTORY / "manifest.json": json_bytes(atlas),
        ROOT / "halo-deltas/theory247/manifest.json": json_bytes(halo),
        ROOT / "benchmark-clients/manifest-v25.json": json_bytes(benchmark),
        ROOT / "benchmark-clients/manifest.json": json_bytes(benchmark),
    }
    for path, packet in packets.items():
        outputs[ROOT / path] = json_bytes(packet)
    for name, raw in atlas_raw.items():
        outputs[ATLAS_DIRECTORY / f"{name}.jsonl"] = raw
    if write:
        install(outputs, mutable=("benchmark-clients/manifest.json",))
        if digest_value(reconstruct_grammar("atlas-deltas/theory247/grammar-manifest.json")) != grammar["target_digest"]:
            raise PublicationError("installed grammar reconstruction failed")
        if digest_value(fast_materialize("atlas-deltas/theory247/atlas/manifest.json")) != atlas["target_semantic_digest"]:
            raise PublicationError("installed atlas reconstruction failed")
    return closure


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    panel = build(args.write)
    print(json.dumps({"failures": panel["failures"], "checks": panel["check_count"],
                      "atlas_target": panel["atlas_target_digest"]}, indent=2))
