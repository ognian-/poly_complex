#!/usr/bin/env python3
"""Deterministic append-only publication for the Theory246 campaign."""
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


PARENT_ATLAS = "atlas-deltas/theory245/atlas/manifest.json"
PARENT_GRAMMAR = "atlas-deltas/theory245/grammar-manifest.json"
PARENT_BENCHMARK = "benchmark-clients/manifest-v23.json"
DIRECTORY = ROOT / "atlas-deltas/theory246"
ATLAS_DIRECTORY = DIRECTORY / "atlas"
COLLECTIONS = ("nodes", "edges", "higher_cells", "proof_routes", "residual_signatures")
GUARDS = [
    "same fixed Fermat octic X for the two join geometries and period square",
    "rational Hodge span is not arbitrary-octic Chow realization or nonsplit persistence",
    "prime adaptive normality requires a degree/height-uniform exceptional-mass certificate",
    "integer base and addressed numeral boundaries retained; gamma ratio is not a Fox-H contour",
    "search and learned ranking propose only; automatic_promotions=0",
]


def sealed(value):
    row = copy.deepcopy(value)
    row.pop("digest", None)
    return seal(row)


def work_manifest():
    rows = [{"work": n, "path": f"work-{n}.md", "sha256": file_digest(f"work-{n}.md")}
            for n in range(38279, 38293)]
    return sealed({"schema": "Theory246-work-manifest-v1", "parent_last_work": 38278,
                   "work_range": [38279, 38292], "record_count": len(rows),
                   "records": rows, "automatic_promotions": 0})


def benchmark_bundle(synthesis):
    parent = load(PARENT_BENCHMARK)
    packets, entries = {}, []
    for item in parent["clients"]:
        old = load(item["path"])
        packet = copy.deepcopy(old)
        packet.pop("digest", None)
        hodge = item["client_id"] == "classical-hodge"
        packet.update({"schema": "BenchmarkClientSpec-v24", "spec_version": 24,
                       "previous_packet_digest": old["digest"],
                       "campaign_state": {
                           "campaign": "Theory246",
                           "authority": ("receiver-local rational special-Fermat Hodge span; standing unrestricted client remains open"
                                         if hodge else "no-change sentinel"),
                           "bounded_advances": ([
                               "same-X Chow/Betti-Tate/de Rham square for pair/surface and curve-product joins",
                               "all 15 pair joins span 5701 primitive rational Hodge character lines; 3+3 joins fill residual 180",
                               "completed fixed-Fermat rank 5882 including h^2; known special case, not arbitrary octics",
                               "one labelled join class has a nonzero nonsplit IVHS product, so flat persistence fails",
                           ] if hodge else ["Theory246 no-change sentinel; no native receiver trigger"]),
                           "conditioned_statuses": (["strict-local-advance", "scoped-instance-complete", "strict-local-advance"]
                                                    if hodge else ["unchanged-open"] * len(old["hard_obligations"])),
                           "remaining_native_inputs": [o["statement"] for o in old["hard_obligations"]],
                           "hard_discharges": [],
                           "next_exact_input": (
                               "explicit 45 residual divisor/period orbits, full Hodge-locus tangent, then native relative Chow replacement on nonsplit fibres"
                               if hodge else old["campaign_state"]["next_exact_input"]),
                       }})
        packet["version_pins"] = {**packet.get("version_pins", {}),
                                  "Theory246_synthesis_digest": synthesis["digest"],
                                  "Theory246_characters_sha256": file_digest("theory246-fermat-characters.json"),
                                  "parent_v23_manifest_digest": parent["digest"],
                                  "automatic_promotions": 0}
        packet = sealed(packet)
        path = f"benchmark-clients/{item['client_id']}-v24.json"
        packets[path] = packet
        entries.append({"client_id": item["client_id"], "path": path,
                        "digest": packet["digest"], "spec_version": 24})
    manifest = sealed({"schema": "BenchmarkClientManifest-v24", "registry_version": 24,
                       "previous_manifest_path": PARENT_BENCHMARK,
                       "previous_manifest_digest": parent["digest"], "clients": entries,
                       "policy": parent["policy"], "hard_discharge_count": 0,
                       "scoped_completed_instance_count": 1, "automatic_promotions": 0})
    return packets, manifest


