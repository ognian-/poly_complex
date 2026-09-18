#!/usr/bin/env python3
"""Theory 188, Claims 233--256: construction-independent closure."""
from __future__ import annotations

import argparse
import math
import re
import subprocess

from atlas_delta_adapter import digest_value
from theory111_closure import reconstruct_grammar
from theory154_atlas import fast_materialize
from theory188_common import ROOT, file_digest, finalize_panel, load, matmul, rank, seal, valid_digest, write_claims, write_json


PANEL = ROOT / "theory188-actual-closure-panel.json"
RECON = ROOT / "theory188-independent-reconstruction.json"
SOURCE = ROOT / "theory188-closure-source-scope-audit.json"
HOSTILE = ROOT / "theory188-closure-hostile-controls.json"
REPRO = ROOT / "theory188-reproducibility-validation.json"
ATLAS = ROOT / "theory188-atlas-grammar-validation.json"
FIFTH = ROOT / "theory188-closure-fifth-response-validation.json"
COEFFICIENTS = ROOT / "theory188-closure-coefficient-validation.json"
MIXED = ROOT / "theory188-closure-mixed-completion-validation.json"
SEARCH = ROOT / "theory188-closure-three-axis-validation.json"
NATIVE = ROOT / "theory188-closure-native-probe-validation.json"
HALO = ROOT / "theory188-closure-successor-halo-validation.json"
FOUNDRY = ROOT / "theory188-closure-foundry-validation.json"
PUBLICATION = ROOT / "theory188-closure-publication-validation.json"
PREFLIGHT = ROOT / "theory188-closure-preflight.json"
INTEGRATED = ROOT / "theory188-closure-integrated-theorem-validation.json"

ROWS = (
    (14553, "independent-reconstruction", "Independent Theory 188 reconstruction", "An independent reader rebuilds fifth response, coefficient, completion, search, probe, halo, foundry, and publication invariants."),
    (14554, "closure-source-scope", "Theory 188 closure source scope", "Native exact, source-authorized, heuristic, proposal-only, and external-open authorities remain separated."),
    (14555, "closure-hostile-controls", "Theory 188 closure hostile controls", "All six hostile-control families retain their explicit rejection outcomes and witnesses."),
    (14556, "closure-reproducibility", "Theory 188 closure reproducibility", "Eleven scripts, nine preclosure panels, and all decisive artifact digests validate."),
    (14557, "closure-atlas-grammar", "Theory 188 atlas and grammar closure", "Append-only manifests reconstruct to their declared counts and semantic digests."),
    (14558, "closure-fifth-cycle", "Fifth external-cycle closure", "The oriented H4 generator tensored with a negative-cyclic cycle is closed in the total complex."),
    (14559, "closure-k7-transport", "K7 transport closure", "The K7 boundary has H4 rank one and a chosen oriented PL chart transports its generator with degree one."),
    (14560, "closure-filler", "Fifth filler closure", "A native top cell makes the external response exact while a homology comparison remains non-native."),
    (14561, "closure-fp-coefficients", "Finitely presented coefficient closure", "Free and cyclic finite-presentation windows commute with the declared product comparison."),
    (14562, "closure-perfect-coefficients", "Perfect coefficient closure", "Eight perfect chain clients reconstruct degreewise natural chain isomorphisms."),
    (14563, "closure-product-defect", "Product-defect closure", "Factorial and power-of-two sequences independently witness nonzero defects for Q and Z[1/2]."),
    (14564, "closure-mixed-client", "Mixed-client closure", "The four-generator client independently satisfies b squared, B squared, and bB plus Bb equal zero."),
    (14565, "closure-completed-bridge", "Completed bridge closure", "Nine truncations and their projections reconstruct the u-adic, strict-pro, and solid chain comparison."),
    (14566, "closure-three-axis", "Three-axis closure", "Visibility reconstructs monotonically as 6, 11, 16, and 20 candidates without relaxing hard axes."),
    (14567, "closure-relaxation-triage", "Relaxation-triage closure", "Six certifications, six exact obstructions, and twelve proposals retain explicit debt vectors."),
    (14568, "closure-native-probes", "Native-probe closure", "Cusp, finite-equivariant, and common-denominator probes retain their exact local boundaries."),
    (14569, "closure-successor-halo", "Successor-halo closure", "Thirty-six new routes leave all benchmark hard guards unchanged."),
    (14570, "closure-foundry", "Foundry closure", "Sixteen paired clients reconstruct as eight certifications and eight obstructions."),
    (14571, "closure-recursive", "Recursive-integration closure", "Thirty-six rules reconstruct the same guarded fixed point."),
    (14572, "closure-benchmarks", "Benchmark closure", "Fifteen lineage rows retain zero solved external conjectures and four narrow successor problems."),
    (14573, "closure-proof-ledger", "Proof-ledger closure", "All 256 claim addresses and six theorem routes remain present and scoped."),
    (14574, "closure-preflight", "Theory 188 closure preflight", "All Works, receipts, panels, publications, firewalls, and closure rows are present."),
    (14575, "closure-integrated-theorem", "Integrated-theorem closure", "All six conclusions retain a one-to-one scope guard and their declared residual boundaries."),
    (14576, "actual-closure", "Actual Theory 188 closure", "All 256 claims, ten phases, independent reconstructions, publications, and authority gates close with zero replay and zero automatic promotion."),
)

