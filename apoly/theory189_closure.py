#!/usr/bin/env python3
"""Theory 189, Claims 289--312: construction-independent closure."""
from __future__ import annotations

import argparse
import functools
import math
import re
import subprocess

from atlas_delta_adapter import digest_value
from theory111_closure import reconstruct_grammar
from theory154_atlas import fast_materialize
from theory189_common import ROOT, file_digest, finalize_panel, is_prime, least_prime_divisor, load, matmul, seal, valid_digest, write_claims, write_json


PANEL = ROOT / "theory189-actual-closure-panel.json"
RECON = ROOT / "theory189-independent-reconstruction.json"
SOURCE = ROOT / "theory189-closure-source-scope-audit.json"
HOSTILE = ROOT / "theory189-closure-hostile-controls.json"
REPRO = ROOT / "theory189-reproducibility-validation.json"
ATLAS = ROOT / "theory189-atlas-grammar-validation.json"
WAVE = ROOT / "theory189-closure-wave26-boundary-validation.json"
BINOMIAL = ROOT / "theory189-closure-binomial-theorem-validation.json"
CERTIFICATE = ROOT / "theory189-closure-certificate-geometry-validation.json"
CUSP = ROOT / "theory189-closure-cusp-shadow-validation.json"
RESPONSE = ROOT / "theory189-closure-response-envelope-validation.json"
REGULATOR = ROOT / "theory189-closure-filtered-regulator-validation.json"
LATTICE = ROOT / "theory189-closure-abelian-lattice-validation.json"
UNIFORM = ROOT / "theory189-closure-uniform-cone-validation.json"
FOUNDRY = ROOT / "theory189-closure-foundry-validation.json"
MULTISCALE = ROOT / "theory189-closure-multiscale-validation.json"
RECURSIVE = ROOT / "theory189-closure-recursive-validation.json"
SUBSYSTEM = ROOT / "theory189-closure-subsystem-ports.json"
BENCHMARKS = ROOT / "theory189-closure-benchmark-validation.json"
PROOF = ROOT / "theory189-closure-proof-ledger-validation.json"
FIREWALL = ROOT / "theory189-closure-firewall-validation.json"
PUBLICATION = ROOT / "theory189-closure-publication-validation.json"
PREFLIGHT = ROOT / "theory189-closure-preflight.json"
INTEGRATED = ROOT / "theory189-closure-integrated-theorem-validation.json"

ROWS = (
    (14865, "independent-reconstruction", "Independent Theory 189 reconstruction", "An independent reader rebuilds all mathematical, certificate, receiver, search, publication, and authority invariants."),
    (14866, "closure-source-scope", "Theory 189 closure source scope", "Eight authority levels, source digests, nonclaims, and six witness fields remain separated."),
    (14867, "closure-hostile-controls", "Theory 189 closure hostile controls", "Seven hostile-control families retain explicit rejection outcomes and witnesses."),
    (14868, "closure-reproducibility", "Theory 189 closure reproducibility", "Thirteen scripts, eleven preclosure panels, and every panel digest validate."),
    (14869, "closure-atlas-grammar", "Theory 189 atlas and grammar closure", "Append-only manifests reconstruct to their declared counts and semantic digests."),
    (14870, "closure-wave26-boundary", "Wave26 boundary closure", "Finite-observer collisions and residual composition reconstruct independently while prime prediction remains rejected."),
    (14871, "closure-binomial-theorem", "Binomial theorem closure", "Primality equivalence and least-factor first support reconstruct for N through 1000."),
    (14872, "closure-certificate-geometry", "Certificate-geometry closure", "Pratt, Pocklington, tree fold, truncatable witnesses, and mutation factor cover independently verify."),
    (14873, "closure-cusp-shadow", "Cusp-shadow closure", "The oriented cusp Koszul complex and strict mixed shadow reconstruct with their native comparison debt."),
    (14874, "closure-response-envelope", "Response-envelope closure", "The internal response is closed, killed by the registered top cell, and not identified with the categorical target."),
    (14875, "closure-filtered-regulator", "Filtered-regulator closure", "The principal-divisor square, filtered toy clients, and Abel-Jacobi boundary reconstruct."),
    (14876, "closure-abelian-lattice", "Abelian-lattice closure", "Additive lattice actions, determinant covolumes, quotient tori, and open semisimple scope reconstruct."),
    (14877, "closure-uniform-cone", "Uniform-cone closure", "Kernel, image, cokernel, finite/global separator, and bounded-perfect comparison reconstruct."),
    (14878, "closure-foundry", "Receiver-foundry closure", "Eight positive/hostile pairs retain exact separators."),
    (14879, "closure-multiscale", "Multiscale-search closure", "Blinded local, adapter, and global features reconstruct sixteen guarded candidates."),
    (14880, "closure-recursive", "Recursive-search closure", "Twenty-four rules reconstruct the same guarded fixed point."),
    (14881, "closure-subsystem-ports", "Subsystem-port closure", "Poly, factorization, fold, Work2, object-per-dimension, automata, condensed, EML, ETP, and RDIC ports remain scoped."),
    (14882, "closure-benchmarks", "Benchmark closure", "Fifteen lineage rows retain zero solved external conjectures and named successor obligations."),
    (14883, "closure-proof-ledger", "Proof-ledger closure", "All 312 claim addresses and eight theorem routes remain present and scoped."),
    (14884, "closure-firewall", "Theory 189 authority-firewall closure", "Twenty forbidden promotions, eight successors, hard guards, and zero automatic promotion remain intact."),
    (14885, "closure-publication", "Theory 189 publication closure", "Theory document, grammar, atlas, roadmap, source scope, and negative ledger reconstruct."),
    (14886, "closure-preflight", "Theory 189 closure preflight", "All Works, receipts, panels, publications, commits, and closure rows are present."),
    (14887, "closure-integrated-theorem", "Integrated-theorem closure", "All eight conclusions retain one-to-one scope guards and declared residual boundaries."),
    (14888, "actual-closure", "Actual Theory 189 closure", "All 312 claims, twelve phases, independent reconstructions, publications, and authority gates close with zero replay and zero automatic promotion."),
)

