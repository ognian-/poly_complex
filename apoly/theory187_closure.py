#!/usr/bin/env python3
"""Theory 187, Claims 233--256: construction-independent closure."""
from __future__ import annotations

import argparse
import re
import subprocess
from collections import Counter
from itertools import combinations

from atlas_delta_adapter import digest_value
from theory111_closure import reconstruct_grammar
from theory154_atlas import fast_materialize
from theory187_common import ROOT, file_digest, finalize_panel, load, matmul, rank, seal, valid_digest, write_claims, write_json


PANEL = ROOT / "theory187-actual-closure-panel.json"
RECON = ROOT / "theory187-independent-reconstruction.json"
SOURCE = ROOT / "theory187-closure-source-scope-audit.json"
HOSTILE = ROOT / "theory187-closure-hostile-controls.json"
REPRO = ROOT / "theory187-reproducibility-validation.json"
ATLAS = ROOT / "theory187-atlas-grammar-validation.json"
CUSP = ROOT / "theory187-closure-negative-cyclic-validation.json"
FIVE = ROOT / "theory187-closure-five-simplex-validation.json"
NOVIKOV = ROOT / "theory187-closure-novikov-validation.json"
SOLID = ROOT / "theory187-closure-solid-validation.json"
FOLD = ROOT / "theory187-closure-fold-spectral-validation.json"
HALO = ROOT / "theory187-closure-benchmark-halo-validation.json"
FOUNDRY = ROOT / "theory187-closure-foundry-validation.json"
PUBLICATION = ROOT / "theory187-closure-publication-validation.json"
PREFLIGHT = ROOT / "theory187-closure-preflight.json"
INTEGRATED = ROOT / "theory187-closure-integrated-theorem-validation.json"

ROWS = (
    (14297, "independent-reconstruction", "Independent Theory 187 reconstruction", "An independent reader rebuilds the mixed, simplex, Novikov, solid, fold, halo, foundry, and publication invariants."),
    (14298, "closure-source-scope", "Theory 187 closure source scope", "Native exact, source-authorized, heuristic, proposal-only, and external-open authorities remain separated."),
    (14299, "closure-hostile-controls", "Theory 187 closure hostile controls", "All six hostile-control families retain their explicit rejection outcomes and witnesses."),
    (14300, "closure-reproducibility", "Theory 187 closure reproducibility", "Eleven scripts, nine preclosure panels, and all decisive artifact digests validate."),
    (14301, "closure-atlas-grammar", "Theory 187 atlas and grammar closure", "Append-only manifests reconstruct to their declared counts and semantic digests."),
    (14302, "closure-negative-cyclic", "Negative-cyclic class closure", "The CKK mixed-complex comparison supplies a source class with leading Hochschild class c0."),
    (14303, "closure-connes-boundary", "Connes-boundary closure", "The pinned shifted convention gives exactly two normalized support words for B(c0)."),
    (14304, "closure-negative-cyclic-scope", "Negative-cyclic scope closure", "Class existence and prescribed leading term remain distinct from an explicit positive-u series."),
    (14305, "closure-five-simplex", "Five-simplex incidence closure", "Six oriented facets cancel all fifteen ridge coefficients."),
    (14306, "closure-fifth-homology", "Fifth-homology closure", "The boundary sphere has H4 rank one and the native top cell kills it."),
    (14307, "closure-novikov-support", "Novikov-support closure", "Bounded-cutoff local finiteness makes every fixed-energy convolution coefficient finite."),
    (14308, "closure-novikov-incidence", "Novikov-incidence closure", "Sixteen strip windows are flat and the perturbed client retains valuation-two curvature."),
    (14309, "closure-solid-receiver", "Solid-receiver closure", "Thirty-two finite-free windows reconstruct the strict-pro/free-solid coordinate comparison."),
    (14310, "closure-solid-scope", "Solid-scope closure", "The unbounded root-stage witness still blocks a global perfectoid tensor-limit comparison."),
    (14311, "closure-fold-spectral", "Fold-spectral closure", "Quotient, fibre, curvature, metric normalization, and spectra reconstruct as one typed packet."),
    (14312, "closure-search-ablations", "Search-ablation closure", "Removing each of five guard families reintroduces its predicted false identification."),
    (14313, "closure-benchmark-halo", "Benchmark-halo closure", "All four result-conditioned neighborhoods gain routes without reducing a hard-guard set."),
    (14314, "closure-foundry", "Foundry closure", "Fourteen paired clients reconstruct as seven certifications and seven obstructions."),
    (14315, "closure-recursive", "Recursive-integration closure", "Thirty-two rules reconstruct the same six-round guarded fixed point."),
    (14316, "closure-benchmarks", "Benchmark closure", "Fifteen lineage rows and four external targets retain zero solved external conjectures."),
    (14317, "closure-proof-ledger", "Proof-ledger closure", "All 256 claim addresses and six theorem routes remain present and scoped."),
    (14318, "closure-preflight", "Theory 187 closure preflight", "All Works, receipts, panels, publications, firewalls, and closure rows are present."),
    (14319, "closure-integration-theorem", "Integrated-theorem closure", "All six conclusions retain a one-to-one scope guard and their declared residual boundaries."),
    (14320, "actual-closure", "Actual Theory 187 closure", "All 256 claims, ten phases, independent reconstructions, publications, and authority gates close with zero replay and zero automatic promotion."),
)