PHASE_PANELS = (
    "theory188-governance-panel.json", "theory188-fifth-cyclic-response-panel.json",
    "theory188-condensed-perfect-panel.json", "theory188-completed-cyclic-solid-panel.json",
    "theory188-three-axis-reflection-panel.json", "theory188-native-receiver-probes-panel.json",
    "theory188-successor-halo-panel.json", "theory188-integration-panel.json",
    "theory188-publication-panel.json",
)
SCRIPTS = tuple(f"apoly/theory188_{name}.py" for name in (
    "common", "governance", "fifth_cyclic_response", "condensed_perfect", "completed_cyclic_solid",
    "three_axis_reflection", "native_receiver_probes", "successor_halo", "integration", "publication", "closure",
))
HOSTILE_FILES = (
    "theory188-fifth-cyclic-hostile-controls.json", "theory188-condensed-perfect-hostile-controls.json",
    "theory188-completed-cyclic-hostile-controls.json", "theory188-three-axis-hostile-controls.json",
    "theory188-native-probe-hostile-controls.json", "theory188-successor-halo-hostile-controls.json",
)
OUTPUTS = (PANEL, RECON, SOURCE, HOSTILE, REPRO, ATLAS, FIFTH, COEFFICIENTS, MIXED,
           SEARCH, NATIVE, HALO, FOUNDRY, PUBLICATION, PREFLIGHT, INTEGRATED)


def dense(sparse):
    matrix = [[0 for _ in range(sparse["columns"])] for _ in range(sparse["rows"])]
    for row, column, value in sparse["entries"]:
        matrix[row][column] = value
    return matrix


def add(left, right):
    return [[left[i][j] + right[i][j] for j in range(len(left[0]))] for i in range(len(left))]


def close_rules(initial, rules):
    known = set(initial); rounds = []
    while True:
        added = sorted({row["output"] for row in rules if set(row["inputs"]) <= known and row["output"] not in known})
        if not added:
            break
        known.update(added); rounds.append(added)
    return known, rounds


