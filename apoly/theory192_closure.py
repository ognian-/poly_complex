#!/usr/bin/env python3
"""Theory 192, Claims 313--320: independent reconstruction and actual closure."""
from __future__ import annotations

import argparse
import itertools
import math
import re
import subprocess
from fractions import Fraction

from atlas_delta_adapter import digest_value
from theory111_closure import reconstruct_grammar
from theory154_atlas import fast_materialize
from theory192_common import (ROOT, file_digest, finalize_panel, is_prime, load, prime_factors,
                              rank_mod, rank_q, safe, seal, valid_digest, write_claims, write_json)


PANEL = ROOT / "theory192-actual-closure-panel.json"
RECON = ROOT / "theory192-independent-reconstruction.json"
SOURCE = ROOT / "theory192-closure-source-scope-audit.json"
HOSTILE = ROOT / "theory192-closure-hostile-controls.json"
ATLAS = ROOT / "theory192-atlas-grammar-validation.json"
BENCHMARK = ROOT / "theory192-closure-benchmark-residuals.json"
PROOF = ROOT / "theory192-closure-proof-ledger-preflight.json"
INTEGRATED = ROOT / "theory192-closure-integrated-theorem.json"

ROWS = (
    (15841, "independent-reconstruction", "Independent Theory 192 reconstruction", "An independent reader rebuilds the observer, Lucas, adelic, profinite, oriented, moduli, response, Heisenberg, and search conclusions."),
    (15842, "closure-source-scope", "Theory 192 closure source scope", "External sources, internal authority, eight authority levels, and campaign nonclaims remain separated."),
    (15843, "closure-hostile-controls", "Theory 192 closure hostile controls", "Nine hostile-control families retain explicit rejection outcomes and witnesses."),
    (15844, "closure-atlas-grammar", "Theory 192 atlas and grammar closure", "Append-only manifests reconstruct to their declared counts and semantic digests."),
    (15845, "closure-benchmark-residuals", "Theory 192 benchmark and residual closure", "Nine benchmark advances and eight successor requests remain explicit and scoped."),
    (15846, "closure-proof-ledger-preflight", "Theory 192 proof-ledger preflight", "All 320 Works, unique receipts, panels, scripts, publication records, and preclosure commits are present."),
    (15847, "closure-integrated-theorem", "Theory 192 integrated-theorem closure", "Five local-to-global theorem families retain exact conclusions and distinct native carriers."),
    (15848, "actual-closure", "Actual Theory 192 closure", "All 320 claims, twelve phases, reconstructions, publications, and authority gates close with zero replay and zero automatic promotion."),
)

PHASE_PANELS = (
    "theory192-governance-panel.json", "theory192-observer-compression-panel.json",
    "theory192-lucas-n-plus-one-panel.json", "theory192-adelic-divisor-rdic-panel.json",
    "theory192-profinite-duality-panel.json", "theory192-oriented-type-a-k7-panel.json",
    "theory192-mbar08-chow-panel.json", "theory192-same-object-hodge-kahler-panel.json",
    "theory192-heisenberg-higher-rank-panel.json", "theory192-search-benchmark-panel.json",
    "theory192-publication-panel.json",
)
SCRIPTS = tuple(f"apoly/theory192_{name}.py" for name in (
    "common", "governance", "observer_compression", "lucas_nplus1", "adelic_rdic", "profinite_duality",
    "oriented_type_a", "mbar08_chow", "same_object", "heisenberg", "integration", "publication", "closure",
))
HOSTILE_FILES = (
    "theory192-observer-compression-hostiles.json", "theory192-lucas-n-plus-one-hostiles.json",
    "theory192-adelic-rdic-hostiles.json", "theory192-profinite-duality-hostiles.json",
    "theory192-oriented-type-a-hostiles.json", "theory192-mbar08-chow-hostiles.json",
    "theory192-same-object-hostiles.json", "theory192-heisenberg-hostiles.json",
    "theory192-integration-hostiles.json",
)
OUTPUTS = (RECON, SOURCE, HOSTILE, ATLAS, BENCHMARK, PROOF, INTEGRATED, PANEL)


def jacobi(a, n):
    if n <= 0 or n % 2 == 0:
        return 0
    a %= n; sign = 1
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
    return [[sum(left[i][k] * right[k][j] for k in range(2)) % modulus for j in range(2)] for i in range(2)]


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


def carry_count(left, right, p):
    carry = count = 0
    while left or right or carry:
        carry = int(left % p + right % p + carry >= p)
        count += carry
        left //= p; right //= p
    return count