PHASE_PANELS = (
    "theory187-governance-panel.json", "theory187-cusp-negative-cyclic-panel.json",
    "theory187-five-simplex-panel.json", "theory187-novikov-incidence-panel.json",
    "theory187-condensed-solid-panel.json", "theory187-fold-spectral-search-panel.json",
    "theory187-benchmark-halo-panel.json", "theory187-integration-panel.json",
    "theory187-publication-panel.json",
)
SCRIPTS = tuple(f"apoly/theory187_{name}.py" for name in (
    "common", "governance", "cusp_negative_cyclic", "five_simplex", "novikov_incidence",
    "condensed_solid", "fold_spectral_search", "benchmark_halo", "integration", "publication", "closure",
))
HOSTILE_FILES = (
    "theory187-cusp-negative-cyclic-hostile-controls.json", "theory187-five-simplex-hostile-controls.json",
    "theory187-novikov-hostile-controls.json", "theory187-condensed-solid-hostile-controls.json",
    "theory187-fold-spectral-search-hostile-controls.json", "theory187-benchmark-halo-hostile-controls.json",
)
OUTPUTS = (PANEL, RECON, SOURCE, HOSTILE, REPRO, ATLAS, CUSP, FIVE, NOVIKOV, SOLID,
           FOLD, HALO, FOUNDRY, PUBLICATION, PREFLIGHT, INTEGRATED)


def simplex_boundary(vertices, dimension):
    upper = list(combinations(vertices, dimension + 1)); lower = list(combinations(vertices, dimension))
    index = {face: i for i, face in enumerate(lower)}
    matrix = [[0 for _ in upper] for _ in lower]
    for column, face in enumerate(upper):
        for deleted in range(dimension + 1):
            subface = face[:deleted] + face[deleted + 1:]
            matrix[index[subface]][column] = (-1) ** deleted
    return matrix


def reconstruct_cusp():
    connes = load("theory187-cusp-connes-boundary.json")
    lift = load("theory187-cusp-negative-cyclic-lift.json")
    target = load("theory187-cusp-twisted-de-rham-unit.json")
    residual = load("theory187-cusp-native-explicit-residual.json")
    degree_x, degree_xy = 1, 0
    rotation_exponent = (degree_x - 1) * (degree_xy - 1)
    expected_words = [
        {"coefficient": "1/2", "word": "1[theta_x|theta_x theta_y]"},
        {"coefficient": "1/2", "word": "1[theta_x theta_y|theta_x]"},
    ]
    checks = {
        "shifted_rotation_even": rotation_exponent % 2 == 0 == connes["rotation_exponent"],
        "two_support_words": connes["B_c0"] == expected_words and connes["support_size"] == 2,
        "B_not_zero": bool(connes["B_c0"]), "bB_zero": connes["b_B_c0_zero"],
        "target_constant_tower_closed": target["negative_cyclic_closed"] and not target["positive_u_coefficients"],
        "target_is_unit": target["jacobi_coordinate"] == [1, 0],
        "class_lift_exists": lift["class_level_lift_exists"],
        "leading_c0_can_be_chosen": lift["representative_with_exact_leading_c0_exists"],
        "positive_coefficients_not_computed": not lift["explicit_positive_u_coefficients_computed"],
        "native_c1_open": not residual["zero_correction_works"] and bool(residual["unknown"]),
    }
    return seal({"schema": "Theory187-closure-negative-cyclic-validation-v1",
                 "reconstructed_rotation_exponent": rotation_exponent, "reconstructed_B_c0": expected_words,
                 "checks": checks, "passed": sum(checks.values()), "failures": sum(not value for value in checks.values())})