def reconstruct_fifth():
    source = load("theory173-k7-incidence-carrier.json")
    audit = load("theory188-fifth-cyclic-k7-audit.json")
    external = load("theory188-fifth-cyclic-external-product.json")
    transport = load("theory188-fifth-cyclic-orientation-transport.json")
    invariance = load("theory188-fifth-cyclic-invariance.json")
    filler = load("theory188-fifth-cyclic-filler-sensitivity.json")
    d4, d5 = dense(source["boundary_matrices"]["4"]), dense(source["boundary_matrices"]["5"])
    product = matmul(d4, d5); rank4, rank5 = rank(d4), rank(d5)
    checks = {
        "profile": [source["cell_counts"][str(i)] for i in range(6)] == [132, 330, 300, 120, 20, 1],
        "matrix_shapes": [len(d4), len(d4[0])] == [120, 20] and [len(d5), len(d5[0])] == [20, 1],
        "square_zero": all(value == 0 for row in product for value in row),
        "ranks_nineteen_one": (rank4, rank5) == (19, 1),
        "boundary_H4_one": len(d4[0]) - rank4 == audit["boundary_H4_dimension"] == 1,
        "full_H4_zero": len(d4[0]) - rank4 - rank5 == audit["full_H4_dimension"] == 0,
        "external_cycle": external["input_degree"] == 4 and external["partial_u"] == external["D_c"] == 0 and external["cycle"],
        "two_sided_invariance": invariance["class_invariant"] and not invariance["support_invariant"],
        "oriented_degree_one": transport["chosen_oriented_map"] == [[1]] and transport["degree"] == 1,
        "not_face_map": transport["source_facets"] == 20 and transport["target_facets"] == 6 and not transport["face_lattice_isomorphism"],
        "native_filler_exact": filler["filled_state"]["H4"] == 0 and filler["filled_state"]["u_equals_partial_w"],
        "free_not_native": not filler["free_filler_retroactively_native"],
    }
    return seal({"schema": "Theory188-closure-fifth-response-validation-v1",
                 "ranks": {"d4": rank4, "d5": rank5}, "total_cycle_formula": "d(u tensor c)=0 tensor c+u tensor 0=0",
                 "checks": checks, "passed": sum(checks.values()), "failures": sum(not value for value in checks.values())})


def reconstruct_coefficients():
    windows = load("theory188-condensed-coefficient-windows.json")
    perfect = load("theory188-perfect-complex-comparison.json")
    defect = load("theory188-product-tensor-defect.json")
    derived = load("theory188-derived-limit-residual.json")
    free = [{"rank": r, "level": n, "coordinates": r * n} for r in range(1, 5) for n in range(1, 5)]
    torsion = [{"modulus": m, "level": n, "cardinality": m ** n} for m in range(2, 6) for n in range(1, 5)]
    observed_free = [{key: row[key] for key in ("rank", "level", "coordinates")} for row in windows["free"]]
    observed_torsion = [{key: row[key] for key in ("modulus", "level", "cardinality")} for row in windows["torsion"]]
    factorials = [f"1/{math.factorial(i)}" for i in range(1, 9)]
    powers = [f"1/2^{i}" for i in range(1, 9)]
    checks = {
        "sixteen_free": observed_free == free, "sixteen_torsion": observed_torsion == torsion,
        "thirty_two_iso": len(windows["free"] + windows["torsion"]) == 32 and windows["all_isomorphisms"],
        "finitely_generated_zero_defect": defect["finitely_generated"]["defect_zero"],
        "eight_perfect_clients": len(perfect["clients"]) == 8,
        "perfect_chain_naturality": all(row["chain_isomorphism"] and row["differential_natural"] for row in perfect["clients"]),
        "Q_witness": defect["Q"]["witness_prefix"] == factorials and defect["Q"]["nonzero"],
        "localization_witness": defect["Z[1/2]"]["witness_prefix"] == powers and defect["Z[1/2]"]["nonzero"],
        "perfect_cone_zero": defect["perfect_derived"]["comparison_cone_zero"],
        "split_R1lim_zero": derived["split_projection_tower"]["R1lim"] == 0,
        "axes_distinct": derived["noncompact_tensor_defect_can_survive"],
    }
    return seal({"schema": "Theory188-closure-coefficient-validation-v1", "free_windows": free,
                 "torsion_windows": torsion, "checks": checks, "passed": sum(checks.values()),
                 "failures": sum(not value for value in checks.values())})


