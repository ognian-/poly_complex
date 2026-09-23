#!/usr/bin/env python3
"""Append-only Theory248 atlas, grammar, coordinate and benchmark publication."""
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

PARENT_ATLAS = "atlas-deltas/theory247/atlas/manifest.json"
PARENT_GRAMMAR = "atlas-deltas/theory247/grammar-manifest.json"
PARENT_BENCHMARK = "benchmark-clients/manifest-v25.json"
PARENT_COORDINATES = "theory247-coordinate-delta.json"
DIRECTORY = ROOT / "atlas-deltas/theory248"
ATLAS_DIRECTORY = DIRECTORY / "atlas"
COLLECTIONS = ("nodes", "edges", "higher_cells", "proof_routes", "residual_signatures")
GUARDS = [
    "non-Fermat split-sum pencil is not a general nonsplit octic",
    "selected relative class is not the full four-character orbit space",
    "Q Chow coefficients are not Q(t) equation descent or integral saturation",
    "relative constant-unit regulator has zero collision boundary",
    "character transfer and geometric curve require graph pairing and blowup",
    "DB companion is chosen two-cell data, not a full mixed comparison",
    "deck, branch, orientation, Tate and 2-primary information retained",
    "search and policy propose only; automatic_promotions=0",
]


def sealed(value):
    row = copy.deepcopy(value)
    row.pop("digest", None)
    return seal(row)


def work_manifest():
    records = [{"work": n, "path": f"work-{n}.md", "sha256": file_digest(f"work-{n}.md")}
               for n in range(38305, 38319)]
    return sealed({"schema": "Theory248-work-manifest-v1", "parent_last_work": 38304,
                   "work_range": [38305, 38318], "record_count": len(records),
                   "records": records, "automatic_promotions": 0})


def benchmark_bundle(synthesis):
    parent = load(PARENT_BENCHMARK)
    packets, entries = {}, []
    for item in parent["clients"]:
        old = load(item["path"])
        packet = copy.deepcopy(old)
        packet.pop("digest", None)
        hodge = item["client_id"] == "classical-hodge"
        packet.update({"schema": "BenchmarkClientSpec-v26", "spec_version": 26,
                       "previous_packet_digest": old["digest"],
                       "campaign_state": {
                           "campaign": "Theory248",
                           "authority": ("receiver-local restricted relative and fixed-surface constructions; all unrestricted gates open"
                                         if hodge else "blind and conditioned no-change sentinel"),
                           "bounded_advances": ([
                               "one selected residual rational class has native relative CH2 cycle on a non-Fermat 3+3 split-sum pencil after finite etale cover",
                               "same-family decomposable CH3(Xt,1) regulator is nonzero and has zero collision boundary",
                               "explicit nonline Fermat-surface curves and rational projectors cover 48 characters outside the line span",
                               "full orbit space, general nonsplit cycle, integral Smith saturation and semistable ray-to-Chow remain open",
                           ] if hodge else ["Theory248 no-change sentinel; no native receiver trigger"]),
                           "conditioned_statuses": ([
                               "open-with-scoped-advance" if ob["id"] in {
                                   "HODGE-CYCLE-CLASS-PASSAGE", "HODGE-GLOBAL-CYCLE-SPAN"
                               } else "unchanged-open"
                               for ob in old["hard_obligations"]
                           ] if hodge else ["unchanged-open"] * len(old["hard_obligations"])),
                           "remaining_native_inputs": [ob["statement"] for ob in old["hard_obligations"]],
                           "hard_discharges": [],
                           "next_exact_input": (
                               "native nonsplit relative cycle and normalized filtered-period comparison; integral Smith and semistable cospan separate"
                               if hodge else old["campaign_state"]["next_exact_input"]),
                       }})
        packet["version_pins"] = {**packet.get("version_pins", {}),
                                  "Theory248_synthesis_digest": synthesis["digest"],
                                  "Theory248_relative_sha256": file_digest("theory248-relative.json"),
                                  "Theory248_nonline_sha256": file_digest("theory248-nonline.json"),
                                  "parent_v25_manifest_digest": parent["digest"],
                                  "automatic_promotions": 0}
        packet = sealed(packet)
        path = f"benchmark-clients/{item['client_id']}-v26.json"
        packets[path] = packet
        entries.append({"client_id": item["client_id"], "path": path,
                        "digest": packet["digest"], "spec_version": 26})
    manifest = sealed({"schema": "BenchmarkClientManifest-v26", "registry_version": 26,
                       "previous_manifest_path": PARENT_BENCHMARK,
                       "previous_manifest_digest": parent["digest"], "clients": entries,
                       "policy": parent["policy"], "hard_discharge_count": 0,
                       "scoped_completed_instance_count": 2, "automatic_promotions": 0})
    return packets, manifest