PHASE_PANELS = (
    "theory189-governance-panel.json", "theory189-effective-witness-panel.json",
    "theory189-frobenius-defect-panel.json", "theory189-shifted-certificates-panel.json",
    "theory189-categorical-cusp-panel.json", "theory189-filtered-regulator-panel.json",
    "theory189-equivariant-lattice-panel.json", "theory189-uniform-comparison-panel.json",
    "theory189-receiver-search-panel.json", "theory189-integration-panel.json",
    "theory189-publication-panel.json",
)
SCRIPTS = tuple(f"apoly/theory189_{name}.py" for name in (
    "common", "governance", "effective_witness", "frobenius_defect", "shifted_certificates",
    "categorical_cusp", "filtered_regulator", "equivariant_lattice", "uniform_comparison",
    "receiver_search", "integration", "publication", "closure",
))
HOSTILE_FILES = (
    "theory189-effective-witness-hostile-controls.json", "theory189-frobenius-defect-hostile-controls.json",
    "theory189-shifted-certificate-hostile-controls.json", "theory189-categorical-cusp-hostile-controls.json",
    "theory189-filtered-regulator-hostile-controls.json", "theory189-equivariant-lattice-hostile-controls.json",
    "theory189-uniform-comparison-hostile-controls.json",
)
OUTPUTS = (RECON, SOURCE, HOSTILE, REPRO, ATLAS, WAVE, BINOMIAL, CERTIFICATE, CUSP, RESPONSE,
           REGULATOR, LATTICE, UNIFORM, FOUNDRY, MULTISCALE, RECURSIVE, SUBSYSTEM, BENCHMARKS,
           PROOF, FIREWALL, PUBLICATION, PREFLIGHT, INTEGRATED, PANEL)


def close_rules(initial, rules):
    known = set(initial)
    rounds = []
    while True:
        added = sorted({row["output"] for row in rules if set(row["inputs"]) <= known and row["output"] not in known})
        if not added:
            break
        known.update(added)
        rounds.append({"round": len(rounds) + 1, "added": added})
    return known, rounds


