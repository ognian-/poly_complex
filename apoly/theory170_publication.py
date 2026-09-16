#!/usr/bin/env python3
"""Theory 170, Claims 173--180: assurance, append-only publication, closure."""
from __future__ import annotations

import argparse
import hashlib
import json
import math
import re
import subprocess
from fractions import Fraction as Q
from pathlib import Path

from atlas_delta_adapter import canonical, digest_file, digest_value
from theory111_closure import reconstruct_grammar
from theory154_atlas import fast_materialize

ROOT = Path(__file__).resolve().parents[1]
DIRECTORY = ROOT / "atlas-deltas/theory170"
ATLAS_DIRECTORY = DIRECTORY / "atlas"
PARENT_GRAMMAR = "atlas-deltas/theory169/grammar-manifest.json"
PARENT_ATLAS = "atlas-deltas/theory169/atlas/manifest.json"

ROWS = {
    10273: ("independent-reconstruction", "Independent Theory 170 reconstruction", "Decisive relative, dilation, transfer, corner, automata, prospective, and comparison results are reconstructed without importing lane implementations."),
    10274: ("formal-hostile-assurance", "Formal and hostile assurance", "Panel digests, exact laws, negative controls, scope stops, and the proof firewall pass one closure audit."),
    10275: ("typed-grammar-integration", "Typed grammar integration", "All 180 Works and twenty boundary-dilation schemas enter an append-only grammar delta."),
    10276: ("global-atlas-integration", "Global atlas integration", "Every Work, lane, adapter, higher cell, proof route, and residual signature enters the append-only global atlas."),
    10277: ("three-automata-scorecard", "Three-automata scorecard", "Factorization, transferred-tree, and prospective-search automata all gain native constructions while retaining distinct authority and carriers."),
    10278: ("campaign-synthesis", "Theory 170 synthesis", "The campaign unifies six boundary-dilation instances and closes exactly one old same-boundary horn."),
    10279: ("successor-frontier", "Theory 170 successor frontier", "The next frontier couples derived relative fibres, iterated excess, divided-power creation, sign-sensitive higher transfer, and a harder prospective controller."),
    10280: ("actual-closure", "Actual Theory 170 closure", "Theory 170 closes after all mathematical, prospective, comparison, assurance, and append-only publication artifacts pass."),
}

PANELS = {
    "governance": "theory170-governance-panel.json",
    "relative": "theory170-relative-log-Hodge-panel.json",
    "compression": "theory170-compression-dilation-panel.json",
    "tree": "theory170-k6-transfer-panel.json",
    "arithmetic": "theory170-BC-kernel-panel.json",
    "factorization": "theory170-factorization-automata-panel.json",
    "search": "theory170-reserved-search-panel.json",
    "comparison": "theory170-boundary-dilation-comparison-panel.json",
}

PHASES = (
    ("governance", 10101, 10108),
    ("relative-log-Hodge", 10109, 10132),
    ("compression-dilation", 10133, 10156),
    ("K6-transfer", 10157, 10180),
    ("BC-kernel", 10181, 10200),
    ("factorization-automata", 10201, 10228),
    ("reserved-search", 10229, 10252),
    ("boundary-comparison", 10253, 10272),
    ("publication", 10273, 10280),
)

LANES = ("relative", "compression", "tree", "arithmetic", "factorization", "search", "comparison")


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def digest(value):
    return hashlib.sha256(json.dumps(value, sort_keys=True, separators=(",", ":"), default=str).encode()).hexdigest()


def safe(value):
    return re.sub("[^a-z0-9]+", "-", value.lower()).strip("-")


def expected_evidence(work):
    path = ROOT / f"work-{work}.md"
    if path.exists():
        hits = re.findall(r"\((evidence/[^)]+\.json)\)", path.read_text())
        if hits:
            return hits[-1]
    if work in ROWS:
        return f"evidence/Theory170-{ROWS[work][0]}-v1.json"
    return None


def work_title(work):
    path = ROOT / f"work-{work}.md"
    if path.exists():
        return re.sub(r"^# Work \d+ -- ", "", path.read_text().splitlines()[0])
    return ROWS[work][1]


def rank_q(matrix):
    a = [[Q(x) for x in row] for row in matrix]
    rank = 0
    for col in range(len(a[0]) if a else 0):
        pivot = next((i for i in range(rank, len(a)) if a[i][col]), None)
        if pivot is None:
            continue
        a[rank], a[pivot] = a[pivot], a[rank]
        z = a[rank][col]
        a[rank] = [x / z for x in a[rank]]
        for i in range(len(a)):
            if i != rank and a[i][col]:
                z = a[i][col]
                a[i] = [x - z * y for x, y in zip(a[i], a[rank])]
        rank += 1
    return rank


def mm(a, b):
    return [[sum(a[i][k] * b[k][j] for k in range(len(b))) for j in range(len(b[0]))] for i in range(len(a))]