def grammar_bundle():
    parent = reconstruct_grammar(PARENT_GRAMMAR)
    specs = [
        ("FermatCharacterCensus", ["FixedFermatOctic", "RationalCharacterCriterion"],
         "RationalHodgeCharacterProfile", "computational-exact", "theory246-fermat-characters.json", "apoly/theory246_fermat_characters.py", 38280),
        ("AllPairJoinUnion", ["CoordinatePairJoinFamily15", "RationalHodgeCharacterProfile"],
         "PairJoinImage5701", "receiver-local-rational-proof", "theory246-fermat-join-closure.md", None, 38281),
        ("CurveProductDivisorJoin", ["FermatCurveProductDivisor", "SameFixedFermatOctic", "RanJoinMap"],
         "ResidualJoinCycle180", "receiver-local-rational-proof", "theory246-fermat-join-closure.md", None, 38281),
        ("SameXFilteredJoinComparison", ["RationalChowJoinCycle", "BettiTateComparison", "AlgebraicDeRhamComparison"],
         "SameXFermatFilteredSquare", "receiver-local-rational-proof", "theory246-same-x-period.md", None, 38282),
        ("NonsplitIVHSSeparator", ["LabelledJoinDifference", "MixedOcticTangent", "JacobianRing"],
         "NonpersistentFlatHodgeClass", "computational-exact", "theory246-hodge-ivhs.json", "apoly/theory246_hodge_ivhs.py", 38283),
        ("AdaptiveBoundaryTransfer", ["GrowingPrimePolynomialTower", "UniformExceptionalMassCertificate", "AddressedNumeralFold"],
         "AdaptiveNormalDigitStream", "conditional-theorem", "theory246-prime-transfer.md", None, 38286),
        ("UniformExceptionalMassCertificate", ["GrowingDegreePrimeDigitEstimates", "TrackedDegreeConstants"],
         "UniformExceptionalMassCertificate", "open-missing-input", "theory246-prime-source-audit.md", None, 38285),
        ("RisingFactorialGammaAdapter", ["PrimeIndex", "DegreeSelector"],
         "VirtualProductGammaRatio", "algebraic-encoding", "theory246-prime-tower-adapters.md", None, 38287),
        ("DrivenSketchV3", ["PublishedAtlasV3Chart", "Theory246PreviewOverlay", "ExactGuardCertificate"],
         "GuardedConstructionPlan", "proposal-computation", "theory246-sketch-v3.json", "apoly/theory246_sketch_v3.py", 38288),
        ("BoundaryCrossingFiniteKernel", ["WordLength", "NumeralCut"],
         "CrossingStartBound", "kernel-checked-finite", "env-lean/EnvLean/Theory246Core.lean", None, 38291),
    ]
    rows = []
    for index, (name, inputs, output, status, evidence, executor, work) in enumerate(specs, 1):
        rows.append({"id": f"P{len(parent)+index}", "name": "Theory246"+name,
                     "arity": len(inputs), "input_sorts": inputs, "output_sort": output,
                     "guards": GUARDS, "lane": "theory246-Hodge-prime-sketch",
                     "status": status, "semantic_executable": executor is not None,
                     "executor": executor,
                     "residual": "receiver-local proof or named native analytic/geometric input",
                     "evidence": evidence, "work": work})
    raw = "".join(atlas_canonical({"ordinal": len(parent)+i, "payload": row}) + "\n"
                  for i, row in enumerate(rows)).encode("ascii")
    manifest = {"format_version": 2, "kind": "grammar-delta",
                "parent_manifest": PARENT_GRAMMAR,
                "parent_manifest_sha256": file_digest(PARENT_GRAMMAR),
                "parent_length": len(parent), "parent_target_digest": digest_value(parent),
                "delta_path": "atlas-deltas/theory246/grammar.jsonl",
                "delta_sha256": hashlib.sha256(raw).hexdigest(),
                "delta_length": len(rows), "target_length": len(parent)+len(rows),
                "target_digest": digest_value(parent+rows)}
    return rows, raw, manifest