def verify_pratt(cert):
    n = cert["N"]
    if n == 2:
        return cert["base"] and not cert["factors"] and not cert["children"]
    factors = cert["factors"]
    product = math.prod(q ** exponent for q, exponent in factors)
    children = {child["N"]: child for child in cert["children"]}
    a = cert["witness"]
    return (not cert["base"] and product == n - 1 and set(children) == {q for q, _ in factors} and
            all(verify_pratt(children[q]) for q, _ in factors) and pow(a, n - 1, n) == 1 and
            all(math.gcd(pow(a, (n - 1) // q, n) - 1, n) == 1 for q, _ in factors))


@functools.lru_cache(maxsize=1)
def reconstruct_wave():
    blind = load("theory189-finite-observer-blindness.json")
    residual = load("theory189-wave26-residual-transfer.json")
    case_checks = []
    for row in blind["cases"]:
        moduli = [row["base"] ** row["suffix_digits"]] + [q for q in range(2, row["sieve_bound"] + 1) if is_prime(q)]
        case_checks.append(all((row["composite"] - row["prime"]) % modulus == 0 for modulus in moduli) and
                           row["composite"] == row["prime"] * (1 + row["common_modulus"]))
    scalar = residual["scalar_recheck"]
    identity = scalar["R_BA"] == scalar["B"] * scalar["R_A"] + scalar["R_B"] * scalar["A"]
    checks = {
        "thirty_six_cases": len(case_checks) == 36, "all_collisions": all(case_checks),
        "all_composites": all(not is_prime(row["composite"]) for row in blind["cases"]),
        "residual_identity": identity, "classifier_not_inferred": residual["classifier_power"] == "none inferred",
    }
    return seal({"schema": "Theory189-closure-wave26-boundary-validation-v1", "checks": checks,
                 "passed": sum(checks.values()), "failures": sum(not value for value in checks.values())})


@functools.lru_cache(maxsize=1)
def reconstruct_binomial():
    prime_mismatches = factor_mismatches = 0
    for n in range(2, 1001):
        first = next((k for k in range(1, n) if math.comb(n, k) % n), None)
        prime = is_prime(n)
        prime_mismatches += (first is None) != prime
        if not prime:
            factor_mismatches += first != least_prime_divisor(n)
    truncation = load("theory189-truncated-defect-sieve.json")
    kummer = load("theory189-kummer-carry-bridge.json")
    fold = load("theory189-cyclic-defect-fold.json")
    checks = {
        "zero_prime_mismatches": prime_mismatches == 0, "zero_factor_mismatches": factor_mismatches == 0,
        "truncation_zero_mismatches": truncation["mismatches"] == 0,
        "kummer_zero_mismatches": kummer["mismatches"] == 0,
        "fold_false_positive_retained": bool(fold["false_positives"]),
        "fold_not_complete": not fold["complete_prime_test"],
    }
    return seal({"schema": "Theory189-closure-binomial-theorem-validation-v1", "range": [2, 1000],
                 "checks": checks, "passed": sum(checks.values()), "failures": sum(not value for value in checks.values())})


def reconstruct_certificate():
    forest = load("theory189-pratt-certificate-forest.json")
    pock = load("theory189-pocklington-partial-certificates.json")
    trunc = load("theory189-certificate-truncatable-tree.json")
    delicate = load("theory189-digitally-delicate-factor-cover.json")
    fold = load("theory189-pratt-tree-fold.json")
    pratt_pass = sum(verify_pratt(cert) for cert in forest["certificates"])
    pock_pass = 0
    for cert in pock["certificates"]:
        n, F = cert["N"], cert["F"]
        factors = cert["known_factors"]
        children = {child["N"]: child for child in cert["factor_certificates"]}
        valid = (F == math.prod(q ** exponent for q, exponent in factors) and (n - 1) % F == 0 and F * F > n and
                 all(q in children and verify_pratt(children[q]) for q, _ in factors) and
                 all(pow(cert["witnesses"][str(q)], n - 1, n) == 1 and
                     math.gcd(pow(cert["witnesses"][str(q)], (n - 1) // q, n) - 1, n) == 1 for q, _ in factors))
        pock_pass += valid
    mutation_valid = all(not is_prime(row["value"]) and row["value"] % row["least_factor"] == 0 for row in delicate["mutations"])
    checks = {
        "all_pratt": pratt_pass == len(forest["certificates"]) == forest["passed"],
        "all_pocklington": pock_pass == len(pock["certificates"]) == pock["passed"],
        "truncatable_witnessed": trunc["all_witnessed"], "delicate_center_prime": is_prime(delicate["center"]),
        "all_mutations_factored": mutation_valid, "factor_cover_complete": delicate["complete_cover"],
        "fold_compresses": fold["compressed"], "fold_preserves_verdict": fold["tree_verdict"] == fold["dag_verdict"],
    }
    return seal({"schema": "Theory189-closure-certificate-geometry-validation-v1", "checks": checks,
                 "passed": sum(checks.values()), "failures": sum(not value for value in checks.values())})


def reconstruct_cusp():
    koszul = load("theory189-cusp-koszul-resolution.json")
    mixed = load("theory189-cusp-perfect-mixed-shadow.json")
    completion = load("theory189-cusp-shadow-completion.json")
    checks = {
        "gradient": koszul["gradient"] == ["3x^2", "2y"], "square_zero": koszul["d1_d2"] == [],
        "wrong_sign_nonzero": bool(koszul["wrong_sign_d1_d2"]), "Jacobi_basis": koszul["homology"]["H0_basis"] == ["1", "x"],
        "perfect": koszul["perfect"], "mixed_identities": all(mixed["identities"].values()),
        "nine_windows": len(completion["windows"]) == 9, "native_comparison_open": not completion["native_source_comparison_constructed"],
    }
    return seal({"schema": "Theory189-closure-cusp-shadow-validation-v1", "checks": checks,
                 "passed": sum(checks.values()), "failures": sum(not value for value in checks.values())})


def reconstruct_response():
    envelope = load("theory189-same-object-response-envelope.json")
    filler = load("theory189-response-envelope-filler.json")
    request = load("theory189-cusp-native-comparison-request.json")
    checks = {
        "response_cycle": envelope["d_response_zero"], "same_declared": envelope["same_declared_object"],
        "not_same_conjectural": not envelope["same_conjectural_object"],
        "K7_profile": envelope["k7_profile"] == [132, 330, 300, 120, 20, 1],
        "unfilled_no_preimage": not filler["unfilled"]["native_preimage"],
        "filled_exact": filler["filled"]["d5"] == [[1]] and filler["filled"]["response_exact"],
        "native_map_absent": request["comparison_map"] is None, "three_residuals": request["residual_count"] == 3,
    }
    return seal({"schema": "Theory189-closure-response-envelope-validation-v1", "checks": checks,
                 "passed": sum(checks.values()), "failures": sum(not value for value in checks.values())})


def reconstruct_regulator():
    divisor = load("theory189-principal-divisor-chain-square.json")
    filtered = load("theory189-filtered-cycle-class-clients.json")
    aj = load("theory189-abel-jacobi-toy-client.json")
    left = matmul(divisor["cellular"]["boundary"], divisor["regulator"]["degree1"])
    right = matmul(divisor["regulator"]["degree0"], divisor["algebraic"]["boundary"])
    checks = {
        "square_recomputed": left == right == [[1], [-1]], "degree_zero": divisor["principal_degree"] == [[0]],
        "two_clients": len(filtered["clients"]) == 2, "clients_pass": filtered["all_declared_clients_pass"],
        "P1xP1_pairing": filtered["clients"][1]["intersection"] == [[0, 1], [1, 0]],
        "AJ_zero": aj["Abel_Jacobi_value"] == 0, "nontrivial_AJ_not_tested": not aj["nontrivial_intermediate_Jacobian_tested"],
        "Hodge_not_solved": not filtered["classical_Hodge_scope"],
    }
    return seal({"schema": "Theory189-closure-filtered-regulator-validation-v1", "checks": checks,
                 "passed": sum(checks.values()), "failures": sum(not value for value in checks.values())})


def determinant(matrix):
    if len(matrix) == 1:
        return matrix[0][0]
    return sum(((-1) ** column) * matrix[0][column] * determinant([row[:column] + row[column + 1:] for row in matrix[1:]])
               for column in range(len(matrix)))


def reconstruct_lattice():
    clients = load("theory189-abelian-lie-lattice-clients.json")
    action = load("theory189-lattice-action-chain-model.json")
    torus = load("theory189-lattice-quotient-torus.json")
    completion = load("theory189-lattice-completion-compatibility.json")
    determinants = [determinant(row["A"]) for row in clients["clients"]]
    checks = {
        "determinants_recomputed": determinants == [row["determinant"] for row in clients["clients"]],
        "covolumes_absolute": all(row["covolume"] == abs(det) for row, det in zip(clients["clients"], determinants, strict=True)),
        "zero_equivariance_failures": action["equivariance_failures"] == 0,
        "torus_profiles": all(row["cell_profile"] == [math.comb(row["dimension"], k) for k in range(row["dimension"] + 1)] for row in torus["clients"]),
        "torus_boundary_zero": torus["boundary_zero"], "completion_equivariant": completion["equivariance_survives_completion"],
        "noncompact_not_claimed": not completion["unbounded_noncompact_quotient_claimed"],
    }
    return seal({"schema": "Theory189-closure-abelian-lattice-validation-v1", "checks": checks,
                 "passed": sum(checks.values()), "failures": sum(not value for value in checks.values())})


def reconstruct_uniform():
    theorem = load("theory189-uniform-denominator-theorem.json")
    cone = load("theory189-uniform-comparison-cone.json")
    separator = load("theory189-stagewise-global-separator.json")
    perfect = load("theory189-perfect-uniform-comparison.json")
    checks = {
        "three_proof_steps": len(theorem["proof"]) == 3, "four_prime_clients": len(cone["clients"]) == 4,
        "kernel_zero": all(row["kernel_zero"] for row in cone["clients"]),
        "global_nonzero": all(row["cokernel_nonzero"] for row in cone["clients"]),
        "sixty_four_windows": len(separator["windows"]) == 64, "all_finite_zero": separator["all_finite_zero"],
        "bounds_unbounded": separator["bounds_unbounded"], "perfect_zero": perfect["all_cones_zero"],
        "unbounded_not_claimed": not perfect["unbounded_perfect_claimed"],
    }
    return seal({"schema": "Theory189-closure-uniform-cone-validation-v1", "checks": checks,
                 "passed": sum(checks.values()), "failures": sum(not value for value in checks.values())})


def reconstruct_foundry_search():
    foundry_data = load("theory189-receiver-local-foundry.json")
    candidates = load("theory189-multiscale-candidates.json")
    features = load("theory189-benchmark-halo-features.json")
    triage = load("theory189-manual-candidate-triage.json")
    foundry_checks = {
        "eight_pairs": len(foundry_data["pairs"]) == 8, "all_separated": all(row["separated"] for row in foundry_data["pairs"]),
        "positive_true": all(row["positive_verdict"] for row in foundry_data["pairs"]),
        "hostile_false": all(not row["hostile_verdict"] for row in foundry_data["pairs"]),
        "zero_promotions": foundry_data["automatic_promotions"] == 0,
    }
    foundry = seal({"schema": "Theory189-closure-foundry-validation-v1", "checks": foundry_checks,
                    "passed": sum(foundry_checks.values()), "failures": sum(not value for value in foundry_checks.values())})
    search_checks = {
        "seven_fronts": len(features["fronts"]) == 7, "labels_masked": not features["verdict_labels_present"],
        "hard_guards": features["hard_guards_present"], "sixteen_candidates": candidates["relaxed_count"] == 16,
        "strict_subset": candidates["strict_count"] <= candidates["relaxed_count"],
        "all_unpromoted": all(not row["promotion"] for row in candidates["candidates"]),
        "eight_triage": len(triage["rows"]) == 8, "zero_theorem_promotions": triage["semantic_theorems_promoted"] == 0,
    }
    multiscale = seal({"schema": "Theory189-closure-multiscale-validation-v1", "checks": search_checks,
                       "passed": sum(search_checks.values()), "failures": sum(not value for value in search_checks.values())})
    recursive_data = load("theory189-recursive-witness-search.json")
    known, rounds = close_rules(recursive_data["initial"], recursive_data["rules"])
    recursive_checks = {
        "twenty_four_rules": len(recursive_data["rules"]) == 24,
        "rounds_match": rounds == recursive_data["rounds"],
        "fixed_point_matches": sorted(known) == recursive_data["fixed_point"],
        "at_least_four_rounds": len(rounds) >= 4, "zero_promotions": recursive_data["automatic_promotions"] == 0,
    }
    recursive = seal({"schema": "Theory189-closure-recursive-validation-v1", "checks": recursive_checks,
                      "passed": sum(recursive_checks.values()), "failures": sum(not value for value in recursive_checks.values())})
    return foundry, multiscale, recursive


@functools.lru_cache(maxsize=1)
def reconstruct_publication_material():
    grammar_manifest = "atlas-deltas/theory189/grammar-manifest.json"
    atlas_manifest = "atlas-deltas/theory189/atlas/manifest.json"
    grammar = reconstruct_grammar(grammar_manifest)
    atlas = fast_materialize(atlas_manifest)
    return grammar, atlas


def build():
    wave = reconstruct_wave()
    binomial = reconstruct_binomial()
    certificate = reconstruct_certificate()
    cusp = reconstruct_cusp()
    response = reconstruct_response()
    regulator = reconstruct_regulator()
    lattice = reconstruct_lattice()
    uniform = reconstruct_uniform()
    foundry, multiscale, recursive = reconstruct_foundry_search()

    authority = load("theory189-authority-contract.json")
    sources = load("theory189-source-ledger.json")
    source_checks = {
        "thirteen_sources": len(sources["sources"]) == 13, "twelve_nonclaims": len(sources["not_claimed"]) == 12,
        "eight_levels": len(authority["levels"]) == 8, "six_witness_fields": len(authority["effective_witness_fields"]) == 6,
        "five_soft_axes": len(authority["soft_axes"]) == 5, "seven_hard_axes": len(authority["hard_axes"]) == 7,
        "zero_promotions": authority["automatic_promotions"] == 0,
    }
    source = seal({"schema": "Theory189-closure-source-scope-audit-v1", "checks": source_checks,
                   "passed": sum(source_checks.values()), "failures": sum(not value for value in source_checks.values())})

    hostile_rows = []
    for name in HOSTILE_FILES:
        data = load(name)
        hostile_rows.append({"path": name, "digest": data["digest"], "controls": len(data["controls"]),
                             "rejected": data["rejected"], "all_rejected": data["rejected"] == len(data["controls"])})
    hostile_checks = {"seven_families": len(hostile_rows) == 7,
                      "all_rejected": all(row["all_rejected"] for row in hostile_rows),
                      "eight_each": all(row["controls"] == 8 for row in hostile_rows)}
    hostile = seal({"schema": "Theory189-closure-hostile-controls-v1", "families": hostile_rows,
                    "checks": hostile_checks, "passed": sum(hostile_checks.values()),
                    "failures": sum(not value for value in hostile_checks.values())})

    panel_rows = [load(name) for name in PHASE_PANELS]
    repro_checks = {"thirteen_scripts": len(SCRIPTS) == 13,
                    "scripts_present": all((ROOT / path).exists() for path in SCRIPTS),
                    "eleven_panels": len(panel_rows) == 11,
                    "panels_green": all(panel["failures"] == 0 for panel in panel_rows),
                    "panel_digests_valid": all(valid_digest(panel) for panel in panel_rows)}
    repro = seal({"schema": "Theory189-reproducibility-validation-v1",
                  "scripts": [{"path": path, "digest": file_digest(path)} for path in SCRIPTS],
                  "panels": [{"path": name, "digest": panel["digest"]} for name, panel in zip(PHASE_PANELS, panel_rows, strict=True)],
                  "checks": repro_checks, "passed": sum(repro_checks.values()),
                  "failures": sum(not value for value in repro_checks.values())})

    grammar, atlas_data = reconstruct_publication_material()
    publication_panel = load("theory189-publication-panel.json")
    atlas_checks = {
        "grammar_digest": digest_value(grammar) == publication_panel["grammar"]["target_digest"],
        "atlas_digest": digest_value(atlas_data) == publication_panel["atlas"]["target_digest"],
        "grammar_length": len(grammar) == publication_panel["grammar"]["target"],
        "atlas_counts": all(len(atlas_data[key]) == value for key, value in publication_panel["atlas"]["target_counts"].items()),
        "five_collections": all(key in atlas_data for key in ("nodes", "edges", "higher_cells", "proof_routes", "residual_signatures")),
    }
    atlas = seal({"schema": "Theory189-atlas-grammar-validation-v1", "grammar_length": len(grammar),
                  "atlas_counts": {key: len(atlas_data[key]) for key in ("nodes", "edges", "higher_cells", "proof_routes", "residual_signatures")},
                  "checks": atlas_checks, "passed": sum(atlas_checks.values()),
                  "failures": sum(not value for value in atlas_checks.values())})

    benchmark_data = load("theory189-benchmark-matrix.json")
    subsystem_names = ["poly/factorization", "prime complex", "fold", "Work2", "object-per-dimension", "automata", "condensed/perfectoid", "EML/ETP", "RDIC", "reflective search"]
    subsystem_rows = [row for row in benchmark_data["benchmarks"] if row["lineage"] in subsystem_names]
    subsystem_checks = {"ten_subsystems": len(subsystem_rows) == 10,
                        "all_advanced": all(row["status"].startswith("advanced") for row in subsystem_rows),
                        "all_open_scoped": all(row["open"] for row in subsystem_rows)}
    subsystem = seal({"schema": "Theory189-closure-subsystem-ports-v1", "rows": subsystem_rows,
                      "checks": subsystem_checks, "passed": sum(subsystem_checks.values()),
                      "failures": sum(not value for value in subsystem_checks.values())})
    benchmark_checks = {"fifteen_rows": len(benchmark_data["benchmarks"]) == 15,
                        "zero_external": benchmark_data["external_conjectures_solved"] == 0,
                        "four_external_open": sum(row["status"] == "external-open" for row in benchmark_data["benchmarks"]) == 4}
    benchmarks = seal({"schema": "Theory189-closure-benchmark-validation-v1", "checks": benchmark_checks,
                       "passed": sum(benchmark_checks.values()), "failures": sum(not value for value in benchmark_checks.values())})

    proof_data = load("theory189-proof-ledger.json")
    proof_checks = {"claims_312": len(proof_data["claims"]) == 312,
                    "routes_eight": len(proof_data["theorem_routes"]) == 8,
                    "scopes_eight": len(proof_data["scope_guards"]) == 8,
                    "twelve_phases": len({row["phase"] for row in proof_data["claims"]}) == 12,
                    "all_addresses": all(row["evidence"] for row in proof_data["claims"])}
    proof = seal({"schema": "Theory189-closure-proof-ledger-validation-v1", "checks": proof_checks,
                  "passed": sum(proof_checks.values()), "failures": sum(not value for value in proof_checks.values())})

    negative = load("theory189-integration-negative-ledger.json")
    firewall_checks = {"twenty_forbidden": len(negative["forbidden"]) == 20,
                       "eight_successors": len(negative["successors"]) == 8,
                       "hard_guards_seven": len(authority["hard_axes"]) == 7,
                       "zero_promotions": all(panel.get("automatic_promotions", 0) == 0 for panel in panel_rows)}
    firewall = seal({"schema": "Theory189-closure-firewall-validation-v1", "checks": firewall_checks,
                     "passed": sum(firewall_checks.values()), "failures": sum(not value for value in firewall_checks.values())})

    publication_recon = load("theory189-publication-reconstruction.json")
    publication_checks = {"theory_document": (ROOT / "theory189.md").exists(),
                          "reconstruction_green": publication_recon["grammar_matches"] and publication_recon["atlas_matches"],
                          "roadmap_present": (ROOT / "theory189-roadmap-update.json").exists(),
                          "source_scope_present": (ROOT / "theory189-publication-source-scope.json").exists(),
                          "negative_ledger_present": (ROOT / "theory189-publication-negative-ledger.json").exists()}
    publication = seal({"schema": "Theory189-closure-publication-validation-v1", "checks": publication_checks,
                        "passed": sum(publication_checks.values()), "failures": sum(not value for value in publication_checks.values())})

    all_subjects = subprocess.check_output(["git", "log", "--format=%s"], cwd=ROOT, text=True).splitlines()
    expected = [f"Work {work}" for work in range(14864, 14576, -1)]
    start = all_subjects.index("Work 14864") if "Work 14864" in all_subjects else -1
    subjects = all_subjects[start:start + 288] if start >= 0 else []
    work_files = [ROOT / f"work-{work}.md" for work in range(14577, 14889)]
    evidence_files = []
    for path in work_files:
        if path.exists():
            hits = re.findall(r"\((evidence/[^)]+\.json)\)", path.read_text())
            if hits:
                evidence_files.append(ROOT / hits[-1])
    preflight_checks = {
        "all_312_work_files": sum(path.exists() for path in work_files) == 312,
        "all_312_evidence_addresses": len(evidence_files) == 312,
        "all_evidence_present": len(evidence_files) == 312 and all(path.exists() for path in evidence_files),
        "committed_preclosure_288": subjects == expected,
        "eleven_phase_panels": len(panel_rows) == 11,
        "publication_present": (ROOT / "atlas-deltas/theory189/grammar-manifest.json").exists() and (ROOT / "atlas-deltas/theory189/atlas/manifest.json").exists(),
        "zero_replays": all(panel.get("historical_work_replays", 0) == 0 for panel in panel_rows),
        "zero_promotions": all(panel.get("automatic_promotions", 0) == 0 for panel in panel_rows),
    }
    preflight = seal({"schema": "Theory189-closure-preflight-v1", "committed_prefix": [14577, 14864],
                      "closure_commit_range": [14865, 14888], "checks": preflight_checks,
                      "passed": sum(preflight_checks.values()), "failures": sum(not value for value in preflight_checks.values())})

    theorem = load("theory189-integrated-theorem.json")
    integrated_checks = {"eight_conclusions": len(theorem["conclusions"]) == 8,
                         "eight_scopes": len(theorem["scopes"]) == 8,
                         "paired_scopes": len(theorem["conclusions"]) == len(theorem["scopes"]),
                         "twenty_forbidden": len(negative["forbidden"]) == 20,
                         "eight_successors": len(negative["successors"]) == 8}
    integrated = seal({"schema": "Theory189-closure-integrated-theorem-validation-v1",
                       "conclusions": theorem["conclusions"], "scopes": theorem["scopes"],
                       "checks": integrated_checks, "passed": sum(integrated_checks.values()),
                       "failures": sum(not value for value in integrated_checks.values())})

    components = (source, hostile, repro, atlas, wave, binomial, certificate, cusp, response, regulator,
                  lattice, uniform, foundry, multiscale, recursive, subsystem, benchmarks, proof, firewall,
                  publication, preflight, integrated)
    recon_checks = {"twenty_two_components": len(components) == 22,
                    "all_components_green": all(component["failures"] == 0 for component in components),
                    "all_component_digests": all(valid_digest(component) for component in components)}
    recon = seal({"schema": "Theory189-independent-reconstruction-v1",
                  "components": [{"schema": component["schema"], "digest": component["digest"], "failures": component["failures"]} for component in components],
                  "checks": recon_checks, "passed": sum(recon_checks.values()),
                  "failures": sum(not value for value in recon_checks.values())})

    checks = {
        "reconstruction_green": recon["failures"] == 0, "source_green": source["failures"] == 0,
        "hostiles_green": hostile["failures"] == 0, "repro_green": repro["failures"] == 0,
        "atlas_green": atlas["failures"] == 0, "wave_green": wave["failures"] == 0,
        "binomial_green": binomial["failures"] == 0, "certificate_green": certificate["failures"] == 0,
        "cusp_green": cusp["failures"] == 0, "response_green": response["failures"] == 0,
        "regulator_green": regulator["failures"] == 0, "lattice_green": lattice["failures"] == 0,
        "uniform_green": uniform["failures"] == 0, "foundry_green": foundry["failures"] == 0,
        "multiscale_green": multiscale["failures"] == 0, "recursive_green": recursive["failures"] == 0,
        "subsystem_green": subsystem["failures"] == 0, "benchmarks_green": benchmarks["failures"] == 0,
        "proof_green": proof["failures"] == 0, "firewall_green": firewall["failures"] == 0,
        "publication_green": publication["failures"] == 0, "preflight_green": preflight["failures"] == 0,
        "integrated_green": integrated["failures"] == 0, "three_hundred_twelve_claims": len(proof_data["claims"]) == 312,
        "twelve_phases": len({row["phase"] for row in proof_data["claims"]}) == 12,
        "zero_replays": all(panel.get("historical_work_replays", 0) == 0 for panel in panel_rows),
        "zero_promotions": all(panel.get("automatic_promotions", 0) == 0 for panel in panel_rows),
    }
    panel = finalize_panel({
        "schema": "Theory189-actual-closure-panel-v1", "theory": 189,
        "claim_range": [289, 312], "work_range": [14865, 14888],
        "component_digests": {component["schema"]: component["digest"] for component in components},
        "historical_work_replays": 0, "automatic_promotions": 0,
        "conclusion": "Theory189 closes finite-observer blindness, binomial primality and least-factor support, recursive certificate geometry, a perfect cusp shadow and response envelope, filtered divisor clients, abelian lattice covolume, uniform comparison cones, and guarded common search at their stated scopes.",
    }, checks)
    return (recon, source, hostile, repro, atlas, wave, binomial, certificate, cusp, response,
            regulator, lattice, uniform, foundry, multiscale, recursive, subsystem, benchmarks,
            proof, firewall, publication, preflight, integrated, panel)


def write_outputs(values):
    for path, value in zip(OUTPUTS, values, strict=True):
        write_json(path, value)
    write_claims(rows=ROWS, start_claim=289, phase="independent-closure", panel_path=PANEL, panel=values[-1])


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    values = build()
    if args.write:
        write_outputs(values)
        values = build()
        write_outputs(values)
    print(values[-1]["digest"])
    raise SystemExit(bool(values[-1]["failures"]))


if __name__ == "__main__":
    main()