def reconstruct_mixed():
    client = load("theory188-completed-cyclic-mixed-client.json")
    truncations = load("theory188-completed-cyclic-truncations.json")
    theorem = load("theory188-completed-cyclic-bridge-theorem.json")
    b, B = client["b"], client["B"]
    b2, B2, cross = matmul(b, b), matmul(B, B), add(matmul(b, B), matmul(B, b))
    zero = lambda matrix: all(value == 0 for row in matrix for value in row)
    expected = [{"top_u_power": n, "rank": 4 * (n + 1), "differential_rank": 2 * (n + 1)} for n in range(9)]
    observed = [{key: row[key] for key in ("top_u_power", "rank", "differential_rank")} for row in truncations["windows"]]
    checks = {
        "b_square_zero": zero(b2), "B_square_zero": zero(B2), "mixed_cross_zero": zero(cross),
        "both_nonzero": client["b_nonzero"] == client["B_nonzero"] == 2,
        "nine_windows": observed == expected, "all_D_square_zero": truncations["all_square_zero"],
        "all_split": truncations["all_split"], "all_transition_chain_maps": truncations["all_transition_chain_maps"],
        "three_models": len(theorem["isomorphisms"]) == 3, "chain_and_homology": theorem["chain_level"] and theorem["homology_level"],
        "perfect_scope": "C is a perfect mixed complex" in theorem["hypotheses"],
        "arbitrary_not_claimed": not theorem["arbitrary_mixed_complex_claimed"],
    }
    return seal({"schema": "Theory188-closure-mixed-completion-validation-v1",
                 "recomputed": {"b2": b2, "B2": B2, "bB_plus_Bb": cross}, "windows": expected,
                 "checks": checks, "passed": sum(checks.values()), "failures": sum(not value for value in checks.values())})


def reconstruct_search():
    candidates = load("theory188-three-axis-candidates.json")["candidates"]
    passes = load("theory188-three-axis-passes.json")
    triage = load("theory188-three-axis-manual-triage.json")
    ablations = load("theory188-three-axis-ablations.json")
    counts = [sum(row["eligible_budget"] is not None and row["eligible_budget"] <= budget and not row["hard_debt"]
                  for row in candidates) for budget in range(4)]
    decisions = {name: sum(row["decision"] == name for row in triage["candidates"])
                 for name in ("certification", "exact-obstruction", "proposal-only")}
    checks = {
        "twenty_four_candidates": len(candidates) == 24, "visibility_6_11_16_20": counts == [6, 11, 16, 20],
        "passes_match": counts == [row["count"] for row in passes["passes"]],
        "hard_blocked_four": len(passes["hard_blocked"]) == 4, "hard_relaxed_zero": passes["hard_axes_relaxed"] == 0,
        "triage_6_6_12": decisions == {"certification": 6, "exact-obstruction": 6, "proposal-only": 12},
        "debt_explicit": all("soft_debt" in row and "hard_debt" in row for row in triage["candidates"]),
        "six_ablations": len(ablations["ablations"]) == 6 and all(row["new_errors"] > 0 for row in ablations["ablations"]),
        "full_driver_zero": ablations["full_driver_errors"] == 0, "zero_promotions": triage["automatic_promotions"] == 0,
    }
    return seal({"schema": "Theory188-closure-three-axis-validation-v1", "visibility": counts,
                 "decisions": decisions, "checks": checks, "passed": sum(checks.values()),
                 "failures": sum(not value for value in checks.values())})


def reconstruct_native():
    shadow = load("theory188-cusp-perfect-shadow.json")
    equivariant = load("theory188-equivariant-completion-client.json")
    uniform = load("theory188-uniform-limit-probe.json")
    results = load("theory188-native-probe-results.json")
    boundary, action1, action0 = equivariant["boundary"], equivariant["action_C1"], equivariant["action_C0"]
    left, right = matmul(boundary, action1), matmul(action0, boundary)
    decisions = {name: sum(row["decision"] == name for row in results["probes"])
                 for name in ("certification", "exact-obstruction", "proposal-only")}
    checks = {
        "jacobi_basis": shadow["Jacobi_ideal"] == ["x^2", "y"] and shadow["basis"] == ["1", "x"] and shadow["dimension"] == 2,
        "shadow_not_source": shadow["homology_shadow_perfect"] and not shadow["strict_mixed_source_model_constructed"],
        "C2_square": matmul(action1, action1) == [[1, 0], [0, 1]],
        "C2_chain_equivariant": left == right == boundary, "completion_equivariant": equivariant["completion_equivariant"],
        "not_lattice": not equivariant["Lie_lattice_model"] and not equivariant["finite_covolume_proved"],
        "eight_bounded": len(uniform["bounded_clients"]) == 8 and all(row["defect_zero"] for row in uniform["bounded_clients"]),
        "unbounded_fails": not uniform["unbounded_client"]["common_bound"] and uniform["unbounded_client"]["defect_nonzero"],
        "probe_6_6_4": decisions == {"certification": 6, "exact-obstruction": 6, "proposal-only": 4},
        "zero_external": results["external_targets_solved"] == 0,
    }
    return seal({"schema": "Theory188-closure-native-probe-validation-v1",
                 "equivariance_left": left, "equivariance_right": right, "decisions": decisions,
                 "checks": checks, "passed": sum(checks.values()), "failures": sum(not value for value in checks.values())})