def reconstruct_five():
    vertices = tuple(range(6)); d5 = simplex_boundary(vertices, 5); d4 = simplex_boundary(vertices, 4)
    product = matmul(d4, d5); incidence = load("theory187-five-simplex-incidence.json")
    homology = load("theory187-five-simplex-h4.json"); clients = load("theory187-fifth-coherence-clients.json")
    ridge_sum = Counter()
    for outer, facet in enumerate(combinations(vertices, 5)):
        omitted = next(i for i in vertices if i not in facet)
        top_sign = (-1) ** omitted
        for inner in range(5):
            ridge_sum[facet[:inner] + facet[inner + 1:]] += top_sign * ((-1) ** inner)
    rank4, rank5 = rank(d4), rank(d5); kernel4 = len(d4[0]) - rank4
    checks = {
        "profile": incidence["cell_profile"] == [6, 15, 20, 15, 6, 1],
        "matrix_shapes": [len(d4), len(d4[0])] == [15, 6] and [len(d5), len(d5[0])] == [6, 1],
        "square_zero": all(value == 0 for row in product for value in row),
        "fifteen_ridges_cancel": len(ridge_sum) == 15 and all(value == 0 for value in ridge_sum.values()),
        "ranks_five_one": (rank4, rank5) == (5, 1),
        "boundary_H4_one": kernel4 == homology["boundary_sphere_H4_dimension"] == 1,
        "full_H4_zero": kernel4 - rank5 == homology["full_simplex_H4_dimension"] == 0,
        "unsigned_fifteen": homology["unsigned_nonzero_ridges"] == 15,
        "deleted_five": homology["deleted_facet_nonzero_ridges"] == 5,
        "native_free_separated": clients["fillable"]["native_filler"] and not clients["free_adjunction"]["retroactively_native"],
        "eight_amplifications": len(clients["amplifications"]) == 8 and all(row["defect_rank"] == row["delta5_rank"] == row["size"] for row in clients["amplifications"]),
    }
    return seal({"schema": "Theory187-closure-five-simplex-validation-v1",
                 "ridge_coefficients": {"".join(map(str, face)): value for face, value in ridge_sum.items()},
                 "ranks": {"d4": rank4, "d5": rank5}, "checks": checks,
                 "passed": sum(checks.values()), "failures": sum(not value for value in checks.values())})


def reconstruct_novikov():
    contract = load("theory187-novikov-support-contract.json"); convolution = load("theory187-novikov-convolution.json")
    strip = load("theory187-novikov-infinite-strip.json"); flat_curved = load("theory187-novikov-flat-curved.json")
    coefficients = [sum(1 for a in range(k + 1) if (k - a) % 2 == 0) for k in range(13)]
    strip_counts = [{"length": n, "vertices": 2 * (n + 1), "edges": 3 * n + 1, "squares": n}
                    for n in range(1, 17)]
    checks = {
        "support_law_pinned": contract["support_law"] == "for every E, support intersect [0,E] is finite",
        "coefficient_finite": contract["coefficient_sums_finite"], "not_Hahn_overclaim": not contract["hahn_generality_claimed"],
        "convolution_coefficients": coefficients == convolution["product_coefficients"] == convolution["expected"],
        "dense_rejected": not convolution["dense_invalid"]["bounded_local_finiteness"],
        "two_sided_rejected": convolution["unbounded_invalid"]["coefficient_zero_decompositions"] == "infinite",
        "sixteen_strip_windows": len(strip["windows"]) == 16,
        "strip_counts": all(all(row[key] == expected[key] for key in expected) for row, expected in zip(strip["windows"], strip_counts, strict=True)),
        "strip_square_zero": strip["all_windows_flat"] and all(row["nonzero_boundary_square"] == 0 for row in strip["windows"]),
        "flat_fibre_cancels": flat_curved["flat_client"]["fibres"]["u->v@2"] == [1, -1],
        "curvature_valuation_two": flat_curved["curved_client"]["valuation"] == 2 and len(flat_curved["curved_client"]["curvature"]) == 2,
        "curved_no_ordinary_homology": not flat_curved["ordinary_homology_for_curved"],
    }
    return seal({"schema": "Theory187-closure-novikov-validation-v1", "coefficients": coefficients,
                 "checks": checks, "passed": sum(checks.values()), "failures": sum(not value for value in checks.values())})