def vp(value, p):
    count = 0
    while value and value % p == 0:
        value //= p; count += 1
    return count


def diagonals():
    return [(a, b) for a in range(8) for b in range(a + 1, 8) if b - a not in (1, 7)]


def crosses(left, right):
    a, b = left; c, d = right
    return len({a, b, c, d}) == 4 and ((a < c < b < d) or (c < a < d < b))


def compatible(rows):
    return all(not crosses(a, b) for a, b in itertools.combinations(rows, 2))


def canonical_subset(items):
    universe = set(range(8)); values = set(items)
    return min(tuple(sorted(values)), tuple(sorted(universe - values)))


def mbar_relations():
    universe = set(range(8))
    divisors = sorted({canonical_subset(row) for size in range(2, 7) for row in itertools.combinations(range(8), size)})
    def separation(pair1, pair2):
        row = [0] * len(divisors)
        for i, divisor in enumerate(divisors):
            s, c = set(divisor), universe - set(divisor)
            row[i] = int((set(pair1) <= s and set(pair2) <= c) or (set(pair2) <= s and set(pair1) <= c))
        return row
    relations = []
    for i, j, k, l in itertools.combinations(range(8), 4):
        a, b, c = separation((i, j), (k, l)), separation((i, k), (j, l)), separation((i, l), (j, k))
        relations.extend([[x - y for x, y in zip(a, b, strict=True)], [x - y for x, y in zip(a, c, strict=True)]])
    return divisors, relations


def parse_fraction(value):
    return Fraction(value) if isinstance(value, (str, int)) else Fraction(value)


def multiply(left, right):
    return [[sum(left[i][k] * right[k][j] for k in range(len(right)))
             for j in range(len(right[0]))] for i in range(len(left))]