def grammar_bundle():
    parent = reconstruct_grammar(PARENT_GRAMMAR)
    specs = [
        ("RelativeReciprocalQuotient", ["OppositeParameterFermatCurvePair", "EtaleFourthRoot"],
         "GenusThreeRelativeGraph", "receiver-local-proof", "theory248-relative.md", "apoly/theory248_relative.py", 38306),
        ("SurvivingOddProjector", ["GenusThreeRelativeGraph", "CurveInvolutionTau"],
         "SelectedOrbitRelativeDivisor", "receiver-local-proof-plus-exact", "theory248-relative.md", "apoly/theory248_relative.py", 38307),
        ("NativeRelativeRanJoin", ["SelectedOrbitRelativeDivisor", "SmoothSplitSumOcticFamily"],
         "RestrictedRelativeCH2Cycle", "receiver-local-proof-source-guarded", "theory248-relative.md", None, 38308),
        ("RelativeConstantUnitRegulator", ["RestrictedRelativeCH2Cycle", "ConstantUnitTwo"],
         "NonzeroDecomposableRelativeRegulator", "receiver-local-proof", "theory248-semistable.md", None, 38308),
        ("NonlineSurfaceGraphTransfer", ["TwoQuotientCurveGraph", "DegreeEightResolvedSplitMap"],
         "NonlineSurfaceDivisor48", "receiver-local-proof-plus-exact", "theory248-nonline.md", "apoly/theory248_nonline.py", 38310),
        ("ChosenDBTwoCellCompanion", ["DBPathCocycleLifts", "ConnesBoundary"],
         "RestrictedMixedTwoCellMap", "receiver-local-restricted", "theory248-db-companion.md", None, 38312),
        ("NativeRayToChowCoordinate", ["OrientedDeckRayPacket", "RegularSemistableModel", "ExceptionalChowLattice"],
         "NativeRayToChowMap", "open-missing-input", "theory248-semistable.md", None, 38313),
        ("FullDBRelativeCyclicComparison", ["ChosenDBTwoCellCompanion", "RelativeDBChainModel", "KoszulMixedTransfer"],
         "FullMixedComparison", "open-missing-input", "theory248-db-companion.md", None, 38312),
        ("GeneralNonsplitHodgeSpread", ["RestrictedRelativeCH2Cycle", "NonsplitDeformation", "FilteredPeriodComparison"],
         "GeneralOcticCycleFamily", "open-missing-input", "theory248-relative.md", None, 38318),
    ]
    rows = []
    for index, (name, inputs, output, status, evidence, executor, work) in enumerate(specs, 1):
        rows.append({"id": f"P{len(parent)+index}", "name": "Theory248"+name,
                     "arity": len(inputs), "input_sorts": inputs, "output_sort": output,
                     "guards": GUARDS, "lane": "theory248-Hodge-relative-and-nonline",
                     "status": status, "semantic_executable": executor is not None,
                     "executor": executor,
                     "executor_scope": ("finite exact checks, not execution of the full geometric construction"
                                        if executor is not None else "no executable checker"),
                     "residual": "restricted native proof or named missing map",
                     "evidence": evidence, "work": work})
    raw = "".join(atlas_canonical({"ordinal": len(parent)+i, "payload": row})+"\n"
                  for i, row in enumerate(rows)).encode("ascii")
    manifest = {"format_version": 2, "kind": "grammar-delta",
                "parent_manifest": PARENT_GRAMMAR,
                "parent_manifest_sha256": file_digest(PARENT_GRAMMAR),
                "parent_length": len(parent), "parent_target_digest": digest_value(parent),
                "delta_path": "atlas-deltas/theory248/grammar.jsonl",
                "delta_sha256": hashlib.sha256(raw).hexdigest(),
                "delta_length": len(rows), "target_length": len(parent)+len(rows),
                "target_digest": digest_value(parent+rows)}
    return rows, raw, manifest