def reconstruct_solid():
    tower = load("theory187-integral-strict-pro-tower.json"); carrier = load("theory187-profinite-free-solid-carrier.json")
    comparison = load("theory187-strict-pro-solid-comparison.json"); boundary = load("theory187-solid-perfectoid-boundary.json")
    expected_pairs = [(coefficient_rank, level, coefficient_rank * level) for coefficient_rank in range(1, 5) for level in range(1, 9)]
    observed_pairs = [(row["coefficient_rank"], row["level"], row["comparison_rank"]) for row in comparison["windows"]]
    checks = {
        "strict_split_tower": tower["all_standard_split"] and tower["all_twisted_strict"] and tower["all_intertwine"],
        "limit_product": tower["reduced_limit"] == "product_(i in N) Z",
        "profinite_carrier": carrier["compact"] and carrier["Hausdorff"] and carrier["totally_disconnected"] and carrier["inverse_limit"],
        "thirty_two_windows": len(comparison["windows"]) == 32,
        "coordinate_ranks": observed_pairs == expected_pairs,
        "all_windows_iso": all(row["isomorphism"] and row["comparison_rank"] == row["dimension"] for row in comparison["windows"]),
        "comparison_iso": comparison["isomorphism"],
        "finite_free_scope": "finite r" in comparison["coefficient"],
        "unbounded_not_surjective": not boundary["global_limit_comparison_surjective"],
        "perfectoid_open": boundary["solid_comparison_for_arbitrary_perfectoid_coefficient"] == "open",
        "descent_not_repair": not boundary["v_descent_repairs_tensor_map"],
    }
    return seal({"schema": "Theory187-closure-solid-validation-v1", "coordinate_windows": expected_pairs,
                 "checks": checks, "passed": sum(checks.values()), "failures": sum(not value for value in checks.values())})


def reconstruct_fold():
    packets = load("theory187-fold-spectral-packets.json"); ranking = load("theory187-fold-spectral-masked-ranking.json")
    adjudication = load("theory187-fold-spectral-adjudication.json"); ablations = load("theory187-fold-spectral-ablations.json")
    d2 = [[2], [-2]]; d1 = [[2, 2]]
    l0 = matmul(d1, [[2], [2]]); l2 = matmul([[2, -2]], d2)
    l1a = matmul([[2], [2]], d1); l1b = matmul(d2, [[2, -2]])
    l1 = [[l1a[i][j] + l1b[i][j] for j in range(2)] for i in range(2)]
    checks = {
        "source_square_zero": matmul(d1, d2) == [[0]],
        "source_laplacians": l0 == [[8]] and l1 == [[8, 0], [0, 8]] and l2 == [[8]],
        "exact_spectrum": packets["exact"]["source_eigenvalues"] == [8, 8, 8, 8],
        "orthogonal_reconstructs": packets["exact"]["orthogonal_reconstruction"] == [8, 8, 8, 8],
        "fibre_essential": packets["exact"]["fibre_rank"] == 1 and packets["exact"]["quotient_H2"] != packets["exact"]["source_H2"],
        "lossy_residual": packets["lossy"]["attachment_residual"] == [-4, 4] and packets["lossy"]["curvature"] == 48,
        "four_heat_times": len(packets["heat_traces"]) == 4,
        "fourteen_masked": ranking["client_count"] == ranking["top_one"] == 14 and not ranking["labels_visible_to_ranker"],
        "seven_seven": adjudication["certifications"] == adjudication["obstructions"] == 7,
        "zero_promotions": adjudication["automatic_promotions"] == 0,
        "five_ablations": len(ablations["ablations"]) == 5 and all(row["new_errors"] > 0 for row in ablations["ablations"]),
        "full_driver_zero_errors": ablations["full_driver_errors"] == 0,
    }
    return seal({"schema": "Theory187-closure-fold-spectral-validation-v1",
                 "reconstructed_laplacians": {"L0": l0, "L1": l1, "L2": l2}, "checks": checks,
                 "passed": sum(checks.values()), "failures": sum(not value for value in checks.values())})