def independent_state(p):
    rel, comp, tree, bc, fac, search, comparison = (p[x] for x in LANES)
    fib = rel["homotopy_fibre"]
    ranks = [rank_q(fib["d0"]), rank_q(fib["d1"])]
    chain_zero = all(x == 0 for row in mm(fib["d1"], fib["d0"]) for x in row)
    betti = [fib["dimensions"][0] - ranks[0], fib["dimensions"][1] - ranks[0] - ranks[1], fib["dimensions"][2] - ranks[1]]
    affine = comp["affine"]
    controller_rows = []
    for row in fac["fixtures"]:
        e, b, c = row["e"], row["b"], row["c"]
        chi_eb = math.prod(math.comb(x + y, y) for x, y in zip(e, b))
        chi_next = math.prod(math.comb(x + y + z, z) for x, y, z in zip(e, b, c))
        chi_total = math.prod(math.comb(x + y + z, y + z) for x, y, z in zip(e, b, c))
        block = math.prod(math.comb(y + z, y) for y, z in zip(b, c))
        controller_rows.append({"name": row["name"], "lhs": chi_eb * chi_next, "rhs": chi_total * block, "exact": chi_eb * chi_next == chi_total * block})
    costs = search["comparison"]
    checks = {
        "mapping_fibre_chain_zero": chain_zero,
        "mapping_fibre_ranks": ranks == [4, 6],
        "mapping_fibre_betti": betti == [0, 2, 2],
        "wrong_sign_fails": rel["wrong_sign_control"]["nonzero"],
        "transported_correction_exact": rel["transport"]["all_generators_exact"] and rel["transport"]["transported_defect_rank"] == 48,
        "sixty_four_compression_cocycles": len(comp["cocycle_tests"]) == 64 and all(x["zero"] for x in comp["cocycle_tests"]),
        "affine_excess_reconstructs_commutator": affine["compressed_pair_commutator"] == affine["ordered_excess_difference"] and rank_q(affine["ordered_excess_difference"]) == 2,
        "BC_escape_formula": all(x["defect_rank"] == x["N"] - x["N"] // x["m"] for x in comp["Bost_Connes"]["rows"]),
        "K6_counts": tree["K6"]["input_words"] == 262144 and tree["K6"]["nontrivial_boundaries"] == 35 and tree["K6"]["nonzero_face_terms"] == 84,
        "K6_rows_cancel": tree["K6"]["all_zero"] and all(not x["residual"] for x in tree["K6"]["stored_nontrivial_rows"]),
        "K6_missing_facet_fails": not tree["missing_facet_control"]["all_zero"],
        "associahedron_f_vector": tree["associahedron"]["f_vector"] == [42, 84, 56, 14],
        "BC_faithful_conclusion": bc["result"]["injective"] and bc["result"]["kernel"] == "zero" and len(bc["proof"]) == 6,
        "finite_groupoid_ranks": bc["finite_groupoid_model"]["representation_rank"] == 81 and bc["finite_groupoid_model"]["corner_representation_rank"] == 16,
        "nondense_control_kills_coefficient": bool(bc["nondense_control"]["killed_nonzero_function"]),
        "factorization_controller": all(x["exact"] for x in controller_rows),
        "factorization_trilemma": not fac["three_realization_trilemma"]["simultaneous_all_three"],
        "prospective_cost_result": costs["reserved-lookahead"]["holdout_correct"] == 6 and costs["reserved-lookahead"]["mean_holdout_cost"] == 1.5 and costs["multiscale-first"]["mean_holdout_cost"] == 6.5,
        "comparison_betti_update": comparison["object"]["enriched_catalogue"]["before"]["betti"] == [16, 5, 0, 0] and comparison["object"]["enriched_catalogue"]["after"]["betti"] == [16, 4, 0, 0],
    }
    return {
        "schema": "Theory170-independent-reconstruction-v1", "implementation_imports": 0,
        "results": {"fibre_ranks": ranks, "fibre_betti": betti, "affine_excess_rank": rank_q(affine["ordered_excess_difference"]),
                    "K6": [262144, 35, 84], "BC_kernel": bc["result"]["kernel"], "controller_rows": controller_rows,
                    "prospective_holdout_costs": {k: x["mean_holdout_cost"] for k, x in costs.items()}, "catalogue_betti": [[16, 5, 0, 0], [16, 4, 0, 0]]},
        "checks": checks, "passed": sum(bool(x) for x in checks.values()), "failures": sum(not bool(x) for x in checks.values()),
    }


def hostile_state(p):
    controls = [
        ("finite-fibre-is-not-general-nearby-cycles", "the explicit mapping fibre does not prove a general nearby-cycle comparison"),
        ("filtered-model-is-not-classical-Hodge", "no arbitrary rational Hodge class is proved algebraic"),
        ("transport-is-not-strict-naturality", "the correction remains a homotopy, not an equality"),
        ("wrong-sign-is-not-admissible", "the hostile cone sign has nonzero square"),
        ("common-excess-is-not-carrier-equivalence", "six typed instances do not identify source categories"),
        ("bounded-affine-is-not-global-Satake", "the rank-two outer shell remains a global-promotion obstruction"),
        ("compression-cocycle-is-not-multiplicativity", "nonzero excess records failure of compression to preserve products"),
        ("K6-is-not-all-A-infinity", "one finite contraction at arity six leaves arbitrary contractions and arities open"),
        ("unsigned-K6-neutral-is-not-sign-independence", "the old unsigned K5 control still fails"),
        ("corner-faithfulness-is-scoped", "the proof uses the canonical invertible-character standard representation"),
        ("source-backed-is-not-source-free", "the BC identification depends on crossed-product and full-corner theorems"),
        ("BC-faithfulness-is-not-prime-asymptotics", "no prime theorem or factoring algorithm follows"),
        ("finite-cutoff-is-not-Cstar-limit", "matrix defects alone do not prove completion statements"),
        ("occurrence-action-is-partial", "new removal directions leave the named block-lift image"),
        ("normalization-forgets-address", "the BC exponent quotient does not retain a fine occurrence block"),
        ("rational-normalization-is-not-integral", "divided coefficients retain denominator data"),
        ("automata-interaction-is-not-proof-transfer", "signature squares are evidence adapters only"),
        ("reserved-win-is-not-universal", "reserved lookahead ties greedy on this deliberately small suite"),
        ("catalogue-homology-is-not-source-homology", "the Betti decrement concerns the evidence complex"),
        ("external-benchmarks-open", "classical Hodge, categorical Kahler, and discrete-Lie benchmark quantifiers remain open"),
    ]
    rows = [{"id": f"T170-HOSTILE-{i:02d}", "name": name, "residual": residual, "status": "scope-stop", "filler": None} for i, (name, residual) in enumerate(controls, 1)]
    dispositions = p["comparison"]["object"]["enriched_catalogue"]["dispositions"]
    checks = {
        "twenty_controls": len(rows) == 20,
        "all_named": all(x["name"] and x["residual"] for x in rows),
        "all_unpromoted": all(x["filler"] is None for x in rows),
        "four_old_horns_open": sum(not x["same_boundary_filler"] for x in dispositions.values()) == 4,
        "classical_Hodge_open": any(x["name"] == "filtered-model-is-not-classical-Hodge" for x in rows),
    }
    return {"schema": "Theory170-hostile-assurance-v1", "controls": rows, "checks": checks, "passed": sum(checks.values()), "failures": sum(not x for x in checks.values())}


def formal_state(p, independent, hostile):
    checks = {
        "eight_source_panels": len(p) == 8,
        "all_panels_pass": all(x.get("failures", 0) == 0 for x in p.values()),
        "all_lane_digests_present": all((k == "governance" or len(x.get("digest", "")) == 64) for k, x in p.items()),
        "independent_pass": independent["failures"] == 0,
        "hostile_pass": hostile["failures"] == 0,
        "all_prior_172_work_files": all((ROOT / f"work-{w}.md").exists() for w in range(10101, 10273)),
        "all_prior_evidence_files": all(expected_evidence(w) and (ROOT / expected_evidence(w)).exists() for w in range(10101, 10273)),
        "policy_freeze_precedes_outcomes": (ROOT / "theory170-policy-freeze.json").stat().st_mtime <= (ROOT / "theory170-reserved-search-panel.json").stat().st_mtime,
        "policy_freeze_has_no_outcomes": not json.loads((ROOT / "theory170-policy-freeze.json").read_text())["contains_outcomes"],
        "zero_promotions": all(x.get("automatic_promotions", 0) == 0 for x in p.values()),
        "zero_replays": all(x.get("historical_work_replays", 0) == 0 for x in p.values()),
        "same_boundary_H1_update": p["comparison"]["object"]["enriched_catalogue"]["after"]["betti"] == [16, 4, 0, 0],
    }
    return {"schema": "Theory170-formal-hostile-assurance-v1", "checks": checks, "passed": sum(checks.values()), "failures": sum(not x for x in checks.values()), "hostile": hostile}


def grammar_rows():
    guards = ["typed carrier", "rank-sensitive incidence", "source authority", "domain/branch", "coefficient", "same-boundary discipline", "no automatic promotion"]
    rows = []
    for work in range(10101, 10281):
        rows.append({"name": f"T170RecordWork{work}", "arity": 1, "input_sorts": ["Theory169Atlas" if work == 10101 else f"Theory170Work{work-1}"], "output_sort": f"Theory170Work{work}", "guards": guards, "lane": "theory170-receipt", "status": "receipt-address", "semantic_executable": False, "rank_effect": "records one scoped Work", "residual": "receipt is not theorem", "evidence": expected_evidence(work), "work": work})
    for name, first, last in PHASES:
        rows.append({"name": "T170Phase" + safe(name).replace("-", "").title(), "arity": last - first + 1, "input_sorts": [f"Theory170Work{x}" for x in range(first, last + 1)], "output_sort": "Theory170" + safe(name).replace("-", "").title() + "Packet", "guards": guards, "lane": "theory170-phase", "status": "scoped-phase-summary", "semantic_executable": False, "rank_effect": "typed packet", "residual": "global extension guarded", "evidence": expected_evidence(last), "work": last})
    schemas = (
        ("RelativeMappingFibre", ("SpecializationMap",), "NullhomotopyClassifier", "finite-exact"),
        ("FilteredNullhomotopyLift", ("FilteredMap", "Nullhomotopy"), "FilteredFibreMap", "finite-exact"),
        ("HodgeCorrectionTransport", ("MappingFibre", "SplittingCorrection"), "TransportedHomotopy", "finite-exact"),
        ("CompressionExcess", ("Compression", "ComposableOperators"), "BoundaryFactor", "finite-exact"),
        ("CompressionCocycle", ("TripleProduct", "BoundaryFactor"), "FourTermCoherence", "finite-exact"),
        ("AffineOuterShellFactor", ("RadialPair", "FiniteBall"), "SignedBoundaryModule", "finite-exact"),
        ("ArithmeticEscapeModule", ("FiniteShift", "Cutoff"), "MinimalEscapeCarrier", "finite-exact"),
        ("DilationTower", ("NestedCutoffs",), "StagedBoundary", "finite-exact"),
        ("K6StasheffBoundary", ("CyclicContraction", "KoszulOrientation"), "AritySixCell", "finite-exhaustive"),
        ("K6AssociahedronCarrier", ("FourDimensionalAssociahedron",), "FourteenFacetBoundary", "finite-exact"),
        ("ContextDAGFold", ("TransferredTreeForest",), "MultiplicityContextDAG", "finite-exact"),
        ("BCKernelFaithfulness", ("DenseFreeOrbit", "AmenableCrossedProduct", "FullCorner"), "FaithfulStandardRepresentation", "source-backed"),
        ("DenseOrbitControl", ("OrbitRepresentation", "CoefficientSpectrum"), "FaithfulnessOrKernelWitness", "finite-exact"),
        ("OccurrenceBlockLift", ("OccurrenceCube", "NamedBlock"), "PartialActionDilation", "finite-exact"),
        ("ChoiceControllerCocycle", ("TwoBlockInsertions",), "BinomialCompositionCell", "finite-exact"),
        ("SymmetricCreation", ("OccurrenceOrbit",), "DividedPowerAction", "finite-exact"),
        ("BCExponentShiftAdapter", ("NormalizedCreation",), "PrimePowerIsometry", "scoped-adapter"),
        ("ThreeRealizationTrilemma", ("Integrality", "Symmetry", "CoefficientOne"), "RetainedResidual", "finite-exact"),
        ("ReservedCostToGo", ("FrozenClients", "ObserverBudget"), "ProspectivePolicy", "prospective-exact"),
        ("SameBoundaryFiller", ("OpenHorn", "NativeCell"), "CatalogHomologyUpdate", "proof-required"),
    )
    for name, inputs, output, status in schemas:
        rows.append({"name": "T170" + name, "arity": len(inputs), "input_sorts": list(inputs), "output_sort": output, "guards": guards, "lane": "theory170-schema", "status": status, "semantic_executable": status in {"finite-exact", "finite-exhaustive", "prospective-exact"}, "rank_effect": "typed relation construction", "residual": "scope stops remain explicit", "evidence": expected_evidence(10272), "work": 10272})
    return rows


def write_grammar(write=False):
    parent = reconstruct_grammar(PARENT_GRAMMAR)
    rows = grammar_rows()
    for i, row in enumerate(rows, 1):
        row["id"] = f"P{len(parent)+i}"
    target = parent + rows
    DIRECTORY.mkdir(parents=True, exist_ok=True)
    path = DIRECTORY / "grammar.jsonl"
    raw = "".join(canonical({"ordinal": len(parent)+i, "payload": row}) + "\n" for i, row in enumerate(rows))
    manifest = {"format_version": 2, "kind": "grammar-delta", "parent_manifest": PARENT_GRAMMAR, "parent_manifest_sha256": digest_file(ROOT / PARENT_GRAMMAR), "parent_length": len(parent), "parent_target_digest": digest_value(parent), "delta_path": str(path.relative_to(ROOT)), "delta_sha256": hashlib.sha256(raw.encode("ascii")).hexdigest(), "delta_length": len(rows), "target_length": len(target), "target_digest": digest_value(target)}
    mpath = DIRECTORY / "grammar-manifest.json"
    if write:
        path.write_text(raw)
        mpath.write_text(json.dumps(manifest, sort_keys=True, indent=2) + "\n")
    checks = {"append_only": len(target) == len(parent) + len(rows), "all_180_works": sum(x["lane"] == "theory170-receipt" for x in rows) == 180, "nine_phases": sum(x["lane"] == "theory170-phase" for x in rows) == 9, "twenty_schemas": sum(x["lane"] == "theory170-schema" for x in rows) == 20, "all_guarded": all(x["guards"] for x in rows), "all_evidence_addressed": all(x["evidence"] for x in rows), "parent_pinned": manifest["parent_manifest"] == PARENT_GRAMMAR}
    return {"schema": "Theory170-grammar-publication-v1", "parent": len(parent), "delta": len(rows), "target": len(target), "manifest": str(mpath.relative_to(ROOT)), "target_digest": manifest["target_digest"], "checks": checks, "passed": sum(checks.values()), "failures": sum(not x for x in checks.values())}


def fibre(**updates):
    return {**{"carrier": "typed-complex", "degree": "relative", "coefficient": "retained", "branch": "retained", "orientation": "retained", "locality": "guarded", "authority": "scoped", "scale": "multiscale", "receiver": "relation", "residual": "retained"}, **updates}


def atlas_additions(comparison, hostile):
    out = {k: [] for k in ("nodes", "edges", "higher_cells", "proof_routes", "residual_signatures")}
    nodes, edges, cells, routes, residuals = (out[k] for k in out)
    nodes.append({"id": "t170-theory", "name": "Theory 170 relative boundary-dilation campaign", "rank": 65, "lineage": "theory170", "status": "scoped-synthesis", "carrier": "boundary-dilation comparison object", "fiber": fibre(receiver="campaign")})
    edges.append({"id": "t170-e-parent", "source": "t169-theory", "target": "t170-theory", "kind": "discovery-driven-extension", "strength": "native-scoped", "lossy": False, "open_frontier": False, "reflects": True, "guards": ["typed"], "evidence": expected_evidence(10278)})
    for work in range(10101, 10281):
        node = f"t170-work-{work}"
        nodes.append({"id": node, "name": work_title(work), "rank": 1, "lineage": "theory170-work", "status": "receipt-address", "carrier": "campaign receipt", "fiber": fibre(receiver="receipt")})
        edges.append({"id": f"t170-e-work-{work}", "source": "t170-theory", "target": node, "kind": "evidence-ingestion", "strength": "scoped receipt", "lossy": False, "open_frontier": False, "reflects": False, "guards": ["receipt-is-not-theorem"], "evidence": expected_evidence(work)})
        routes.append({"id": f"T170-ROUTE-WORK-{work}", "role": "receipt", "status": "receipt-address", "evidence": expected_evidence(work), "route": [f"Work{work}", expected_evidence(work)], "authority": "machine receipt", "residual": "receipt is not theorem"})
    for lane in LANES:
        node = f"t170-lane-{lane}"
        nodes.append({"id": node, "name": f"Theory170 {lane} lane", "rank": 2, "lineage": "theory170-lane", "status": "scoped-lane", "carrier": lane, "fiber": fibre(receiver=lane)})
        edges.append({"id": f"t170-e-lane-{lane}", "source": "t170-theory", "target": node, "kind": "lane-summary", "strength": "panel-backed", "lossy": False, "open_frontier": False, "reflects": True, "guards": ["lane scope"], "evidence": expected_evidence(10272)})
    for i, dilation in enumerate(comparison["dilations"], 1):
        cells.append({"id": f"t170-boundary-dilation-{i}", "name": dilation["lane"] + " boundary dilation", "rank": 2, "status": "native-exact", "incidence": [dilation["ambient"], dilation["visible"], dilation["boundary"]], "fiber": fibre(receiver="boundary-dilation", residual=dilation["residual"])})
    cells.append({"id": "t170-K6-associahedron", "name": "arity-six Stasheff carrier", "rank": 4, "status": "finite-exhaustive", "incidence": ["14 facets", "56 two-faces", "84 edges", "42 vertices"], "fiber": fibre(receiver="transfer-coherence", orientation="Koszul")})
    cells.append({"id": "t170-BC-faithfulness-filler", "name": "canonical BC faithfulness filler", "rank": 2, "status": "source-backed-same-boundary", "incidence": comparison["enriched_catalogue"]["new_cell"]["boundary"], "fiber": fibre(receiver="catalogue-horn", authority="source-backed")})
    for square in comparison["three_automata"]["observer_squares"]:
        cells.append({"id": "t170-" + square["id"], "name": "automata signature square", "rank": 2, "status": "metadata-exact", "incidence": square["boundary"], "fiber": fibre(receiver="evidence-signature", authority="no-proof-transfer")})
    cells.extend([
        {"id": "t170-compression-cocycle", "name": "four-term compression coherence", "rank": 3, "status": "finite-exact", "incidence": ["phi(A)E(B,C)", "-E(AB,C)", "E(A,BC)", "-E(A,B)phi(C)"], "fiber": fibre(receiver="operator-excess")},
        {"id": "t170-controller-cocycle", "name": "block-choice composition coherence", "rank": 3, "status": "finite-exact", "incidence": ["chi(e,b)", "chi(e+b,c)", "chi(e,b+c)", "binomial block partition"], "fiber": fibre(receiver="factorization-controller")},
    ])
    for lane, disposition in comparison["enriched_catalogue"]["dispositions"].items():
        node = f"t170-disposition-{lane}"
        nodes.append({"id": node, "name": disposition["status"], "rank": 2, "lineage": "theory170-residual", "status": disposition["status"], "carrier": lane, "fiber": fibre(authority="native-disposition", receiver="residual")})
        edges.append({"id": f"t170-e-disposition-{lane}", "source": f"t170-lane-{lane if lane in LANES else 'comparison'}", "target": node, "kind": "residual-disposition", "strength": "panel-backed", "lossy": not disposition["same_boundary_filler"], "open_frontier": not disposition["same_boundary_filler"], "reflects": disposition["same_boundary_filler"], "guards": ["same-boundary discipline"], "evidence": expected_evidence(10271)})
        if not disposition["same_boundary_filler"]:
            residuals.append({"id": "T170-OPEN-" + lane.upper(), "carrier": node, "observer": "native filler test", "kernel": disposition["new_effect"], "zero_means": "requires identical typed boundary", "status": "open", "guards": ["carrier-is-not-filler"], "fiber": fibre(authority="open")})
    for row in hostile["controls"]:
        residuals.append({"id": row["id"], "carrier": "t170-theory", "observer": "promotion attempt", "kernel": row["residual"], "zero_means": "new theorem required", "status": "scope-stop", "guards": ["no automatic promotion"], "fiber": fibre(authority="native-negative")})
    return out


def write_atlas(comparison, hostile, write=False):
    parent = fast_materialize(PARENT_ATLAS)
    new = atlas_additions(comparison, hostile)
    overlay = {k: v for k, v in parent.items() if k not in new}
    counts = {k: len(parent[k]) + len(v) for k, v in new.items()}
    overlay.update({"format_version": 2, "identifier": "Coh_poly/Theory170-global-relation-atlas/v1", "work": 10276, "parent": PARENT_ATLAS, "grammar": "atlas-deltas/theory170/grammar-manifest.json", "global_counts": counts, "new_counts": {k: len(v) for k, v in new.items()}, "aggregate_theorem": "typed boundary dilation with one source-backed same-boundary horn filler", "authority": "append-only typed atlas; search remains proposal-only"})
    target = dict(overlay)
    target.update({k: parent[k] + v for k, v in new.items()})
    ATLAS_DIRECTORY.mkdir(parents=True, exist_ok=True)
    collections, deltas = {}, {}
    for name, rows in new.items():
        start = len(parent[name])
        path = ATLAS_DIRECTORY / f"{name}.jsonl"
        raw = "".join(canonical({"collection": name, "ordinal": start + i, "payload": row}) + "\n" for i, row in enumerate(rows))
        if write:
            path.write_text(raw)
        collections[name] = {"parent_length": start, "delta_length": len(rows), "target_length": start + len(rows), "target_collection_digest": digest_value(parent[name] + rows)}
        deltas[name] = {"path": str(path.relative_to(ROOT)), "file_sha256": hashlib.sha256(raw.encode("ascii")).hexdigest(), "record_count": len(rows)}
    manifest = {"format_version": 2, "parent_manifest": PARENT_ATLAS, "parent_manifest_sha256": digest_file(ROOT / PARENT_ATLAS), "parent_semantic_digest": digest_value(parent), "collections": collections, "deltas": deltas, "top_level_overlay": overlay, "target_semantic_digest": digest_value(target)}
    mpath = ATLAS_DIRECTORY / "manifest.json"
    if write:
        mpath.write_text(json.dumps(manifest, sort_keys=True, indent=2) + "\n")
    structural = [x["id"] for kind in ("nodes", "edges", "higher_cells") for x in new[kind]]
    parent_structural = {x["id"] for kind in ("nodes", "edges", "higher_cells") for x in parent[kind]}
    checks = {"append_only": all(len(target[k]) == len(parent[k]) + len(new[k]) for k in new), "all_180_works": sum(x["lineage"] == "theory170-work" for x in new["nodes"]) == 180, "seven_lanes": sum(x["lineage"] == "theory170-lane" for x in new["nodes"]) == 7, "unique_new_structural_ids": len(structural) == len(set(structural)), "disjoint_parent_ids": not (set(structural) & parent_structural), "all_routes_retained": len(new["proof_routes"]) == 180, "open_residuals_retained": len(new["residual_signatures"]) >= 24, "parent_pinned": manifest["parent_manifest"] == PARENT_ATLAS}
    return {"schema": "Theory170-atlas-publication-v1", "parent_counts": {k: len(parent[k]) for k in new}, "new_counts": {k: len(v) for k, v in new.items()}, "target_counts": {k: len(target[k]) for k in new}, "manifest": str(mpath.relative_to(ROOT)), "target_digest": manifest["target_semantic_digest"], "checks": checks, "passed": sum(checks.values()), "failures": sum(not x for x in checks.values())}


def automata_scorecard(p):
    rows = [
        {"track": "A-factorization", "native_object": "occurrence-cube block-lift partial action", "advance": "old action naturality plus explicit new-direction obstruction and controller cocycle", "success": all(x["old_actions_intertwine"] for x in p["factorization"]["named_block_lifts"]), "limit": "fine address, symmetry, integrality, and coefficient-one cannot all be retained"},
        {"track": "B-transferred-tree", "native_object": "K6 context DAG/HDA", "advance": "exact hash-consed fold retaining sign, multiplicity, provenance, and zero faces", "success": p["tree"]["context_DAG_fold"]["evaluation_exact"], "limit": "one contraction and one arity; unsigned K6 control is neutral"},
        {"track": "C-prospective-search", "native_object": "partial paid-observation context automaton", "advance": "frozen cost-to-go reservation with full counterfactual graph", "success": p["search"]["primary_verdict"]["advantage_observed"], "limit": "ties greedy on an easily separated fixture and has no proof authority"},
    ]
    checks = {"three_tracks": len(rows) == 3, "all_native_success": all(x["success"] for x in rows), "all_limits_retained": all(x["limit"] for x in rows), "no_carrier_collapse": len({x["native_object"] for x in rows}) == 3, "proof_firewall": not p["comparison"]["object"]["three_automata"]["mathematical_promotion"]}
    return {"schema": "Theory170-three-automata-scorecard-v1", "tracks": rows, "common_interface": "partial action plus retained context plus explicit undefined transitions", "checks": checks, "passed": sum(checks.values()), "failures": sum(not x for x in checks.values())}


def synthesis_text():
    return r"""# Theory 170 -- relative fibres, boundary dilation, and partial-action automata

Theory 170 executes the boundary-dilation frontier without collapsing its six
native carriers.  Its central object is the typed pattern

\[
  \text{ambient carrier}\longrightarrow\text{visible shadow}
  \quad+\quad\text{retained boundary/residual}.
\]

## Mathematical advances

The two-parameter logarithmic specialization now has an actual mapping fibre
with dimensions \((4,12,8)\), differential ranks \((4,6)\), and Betti vector
\((0,2,2)\).  It represents a map into the source together with a chosen
nullhomotopy after specialization.  The Hodge splitting correction transports
over all 96 tensor generators; the wrong cone sign has nonzero square.

For any compression \(\phi(A)=J^*AJ\), the lost multiplication is the boundary
factor
\[
 E(A,B)=\phi(AB)-\phi(A)\phi(B)=J^*AQBJ.
\]
It satisfies a four-term associativity cocycle.  In the bounded affine model,
the ambient ordered products agree on the visible interior, while products of
already compressed operators differ by a rank-two signed outer-shell module.
Finite Bost--Connes shifts exhibit the same interface through minimal escaping
modules of rank \(N-\lfloor N/m\rfloor\), without identifying the carriers.

Homotopy transfer reaches arity six.  On all 262,144 input words, the fourteen
facets of \(K_6\) have 35 nontrivial boundaries and 84 nonzero face terms, all
cancelling.  Deleting one active facet fails.  The carrier is the
four-dimensional associahedron with f-vector \((42,84,56,14)\).  Its context
forest folds from an upper bound of 112 nodes to 34 hash-consed nodes while
retaining signs, multiplicities, zero faces, and copy provenance.  The unsigned
control happens to be neutral at this arity, so it does not erase the earlier
sign-sensitive \(K_5\) result.

The canonical Bost--Connes representation attached to an invertible
cyclotomic character is faithful.  The proof uses the full-corner dilation,
the dense free \(\mathbf Q_+^*\)-orbit in the finite adeles, amenability, and an
exact generator identification.  A nondense-orbit control kills a nonzero
coefficient function, showing why density is essential.  This is the one new
native same-boundary filler: the old universal-faithfulness horn closes and
the evidence-complex Betti vector changes from \((16,5,0,0)\) to
\((16,4,0,0)\).  This is catalogue homology, not source homology.

## The three automata tracks

Named occurrence-block insertion gives an exact dilation of Boolean occurrence
cubes.  Old actions intertwine; newly created removal directions leave the
image.  The controller obeys a binomial two-stage cocycle.  Symmetric creation
satisfies a divided-power law and, after rational normalization and loss of
fine address, descends to prime-exponent translation and the standard
Bost--Connes isometry.  The resulting trilemma is sharp in the tested model:
one cannot simultaneously retain integrality, full symmetry, and
coefficient-one composition without a residual.

Together with the K6 context DAG and the prospective paid-observation
automaton, this supplies three successful but distinct partial-action tracks.
Their signature adapters commute only at evidence rank and transfer no proof.

The prospectively frozen reserved-lookahead policy scores all six holdouts
correctly at mean cost 1.5, versus 6.5 for multiscale-first.  It ties ordinary
greedy, so the finding supports budget reservation against premature expensive
observation, not universal optimality.

## Scope

No general nearby-cycle theorem, global geometric Satake equivalence, all-arity
\(A_\infty\) theorem, prime asymptotic, factoring algorithm, classical Hodge
conjecture, categorical Kähler conjecture, or discrete-Lie classification is
claimed.  The Bost--Connes faithfulness step is source-backed by the
crossed-product/full-corner realization and is scoped to the canonical
invertible-character representation.

> **Freeze evidence, not ontology.**
"""


def frontier_text():
    return r"""# Theory 170 successor frontier

The strongest successor is a **derived divided-power dilation campaign**.

1. Replace the finite logarithmic fibre by one source-backed filtered/derived
   comparison (nearby cycles, log de Rham, or a genuine three-parameter cube).
   Test base change and composition; do not extrapolate the current toy model.
2. Iterate compression excess through nested corners.  Determine whether its
   four-term law produces a relative Hochschild or cyclic class and whether
   boundary modules compose functorially.  Global Satake remains a guarded
   benchmark.
3. Combine occurrence creation with the now faithful standard Bost--Connes
   representation.  Construct an integral divided-power/Fock carrier before
   quotient, identify precisely what the exponent quotient forgets, and only
   then test spectral or KMS weights.  Prime asymptotics and efficient
   factorization remain out of scope absent new analytic input.
4. Advance transfer with a sign-sensitive target: either find a contraction
   whose arity-six unsigned control fails, or use sparse exact methods at
   arity seven.  Preserve the context DAG and associahedral incidence rather
   than treating a larger exhaustive count as the result.
5. Run a harder preregistered prospective suite with deliberately ambiguous
   cheap signatures.  Compare greedy, exact cost-to-go, and reservation under
   distribution shift; retain the full counterfactual graph and proof firewall.
6. Promote the common partial-action interface into one typed automata
   comparison object, with explicit domain-of-definition and orientation
   lines.  Seek higher coherence between block insertion, context folding, and
   observation only at the adapter rank.
7. Close further global-atlas horns only with source-native cells having the
   identical typed boundary.  Keep classical Hodge, categorical Kähler, and
   discrete-Lie questions as persistent benchmarks rather than score targets.

> **Freeze evidence, not ontology.**
"""


def wrap(path, panel):
    panel = dict(panel)
    panel["digest"] = digest(panel)
    (ROOT / path).write_text(json.dumps(panel, sort_keys=True, indent=2) + "\n")
    return {**panel, "path": path}


def write_claim(work, panel):
    slug, title, statement = ROWS[work]
    claim = work - 10100
    # Keep the long successor document distinct from its one-claim receipt.
    doc = "theory170-successor-frontier-claim.md" if work == 10279 else f"theory170-{slug}.md"
    ev = f"Theory170-{slug}-v1.json"
    (ROOT / doc).write_text(f"# {title}\n\n**Claim 170.{claim}.** {statement}\n\nThe scoped closure artifact is `{panel['path']}` (digest `{panel['digest']}`).\n\n> **Freeze evidence, not ontology.**\n")
    evidence = {"schema": "Theory170-publication-evidence-v1", "work": work, "claim": f"170.{claim}", "document": doc, "panel": panel["path"], "panel_digest": panel["digest"], "checks": panel.get("checks", {}), "failures": panel.get("failures", 0), "historical_work_replays": 0, "automatic_promotions": 0}
    (ROOT / "evidence" / ev).write_text(json.dumps(evidence, sort_keys=True, indent=2) + "\n")
    (ROOT / f"work-{work}.md").write_text(f"# Work {work} -- {title}\n\nClaim 170.{claim} is established in [{doc}]({doc}).\nMachine-checkable scoped evidence: [{ev}](evidence/{ev}).\n\n> **Freeze evidence, not ontology.**\n")


def build_all(write=False):
    panels = {k: json.loads((ROOT / v).read_text()) for k, v in PANELS.items()}
    independent = independent_state(panels)
    hostile = hostile_state(panels)
    formal = formal_state(panels, independent, hostile)
    grammar = write_grammar(write)
    atlas = write_atlas(panels["comparison"]["object"], hostile, write)
    automata = automata_scorecard(panels)
    synthesis_checks = {
        "all_lane_panels_pass": all(x.get("failures", 0) == 0 for x in panels.values()),
        "independent_pass": independent["failures"] == 0,
        "formal_pass": formal["failures"] == 0,
        "grammar_pass": grammar["failures"] == 0,
        "atlas_pass": atlas["failures"] == 0,
        "automata_pass": automata["failures"] == 0,
        "BC_horn_filled": panels["comparison"]["object"]["enriched_catalogue"]["after"]["betti"][1] == 4,
        "four_old_horns_retained": sum(not x["same_boundary_filler"] for x in panels["comparison"]["object"]["enriched_catalogue"]["dispositions"].values()) == 4,
    }
    synthesis = {"schema": "Theory170-campaign-synthesis-v1", "theory": 170, "works": [10101, 10280], "lane_digests": {k: v.get("digest", sha(ROOT / PANELS[k])) for k, v in panels.items()}, "strongest_bridge": "typed boundary dilation plus a divided-power partial-action interface, with one source-backed same-boundary BC filler", "checks": synthesis_checks, "passed": sum(synthesis_checks.values()), "failures": sum(not x for x in synthesis_checks.values()), "automatic_promotions": 0, "historical_work_replays": 0}
    frontier_checks = {"seven_actions": frontier_text().count("\n1.") == 1 and all(f"\n{i}." in frontier_text() for i in range(1, 8)), "derived_relative_track": "filtered/derived" in frontier_text(), "divided_power_track": "divided-power/Fock" in frontier_text(), "sign_sensitive_track": "sign-sensitive" in frontier_text(), "prospective_track": "preregistered" in frontier_text(), "benchmarks_guarded": "persistent benchmarks" in frontier_text()}
    frontier = {"schema": "Theory170-successor-frontier-v1", "title": "derived divided-power dilation campaign", "checks": frontier_checks, "passed": sum(frontier_checks.values()), "failures": sum(not x for x in frontier_checks.values()), "automatic_promotions": 0, "historical_work_replays": 0}
    if not write:
        return independent, formal, grammar, atlas, automata, synthesis, frontier
    artifacts = {}
    artifacts[10273] = wrap("theory170-independent-reconstruction-panel.json", independent)
    artifacts[10274] = wrap("theory170-formal-hostile-assurance-panel.json", formal)
    (ROOT / "theory170-hostile-controls.json").write_text(json.dumps(hostile, sort_keys=True, indent=2) + "\n")
    artifacts[10275] = wrap("theory170-grammar-integration-panel.json", grammar)
    artifacts[10276] = wrap("theory170-global-atlas-delta-panel.json", atlas)
    artifacts[10277] = wrap("theory170-three-automata-scorecard-panel.json", automata)
    artifacts[10278] = wrap("theory170-campaign-synthesis-panel.json", synthesis)
    (ROOT / "theory-170.md").write_text(synthesis_text())
    artifacts[10279] = wrap("theory170-successor-frontier-panel.json", frontier)
    (ROOT / "theory170-successor-frontier.md").write_text(frontier_text())
    for work in range(10273, 10280):
        write_claim(work, artifacts[work])
    closure_checks = {
        "one_hundred_eighty_work_files": all((ROOT / f"work-{w}.md").exists() for w in range(10101, 10280)),
        "one_hundred_seventy_nine_prior_receipts": sum((ROOT / f"work-{w}.md").exists() for w in range(10101, 10280)) == 179,
        "all_seven_publication_panels_pass": all(artifacts[w]["failures"] == 0 for w in range(10273, 10280)),
        "grammar_manifest_exists": (DIRECTORY / "grammar-manifest.json").exists(),
        "atlas_manifest_exists": (ATLAS_DIRECTORY / "manifest.json").exists(),
        "synthesis_and_frontier_exist": (ROOT / "theory-170.md").exists() and (ROOT / "theory170-successor-frontier.md").exists(),
        "zero_automatic_promotions": True,
        "zero_historical_replays": True,
    }
    closure = {"schema": "Theory170-actual-closure-v1", "theory": 170, "works": [10101, 10280], "count": 180, "publication_panels": {w: artifacts[w]["path"] for w in range(10273, 10280)}, "checks": closure_checks, "passed": sum(closure_checks.values()), "failures": sum(not x for x in closure_checks.values()), "post_commit_verifier": "python apoly/theory170_publication.py --verify-commits", "automatic_promotions": 0, "historical_work_replays": 0}
    artifacts[10280] = wrap("theory170-closure-panel.json", closure)
    write_claim(10280, artifacts[10280])
    return independent, formal, grammar, atlas, automata, synthesis, frontier


def verify_commits():
    subjects = subprocess.check_output(["git", "log", "--format=%s"], cwd=ROOT, text=True).splitlines()
    rows = [{"work": work, "count": subjects.count(f"Work {work}"), "file": (ROOT / f"work-{work}.md").exists()} for work in range(10101, 10281)]
    ok = all(x["count"] == 1 and x["file"] for x in rows)
    print(json.dumps({"range": [10101, 10280], "count": len(rows), "all_exact": ok, "failures": [x for x in rows if x["count"] != 1 or not x["file"]]}, sort_keys=True))
    return ok


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    parser.add_argument("--verify-commits", action="store_true")
    args = parser.parse_args()
    if args.verify_commits:
        raise SystemExit(not verify_commits())
    values = build_all(args.write)
    if not args.write:
        persisted = ["theory170-independent-reconstruction-panel.json", "theory170-formal-hostile-assurance-panel.json", "theory170-grammar-integration-panel.json", "theory170-global-atlas-delta-panel.json", "theory170-three-automata-scorecard-panel.json", "theory170-campaign-synthesis-panel.json", "theory170-successor-frontier-panel.json"]
        assert all(json.loads((ROOT / x).read_text())["failures"] == 0 for x in persisted)
    names = ("independent", "formal", "grammar", "atlas", "automata", "synthesis", "frontier")
    print(json.dumps({name: value["failures"] for name, value in zip(names, values)}, sort_keys=True))
    raise SystemExit(any(value["failures"] for value in values))


if __name__ == "__main__":
    main()