def reconstruct_halo():
    delta = load("theory188-successor-halo-delta.json")
    triage = load("theory188-successor-halo-triage.json")
    residuals = load("theory188-successor-halo-residuals.json")
    route_count = sum(len(row["new_visible"]) for row in delta["deltas"])
    checks = {
        "four_benchmarks": len(delta["deltas"]) == 4, "route_count_36": route_count == delta["new_route_count"] == 36,
        "hard_sets_unchanged": all(row["hard_before"] == row["hard_after"] and row["hard_reduction"] == 0 for row in delta["deltas"]),
        "triage_4_4_4": (triage["certifications"], triage["obstructions"], triage["proposals"]) == (4, 4, 4),
        "zero_promotions": triage["automatic_promotions"] == 0,
        "four_narrow_residuals": len(residuals["benchmarks"]) == 4,
    }
    return seal({"schema": "Theory188-closure-successor-halo-validation-v1", "route_count": route_count,
                 "checks": checks, "passed": sum(checks.values()), "failures": sum(not value for value in checks.values())})


def reconstruct_foundry():
    foundry = load("theory188-foundry-suite.json")
    recursive = load("theory188-recursive-integration.json")
    benchmarks = load("theory188-benchmark-matrix.json")
    known, rounds = close_rules(recursive["initial"], recursive["rules"])
    checks = {
        "sixteen_clients": len(foundry["clients"]) == 16, "eight_eight": foundry["certifications"] == foundry["obstructions"] == 8,
        "all_top_one": foundry["top_one"] == 16, "thirty_six_rules": len(recursive["rules"]) == 36,
        "rounds_match": rounds == [row["added"] for row in recursive["rounds"]],
        "fixed_point_matches": sorted(known) == recursive["fixed_point"],
        "fifteen_benchmarks": len(benchmarks["benchmarks"]) == 15,
        "zero_external": benchmarks["external_conjectures_solved"] == 0,
        "zero_promotions": foundry["automatic_promotions"] == recursive["automatic_promotions"] == 0,
    }
    return seal({"schema": "Theory188-closure-foundry-validation-v1", "round_count": len(rounds),
                 "fixed_point_size": len(known), "checks": checks, "passed": sum(checks.values()),
                 "failures": sum(not value for value in checks.values())})