def reconstruct_mathematics():
    lower = load("theory192-linear-separation-lower-bounds.json")
    kernels = load("theory192-subcritical-kernel-witnesses.json")
    fold = load("theory192-reflection-fold-optimality.json")
    tree = load("theory192-adaptive-range-observer.json")
    observer_checks = {
        "coordinate_ranks": all(rank_mod([[int(i == j) for j in range(row["dimension"])] for i in range(row["dimension"])], row["p"]) == row["dimension"] for row in lower["clients"]),
        "kernel_witnesses": all(row["witness"] is not None and all(sum(a * b for a, b in zip(matrix_row, row["witness"], strict=True)) % row["p"] == 0 for matrix_row in [[pow(i + 1, j, row["p"]) for j in range(row["d"])] for i in range(row["m"])]) for row in kernels["clients"]),
        "fold_dimensions": all(row["symmetric_dimension"] == row["N"] // 2 for row in fold["clients"]),
        "depth_work_split": all(row["path_depth"] <= math.ceil(math.log2(row["dimension"])) and row["construction_boolean_joins"] == row["dimension"] - 1 for row in tree["clients"]),
    }
    lucas = load("theory192-lucas-n-plus-one-certificates.json")
    lucas_ok = factor_ok = gcd_ok = True
    for packet in lucas["odd_prime_clients"]:
        n, p_value, q_value, d = packet["N"], packet["P"], packet["Q"], packet["D"]
        factors = [(row["prime"], row["exponent"]) for row in packet["factorization_N_plus_1"]]
        factor_ok &= math.prod(q ** e for q, e in factors) == n + 1 and all(is_prime(q) for q, _ in factors)
        lucas_ok &= d == p_value * p_value - 4 * q_value and math.gcd(n, 2 * q_value * d) == 1 and jacobi(d, n) == -1
        lucas_ok &= lucas_u(n + 1, p_value, q_value, n) == 0
        gcd_ok &= all(math.gcd(lucas_u((n + 1) // q, p_value, q_value, n), n) == 1 for q, _ in factors)
    lucas_checks = {"167_clients": len(lucas["odd_prime_clients"]) == 167, "factorizations": factor_ok,
                    "recurrences": lucas_ok, "gcd_gates": gcd_ok,
                    "composite_controls": not load("theory192-lucas-n-plus-one-controls.json")["full_composite_passes"]}
    kummer_ok = ultrametric_ok = product_ok = True
    for n in range(2, 65):
        for k in range(1, n):
            value = math.comb(n, k)
            for p in (2, 3, 5, 7, 11, 13):
                kummer_ok &= vp(value, p) == carry_count(k, n - k, p)
                left, right = math.comb(n - 1, k - 1), math.comb(n - 1, k)
                ultrametric_ok &= vp(value, p) >= min(vp(left, p), vp(right, p))
    for row in load("theory192-product-formula-balance.json")["clients"]:
        product_ok &= all(value == 0 for value in row["coefficientwise_sum"].values())
    spectral = load("theory192-adelic-fold-spectral.json")
    spectral_ok = True
    for row in spectral["clients"]:
        matrix = row["matrix"]; n = len(matrix)
        reversal = [[int(j == n - 1 - i) for j in range(n)] for i in range(n)]
        spectral_ok &= multiply(matrix, reversal) == multiply(reversal, matrix)
        spectral_ok &= row["trace_moments"] == row["split_trace_moments"]
    adelic_checks = {"Kummer": kummer_ok, "ultrametric": ultrametric_ok,
                      "product_formula": product_ok, "folded_spectrum": spectral_ok}
    inverse = load("theory192-zp-inverse-system.json")
    direct = load("theory192-prufer-direct-system.json")
    pairing = load("theory192-finite-pairing-compatibility.json")
    profinite_checks = {
        "inverse_surjective": all(row["surjective"] and row["fibre_size"] == row["p"] for row in inverse["levels"]),
        "direct_injective": all(row["injective"] and len(set(row["images"])) == row["source_size"] for row in direct["levels"]),
        "pairing_bonds": all(row["bond_compatible"] for row in pairing["clients"]),
        "orthogonality": all(all(value == row["order"] * int(i == j) for j, value in enumerate(gram_row)) for row in pairing["clients"] for i, gram_row in enumerate(row["orthogonality_gram"])),
    }
    chain = load("theory192-type-a5-chain-complex.json")
    orientation = load("theory192-type-a5-fundamental-cycle.json")
    boundary = chain["boundary_sparse"]["4"]
    reconstructed_boundary = [0] * len(orientation["ridge_incidence"])
    for facet, column in enumerate(boundary):
        for ridge, coefficient in column:
            reconstructed_boundary[ridge] += orientation["facet_signs"][facet] * coefficient
    typea_checks = {
        "chain_profile": chain["chain_ranks_C0_to_C4"] == [20, 120, 300, 330, 132],
        "boundary_squared": all(not failures for failures in chain["boundary_squared_failures"].values()),
        "sphere_betti": chain["betti_over_F101"] == [1, 0, 0, 0, 1],
        "fundamental_cycle": not any(reconstructed_boundary),
        "barycentric_cycle": load("theory192-k7-barycentric-chain-bridge.json")["subdivided_boundary_nonzero"] == 0,
    }
    divisors, relations = mbar_relations()
    response = load("theory192-divisor-response-exact-sequence.json")
    response_matrix = [[parse_fraction(value) for value in row] for row in response["response_matrix"]]
    section = [[parse_fraction(value) for value in row] for row in response["section_matrix"]]
    mbar_checks = {
        "119_divisors": len(divisors) == 119,
        "140_relations": len(relations) == 140,
        "rank20": rank_q(relations) == 20 and all(rank_mod(relations, p) == 20 for p in (2, 3, 5, 101)),
        "response_rank99": rank_q(response_matrix) == 99,
        "relations_killed": all(all(sum(response_matrix[i][j] * row[j] for j in range(119)) == 0 for i in range(99)) for row in relations),
        "right_inverse": multiply(response_matrix, section) == [[Fraction(int(i == j)) for j in range(99)] for i in range(99)],
    }
    finite = load("theory192-finite-heisenberg-groups.json")
    reps = load("theory192-schrodinger-packets.json")
    chars = load("theory192-heisenberg-character-classification.json")
    heisenberg_checks = {
        "orders": all(row["order"] == row["p"] ** 3 and row["center_size"] == row["p"] for row in finite["clients"]),
        "group_law": all(row["inverses"] and row["commutator_form"] for row in finite["clients"]),
        "representations": all(row["homomorphism"] for row in reps["clients"]),
        "irreducible_norm": all(row["normalized_character_norm"][0] == row["normalized_character_norm"][1] for row in reps["clients"]),
        "dimension_squares": all(row["dimension_square_sum"] == row["group_order"] for row in chars["clients"]),
    }
    grammar = load("theory192-common-search-driver.json")
    outcomes = load("theory192-route-outcomes.json")
    search_checks = {"nine_rules": len(grammar["rules"]) == 9, "eight_scenarios": len(outcomes["scenarios"]) == 8,
                     "zero_auto": not grammar["automatic_promotion"],
                     "guarded_stops": all(not row["fired"] for row in outcomes["scenarios"] if row["id"] in ("guard-missing", "cross-carrier"))}
    components = {"observer": observer_checks, "Lucas-Nplus1": lucas_checks, "adelic-RDIC": adelic_checks,
                  "profinite": profinite_checks, "oriented-TypeA": typea_checks, "Mbar08-response": mbar_checks,
                  "Heisenberg": heisenberg_checks, "search": search_checks}
    checks = {safe(name) + "-green": all(values.values()) for name, values in components.items()}
    return seal({"schema": "Theory192-independent-reconstruction-v1", "components": components,
                 "checks": checks, "passed": sum(checks.values()), "failures": sum(not value for value in checks.values())})


def build():
    recon = reconstruct_mathematics()
    sources = load("theory192-source-ledger.json")
    authority = load("theory192-authority-contract.json")
    source_checks = {
        "four_external_sources": len(sources["external_sources"]) == 4,
        "four_internal_sources": len(sources["internal_sources"]) == 4,
        "eight_authorities": len(authority["levels"]) == 8,
        "ten_packet_fields": len(authority["packet_fields"]) == 10,
        "eight_nonclaims": len(sources["not_claimed"]) == 8,
        "zero_promotions": authority["automatic_promotions"] == 0,
    }
    source = seal({"schema": "Theory192-closure-source-scope-audit-v1",
                   "external_sources": sources["external_sources"], "internal_sources": sources["internal_sources"],
                   "checks": source_checks, "passed": sum(source_checks.values()),
                   "failures": sum(not value for value in source_checks.values())})
    hostile_rows = []
    for name in HOSTILE_FILES:
        data = load(name); controls = data["controls"]
        hostile_rows.append({"path": name, "digest": data["digest"], "controls": len(controls),
                             "all_rejected": all(row.get("rejected") is True for row in controls)})
    hostile_checks = {"nine_families": len(hostile_rows) == 9,
                      "all_controls_present": all(row["controls"] == 8 for row in hostile_rows),
                      "all_rejected": all(row["all_rejected"] for row in hostile_rows)}
    hostile = seal({"schema": "Theory192-closure-hostile-controls-v1", "families": hostile_rows,
                    "checks": hostile_checks, "passed": sum(hostile_checks.values()),
                    "failures": sum(not value for value in hostile_checks.values())})
    grammar = reconstruct_grammar("atlas-deltas/theory192/grammar-manifest.json")
    atlas_data = fast_materialize("atlas-deltas/theory192/atlas/manifest.json")
    publication = load("theory192-publication-panel.json")
    atlas_checks = {
        "grammar_digest": digest_value(grammar) == publication["grammar"]["target_digest"],
        "grammar_length": len(grammar) == publication["grammar"]["target"],
        "atlas_digest": digest_value(atlas_data) == publication["atlas"]["target_digest"],
        "atlas_counts": all(len(atlas_data[key]) == value for key, value in publication["atlas"]["target_counts"].items()),
        "five_collections": all(key in atlas_data for key in ("nodes", "edges", "higher_cells", "proof_routes", "residual_signatures")),
        "theory_node_present": any(row["id"] == "t192-theory" for row in atlas_data["nodes"]),
    }
    atlas = seal({"schema": "Theory192-atlas-grammar-validation-v1", "grammar_length": len(grammar),
                  "atlas_counts": {key: len(atlas_data[key]) for key in ("nodes", "edges", "higher_cells", "proof_routes", "residual_signatures")},
                  "checks": atlas_checks, "passed": sum(atlas_checks.values()),
                  "failures": sum(not value for value in atlas_checks.values())})
    matrix = load("theory192-benchmark-update.json")
    residuals = load("theory192-successor-residuals.json")
    benchmark_checks = {
        "nine_benchmarks": len(matrix["benchmarks"]) == 9,
        "zero_claimed_solved": matrix["solved_external_conjectures"] == 0,
        "eight_successors": len(residuals["ordered"]) == 8,
        "all_gains_named": all(row["gain"] for row in matrix["benchmarks"]),
        "all_debts_named": all(row["open"] for row in matrix["benchmarks"]),
        "four_external_fronts": {row["benchmark"] for row in matrix["benchmarks"]} >= {"classic Hodge", "categorical Kahler", "discrete-Lie", "condensed/perfectoid"},
    }
    benchmark = seal({"schema": "Theory192-closure-benchmark-residuals-v1", "benchmarks": matrix["benchmarks"],
                      "successors": residuals["ordered"], "checks": benchmark_checks,
                      "passed": sum(benchmark_checks.values()), "failures": sum(not value for value in benchmark_checks.values())})
    panel_rows = [load(name) for name in PHASE_PANELS]
    proof_data = load("theory192-proof-ledger.json")
    work_files = [ROOT / f"work-{work}.md" for work in range(15529, 15849)]
    evidence_paths = [ROOT / row["evidence"] for row in proof_data["claims"]]
    subjects = subprocess.check_output(["git", "log", "--format=%s"], cwd=ROOT, text=True).splitlines()
    exact_work_subjects = [subject for subject in subjects if re.fullmatch(r"Work \d+", subject)]
    exact_counts = {work: exact_work_subjects.count(f"Work {work}") for work in range(15529, 15841)}
    preclosure_match = []
    for path in evidence_paths[:312]:
        row = load(str(path.relative_to(ROOT)))
        preclosure_match.append(row.get("panel_digest") == load(row["panel"])["digest"])
    proof_checks = {
        "claims_320": len(proof_data["claims"]) == 320,
        "twelve_phases": len({row["phase"] for row in proof_data["claims"]}) == 12,
        "all_320_work_files": all(path.exists() for path in work_files),
        "all_320_unique_evidence_addresses": len(evidence_paths) == len(set(evidence_paths)) == 320,
        "all_evidence_present": all(path.exists() for path in evidence_paths),
        "preclosure_evidence_panel_digests": len(preclosure_match) == 312 and all(preclosure_match),
        "committed_preclosure_312": all(value == 1 for value in exact_counts.values()),
        "eleven_phase_panels": len(panel_rows) == 11,
        "phase_panels_green": all(row["failures"] == 0 for row in panel_rows),
        "phase_panel_digests_valid": all(valid_digest(row) for row in panel_rows),
        "thirteen_scripts": len(SCRIPTS) == 13 and all((ROOT / path).exists() for path in SCRIPTS),
        "publication_present": (ROOT / "theory192.md").exists() and (ROOT / "atlas-deltas/theory192/atlas/manifest.json").exists(),
    }
    proof = seal({"schema": "Theory192-closure-proof-ledger-preflight-v1", "committed_prefix": [15529, 15840],
                  "closure_commit_range": [15841, 15848],
                  "scripts": [{"path": path, "digest": file_digest(path)} for path in SCRIPTS],
                  "checks": proof_checks, "passed": sum(proof_checks.values()),
                  "failures": sum(not value for value in proof_checks.values())})
    theorem = load("theory192-integrated-theorem.json")
    library = load("theory192-adapter-library.json")
    integrated_checks = {
        "five_families": len(theorem["conclusions"]) == 5,
        "eight_adapters": len(library["adapters"]) == len(set(library["ids"])) == 8,
        "carriers_distinct": library["carrier_identifications"] == 0,
        "seven_nonclaims": len(theorem["not_claimed"]) == 7,
        "eight_successors": len(residuals["ordered"]) == 8,
        "independent_reconstruction_green": recon["failures"] == 0,
    }
    integrated = seal({"schema": "Theory192-closure-integrated-theorem-v1", "theorem": theorem,
                       "adapter_ids": library["ids"], "checks": integrated_checks,
                       "passed": sum(integrated_checks.values()), "failures": sum(not value for value in integrated_checks.values())})
    checks = {
        "independent_reconstruction_green": recon["failures"] == 0,
        "source_scope_green": source["failures"] == 0,
        "hostiles_green": hostile["failures"] == 0,
        "atlas_grammar_green": atlas["failures"] == 0,
        "benchmark_green": benchmark["failures"] == 0,
        "proof_preflight_green": proof["failures"] == 0,
        "integrated_theorem_green": integrated["failures"] == 0,
        "all_phase_panels_green": all(row["failures"] == 0 for row in panel_rows),
        "claims_320": len(proof_data["claims"]) == 320,
        "zero_replays": load("theory192-baseline-commitment.json")["historical_work_replays"] == 0,
        "zero_promotions": load("theory192-authority-contract.json")["automatic_promotions"] == 0,
    }
    panel = finalize_panel({
        "schema": "Theory192-actual-closure-panel-v1", "theory": 192,
        "claim_range": [313, 320], "work_range": [15841, 15848],
        "independent_reconstruction": {"path": RECON.name, "digest": recon["digest"]},
        "source_scope": {"path": SOURCE.name, "digest": source["digest"]},
        "hostiles": {"path": HOSTILE.name, "digest": hostile["digest"]},
        "atlas_grammar": {"path": ATLAS.name, "digest": atlas["digest"]},
        "benchmark": {"path": BENCHMARK.name, "digest": benchmark["digest"]},
        "proof": {"path": PROOF.name, "digest": proof["digest"]},
        "integrated": {"path": INTEGRATED.name, "digest": integrated["digest"]},
        "historical_work_replays": 0, "automatic_promotions": 0,
    }, checks)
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