def coordinate(identifier, kind, carrier, values, axes, authority, evidence):
    typed = {"carrier": carrier, "coefficient": "declared per axis",
             "coordinate_type": kind, "values": values, "axes": axes}
    return {"schema": "Theory248-coordinate-object-v1", "id": identifier,
            "coordinate_type": kind, "carrier": carrier, "coefficient": "declared per axis",
            "values": values, "axes": axes, "shape": [len(values)],
            "normalization": "literal exact", "observer": kind, "authority": authority,
            "guards": GUARDS, "symmetry": [],
            "provenance": {"extractor": "Theory248TypedCoordinate/v1", "path": evidence,
                           "source_sha256": file_digest(evidence)},
            "raw_value_hash": digest(values), "shape_hash": digest([len(values)]),
            "typed_value_hash": digest(typed),
            "semantic_hash": digest({"typed": typed, "guards": GUARDS, "authority": authority})}


def coordinate_bundle():
    relative = load("theory248-relative.json")
    nonline = load("theory248-nonline.json")
    search = load("theory248-search.json")
    rows = [
        coordinate("coord-t248-relative-graph", "RelativeQuotientGraphProfile",
                   "smooth non-Fermat 3+3 octic pencil over finite etale base",
                   [8, 3, 4, 2, relative["single_orbit_common_annihilator_monomials"]],
                   ["quotient-degree", "quotient-genus", "central-complex-character-lines",
                    "family-tangent-selected-kernel", "whole-orbit-common-annihilator"],
                   "receiver-local-proof-plus-exact", "theory248-relative.json"),
        coordinate("coord-t248-nonline-surface", "NonlineFermatSurfaceDivisorProfile",
                   "fixed Fermat octic surface rational NS character lattice",
                   [nonline["primitive_rational_hodge_characters"],
                    nonline["line_supported_characters"],
                    nonline["missing_nonline_characters"], nonline["rational_orbit_count"]],
                   ["primitive-NS", "line-span", "nonline-complement", "rational-orbits"],
                   "receiver-local-proof-plus-exact", "theory248-nonline.json"),
        coordinate("coord-t248-relative-regulator", "RelativeHigherChowRegulatorStatus",
                   "smooth split-sum octic family CH3(Xt,1) to Deligne H5",
                   [1, 1, 0],
                   ["native-relative-cycle", "nonzero-decomposable-regulator", "collision-boundary"],
                   "receiver-local-proof", "theory248-semistable.md"),
        coordinate("coord-t248-db-two-cell", "RestrictedDBMixedMapStatus",
                   "chosen DB path-cdga cocycle and relative Hochschild two-cell",
                   [2, 1, 0],
                   ["source-cells", "degree-one-companion", "full-relative-comparison"],
                   "receiver-local-restricted", "theory248-db-companion.md"),
        coordinate("coord-t248-search", "Theory248DrivenSearchProfile",
                   "Theory247 atlas plus Theory248 bounded preview",
                   [search["check_count"], search["automatic_promotions"]],
                   ["exact-checks", "automatic-promotions"],
                   "proposal-computation", "theory248-search.json"),
    ]
    raw = "".join(atlas_canonical(row)+"\n" for row in rows).encode("ascii")
    parent_count = load(PARENT_COORDINATES)["target_count"]
    meta = sealed({"schema": "Theory248-coordinate-delta-v1",
                   "parent_count": parent_count, "parent_delta": "theory247-coordinate-delta.jsonl",
                   "new_count": len(rows), "target_count": parent_count+len(rows),
                   "jsonl": "theory248-coordinate-delta.jsonl",
                   "jsonl_sha256": hashlib.sha256(raw).hexdigest(), "records": rows})
    return rows, raw, meta