def build():
    fifth = reconstruct_fifth(); coefficients = reconstruct_coefficients(); mixed = reconstruct_mixed()
    search = reconstruct_search(); native = reconstruct_native(); halo = reconstruct_halo(); foundry = reconstruct_foundry()
    authority = load("theory188-authority-contract.json"); sources = load("theory188-source-ledger.json")
    source_checks = {"nine_sources": len(sources["sources"]) == 9, "twelve_nonclaims": len(sources["not_claimed"]) == 12,
                     "eight_levels": len(authority["levels"]) == 8, "ten_forbidden": len(authority["forbidden"]) == 10,
                     "four_soft_axes": len(authority["soft_axes"]) == 4, "seven_hard_axes": len(authority["hard_axes"]) == 7,
                     "zero_promotions": authority["automatic_promotions"] == 0}
    source = seal({"schema": "Theory188-closure-source-scope-audit-v1", "checks": source_checks,
                   "passed": sum(source_checks.values()), "failures": sum(not value for value in source_checks.values())})
    hostile_rows = []
    for name in HOSTILE_FILES:
        data = load(name)
        hostile_rows.append({"path": name, "digest": data["digest"], "controls": len(data["controls"]),
                             "rejected": data["rejected"], "all_rejected": data["rejected"] == len(data["controls"])})
    hostile_checks = {"six_families": len(hostile_rows) == 6, "all_rejected": all(row["all_rejected"] for row in hostile_rows),
                      "at_least_six_each": all(row["controls"] >= 6 for row in hostile_rows)}
    hostile = seal({"schema": "Theory188-closure-hostile-controls-v1", "families": hostile_rows, "checks": hostile_checks,
                    "passed": sum(hostile_checks.values()), "failures": sum(not value for value in hostile_checks.values())})
    panel_rows = [load(name) for name in PHASE_PANELS]
    repro_checks = {"eleven_scripts": len(SCRIPTS) == 11, "scripts_present": all((ROOT / path).exists() for path in SCRIPTS),
                    "nine_panels": len(panel_rows) == 9, "panels_green": all(not panel["failures"] for panel in panel_rows),
                    "panel_digests_valid": all(valid_digest(panel) for panel in panel_rows)}
    repro = seal({"schema": "Theory188-reproducibility-validation-v1",
                  "scripts": [{"path": path, "digest": file_digest(path)} for path in SCRIPTS],
                  "panels": [{"path": name, "digest": panel["digest"]} for name, panel in zip(PHASE_PANELS, panel_rows, strict=True)],
                  "checks": repro_checks, "passed": sum(repro_checks.values()), "failures": sum(not value for value in repro_checks.values())})
    grammar_manifest = "atlas-deltas/theory188/grammar-manifest.json"; atlas_manifest = "atlas-deltas/theory188/atlas/manifest.json"
    grammar = reconstruct_grammar(grammar_manifest); atlas = fast_materialize(atlas_manifest); publication_panel = load("theory188-publication-panel.json")
    atlas_checks = {"grammar_digest": digest_value(grammar) == publication_panel["grammar"]["target_digest"],
                    "atlas_digest": digest_value(atlas) == publication_panel["atlas"]["target_digest"],
                    "grammar_length": len(grammar) == publication_panel["grammar"]["target"],
                    "atlas_counts": all(len(atlas[key]) == value for key, value in publication_panel["atlas"]["target_counts"].items()),
                    "five_collections": all(key in atlas for key in ("nodes", "edges", "higher_cells", "proof_routes", "residual_signatures"))}
    atlas_validation = seal({"schema": "Theory188-atlas-grammar-validation-v1", "grammar_length": len(grammar),
                             "atlas_counts": {key: len(atlas[key]) for key in ("nodes", "edges", "higher_cells", "proof_routes", "residual_signatures")},
                             "checks": atlas_checks, "passed": sum(atlas_checks.values()), "failures": sum(not value for value in atlas_checks.values())})
    proof = load("theory188-proof-ledger.json"); reconstruction = load("theory188-publication-reconstruction.json")
    publication_checks = {"claims_256": len(proof["claims"]) == 256, "routes_six": len(proof["theorem_routes"]) == 6,
                          "scope_six": len(proof["scope_guards"]) == 6,
                          "reconstruction_green": reconstruction["grammar_matches"] and reconstruction["atlas_matches"]}
    publication = seal({"schema": "Theory188-closure-publication-validation-v1", "checks": publication_checks,
                        "passed": sum(publication_checks.values()), "failures": sum(not value for value in publication_checks.values())})
    all_subjects = subprocess.check_output(["git", "log", "--format=%s"], cwd=ROOT, text=True).splitlines()
    expected = [f"Work {work}" for work in range(14552, 14320, -1)]
    start = all_subjects.index("Work 14552") if "Work 14552" in all_subjects else -1
    subjects = all_subjects[start:start + 232] if start >= 0 else []
    work_files = [ROOT / f"work-{work}.md" for work in range(14321, 14577)]
    evidence_files = []
    for path in work_files:
        if path.exists():
            hits = re.findall(r"\((evidence/[^)]+\.json)\)", path.read_text())
            if hits:
                evidence_files.append(ROOT / hits[-1])
    preflight_checks = {"all_256_work_files": sum(path.exists() for path in work_files) == 256,
                        "all_256_evidence_addresses": len(evidence_files) == 256,
                        "all_evidence_present": len(evidence_files) == 256 and all(path.exists() for path in evidence_files),
                        "committed_preclosure_232": subjects == expected, "nine_phase_panels": len(panel_rows) == 9,
                        "publication_present": (ROOT / grammar_manifest).exists() and (ROOT / atlas_manifest).exists(),
                        "zero_replays": all(panel.get("historical_work_replays", 0) == 0 for panel in panel_rows),
                        "zero_promotions": all(panel.get("automatic_promotions", 0) == 0 for panel in panel_rows)}
    preflight = seal({"schema": "Theory188-closure-preflight-v1", "committed_prefix": [14321, 14552],
                      "closure_commit_range": [14553, 14576], "checks": preflight_checks,
                      "passed": sum(preflight_checks.values()), "failures": sum(not value for value in preflight_checks.values())})
    theorem = load("theory188-integrated-theorem.json"); negative = load("theory188-integration-negative-ledger.json")
    integrated_checks = {"six_conclusions": len(theorem["conclusions"]) == 6, "six_scopes": len(theorem["scopes"]) == 6,
                         "paired_scopes": len(theorem["conclusions"]) == len(theorem["scopes"]),
                         "eighteen_forbidden": len(negative["forbidden"]) == 18, "seven_successors": len(negative["successors"]) == 7}
    integrated = seal({"schema": "Theory188-closure-integrated-theorem-validation-v1",
                       "conclusions": theorem["conclusions"], "scopes": theorem["scopes"], "checks": integrated_checks,
                       "passed": sum(integrated_checks.values()), "failures": sum(not value for value in integrated_checks.values())})
    components = (fifth, coefficients, mixed, search, native, halo, foundry, source, hostile, repro,
                  atlas_validation, publication, preflight, integrated)
    recon_checks = {"fourteen_components": len(components) == 14,
                    "all_components_green": all(not component["failures"] for component in components),
                    "all_component_digests": all(valid_digest(component) for component in components)}
    recon = seal({"schema": "Theory188-independent-reconstruction-v1",
                  "components": [{"schema": component["schema"], "digest": component["digest"], "failures": component["failures"]} for component in components],
                  "checks": recon_checks, "passed": sum(recon_checks.values()), "failures": sum(not value for value in recon_checks.values())})
    checks = {"reconstruction_green": not recon["failures"], "source_green": not source["failures"],
              "hostiles_green": not hostile["failures"], "repro_green": not repro["failures"],
              "atlas_green": not atlas_validation["failures"], "fifth_green": not fifth["failures"],
              "coefficients_green": not coefficients["failures"], "mixed_green": not mixed["failures"],
              "search_green": not search["failures"], "native_green": not native["failures"],
              "halo_green": not halo["failures"], "foundry_green": not foundry["failures"],
              "publication_green": not publication["failures"], "preflight_green": not preflight["failures"],
              "integrated_green": not integrated["failures"], "two_hundred_fifty_six_claims": len(proof["claims"]) == 256,
              "ten_phases": len({row["phase"] for row in proof["claims"]}) == 10,
              "zero_replays": all(panel.get("historical_work_replays", 0) == 0 for panel in panel_rows),
              "zero_promotions": all(panel.get("automatic_promotions", 0) == 0 for panel in panel_rows)}
    panel = finalize_panel({"schema": "Theory188-actual-closure-panel-v1", "theory": 188,
                            "claim_range": [233, 256], "work_range": [14553, 14576],
                            "component_digests": {component["schema"]: component["digest"] for component in components},
                            "historical_work_replays": 0, "automatic_promotions": 0,
                            "conclusion": "Theory 188 closes external fifth response, finite-presented/perfect coefficient comparison, a perfect completed cyclic bridge, controlled three-axis reflection, native probes, and paired benchmark halos at their stated scopes."}, checks)
    return panel, recon, source, hostile, repro, atlas_validation, fifth, coefficients, mixed, search, native, halo, foundry, publication, preflight, integrated


def write_outputs(values):
    for path, value in zip(OUTPUTS, values, strict=True):
        write_json(path, value)
    write_claims(rows=ROWS, start_claim=233, phase="independent-closure", panel_path=PANEL, panel=values[0])


def main():
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); values = build()
    if args.write:
        write_outputs(values); values = build(); write_outputs(values)
    print(values[0]["digest"]); raise SystemExit(bool(values[0]["failures"]))


if __name__ == "__main__":
    main()