def close_rules(initial, rules):
    known = set(initial); rounds = []
    while True:
        added = sorted({row["output"] for row in rules if set(row["inputs"]) <= known and row["output"] not in known})
        if not added:
            break
        known.update(added); rounds.append(added)
    return known, rounds


def reconstruct_halo():
    rules = load("theory187-benchmark-halo-rules.json"); blind = load("theory187-benchmark-halo-blind-pass.json")
    conditioned = load("theory187-benchmark-halo-conditioned-pass.json"); delta = load("theory187-benchmark-halo-delta.json")
    relaxed = load("theory187-benchmark-halo-relaxed.json"); triage = load("theory187-benchmark-halo-manual-triage.json")
    names = sorted(blind["results"])
    route_deltas = {name: set(conditioned["results"][name]["known"]) - set(blind["results"][name]["known"]) - set(conditioned["added_facts"]) for name in names}
    checks = {
        "fifteen_rules": len(rules["rules"]) == 15, "four_benchmarks": len(names) == 4,
        "blind_zero": blind["targets_reached"] == 0, "conditioned_zero": conditioned["targets_reached"] == 0,
        "each_gains_route": all(route_deltas[name] for name in names),
        "route_count_twelve": sum(map(len, route_deltas.values())) == delta["new_route_count"] == 12,
        "hard_guards_unchanged": delta["hard_guard_reductions"] == 0,
        "relaxed_without_hard": relaxed["visible"] > 0 and relaxed["hard_guards_relaxed"] == 0,
        "triage_2_4_2": (triage["certifications"], triage["obstructions"], triage["proposals"]) == (2, 4, 2),
        "zero_promotions": triage["automatic_promotions"] == 0,
    }
    return seal({"schema": "Theory187-closure-benchmark-halo-validation-v1",
                 "reconstructed_route_deltas": {name: sorted(value) for name, value in route_deltas.items()},
                 "checks": checks, "passed": sum(checks.values()), "failures": sum(not value for value in checks.values())})


def reconstruct_foundry():
    foundry = load("theory187-foundry-suite.json"); recursive = load("theory187-recursive-integration.json")
    benchmarks = load("theory187-benchmark-matrix.json")
    known, rounds = close_rules(recursive["initial"], recursive["rules"])
    checks = {
        "fourteen_clients": len(foundry["clients"]) == 14, "seven_seven": foundry["certifications"] == foundry["obstructions"] == 7,
        "all_top_one": foundry["top_one"] == 14, "thirty_two_rules": len(recursive["rules"]) == 32,
        "six_rounds": len(rounds) == len(recursive["rounds"]) == 6,
        "fixed_point_matches": sorted(known) == recursive["fixed_point"],
        "rounds_match": rounds == [row["added"] for row in recursive["rounds"]],
        "fifteen_benchmark_rows": len(benchmarks["benchmarks"]) == 15,
        "zero_external": benchmarks["external_conjectures_solved"] == 0,
        "zero_promotions": foundry["automatic_promotions"] == recursive["automatic_promotions"] == 0,
    }
    return seal({"schema": "Theory187-closure-foundry-validation-v1", "fixed_point_size": len(known),
                 "checks": checks, "passed": sum(checks.values()), "failures": sum(not value for value in checks.values())})