def coordinate(identifier, kind, carrier, values, axes, authority, evidence, guards=()):
    typed = {"carrier": carrier, "coefficient": "declared per axis",
             "coordinate_type": kind, "values": values, "axes": axes}
    return {"schema": "Theory246-coordinate-object-v1", "id": identifier,
            "coordinate_type": kind, "carrier": carrier, "coefficient": "declared per axis",
            "values": values, "axes": axes, "shape": [len(values)],
            "normalization": "literal exact", "observer": kind, "authority": authority,
            "guards": list(guards), "symmetry": [],
            "provenance": {"extractor": "Theory246TypedCoordinate/v1", "path": evidence,
                           "source_sha256": file_digest(evidence)},
            "raw_value_hash": digest(values), "shape_hash": digest([len(values)]),
            "typed_value_hash": digest(typed),
            "semantic_hash": digest({"typed": typed, "guards": list(guards),
                                     "authority": authority})}


def coordinate_bundle():
    char = load("theory246-fermat-characters.json")
    ivhs = load("theory246-hodge-ivhs.json")
    prime = load("theory246-prime-transfer.json")
    sketch = load("theory246-sketch-v3.json")
    rows = [
        coordinate("coord-t246-fermat-hodge", "FermatOcticRationalHodgeProfile",
                   "fixed Fermat octic fourfold H4", [5881, 5882, 9331, 9332],
                   ["primitive-Q-Hodge", "total-Q-Hodge", "primitive-C-h22", "total-C-h22"],
                   "finite-character-plus-source-proof", "theory246-fermat-characters.json", GUARDS),
        coordinate("coord-t246-two-join", "DualJoinHodgeSpanProfile",
                   "same fixed Fermat octic rational character support",
                   [1225, 5701, 180, 3870, 5882],
                   ["one-pair", "15-pair-union", "residual", "3+3-union", "total-with-h2"],
                   "receiver-local-rational-proof", "theory246-fermat-join-closure.md", GUARDS),
        coordinate("coord-t246-exceptional", "ResidualGaloisOrbitProfile",
                   "Fermat octic dual-join residual", [90, 90, 45, 2],
                   ["first-multiset", "second-multiset", "Q-orbits", "splits-per-address"],
                   "finite-character-exact", "theory246-fermat-characters.json", GUARDS),
        coordinate("coord-t246-ivhs", "NonsplitIVHSWitnessProfile",
                   "labelled join difference at fixed Fermat octic",
                   [ivhs["coefficient"]["integer"], ivhs["coefficient"]["eta_power"], ivhs["check_count"]],
                   ["integer-coefficient", "eta-power", "exact-checks"],
                   "receiver-local-Jacobian-ring", "theory246-hodge-ivhs.json", GUARDS),
        coordinate("coord-t246-prime-transfer", "ConditionalAdaptiveNormalityProfile",
                   "prime-indexed degree-growing polynomial numeral stream",
                   [len(prime["boundary_cases"]), prime["check_count"], 0],
                   ["finite-boundary-cases", "finite-checks", "proved-uniform-analytic-estimates"],
                   "conditional-plus-finite", "theory246-prime-transfer.json", GUARDS),
        coordinate("coord-t246-sketch", "DrivenConstructionSketchProfile",
                   "Theory245 published atlas plus Theory246 preview overlay",
                   [sketch["check_count"], len(sketch["charts"]), 2],
                   ["exact-checks", "charts", "named-native-holes"],
                   "proposal-computation", "theory246-sketch-v3.json", GUARDS),
        coordinate("coord-t246-benchmark", "Theory246BenchmarkStatus",
                   "benchmark registry v24", [15, 0, 1],
                   ["standing-hard-open", "hard-discharged", "scoped-completed-instances"],
                   "manual-adjudicated", "theory246-conditioned-halo.md", GUARDS),
    ]
    raw = "".join(atlas_canonical(row)+"\n" for row in rows).encode("ascii")
    parent_count = load("theory245-coordinate-delta.json")["target_count"]
    meta = sealed({"schema": "Theory246-coordinate-delta-v1",
                   "parent_count": parent_count, "parent_delta": "theory245-coordinate-delta.jsonl",
                   "new_count": len(rows), "target_count": parent_count+len(rows),
                   "jsonl": "theory246-coordinate-delta.jsonl",
                   "jsonl_sha256": hashlib.sha256(raw).hexdigest(), "records": rows})
    assert char["primitive_rational_Hodge_rank"] == rows[0]["values"][0]
    assert char["all_15_pair_join_support_union"] == rows[1]["values"][1]
    return rows, raw, meta


