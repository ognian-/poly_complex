#!/usr/bin/env python3
"""Theory 193, Claims 313--320: independent reconstruction and actual closure."""
from __future__ import annotations

import argparse
import itertools
import math
import re
import subprocess
from collections import Counter

from atlas_delta_adapter import digest_value
from theory111_closure import reconstruct_grammar
from theory154_atlas import fast_materialize
from theory193_common import (ROOT, file_digest, finalize_panel, is_prime, load, prime_factors,
                              primes_up_to, safe, seal, valid_digest, write_claims, write_json)


PANEL = ROOT / "theory193-actual-closure-panel.json"
RECON = ROOT / "theory193-independent-reconstruction.json"
SOURCE = ROOT / "theory193-closure-source-scope-audit.json"
HOSTILE = ROOT / "theory193-closure-hostile-controls.json"
ATLAS = ROOT / "theory193-atlas-grammar-validation.json"
BENCHMARK = ROOT / "theory193-closure-benchmark-residuals.json"
PROOF = ROOT / "theory193-closure-proof-ledger-preflight.json"
INTEGRATED = ROOT / "theory193-closure-integrated-theorem.json"

ROWS = (
    (16161, "independent-reconstruction", "Independent Theory 193 reconstruction", "An independent reader rebuilds the promised observer, recursive Lucas DAG, divisor RDIC, Iwasawa, operadic K7, stable-tree, Chow-Hodge, and Heisenberg conclusions."),
    (16162, "closure-source-scope", "Theory 193 closure source scope", "External sources, internal authority, eight authority levels, and campaign nonclaims remain separated."),
    (16163, "closure-hostile-controls", "Theory 193 closure hostile controls", "Nine hostile-control families retain explicit rejection outcomes and witnesses."),
    (16164, "closure-atlas-grammar", "Theory 193 atlas and grammar closure", "Append-only manifests reconstruct to their declared counts and semantic digests."),
    (16165, "closure-benchmark-residuals", "Theory 193 benchmark and residual closure", "Eight benchmark advances and eight successor requests remain explicit and scoped."),
    (16166, "closure-proof-ledger-preflight", "Theory 193 proof-ledger preflight", "All 320 Works, unique receipts, panels, scripts, publication records, and preclosure commits are present."),
    (16167, "closure-integrated-theorem", "Theory 193 integrated-theorem closure", "Five local-to-global theorem families retain exact conclusions and distinct native carriers."),
    (16168, "actual-closure", "Actual Theory 193 closure", "All 320 claims, twelve phases, reconstructions, publications, and authority gates close with zero replay and zero automatic promotion."),
)

PHASE_PANELS = (
    "theory193-governance-panel.json", "theory193-promise-observer-panel.json",
    "theory193-recursive-lucas-panel.json", "theory193-spatial-divisor-rdic-panel.json",
    "theory193-iwasawa-completion-panel.json", "theory193-operadic-koszul-k7-panel.json",
    "theory193-stable-tree-mbar08-panel.json", "theory193-all-codimension-chow-hodge-panel.json",
    "theory193-heisenberg-induction-weil-panel.json", "theory193-search-benchmark-panel.json",
    "theory193-publication-panel.json",
)
SCRIPTS = tuple(f"apoly/theory193_{name}.py" for name in (
    "common", "governance", "promise_observer", "recursive_lucas", "spatial_rdic",
    "iwasawa_completion", "operadic_k7", "stable_tree_mbar08", "chow_hodge",
    "heisenberg_weil", "integration", "publication", "closure",
))
HOSTILE_FILES = (
    "theory193-promise-observer-hostiles.json", "theory193-recursive-lucas-hostiles.json",
    "theory193-spatial-rdic-hostiles.json", "theory193-iwasawa-hostiles.json",
    "theory193-operadic-k7-hostiles.json", "theory193-stable-tree-hostiles.json",
    "theory193-chow-hodge-hostiles.json", "theory193-heisenberg-weil-hostiles.json",
    "theory193-integration-hostiles.json",
)
OUTPUTS = (RECON, SOURCE, HOSTILE, ATLAS, BENCHMARK, PROOF, INTEGRATED, PANEL)