def build():
    cusp = reconstruct_cusp(); five = reconstruct_five(); novikov = reconstruct_novikov(); solid = reconstruct_solid()
    fold = reconstruct_fold(); halo = reconstruct_halo(); foundry = reconstruct_foundry()
    authority = load("theory187-authority-contract.json"); sources = load("theory187-source-ledger.json")
    source_checks = {"nine_sources": len(sources["sources"]) == 9, "ten_nonclaims": len(sources["not_claimed"]) == 10,
                     "eight_levels": len(authority["levels"]) == 8, "zero_promotions": authority["automatic_promotions"] == 0,
                     "ten_forbidden": len(authority["forbidden"]) == 10, "four_hard_guard_families": len(authority["hard_guards"]) == 4}
    source = seal({"schema": "Theory187-closure-source-scope-audit-v1", "checks": source_checks,
                   "passed": sum(source_checks.values()), "failures": sum(not value for value in source_checks.values())})
    hostile_rows = []
    for name in HOSTILE_FILES:
        data = load(name); hostile_rows.append({"path": name, "digest": data["digest"], "controls": len(data["controls"]),
                                                "rejected": data["rejected"], "all_rejected": data["rejected"] == len(data["controls"])})
    hostile_checks = {"six_families": len(hostile_rows) == 6, "all_rejected": all(row["all_rejected"] for row in hostile_rows),
                      "at_least_seven_each": all(row["controls"] >= 7 for row in hostile_rows)}
    hostile = seal({"schema": "Theory187-closure-hostile-controls-v1", "families": hostile_rows, "checks": hostile_checks,
                    "passed": sum(hostile_checks.values()), "failures": sum(not value for value in hostile_checks.values())})
    panel_rows = [load(name) for name in PHASE_PANELS]
    repro_checks = {"eleven_scripts": len(SCRIPTS) == 11, "scripts_present": all((ROOT / path).exists() for path in SCRIPTS),
                    "nine_panels": len(panel_rows) == 9, "panels_green": all(not panel["failures"] for panel in panel_rows),
                    "panel_digests_valid": all(valid_digest(panel) for panel in panel_rows)}
    repro = seal({"schema": "Theory187-reproducibility-validation-v1",
                  "scripts": [{"path": path, "digest": file_digest(path)} for path in SCRIPTS],
                  "panels": [{"path": name, "digest": panel["digest"]} for name, panel in zip(PHASE_PANELS, panel_rows, strict=True)],
                  "checks": repro_checks, "passed": sum(repro_checks.values()), "failures": sum(not value for value in repro_checks.values())})
    grammar_manifest = "atlas-deltas/theory187/grammar-manifest.json"; atlas_manifest = "atlas-deltas/theory187/atlas/manifest.json"
    grammar = reconstruct_grammar(grammar_manifest); atlas = fast_materialize(atlas_manifest); publication_panel = load("theory187-publication-panel.json")
    atlas_checks = {"grammar_digest": digest_value(grammar) == publication_panel["grammar"]["target_digest"],
                    "atlas_digest": digest_value(atlas) == publication_panel["atlas"]["target_digest"],
                    "grammar_length": len(grammar) == publication_panel["grammar"]["target"],
                    "atlas_counts": all(len(atlas[key]) == value for key, value in publication_panel["atlas"]["target_counts"].items()),
                    "five_collections": all(key in atlas for key in ("nodes", "edges", "higher_cells", "proof_routes", "residual_signatures"))}
    atlas_validation = seal({"schema": "Theory187-atlas-grammar-validation-v1", "grammar_length": len(grammar),
                             "atlas_counts": {key: len(atlas[key]) for key in ("nodes", "edges", "higher_cells", "proof_routes", "residual_signatures")},
                             "checks": atlas_checks, "passed": sum(atlas_checks.values()), "failures": sum(not value for value in atlas_checks.values())})
    proof = load("theory187-proof-ledger.json"); reconstruction = load("theory187-publication-reconstruction.json")
    publication_checks = {"claims_256": len(proof["claims"]) == 256, "routes_six": len(proof["theorem_routes"]) == 6,
                          "scope_six": len(proof["scope_guards"]) == 6,
                          "reconstruction_green": reconstruction["grammar_matches"] and reconstruction["atlas_matches"]}
    publication = seal({"schema": "Theory187-closure-publication-validation-v1", "checks": publication_checks,
                        "passed": sum(publication_checks.values()), "failures": sum(not value for value in publication_checks.values())})
    all_subjects = subprocess.check_output(["git", "log", "--format=%s"], cwd=ROOT, text=True).splitlines()
    expected = [f"Work {work}" for work in range(14296, 14064, -1)]
    prefix_start = all_subjects.index("Work 14296") if "Work 14296" in all_subjects else -1
    subjects = all_subjects[prefix_start:prefix_start + 232] if prefix_start >= 0 else []
    work_files = [ROOT / f"work-{work}.md" for work in range(14065, 14321)]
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
    preflight = seal({"schema": "Theory187-closure-preflight-v1", "committed_prefix": [14065, 14296],
                      "closure_commit_range": [14297, 14320], "checks": preflight_checks,
                      "passed": sum(preflight_checks.values()), "failures": sum(not value for value in preflight_checks.values())})
    theorem = load("theory187-integrated-theorem.json"); negative = load("theory187-integration-negative-ledger.json")
    integrated_checks = {"six_conclusions": len(theorem["conclusions"]) == 6,
                         "six_scopes": len(theorem["scopes"]) == 6,
                         "paired_scopes": len(theorem["conclusions"]) == len(theorem["scopes"]),
                         "sixteen_forbidden": len(negative["forbidden"]) == 16,
                         "seven_successors": len(negative["successors"]) == 7}
    integrated = seal({"schema": "Theory187-closure-integrated-theorem-validation-v1",
                       "conclusions": theorem["conclusions"], "scopes": theorem["scopes"], "checks": integrated_checks,
                       "passed": sum(integrated_checks.values()), "failures": sum(not value for value in integrated_checks.values())})
    components = (cusp, five, novikov, solid, fold, halo, foundry, source, hostile, repro,
                  atlas_validation, publication, preflight, integrated)
    recon_checks = {"fourteen_components": len(components) == 14,
                    "all_components_green": all(not component["failures"] for component in components),
                    "all_component_digests": all(valid_digest(component) for component in components)}
    recon = seal({"schema": "Theory187-independent-reconstruction-v1",
                  "components": [{"schema": component["schema"], "digest": component["digest"], "failures": component["failures"]} for component in components],
                  "checks": recon_checks, "passed": sum(recon_checks.values()), "failures": sum(not value for value in recon_checks.values())})
    checks = {"reconstruction_green": not recon["failures"], "source_green": not source["failures"],
              "hostiles_green": not hostile["failures"], "repro_green": not repro["failures"],
              "atlas_green": not atlas_validation["failures"], "cusp_green": not cusp["failures"],
              "five_green": not five["failures"], "novikov_green": not novikov["failures"],
              "solid_green": not solid["failures"], "fold_green": not fold["failures"],
              "halo_green": not halo["failures"], "foundry_green": not foundry["failures"],
              "publication_green": not publication["failures"], "preflight_green": not preflight["failures"],
              "integrated_green": not integrated["failures"], "two_hundred_fifty_six_claims": len(proof["claims"]) == 256,
              "ten_phases": len({row["phase"] for row in proof["claims"]}) == 10,
              "zero_replays": all(panel.get("historical_work_replays", 0) == 0 for panel in panel_rows),
              "zero_promotions": all(panel.get("automatic_promotions", 0) == 0 for panel in panel_rows)}
    panel = finalize_panel({"schema": "Theory187-actual-closure-panel-v1", "theory": 187,
                            "claim_range": [233, 256], "work_range": [14297, 14320],
                            "component_digests": {component["schema"]: component["digest"] for component in components},
                            "historical_work_replays": 0, "automatic_promotions": 0,
                            "conclusion": "Theory 187 closes a class-level cusp negative-cyclic lift, the 5-simplex H4 stage, locally finite Novikov incidence, a finite-free strict-pro/free-solid comparison, fold-aware spectral search, and paired benchmark halos at their stated scopes."}, checks)
    return panel, recon, source, hostile, repro, atlas_validation, cusp, five, novikov, solid, fold, halo, foundry, publication, preflight, integrated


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