def fibre(authority, receiver):
    return {"carrier": "typed-complex", "coefficient": "retained", "grading": "retained",
            "orientation": "retained", "occurrence": "retained", "action": "retained",
            "filtration": "retained", "effectivity": "retained", "observer_family": "retained",
            "receiver": receiver, "source_version": "retained", "residual_family": "retained",
            "authority": authority, "registry_version": "Theory246-v1"}


def atlas_bundle(coords, coord_meta, synthesis):
    parent = fast_materialize(PARENT_ATLAS)
    new = {name: [] for name in COLLECTIONS}
    nodes, edges, cells, routes, residuals = (new[name] for name in COLLECTIONS)
    nodes.append({"id": "t246-theory", "name": "Theory246 dual-join Fermat closure and conditional prime tower",
                  "rank": 161, "lineage": "theory246", "status": "mixed-scoped-proof-and-conditional",
                  "carrier": "theory246-synthesis.json", "fiber": fibre("mixed-authority", "theory")})
    edges.append({"id": "t246-e-parent", "source": "t245-theory", "target": "t246-theory",
                  "kind": "same-object-dual-join-and-prime-tower-extension", "strength": "append-only",
                  "lossy": False, "open_frontier": True, "reflects": True, "guards": GUARDS,
                  "evidence": "theory246-synthesis.json"})
    clients = [
        ("hodge", "special-Fermat rational Hodge closure by two joins", "receiver-local-rational-proof", "theory246-fermat-join-closure.md"),
        ("period", "same-X rational Chow-to-filtered comparison", "receiver-local-rational-proof", "theory246-same-x-period.md"),
        ("ivhs", "explicit nonsplit flat-class separator", "receiver-local-Jacobian-ring", "theory246-hodge-ivhs.json"),
        ("prime", "conditional adaptive polynomial prime normality", "conditional-theorem", "theory246-prime-transfer.md"),
        ("source", "prime growing-degree source audit", "source-scoped", "theory246-prime-source-audit.md"),
        ("sketch", "driven V3 construction and native holes", "proposal-computation", "theory246-sketch-v3.json"),
        ("corpus", "read-only mirrored-source intake", "source-scoped", "theory246-corpus.md"),
        ("halo", "four-client blind and conditioned benchmark", "manual-advisory", "theory246-conditioned-halo.md"),
        ("policy", "verifier-constrained trajectory policy", "evaluated-no-update", "theory246-policy.json"),
        ("formal", "finite numeral boundary Lean kernel", "kernel-checked-finite", "theory246-formal.md"),
        ("orthogonal", "dual-join reopening and weighted-fold guard", "manual-advisory", "theory246-orthogonal.md"),
    ]
    for slug, name, authority, carrier in clients:
        ident = "t246-client-"+slug
        nodes.append({"id": ident, "name": name, "rank": 9, "lineage": "theory246-client",
                      "status": authority, "carrier": carrier, "fiber": fibre(authority, slug)})
        edges.append({"id": "t246-e-client-"+slug, "source": ident,
                      "target": "t246-theory", "kind": "scoped-client-of-campaign",
                      "strength": authority, "lossy": False, "open_frontier": True,
                      "reflects": True, "guards": GUARDS, "evidence": carrier})
    for slug, target in (("t245-client-join", "t246-client-hodge"),
                         ("t213-theory", "t246-client-prime"),
                         ("t189-theory", "t246-client-sketch")):
        edges.append({"id": "t246-e-bridge-"+slug, "source": slug, "target": target,
                      "kind": "typed-inheritance-not-semantic-identification", "strength": "guarded",
                      "lossy": False, "open_frontier": True, "reflects": True,
                      "guards": GUARDS, "evidence": "theory246-synthesis.json"})
    for row in coords:
        slug = row["id"].removeprefix("coord-t246-")
        ident = "t246-coord-"+slug
        nodes.append({"id": ident, "name": row["coordinate_type"], "rank": 10,
                      "lineage": "theory246-coordinate", "status": row["authority"],
                      "carrier": row["provenance"]["path"], "features": [row["semantic_hash"]],
                      "fiber": fibre(row["authority"], "coord-"+slug)})
        edges.append({"id": "t246-e-coord-"+slug, "source": ident,
                      "target": "t246-theory", "kind": "typed-coordinate-of-campaign",
                      "strength": row["authority"], "lossy": False, "open_frontier": False,
                      "reflects": True, "guards": GUARDS,
                      "evidence": row["provenance"]["path"]})
    cells.extend([
        {"id": "t246-cell-dual-join", "name": "pair and curve joins on the same Fermat octic",
         "rank": 26, "status": "receiver-local-rational-proof",
         "incidence": ["t246-client-hodge", "t246-client-period", "t245-client-join"],
         "fiber": fibre("receiver-local-rational-proof", "dual-join")},
        {"id": "t246-cell-ivhs", "name": "special-fibre closure versus nonsplit persistence",
         "rank": 26, "status": "exact-separator",
         "incidence": ["t246-client-hodge", "t246-client-ivhs"],
         "fiber": fibre("receiver-local-Jacobian-ring", "IVHS")},
        {"id": "t246-cell-prime", "name": "addressed boundary transfer with uniformity hole",
         "rank": 26, "status": "conditional-theorem",
         "incidence": ["t246-client-prime", "t246-client-source", "t246-client-formal"],
         "fiber": fibre("conditional-plus-finite", "prime-tower")},
        {"id": "t246-cell-search", "name": "V3 plans versus receiver-local authority",
         "rank": 26, "status": "proposal-only",
         "incidence": ["t246-client-sketch", "t246-client-halo", "t246-client-policy"],
         "fiber": fibre("proposal-only", "search")},
        {"id": "t246-cell-unified", "name": "Theory246 special closure and named open native inputs",
         "rank": 42, "status": "mixed-guarded",
         "incidence": ["t246-cell-dual-join", "t246-cell-ivhs", "t246-cell-prime", "t246-cell-search"],
         "fiber": fibre("mixed-guarded", "unified")},
    ])
    named_routes = [
        ("HODGE-CENSUS", "Ran criterion and exact 5881 rational primitive census", "finite-plus-source", "theory246-fermat-characters.json"),
        ("PAIR-JOIN", "15 coordinate-pair joins give 5701 character directions", "receiver-local-rational-proof", "theory246-fermat-join-closure.md"),
        ("CURVE-JOIN", "3+3 curve-product divisors fill 180 residual directions", "receiver-local-rational-proof", "theory246-fermat-join-closure.md"),
        ("PERIOD", "same-X Chow/Betti-Tate/de Rham comparison", "receiver-local-rational-proof", "theory246-same-x-period.md"),
        ("IVHS", "nonzero mixed Jacobian-ring product blocks one flat class", "receiver-local-Jacobian-ring", "theory246-hodge-ivhs.json"),
        ("PRIME-TRANSFER", "uniform exceptional mass implies adaptive normality", "conditional-theorem", "theory246-prime-transfer.md"),
        ("RISING-FACTORIAL", "virtual product and gamma-ratio encoding", "algebraic-encoding", "theory246-prime-tower-adapters.md"),
        ("SKETCH", "driven V3 plan and exact native holes", "proposal-computation", "theory246-sketch-v3.json"),
    ]
    for slug, name, authority, evidence in named_routes:
        routes.append({"id": "T246-ROUTE-"+slug, "role": "retained-proof-or-search-route",
                       "status": authority, "evidence": evidence, "route": [name],
                       "authority": authority,
                       "residual": [] if authority.startswith("receiver-local") else GUARDS})
    for index, item in enumerate(synthesis["successor_frontier"], 1):
        residuals.append({"id": f"T246-RESIDUAL-{index:02d}", "carrier": "t246-theory",
                          "observer": "named native successor debt", "kernel": item,
                          "zero_means": "receiver-local discharge of the exact named input",
                          "status": "open", "guards": GUARDS,
                          "fiber": fibre("standing-open", "successor")})
    overlay = copy.deepcopy(load(PARENT_ATLAS)["top_level_overlay"])
    overlay.update({"format_version": 2,
                    "identifier": "Coh_poly/Theory246-dual-join-prime-tower/v1",
                    "parent": PARENT_ATLAS, "work": 38292,
                    "grammar": "atlas-deltas/theory246/grammar-manifest.json",
                    "halo": "halo-deltas/theory246/manifest.json",
                    "benchmark_registry": "benchmark-clients/manifest-v24.json",
                    "coordinate_registry": {"parent_count": coord_meta["parent_count"],
                                            "delta": coord_meta["jsonl"],
                                            "count": coord_meta["target_count"]},
                    "global_counts": {name: len(parent[name])+len(new[name]) for name in COLLECTIONS},
                    "new_counts": {name: len(new[name]) for name in COLLECTIONS},
                    "global_frontiers": list(parent.get("global_frontiers", []))+
                                        [row["id"] for row in residuals],
                    "aggregate_theorem": synthesis["headline_discoveries"][0],
                    "authority": "special-Fermat rational closure, conditional prime theorem, guarded search; no automatic promotion"})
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
        deltas[name] = {"path": f"atlas-deltas/theory246/atlas/{name}.jsonl",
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
    paths = ["theory246-blind-halo.md", "theory246-corpus.md",
             "theory246-conditioned-halo.md", "theory246-sketch-v3.md",
             "theory246-orthogonal.md", "theory246-formal.md"]
    packets = [{"path": path, "sha256": file_digest(path)} for path in paths]
    return sealed({"schema": "Theory246-halo-delta-manifest-v1",
                   "campaign": "Theory246",
                   "parent_manifest": "halo-deltas/theory245/manifest.json",
                   "parent_manifest_sha256": file_digest("halo-deltas/theory245/manifest.json"),
                   "blind_input_manifest": PARENT_BENCHMARK,
                   "published_registry_manifest": "benchmark-clients/manifest-v24.json",
                   "blind_isolation": "fresh blind sentinel before source/candidate exposure",
                   "packet_count": len(packets), "packets": packets,
                   "automatic_promotions": 0})


def build(write=False):
    synthesis = load("theory246-synthesis.json")
    if not valid_digest(synthesis):
        raise PublicationError("synthesis digest invalid")
    if synthesis["parent_digest"] != load("theory245-synthesis.json")["digest"]:
        raise PublicationError("synthesis parent mismatch")
    works = work_manifest()
    packets, benchmark = benchmark_bundle(synthesis)
    grammar_rows, grammar_raw, grammar = grammar_bundle()
    coords, coord_raw, coord_meta = coordinate_bundle()
    _, target, atlas_raw, atlas = atlas_bundle(coords, coord_meta, synthesis)
    halo = halo_manifest()
    char = load("theory246-fermat-characters.json")
    ivhs = load("theory246-hodge-ivhs.json")
    prime = load("theory246-prime-transfer.json")
    sketch = load("theory246-sketch-v3.json")
    policy = load("theory246-policy.json")
    checks = {
        "fourteen_work_records": works["record_count"] == 14,
        "all_hard_obligations_open": len(packets) == 4 and sum(
            len(p["hard_obligations"]) for p in packets.values()) == 15 and all(
                ob["status"] == "open" for p in packets.values() for ob in p["hard_obligations"]),
        "Fermat_character_census": valid_digest(char) and char["failures"] == 0 and
                                    char["passed"] == 18 and char["primitive_rational_Hodge_rank"] == 5881 and
                                    char["all_15_pair_join_support_union"] == 5701 and
                                    char["all_15_pair_join_residual"] == 180,
        "nonsplit_IVHS_hostile": valid_digest(ivhs) and ivhs["failures"] == 0 and
                                 ivhs["check_count"] == 6 and ivhs["coefficient"]["integer"] == 256,
        "prime_boundary_controls": valid_digest(prime) and prime["failures"] == 0 and
                                   prime["check_count"] == 6 and len(prime["boundary_cases"]) == 18,
        "driven_V3_zero_promotion": valid_digest(sketch) and sketch["failures"] == 0 and
                                    sketch["check_count"] == 8 and sketch["automatic_promotions"] == 0,
        "policy_zero_promotion": valid_digest(policy) and policy["automatic_promotions"] == 0 and
                                 policy["hostile_abstention"] == {"rejected": 2, "tested": 2},
        "grammar_reconstructs": digest_value(reconstruct_grammar(PARENT_GRAMMAR)+grammar_rows) == grammar["target_digest"],
        "atlas_target_exact": digest_value(target) == atlas["target_semantic_digest"],
        "seven_coordinates": len(coords) == 7 and coord_meta["parent_count"] == 426,
        "Lean_source_present": file_digest("env-lean/EnvLean/Theory246Core.lean") != "",
        "zero_hard_discharge": synthesis["benchmark_results"]["hard_discharges"] == 0,
        "zero_automatic_promotions": synthesis["automatic_promotions"] == 0,
    }
    closure = sealed({"schema": "Theory246-publication-closure-v1", "checks": checks,
                      "check_count": len(checks), "passed": sum(checks.values()),
                      "failures": sum(not x for x in checks.values()),
                      "synthesis_digest": synthesis["digest"],
                      "work_manifest_digest": works["digest"],
                      "halo_manifest_digest": halo["digest"],
                      "benchmark_manifest_digest": benchmark["digest"],
                      "grammar_target_digest": grammar["target_digest"],
                      "atlas_target_digest": atlas["target_semantic_digest"],
                      "coordinate_delta_digest": coord_meta["digest"],
                      "characters_sha256": file_digest("theory246-fermat-characters.json"),
                      "IVHS_sha256": file_digest("theory246-hodge-ivhs.json"),
                      "prime_sha256": file_digest("theory246-prime-transfer.json"),
                      "sketch_sha256": file_digest("theory246-sketch-v3.json"),
                      "Lean_sha256": file_digest("env-lean/EnvLean/Theory246Core.lean"),
                      "historical_work_replays": 0, "automatic_promotions": 0})
    if closure["failures"]:
        raise PublicationError(f"closure failures: {[k for k,v in checks.items() if not v]}")
    outputs = {
        ROOT / "theory246-work-manifest.json": json_bytes(works),
        ROOT / "theory246-coordinate-delta.json": json_bytes(coord_meta),
        ROOT / "theory246-coordinate-delta.jsonl": coord_raw,
        ROOT / "theory246-closure-panel.json": json_bytes(closure),
        DIRECTORY / "grammar.jsonl": grammar_raw,
        DIRECTORY / "grammar-manifest.json": json_bytes(grammar),
        ATLAS_DIRECTORY / "manifest.json": json_bytes(atlas),
        ROOT / "halo-deltas/theory246/manifest.json": json_bytes(halo),
        ROOT / "benchmark-clients/manifest-v24.json": json_bytes(benchmark),
        ROOT / "benchmark-clients/manifest.json": json_bytes(benchmark),
    }
    for path, packet in packets.items():
        outputs[ROOT/path] = json_bytes(packet)
    for name, raw in atlas_raw.items():
        outputs[ATLAS_DIRECTORY/f"{name}.jsonl"] = raw
    if write:
        install(outputs, mutable=("benchmark-clients/manifest.json",))
        if digest_value(reconstruct_grammar("atlas-deltas/theory246/grammar-manifest.json")) != grammar["target_digest"]:
            raise PublicationError("installed grammar reconstruction failed")
        if digest_value(fast_materialize("atlas-deltas/theory246/atlas/manifest.json")) != atlas["target_semantic_digest"]:
            raise PublicationError("installed atlas reconstruction failed")
    return closure


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    panel = build(args.write)
    print(json.dumps({"failures": panel["failures"], "checks": panel["check_count"],
                      "atlas_target": panel["atlas_target_digest"]}, indent=2))