def fibre(authority, receiver):
    return {"carrier": "typed-complex", "coefficient": "retained", "grading": "retained",
            "orientation": "retained", "occurrence": "retained", "action": "retained",
            "filtration": "retained", "effectivity": "retained", "observer_family": "retained",
            "receiver": receiver, "source_version": "retained", "residual_family": "retained",
            "authority": authority, "registry_version": "Theory248-v1"}


def atlas_bundle(coords, coord_meta, synthesis):
    parent = fast_materialize(PARENT_ATLAS)
    new = {name: [] for name in COLLECTIONS}
    nodes, edges, cells, routes, residuals = (new[name] for name in COLLECTIONS)
    nodes.append({"id": "t248-theory", "name": "Theory248 native relative and nonline Hodge campaign",
                  "rank": 163, "lineage": "theory248", "status": "scoped-receiver-local-proof",
                  "carrier": "theory248-synthesis.json", "fiber": fibre("mixed-authority", "theory")})
    edges.append({"id": "t248-e-parent", "source": "t247-theory", "target": "t248-theory",
                  "kind": "scoped-relative-and-nonline-successor", "strength": "append-only",
                  "lossy": False, "open_frontier": True, "reflects": True,
                  "guards": GUARDS, "evidence": "theory248-synthesis.json"})
    clients = [
        ("relative", "native relative quotient graph join on non-Fermat split pencil",
         "receiver-local-proof-plus-exact", "theory248-relative.md"),
        ("nonline", "nonline Fermat surface divisor covers rational 48-character complement",
         "receiver-local-proof-plus-exact", "theory248-nonline.md"),
        ("semistable", "relative regulator versus open ray-to-exceptional Chow cospan",
         "mixed-positive-and-open", "theory248-semistable.md"),
        ("db", "chosen DB degree-one two-cell companion", "restricted-receiver-local",
         "theory248-db-companion.md"),
        ("source", "read-only primary corpus semistable audit", "source-scoped",
         "theory248-corpus-semistable-agent.md"),
        ("search", "driven Theory248 atlas V3 plans", "proposal-computation",
         "theory248-search.json"),
        ("policy", "verifier-constrained trajectory evaluation", "evaluated-no-promotion",
         "theory248-policy.json"),
        ("halo", "four-client blind and conditioned benchmark passes", "manual-advisory",
         "theory248-conditioned-halo.md"),
        ("review", "independent skeptical reconstruction", "manual-independent-review",
         "theory248-independent-review.md"),
    ]
    for slug, name, authority, carrier in clients:
        ident = "t248-client-"+slug
        nodes.append({"id": ident, "name": name, "rank": 10,
                      "lineage": "theory248-client", "status": authority,
                      "carrier": carrier, "fiber": fibre(authority, slug)})
        edges.append({"id": "t248-e-client-"+slug, "source": ident,
                      "target": "t248-theory", "kind": "scoped-client-of-campaign",
                      "strength": authority, "lossy": False, "open_frontier": True,
                      "reflects": True, "guards": GUARDS, "evidence": carrier})
    bridges = [("t247-client-explicit", "t248-client-relative"),
               ("t247-client-hodge", "t248-client-relative"),
               ("t247-client-regulator", "t248-client-semistable"),
               ("t247-client-db", "t248-client-db"),
               ("t246-client-hodge", "t248-client-nonline")]
    parent_node_ids = {row["id"] for row in parent["nodes"]}
    for source, target in bridges:
        if source in parent_node_ids:
            edges.append({"id": "t248-e-bridge-"+source+"-"+target,
                          "source": source, "target": target,
                          "kind": "typed-inheritance-not-identification",
                          "strength": "guarded", "lossy": False, "open_frontier": True,
                          "reflects": True, "guards": GUARDS,
                          "evidence": "theory248-independent-review.md"})
    for row in coords:
        slug = row["id"].removeprefix("coord-t248-")
        ident = "t248-coord-"+slug
        nodes.append({"id": ident, "name": row["coordinate_type"], "rank": 11,
                      "lineage": "theory248-coordinate", "status": row["authority"],
                      "carrier": row["provenance"]["path"],
                      "features": [row["semantic_hash"]],
                      "fiber": fibre(row["authority"], "coord-"+slug)})
        edges.append({"id": "t248-e-coord-"+slug, "source": ident,
                      "target": "t248-theory", "kind": "typed-coordinate-of-campaign",
                      "strength": row["authority"], "lossy": False,
                      "open_frontier": False, "reflects": True,
                      "guards": GUARDS, "evidence": row["provenance"]["path"]})
    cells.extend([
        {"id": "t248-cell-relative", "name": "surviving graph projector and native relative Ran join",
         "rank": 28, "status": "scoped-receiver-local-proof",
         "incidence": ["t247-client-explicit", "t248-client-relative",
                       "t248-client-semistable", "t248-client-review"],
         "fiber": fibre("scoped-proof", "relative-Hodge")},
        {"id": "t248-cell-nonline", "name": "two quotient graph, resolved split map, nonline surface divisor",
         "rank": 28, "status": "receiver-local-proof-plus-exact",
         "incidence": ["t248-client-nonline", "t248-client-review", "t248-coord-nonline-surface"],
         "fiber": fibre("receiver-local-proof", "surface-Chow")},
        {"id": "t248-cell-db", "name": "chosen two-cell mixed map versus full comparison hole",
         "rank": 28, "status": "restricted-with-open-map",
         "incidence": ["t247-client-db", "t248-client-db", "t248-client-source"],
         "fiber": fibre("restricted", "DB-Connes")},
        {"id": "t248-cell-search", "name": "search and policy receive but cannot promote constructions",
         "rank": 28, "status": "proposal-only",
         "incidence": ["t248-client-search", "t248-client-policy", "t248-client-halo"],
         "fiber": fibre("proposal-only", "search")},
        {"id": "t248-cell-unified", "name": "Theory248 restricted relative and nonline Hodge synthesis",
         "rank": 44, "status": "mixed-guarded",
         "incidence": ["t248-cell-relative", "t248-cell-nonline",
                       "t248-cell-db", "t248-cell-search"],
         "fiber": fibre("mixed-guarded", "unified")},
    ])
    route_specs = [
        ("RELATIVE", "opposite-parameter quotient graph, odd projector and join",
         "receiver-local-proof-plus-exact", "theory248-relative.md"),
        ("TANGENT", "rank-two selected-class tangent kernel versus full-orbit hostile",
         "finite-exact-plus-receiver-local", "theory248-relative.json"),
        ("NONLINE", "two quotient graph and degree-eight transfer realize missing surface characters",
         "receiver-local-proof-plus-exact", "theory248-nonline.md"),
        ("REGULATOR", "native relative decomposable regulator with zero collision boundary",
         "receiver-local-proof", "theory248-semistable.md"),
        ("DB", "chosen DB two-cell source companion, full map open",
         "restricted-receiver-local", "theory248-db-companion.md"),
        ("SEARCH", "driven search and manual adjudication retain candidates",
         "proposal-computation", "theory248-search.json"),
    ]
    for slug, name, authority, evidence in route_specs:
        routes.append({"id": "T248-ROUTE-"+slug, "role": "retained-proof-or-search-route",
                       "status": authority, "evidence": evidence, "route": [name],
                       "authority": authority, "residual": GUARDS})
    for index, item in enumerate(synthesis["successor_frontier"], 1):
        residuals.append({"id": f"T248-RESIDUAL-{index:02d}", "carrier": "t248-theory",
                          "observer": "named native successor debt", "kernel": item,
                          "zero_means": "receiver-local discharge of exact named input",
                          "status": "open", "guards": GUARDS,
                          "fiber": fibre("standing-open", "successor")})
    overlay = copy.deepcopy(load(PARENT_ATLAS)["top_level_overlay"])
    overlay.update({"format_version": 2,
                    "identifier": "Coh_poly/Theory248-native-relative-nonline/v1",
                    "parent": PARENT_ATLAS, "work": 38318,
                    "grammar": "atlas-deltas/theory248/grammar-manifest.json",
                    "halo": "halo-deltas/theory248/manifest.json",
                    "benchmark_registry": "benchmark-clients/manifest-v26.json",
                    "coordinate_registry": {"parent_count": coord_meta["parent_count"],
                                            "delta": coord_meta["jsonl"],
                                            "count": coord_meta["target_count"]},
                    "global_counts": {name: len(parent[name])+len(new[name]) for name in COLLECTIONS},
                    "new_counts": {name: len(new[name]) for name in COLLECTIONS},
                    "global_frontiers": list(parent.get("global_frontiers", []))+
                                        [row["id"] for row in residuals],
                    "aggregate_theorem": synthesis["headline_discoveries"][0],
                    "authority": "restricted relative Hodge and fixed-surface proof; all unrestricted hard gates open"})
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
        deltas[name] = {"path": f"atlas-deltas/theory248/atlas/{name}.jsonl",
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
    paths = ["theory248-blind-halo.md", "theory248-corpus-semistable-agent.md",
             "theory248-orthogonal-agent.md", "theory248-conditioned-halo.md",
             "theory248-independent-review.md", "theory248-search.md",
             "theory248-policy.md", "theory248-formal.md"]
    packets = [{"path": path, "sha256": file_digest(path)} for path in paths]
    return sealed({"schema": "Theory248-halo-delta-manifest-v1", "campaign": "Theory248",
                   "parent_manifest": "halo-deltas/theory247/manifest.json",
                   "parent_manifest_sha256": file_digest("halo-deltas/theory247/manifest.json"),
                   "blind_input_manifest": PARENT_BENCHMARK,
                   "published_registry_manifest": "benchmark-clients/manifest-v26.json",
                   "blind_isolation": "fresh blind sentinel committed before Theory248 frontier exposure",
                   "packet_count": len(packets), "packets": packets,
                   "automatic_promotions": 0})


def build(write=False):
    synthesis = load("theory248-synthesis.json")
    if not valid_digest(synthesis) or synthesis["failures"]:
        raise PublicationError("synthesis invalid")
    if synthesis["parent_digest"] != load("theory247-synthesis.json")["digest"]:
        raise PublicationError("synthesis parent mismatch")
    works = work_manifest()
    packets, benchmark = benchmark_bundle(synthesis)
    grammar_rows, grammar_raw, grammar = grammar_bundle()
    coords, coord_raw, coord_meta = coordinate_bundle()
    _, target, atlas_raw, atlas = atlas_bundle(coords, coord_meta, synthesis)
    halo = halo_manifest()
    relative = load("theory248-relative.json")
    nonline = load("theory248-nonline.json")
    search = load("theory248-search.json")
    policy = load("theory248-policy.json")
    checks = {
        "fourteen_work_records": works["record_count"] == 14,
        "all_hard_obligations_open": len(packets) == 4 and sum(
            len(p["hard_obligations"]) for p in packets.values()) == 15 and all(
                ob["status"] == "open" for p in packets.values() for ob in p["hard_obligations"]),
        "relative_tangent_exact": valid_digest(relative) and relative["failures"] == 0
                                  and relative["relative_tangent"]["rank_on_orbit_complex_span"] == 2,
        "nonline_48_exact": valid_digest(nonline) and nonline["failures"] == 0
                              and nonline["missing_nonline_characters"] == 48,
        "driven_search_zero_promotion": valid_digest(search) and search["failures"] == 0
                                        and search["automatic_promotions"] == 0,
        "policy_zero_promotion": valid_digest(policy) and policy["automatic_promotions"] == 0,
        "grammar_reconstructs": digest_value(reconstruct_grammar(PARENT_GRAMMAR)+grammar_rows) == grammar["target_digest"],
        "atlas_target_exact": digest_value(target) == atlas["target_semantic_digest"],
        "five_coordinates": len(coords) == 5 and coord_meta["parent_count"] == 439,
        "zero_hard_discharge": synthesis["benchmark_results"]["hard_discharges"] == 0,
        "zero_automatic_promotions": synthesis["automatic_promotions"] == 0,
    }
    closure = sealed({"schema": "Theory248-publication-closure-v1", "checks": checks,
                      "check_count": len(checks), "passed": sum(checks.values()),
                      "failures": sum(not x for x in checks.values()),
                      "synthesis_digest": synthesis["digest"],
                      "work_manifest_digest": works["digest"],
                      "halo_manifest_digest": halo["digest"],
                      "benchmark_manifest_digest": benchmark["digest"],
                      "grammar_target_digest": grammar["target_digest"],
                      "atlas_target_digest": atlas["target_semantic_digest"],
                      "coordinate_delta_digest": coord_meta["digest"],
                      "relative_sha256": file_digest("theory248-relative.json"),
                      "nonline_sha256": file_digest("theory248-nonline.json"),
                      "search_sha256": file_digest("theory248-search.json"),
                      "historical_work_replays": 0, "automatic_promotions": 0})
    if closure["failures"]:
        raise PublicationError(f"closure failures: {[k for k, v in checks.items() if not v]}")
    outputs = {
        ROOT / "theory248-work-manifest.json": json_bytes(works),
        ROOT / "theory248-coordinate-delta.json": json_bytes(coord_meta),
        ROOT / "theory248-coordinate-delta.jsonl": coord_raw,
        ROOT / "theory248-closure-panel.json": json_bytes(closure),
        DIRECTORY / "grammar.jsonl": grammar_raw,
        DIRECTORY / "grammar-manifest.json": json_bytes(grammar),
        ATLAS_DIRECTORY / "manifest.json": json_bytes(atlas),
        ROOT / "halo-deltas/theory248/manifest.json": json_bytes(halo),
        ROOT / "benchmark-clients/manifest-v26.json": json_bytes(benchmark),
        ROOT / "benchmark-clients/manifest.json": json_bytes(benchmark),
    }
    for path, packet in packets.items():
        outputs[ROOT / path] = json_bytes(packet)
    for name, raw in atlas_raw.items():
        outputs[ATLAS_DIRECTORY / f"{name}.jsonl"] = raw
    if write:
        install(outputs, mutable=("benchmark-clients/manifest.json",))
        if digest_value(reconstruct_grammar("atlas-deltas/theory248/grammar-manifest.json")) != grammar["target_digest"]:
            raise PublicationError("installed grammar reconstruction failed")
        if digest_value(fast_materialize("atlas-deltas/theory248/atlas/manifest.json")) != atlas["target_semantic_digest"]:
            raise PublicationError("installed atlas reconstruction failed")
    return closure


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    panel = build(args.write)
    print(json.dumps({"failures": panel["failures"], "checks": panel["check_count"],
                      "atlas_target": panel["atlas_target_digest"]}, indent=2))