def jacobi(a, n):
    if n <= 0 or n % 2 == 0:
        return 0
    a %= n
    sign = 1
    while a:
        while a % 2 == 0:
            a //= 2
            if n % 8 in (3, 5):
                sign = -sign
        a, n = n, a
        if a % 4 == n % 4 == 3:
            sign = -sign
        a %= n
    return sign if n == 1 else 0


def mat2(left, right, modulus):
    return [[sum(left[i][k] * right[k][j] for k in range(2)) % modulus
             for j in range(2)] for i in range(2)]


def lucas_u(index, p_value, q_value, modulus):
    if index == 0:
        return 0
    out = [[1, 0], [0, 1]]
    base = [[p_value % modulus, -q_value % modulus], [1, 0]]
    while index:
        if index & 1:
            out = mat2(out, base, modulus)
        base = mat2(base, base, modulus)
        index //= 2
    return out[1][0]


def matrix_mul(left, right):
    return [[sum(left[i][k] * right[k][j] for k in range(len(right)))
             for j in range(len(right[0]))] for i in range(len(left))]


def matrix_trace_power(matrix, exponent):
    size = len(matrix)
    out = [[int(i == j) for j in range(size)] for i in range(size)]
    for _ in range(exponent):
        out = matrix_mul(out, matrix)
    return sum(out[i][i] for i in range(size))


def poly_mul(left, right):
    out = [0] * (len(left) + len(right) - 1)
    for i, a in enumerate(left):
        for j, b in enumerate(right):
            out[i + j] += a * b
    return out


def enumerate_stable_trees():
    universe = frozenset(range(1, 8))
    splits = [frozenset(row) for size in range(2, 7)
              for row in itertools.combinations(sorted(universe), size)]

    def compatible(left, right):
        return left <= right or right <= left or left.isdisjoint(right)

    adjacency = [{j for j in range(i + 1, len(splits)) if compatible(splits[i], splits[j])}
                 for i in range(len(splits))]
    counts = Counter()
    total = [0]
    stable = True

    def record(family):
        nonlocal stable
        clusters = [splits[index] for index in family]
        valences = []
        for cluster in [universe] + clusters:
            proper = [child for child in clusters if child < cluster]
            children = [child for child in proper
                        if not any(child < middle < cluster for middle in proper)]
            covered = set().union(*children) if children else set()
            direct = set(cluster) - covered
            valences.append(len(children) + len(direct) + 1)
        stable &= all(value >= 3 for value in valences)
        polynomial = [1]
        for valence in valences:
            factor = [1]
            for value in range(2, valence - 1):
                factor = poly_mul(factor, [-value, 1])
            polynomial = poly_mul(polynomial, factor)
        if len(total) < len(polynomial):
            total.extend([0] * (len(polynomial) - len(total)))
        for degree, coefficient in enumerate(polynomial):
            total[degree] += coefficient
        counts[len(family)] += 1

    def visit(prefix, candidates):
        record(prefix)
        if len(prefix) == 5:
            return
        for position, index in enumerate(candidates):
            visit(prefix + (index,), [other for other in candidates[position + 1:]
                                      if other in adjacency[index]])

    visit((), list(range(len(splits))))
    return len(splits), [counts[i] for i in range(6)], total, stable


def reconstruct_mathematics():
    # Promise observers: recompute the exact coordinates and the gcd classifier.
    hitting = load("theory193-prime-index-hitting-sets.json")
    hit_ok = True
    for client in hitting["clients"]:
        bound = client["bound"]
        indices = primes_up_to(math.isqrt(bound))
        hit_ok &= indices == client["indices"]
        for n in range(4, bound + 1):
            if not is_prime(n):
                hit_ok &= any(math.comb(n, p) % n for p in indices if p < n)
    gcd_rows = []
    gcd_ok = True
    stored_gcd = load("theory193-binomial-gcd-classifier.json")["clients"]
    for n in range(2, 513):
        value = 0
        for k in range(1, n):
            value = math.gcd(value, math.comb(n, k))
        factors = prime_factors(n)
        expected = factors[0][0] if len(factors) == 1 else 1
        gcd_rows.append(value)
        gcd_ok &= value == expected == stored_gcd[n - 2]["gcd"]
    observer_checks = {"bounded_prime_hits": hit_ok, "gcd_classifier_2_to_512": gcd_ok,
                       "prime_square_barrier": all(row["all_valuations_match"] for row in load("theory193-prime-power-prefix-theorem.json")["clients"])}

    # Lucas packets: redo every local recurrence and factor-product gate without primality in acceptance.
    packets = load("theory192-lucas-n-plus-one-certificates.json")["odd_prime_clients"]
    lucas_ok = factor_ok = descent_ok = True
    for packet in packets:
        n, p_value, q_value, d = packet["N"], packet["P"], packet["Q"], packet["D"]
        factors = packet["factorization_N_plus_1"]
        primes = [row["prime"] for row in factors]
        factor_ok &= math.prod(row["prime"] ** row["exponent"] for row in factors) == n + 1
        descent_ok &= len(primes) == len(set(primes)) and all(2 <= q < n for q in primes)
        lucas_ok &= d == p_value * p_value - 4 * q_value and math.gcd(n, 2 * q_value * d) == 1
        lucas_ok &= jacobi(d, n) == -1 and lucas_u(n + 1, p_value, q_value, n) == 0
        lucas_ok &= all(math.gcd(lucas_u((n + 1) // q, p_value, q_value, n), n) == 1 for q in primes)
    dag = load("theory193-recursive-lucas-dag.json")
    verification = load("theory193-recursive-lucas-verification.json")
    dag_ok = (dag["root_count"], dag["node_count"], dag["edge_count"], dag["max_depth"]) == (167, 168, 439, 5)
    dag_ok &= all(row["to"] < row["from"] for row in dag["edges"])
    lucas_checks = {"factor_products": factor_ok, "strict_descent": descent_ok,
                    "local_lucas_arithmetic": lucas_ok, "dag_shape": dag_ok,
                    "oracle_free_acceptance": not verification["acceptance_uses_primality_oracle"]}

    # Spatial divisor complex: compose sparse boundaries and recompute spectral moments.
    cube = load("theory193-weighted-divisor-cubical-complex.json")
    boundary = {int(key): value for key, value in cube["boundary_sparse"].items()}
    boundary_squared = True
    for dimension in (2, 3):
        for column in boundary[dimension]:
            totals = Counter()
            for middle, coefficient in column:
                for lower, lower_coefficient in boundary[dimension - 1][middle]:
                    totals[lower] += coefficient * lower_coefficient
            boundary_squared &= all(value == 0 for value in totals.values())
    spectral = load("theory193-divisor-cubical-spectrum.json")
    moments = [matrix_trace_power(spectral["laplacian"], power) for power in range(1, 5)]
    completion = load("theory193-divisor-completion-theorem.json")
    rdic_checks = {"profile": cube["profile"] == [27, 54, 36, 8],
                   "boundary_squared": boundary_squared,
                   "spectral_moments": moments == spectral["direct_trace_moments"],
                   "integral_complete": completion["integral"]["complete"],
                   "linear_completion": completion["completion"]["space"] == "weighted l1(primes;R)",
                   "rank_not_fractional": not completion["cell_dimension_change"]}

    # Iwasawa: finite truncations, associated gradeds, and Frobenius support obstruction.
    finite = load("theory193-finite-cyclic-group-rings.json")
    finite_ok = all(row["order"] == row["p"] ** row["r"] == row["basis_rank"]
                    and row["bond_is_truncation"] and row["multiplication_samples"]
                    for row in finite["levels"])
    inverse = load("theory193-iwasawa-inverse-limit.json")
    inverse_ok = all(row["truncations_compatible"] for row in inverse["characteristic_p"]["clients"])
    graded = load("theory193-iwasawa-associated-graded.json")
    frobenius = load("theory193-iwasawa-frobenius-obstruction.json")
    iwasawa_checks = {"finite_truncations": finite_ok, "inverse_compatibility": inverse_ok,
                      "augmentation_graded": graded["Fp_augmentation"]["degree_dimensions"] == [1] * 9,
                      "maximal_graded": graded["Zp_maximal"]["degree_dimensions"] == list(range(1, 10)),
                      "frobenius_injective_not_surjective": frobenius["injective"] and not frobenius["surjective"] and frobenius["missing_element"] == "T",
                      "perfectoid_guard": load("theory193-iwasawa-perfection-port.json")["perfectoid_status"] == "guarded port only"}

    # K7: cellular top boundary and the input-degree coefficient system are reconstructed separately.
    facets = load("theory193-k7-stasheff-facet-packets.json")
    carrier = load("theory173-k7-incidence-carrier.json")
    boundary4_packet = carrier["boundary_matrices"]["4"]
    boundary4 = [[] for _ in range(boundary4_packet["columns"])]
    for ridge, facet, coefficient in boundary4_packet["entries"]:
        boundary4[facet].append((ridge, coefficient))
    next_boundary = [0] * carrier["boundary_matrices"]["4"]["rows"]
    for facet, coefficient in enumerate(facets["top_boundary"]):
        for ridge, face_coefficient in boundary4[facet]:
            next_boundary[ridge] += coefficient * face_coefficient
    sign_vectors = Counter()
    for bits in itertools.product((0, 1), repeat=7):
        signs = tuple(-1 if sum(bits[:row["slot"]]) % 2 else 1 for row in facets["facets"])
        sign_vectors[signs] += 1
    receiver = load("theory193-k7-receiver-evaluation.json")
    work2 = load("theory193-k7-work2-three-way.json")
    k7_checks = {"face_profile": facets["face_profile"] == [132, 330, 300, 120, 20, 1],
                 "cellular_boundary_cycle": not any(next_boundary),
                 "degree_sign_vectors": len(sign_vectors) == 32 and set(sign_vectors.values()) == {4},
                 "receiver_exact": receiver["support_words"] == 3833 and receiver["signed_failures"] == 0 and receiver["unsigned_failures"] == 1120,
                 "canonical_cancellation": receiver["canonical"]["active_faces"] == [0, 19] and not receiver["canonical"]["signed_residual"],
                 "three_way_separation": all(work2["tests"].values()) and not work2["retroactive_native_filling"]}

    split_count, tree_counts, e_polynomial, stable = enumerate_stable_trees()
    tree_atlas = load("theory193-mbar08-stable-tree-atlas.json")
    incidence = load("theory193-mbar08-stratum-incidence.json")
    tree_checks = {"stable_splits_119": split_count == 119,
                   "stratum_counts": tree_counts == [1, 119, 1918, 9450, 17325, 10395],
                   "all_vertices_stable": stable,
                   "E_polynomial": e_polynomial == [1, 99, 715, 715, 99, 1],
                   "atlas_agrees": sum(tree_counts) == len(tree_atlas["strata"]) == 39208,
                   "incidence_layers": incidence["cover_counts"] == [119, 3836, 28350, 69300, 51975] and incidence["boundary_squared"]}

    cycle = load("theory193-mbar08-all-codimension-cycle-pass.json")
    ranks = [row["Chow_rank"] for row in cycle["degrees"]]
    debt_ok = all(row["support_count"] - row["support_relation_rank"] == row["Chow_rank"]
                  for row in cycle["degrees"])
    hodge = load("theory193-mbar08-hodge-benchmark.json")
    lefschetz = load("theory193-mbar08-poincare-lefschetz.json")
    chow_checks = {"all_codimension_ranks": ranks == [1, 99, 715, 715, 99, 1],
                   "support_debt": debt_ok, "cycle_surjective": cycle["surjective_all_degrees"],
                   "diagonal_Hodge": hodge["Poincare_coefficients_q"] == ranks and not hodge["off_diagonal_nonzero"],
                   "Poincare": lefschetz["Poincare_palindromic"],
                   "Hard_Lefschetz_scoped": lefschetz["Hard_Lefschetz"]["exists"] and not lefschetz["Hard_Lefschetz"]["explicit_boundary_basis_matrix"]}

    # Heisenberg: brute-force the induced action exponent and the finite symplectic census.
    induction_ok = True
    for p in (3, 5, 7):
        for t in range(1, p):
            for a, b, c, aa, bb, cc, x in itertools.product(range(p), repeat=7):
                lhs = (t * (c + b * x + cc + bb * (x + a))) % p
                rhs = (t * (c + cc + a * bb + (b + bb) * x)) % p
                induction_ok &= lhs == rhs
    symplectic_ok = True
    orders = []
    for p in (3, 5, 7):
        matrices = [(a, b, c, d) for a, b, c, d in itertools.product(range(p), repeat=4)
                    if (a * d - b * c) % p == 1]
        orders.append(len(matrices))
        for a, b, c, d in matrices:
            for x, y, u, v in itertools.product(range(p), repeat=4):
                old = (x * v - y * u) % p
                new = ((a*x+b*y)*(c*u+d*v) - (c*x+d*y)*(a*u+b*v)) % p
                symplectic_ok &= old == new
    weil = load("theory193-guarded-weil-port.json")
    heisenberg_checks = {"induced_action": induction_ok,
                         "client_dimensions": all(row["dimension"] == row["p"] and row["homomorphism"] for row in load("theory193-heisenberg-induced-representations.json")["clients"]),
                         "SL2_orders": orders == [24, 120, 336], "symplectic": symplectic_ok,
                         "Weil_covariance": weil["max_Fourier_error"] < 1e-12 and weil["max_chirp_error"] < 1e-12,
                         "global_guard": not weil["global_SL3_automorphy"]}

    components = {"promise-observer": observer_checks, "recursive-Lucas": lucas_checks,
                  "spatial-divisor-RDIC": rdic_checks, "Iwasawa": iwasawa_checks,
                  "operadic-K7": k7_checks, "stable-tree-Mbar08": tree_checks,
                  "Chow-Hodge": chow_checks, "Heisenberg-Weil": heisenberg_checks}
    checks = {safe(name) + "-green": all(values.values()) for name, values in components.items()}
    return seal({"schema": "Theory193-independent-reconstruction-v1", "components": components,
                 "checks": checks, "passed": sum(checks.values()),
                 "failures": sum(not value for value in checks.values())})


def build():
    recon = reconstruct_mathematics()
    sources = load("theory193-source-ledger.json")
    authority = load("theory193-authority-contract.json")
    source_checks = {"five_external_sources": len(sources["external_sources"]) == 5,
                     "four_internal_sources": len(sources["internal_sources"]) == 4,
                     "eight_authorities": len(authority["levels"]) == 8,
                     "twelve_packet_fields": len(authority["packet_fields"]) == 12,
                     "eight_nonclaims": len(sources["not_claimed"]) == 8,
                     "zero_promotions": authority["automatic_promotions"] == 0}
    source = seal({"schema": "Theory193-closure-source-scope-audit-v1",
                   "external_sources": sources["external_sources"], "internal_sources": sources["internal_sources"],
                   "checks": source_checks, "passed": sum(source_checks.values()),
                   "failures": sum(not value for value in source_checks.values())})

    hostile_rows = []
    for name in HOSTILE_FILES:
        data = load(name)
        hostile_rows.append({"path": name, "digest": data["digest"], "controls": len(data["controls"]),
                             "all_rejected": all(row.get("rejected") is True for row in data["controls"])})
    hostile_checks = {"nine_families": len(hostile_rows) == 9,
                      "eight_controls_each": all(row["controls"] == 8 for row in hostile_rows),
                      "all_rejected": all(row["all_rejected"] for row in hostile_rows)}
    hostile = seal({"schema": "Theory193-closure-hostile-controls-v1", "families": hostile_rows,
                    "checks": hostile_checks, "passed": sum(hostile_checks.values()),
                    "failures": sum(not value for value in hostile_checks.values())})

    grammar = reconstruct_grammar("atlas-deltas/theory193/grammar-manifest.json")
    atlas_data = fast_materialize("atlas-deltas/theory193/atlas/manifest.json")
    publication = load("theory193-publication-panel.json")
    atlas_checks = {"grammar_digest": digest_value(grammar) == publication["grammar"]["target_digest"],
                    "grammar_length": len(grammar) == publication["grammar"]["target"],
                    "atlas_digest": digest_value(atlas_data) == publication["atlas"]["target_digest"],
                    "atlas_counts": all(len(atlas_data[key]) == value for key, value in publication["atlas"]["target_counts"].items()),
                    "five_collections": all(key in atlas_data for key in ("nodes", "edges", "higher_cells", "proof_routes", "residual_signatures")),
                    "theory_node_present": any(row["id"] == "t193-theory" for row in atlas_data["nodes"])}
    atlas = seal({"schema": "Theory193-atlas-grammar-validation-v1", "grammar_length": len(grammar),
                  "atlas_counts": {key: len(atlas_data[key]) for key in ("nodes", "edges", "higher_cells", "proof_routes", "residual_signatures")},
                  "checks": atlas_checks, "passed": sum(atlas_checks.values()),
                  "failures": sum(not value for value in atlas_checks.values())})

    matrix = load("theory193-benchmark-update.json")
    residuals = load("theory193-successor-residuals.json")
    benchmark_checks = {"eight_benchmarks": len(matrix["benchmarks"]) == 8,
                        "zero_external_solved": matrix["solved_external_conjectures"] == 0,
                        "eight_successors": len(residuals["ordered"]) == 8,
                        "all_gains_named": all(row["gain"] for row in matrix["benchmarks"]),
                        "all_debts_named": all(row["open"] for row in matrix["benchmarks"]),
                        "four_external_fronts": {row["benchmark"] for row in matrix["benchmarks"]} >= {"classic Hodge", "categorical Kahler", "discrete-Lie", "condensed/perfectoid"}}
    benchmark = seal({"schema": "Theory193-closure-benchmark-residuals-v1", "benchmarks": matrix["benchmarks"],
                      "successors": residuals["ordered"], "checks": benchmark_checks,
                      "passed": sum(benchmark_checks.values()), "failures": sum(not value for value in benchmark_checks.values())})

    panel_rows = [load(name) for name in PHASE_PANELS]
    proof_data = load("theory193-proof-ledger.json")
    work_files = [ROOT / f"work-{work}.md" for work in range(15849, 16169)]
    evidence_paths = [ROOT / row["evidence"] for row in proof_data["claims"]]
    subjects = subprocess.check_output(["git", "log", "--format=%s"], cwd=ROOT, text=True).splitlines()
    exact_subjects = [subject for subject in subjects if re.fullmatch(r"Work \d+", subject)]
    exact_counts = {work: exact_subjects.count(f"Work {work}") for work in range(15849, 16161)}
    preclosure_match = []
    for path in evidence_paths[:312]:
        row = load(str(path.relative_to(ROOT)))
        preclosure_match.append(row.get("panel_digest") == load(row["panel"])["digest"])
    address_repairs = [{
        "work": 15854,
        "cause": "governance contract initially shared the later spatial-RDIC claim slug",
        "old_shared_address": "evidence/Theory193-spatial-rdic-contract-v1.json",
        "new_unique_address": "evidence/Theory193-governance-spatial-rdic-contract-v1.json",
        "historical_commit_replayed": False,
    }]
    proof_checks = {"claims_320": len(proof_data["claims"]) == 320,
                    "twelve_phases": len({row["phase"] for row in proof_data["claims"]}) == 12,
                    "all_320_work_files": all(path.exists() for path in work_files),
                    "unique_evidence_addresses": len(evidence_paths) == len(set(evidence_paths)) == 320,
                    "all_evidence_present": all(path.exists() for path in evidence_paths),
                    "preclosure_panel_digests": len(preclosure_match) == 312 and all(preclosure_match),
                    "committed_preclosure_312": all(value == 1 for value in exact_counts.values()),
                    "eleven_phase_panels": len(panel_rows) == 11,
                    "phase_panels_green": all(row["failures"] == 0 for row in panel_rows),
                    "phase_panel_digests_valid": all(valid_digest(row) for row in panel_rows),
                    "thirteen_scripts": len(SCRIPTS) == 13 and all((ROOT / path).exists() for path in SCRIPTS),
                    "publication_present": (ROOT / "theory193-publication-synthesis.md").exists() and (ROOT / "atlas-deltas/theory193/atlas/manifest.json").exists(),
                    "address_collision_repaired": evidence_paths[5].name == "Theory193-governance-spatial-rdic-contract-v1.json"}
    proof = seal({"schema": "Theory193-closure-proof-ledger-preflight-v1", "committed_prefix": [15849, 16160],
                  "closure_commit_range": [16161, 16168],
                  "address_repairs": address_repairs,
                  "scripts": [{"path": path, "digest": file_digest(path)} for path in SCRIPTS],
                  "checks": proof_checks, "passed": sum(proof_checks.values()),
                  "failures": sum(not value for value in proof_checks.values())})

    theorem = load("theory193-integrated-theorem.json")
    library = load("theory193-adapter-library.json")
    integrated_checks = {"five_families": len(theorem["conclusions"]) == 5,
                         "eight_adapters": len(library["adapters"]) == len(set(library["ids"])) == 8,
                         "carriers_distinct": library["carrier_identifications"] == 0,
                         "seven_nonclaims": len(theorem["not_claimed"]) == 7,
                         "eight_successors": len(residuals["ordered"]) == 8,
                         "independent_green": recon["failures"] == 0}
    integrated = seal({"schema": "Theory193-closure-integrated-theorem-v1", "theorem": theorem,
                       "adapter_ids": library["ids"], "checks": integrated_checks,
                       "passed": sum(integrated_checks.values()), "failures": sum(not value for value in integrated_checks.values())})

    checks = {"independent_reconstruction_green": recon["failures"] == 0,
              "source_scope_green": source["failures"] == 0,
              "hostiles_green": hostile["failures"] == 0,
              "atlas_grammar_green": atlas["failures"] == 0,
              "benchmark_green": benchmark["failures"] == 0,
              "proof_preflight_green": proof["failures"] == 0,
              "integrated_theorem_green": integrated["failures"] == 0,
              "all_phase_panels_green": all(row["failures"] == 0 for row in panel_rows),
              "claims_320": len(proof_data["claims"]) == 320,
              "zero_replays": load("theory193-baseline-commitment.json")["historical_work_replays"] == 0,
              "zero_promotions": load("theory193-authority-contract.json")["automatic_promotions"] == 0}
    panel = finalize_panel({"schema": "Theory193-actual-closure-panel-v1", "theory": 193,
                            "claim_range": [313, 320], "work_range": [16161, 16168],
                            "independent_reconstruction": {"path": RECON.name, "digest": recon["digest"]},
                            "source_scope": {"path": SOURCE.name, "digest": source["digest"]},
                            "hostiles": {"path": HOSTILE.name, "digest": hostile["digest"]},
                            "atlas_grammar": {"path": ATLAS.name, "digest": atlas["digest"]},
                            "benchmark": {"path": BENCHMARK.name, "digest": benchmark["digest"]},
                            "proof": {"path": PROOF.name, "digest": proof["digest"]},
                            "integrated": {"path": INTEGRATED.name, "digest": integrated["digest"]},
                            "historical_work_replays": 0, "automatic_promotions": 0}, checks)
    return panel, recon, source, hostile, atlas, benchmark, proof, integrated


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    if args.write:
        provisional = {"digest": "provisional", "checks": {}, "failures": 0}
        write_claims(rows=ROWS, start_claim=313, phase="independent-closure", panel_path=PANEL, panel=provisional)
    values = build()
    if args.write:
        for path, value in zip(OUTPUTS, values[1:] + values[:1], strict=True):
            write_json(path, value)
        write_claims(rows=ROWS, start_claim=313, phase="independent-closure", panel_path=PANEL, panel=values[0])
    print(values[0]["digest"])
    raise SystemExit(bool(values[0]["failures"]))


if __name__ == "__main__":
    main()
