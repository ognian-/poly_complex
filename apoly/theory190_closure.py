#!/usr/bin/env python3
"""Theory 190, Claims 313--320: construction-independent campaign closure."""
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
from theory190_common import (
    ROOT, file_digest, finalize_panel, is_prime, least_prime_divisor, load,
    matmul, seal, valid_digest, write_claims, write_json,
)


PANEL = ROOT / "theory190-actual-closure-panel.json"
RECON = ROOT / "theory190-independent-reconstruction.json"
SOURCE = ROOT / "theory190-closure-source-scope-audit.json"
HOSTILE = ROOT / "theory190-closure-hostile-controls.json"
ATLAS = ROOT / "theory190-atlas-grammar-validation.json"
BENCHMARK = ROOT / "theory190-closure-benchmark-residuals.json"
PROOF = ROOT / "theory190-closure-proof-ledger-preflight.json"
INTEGRATED = ROOT / "theory190-closure-integrated-theorem.json"

ROWS = (
    (15201, "independent-reconstruction", "Independent Theory 190 reconstruction", "An independent reader rebuilds the eight mathematical clients and the recursive search fixed point."),
    (15202, "closure-source-scope", "Theory 190 closure source scope", "Five versioned paper roles, eight authority levels, and all campaign nonclaims remain separated."),
    (15203, "closure-hostile-controls", "Theory 190 closure hostile controls", "Eight hostile-control families retain explicit rejection outcomes and witnesses."),
    (15204, "closure-atlas-grammar", "Theory 190 atlas and grammar closure", "Append-only manifests reconstruct to their declared counts and semantic digests."),
    (15205, "closure-benchmark-residuals", "Theory 190 benchmark and residual closure", "Six benchmark advances and eight successor requests remain explicit, scoped, and unsolved."),
    (15206, "closure-proof-ledger-preflight", "Theory 190 proof-ledger preflight", "All 320 Works, receipts, panels, scripts, publication records, and preclosure commits are present."),
    (15207, "closure-integrated-theorem", "Theory 190 integrated-theorem closure", "Eight clients retain the common verifier-residual-effectivity theorem and distinct native carriers."),
    (15208, "actual-closure", "Actual Theory 190 closure", "All 320 claims, twelve phases, independent reconstructions, publications, and authority gates close with zero replay and zero automatic promotion."),
)

PHASE_PANELS = (
    "theory190-governance-panel.json", "theory190-primality-panel.json",
    "theory190-condensed-duality-panel.json", "theory190-hodge-defect-panel.json",
    "theory190-cluster-motive-panel.json", "theory190-thom-realization-panel.json",
    "theory190-motzkin-jacobi-panel.json", "theory190-categorical-response-panel.json",
    "theory190-semisimple-lie-panel.json", "theory190-search-integration-panel.json",
    "theory190-publication-panel.json",
)
SCRIPTS = tuple(f"apoly/theory190_{name}.py" for name in (
    "common", "governance", "primality", "condensed_duality", "hodge_defect",
    "cluster_motive", "thom_realization", "motzkin_jacobi", "categorical_response",
    "semisimple_lie", "search_integration", "publication", "closure",
))
HOSTILE_FILES = (
    "theory190-primality-hostile-controls.json", "theory190-condensed-duality-hostiles.json",
    "theory190-hodge-defect-hostiles.json", "theory190-cluster-motive-hostiles.json",
    "theory190-thom-hostile-controls.json", "theory190-motzkin-hostiles.json",
    "theory190-categorical-response-hostiles.json", "theory190-semisimple-lie-hostiles.json",
)
OUTPUTS = (RECON, SOURCE, HOSTILE, ATLAS, BENCHMARK, PROOF, INTEGRATED, PANEL)


def parse_fraction(value):
    return Fraction(value)


def matrix_product(left, right):
    return [[sum(left[i][k] * right[k][j] for k in range(len(right)))
             for j in range(len(right[0]))] for i in range(len(left))]


def independent_path_moment(n):
    state = {0: 1}
    for _ in range(n):
        nxt = {}
        for height, weight in state.items():
            nxt[height] = nxt.get(height, 0) + 2 * (height + 1) * weight
            nxt[height + 1] = nxt.get(height + 1, 0) + weight
            if height:
                nxt[height - 1] = nxt.get(height - 1, 0) + height * (height + 1) * weight
        state = nxt
    return state.get(0, 0)


def close_rules(initial, rules):
    known = set(initial)
    rounds = []
    while True:
        added = sorted({row["output"] for row in rules if set(row["inputs"]) <= known and row["output"] not in known})
        if not added:
            break
        known.update(added)
        rounds.append({"round": len(rounds) + 1, "added": added})
    return sorted(known), rounds


def reconstruct_mathematics():
    defect = load("theory190-binomial-defect-stream.json")
    prime_mismatches = factor_mismatches = 0
    for n in range(2, 513):
        first = next((k for k in range(1, n) if math.comb(n, k) % n), None)
        prime_mismatches += (first is None) != is_prime(n)
        if not is_prime(n):
            factor_mismatches += first != least_prime_divisor(n)
    prime_checks = {
        "independent_range_2_512": prime_mismatches == 0,
        "least_factor_range_2_512": factor_mismatches == 0,
        "stored_255_rows": len(defect["rows"]) == 255,
        "stored_slots": defect["materialized_slots"] == sum(range(1, 256)),
    }

    lca = load("theory190-lca-duality-clients.json")
    exactness = load("theory190-finite-character-exactness.json")
    finite_recomputed = all(
        row["kernel_size"] == math.gcd(row["order"], row["multiplier"]) and
        row["image_size"] == row["order"] // math.gcd(row["order"], row["multiplier"]) and
        row["dual_kernel_size"] == row["cokernel_size"] and
        row["dual_cokernel_size"] == row["kernel_size"]
        for row in exactness["maps"]
    )
    condensed_checks = {
        "all_LCA": all(row["locally_compact"] for row in lca["clients"]),
        "bidual_type_returns": all(row["type"] == row["bidual"]["type"] for row in lca["clients"]),
        "finite_exactness_recomputed": finite_recomputed,
    }

    words = load("theory190-associator-word-series.json")
    expected_words = ["".join(bits) for n in range(6) for bits in itertools.product("01", repeat=n)]
    stored = {row["word"]: row for row in words["coefficients"]}
    formula_matches = True
    for word in expected_words:
        trailing = len(word) - len(word.rstrip("1"))
        expected = []
        for m in range(trailing + 1):
            prefix = word[:-m] if m else word
            coefficient = "1" if prefix == "" else ("b[" + prefix[1:] + "]" if prefix.startswith("1") else None)
            if coefficient is not None:
                expected.append({
                    "B_coefficient": coefficient, "tau_power": m,
                    "rational": str(Fraction(1, math.factorial(m + 1))), "removed_suffix": "1" * m,
                })
        formula_matches &= stored[word]["terms"] == expected
    local = load("theory190-local-monodromy-factor.json")
    inverse_checks = []
    for client in local["matrix_clients"]:
        matrix = [[parse_fraction(x) for x in row] for row in client["matrix"]]
        inverse = [[parse_fraction(x) for x in row] for row in client["inverse"]]
        size = client["size"]
        inverse_checks.append(matrix_product(matrix, inverse) == [[Fraction(i == j) for j in range(size)] for i in range(size)])
    square = load("theory190-filtered-comparison-square.json")
    hodge_checks = {
        "sixty_three_words": len(stored) == 63 and set(stored) == set(expected_words),
        "convolution_recomputed": formula_matches,
        "all_local_inverses": all(inverse_checks),
        "graded_filtered_separated": square["square"]["commutes_on_associated_graded"] and not square["square"]["commutes_filtered"],
    }

    strata = load("theory190-cluster-stratification-recursion.json")
    tate = load("theory190-split-tate-motive-shadow.json")
    cluster_checks = {
        "rank_descent_profiles": all(row["shift_profile"] == [math.comb(row["rank"], k) for k in range(row["rank"] + 1)] for row in strata["clients"]),
        "binary_node_counts": all(row["nodes"] == 2 ** (row["rank"] + 1) - 1 and row["leaves"] == 2 ** row["rank"] for row in strata["clients"]),
        "Tate_profiles": all(row["tate_multiplicities"] == [math.comb(row["rank"], k) for k in range(row["rank"] + 1)] for row in tate["clients"]),
        "scope_stays_synthetic": "synthetic" in strata["scope"],
    }

    power = load("theory190-power-operation-binomial-shadow.json")
    obstruction = load("theory190-hz4-obstruction-certificate.json")
    thom_checks = {
        "binomial_residues_recomputed": all(row["binomial_mod_n"] == math.comb(row["n"], 2) % row["n"] for row in power["modular_rows"]),
        "parity_formula": all(row["expected"] == (0 if row["n"] % 2 else row["n"] // 2) for row in power["modular_rows"]),
        "HZ4_obstruction_constructed": obstruction["constructed"],
        "same_class_two_routes": obstruction["same_class"],
    }

    moments = load("theory190-weighted-motzkin-moments.json")
    fraction = load("theory190-jfraction-reconstruction.json")
    hankel = load("theory190-hankel-total-positivity.json")
    independent_moments = [independent_path_moment(n) for n in range(11)]
    motzkin_checks = {
        "independent_factorial_moments": independent_moments == [math.factorial(n + 1) for n in range(11)],
        "stored_path_agrees": independent_moments == [row["moment"] for row in moments["moments"]],
        "three_way_agreement": fraction["path_moments"] == fraction["jacobi_power_moments"] == fraction["continued_fraction_coefficients"],
        "all_251_minors_positive": hankel["minor_count"] == 251 and all(row["determinant"] > 0 for row in hankel["minors"]),
    }

    k7 = load("theory190-k7-ainfinity-interface.json")
    response = load("theory190-filtered-work2-effectivity.json")
    categorical_checks = {
        "K7_profile": k7["profile"] == [132, 330, 300, 120, 20, 1],
        "twenty_unique_facets": len(k7["facets"]) == len({(row["inner_arity"], row["slot"]) for row in k7["facets"]}) == 20,
        "one_boundary_generator": k7["boundary_betti"]["4"] == 1,
        "one_hundred_twenty_eight_words": len(k7["Kummer_words"]) == 128,
        "three_effectivity_questions": len(response["tests"]) == 3 and response["tests"][0]["Hodge"] and not response["tests"][2]["Hodge"],
    }

    group = load("theory190-sl2z-generator-clients.json")
    covolume = load("theory190-hyperbolic-covolume.json")
    orbifold = load("theory190-modular-orbifold-cell.json")
    lie_checks = {
        "modular_relations": group["S2"] == group["ST3"] == group["minus_identity"],
        "generator_determinants": group["det_S"] == group["det_T"] == 1,
        "area_pi_over_three": abs(covolume["numeric"] - math.pi / 3) < 1e-12,
        "cusp_tail_one_over_Y": all(abs(row["tail_area"] - 1 / row["height"]) < 1e-12 for row in covolume["truncations"]),
        "orbifold_euler": abs(orbifold["orbifold_euler"] + Fraction(1, 6)) < 1e-12,
    }

    foundry = load("theory190-paired-foundry.json")
    recursive = load("theory190-recursive-search.json")
    fixed, rounds = close_rules(recursive["initial"], recursive["rules"])
    search_checks = {
        "eight_foundry_pairs": len(foundry["pairs"]) == 8,
        "all_foundry_pairs_separated": all(row["separated"] for row in foundry["pairs"]),
        "recursive_rounds_recomputed": rounds == recursive["rounds"],
        "recursive_fixed_point_recomputed": fixed == recursive["fixed_point"],
        "zero_search_promotions": recursive["automatic_promotions"] == 0,
    }

    components = {
        "primality": prime_checks, "condensed-duality": condensed_checks, "Hodge-defect": hodge_checks,
        "cluster-motive": cluster_checks, "Thom-realization": thom_checks, "Motzkin-Jacobi": motzkin_checks,
        "categorical-response": categorical_checks, "semisimple-Lie": lie_checks, "reflective-search": search_checks,
    }
    checks = {f"{name}_green": all(values.values()) for name, values in components.items()}
    return seal({
        "schema": "Theory190-independent-reconstruction-v1", "components": components,
        "checks": checks, "passed": sum(checks.values()), "failures": sum(not value for value in checks.values()),
    })


def build():
    recon = reconstruct_mathematics()

    sources = load("theory190-source-ledger.json")
    authority = load("theory190-authority-contract.json")
    source_checks = {
        "five_versioned_papers": len(sources["papers"]) == 5 and all("v1" in row["arxiv"] for row in sources["papers"]),
        "five_roles": len({row["role"] for row in sources["papers"]}) == 5,
        "eight_authorities": len(authority["levels"]) == 8,
        "nine_packet_fields": len(authority["packet_fields"]) == 9,
        "ten_nonclaims": len(sources["not_claimed"]) == 10,
        "zero_promotions": authority["automatic_promotions"] == 0,
    }
    source = seal({
        "schema": "Theory190-closure-source-scope-audit-v1", "papers": sources["papers"],
        "checks": source_checks, "passed": sum(source_checks.values()),
        "failures": sum(not value for value in source_checks.values()),
    })

    hostile_rows = []
    for name in HOSTILE_FILES:
        data = load(name)
        controls = data["controls"]
        hostile_rows.append({
            "path": name, "digest": data["digest"], "controls": len(controls),
            "all_rejected": all(row.get("rejected") is True for row in controls),
        })
    hostile_checks = {
        "eight_families": len(hostile_rows) == 8,
        "all_controls_present": all(row["controls"] >= 5 for row in hostile_rows),
        "all_rejected": all(row["all_rejected"] for row in hostile_rows),
    }
    hostile = seal({
        "schema": "Theory190-closure-hostile-controls-v1", "families": hostile_rows,
        "checks": hostile_checks, "passed": sum(hostile_checks.values()),
        "failures": sum(not value for value in hostile_checks.values()),
    })

    grammar = reconstruct_grammar("atlas-deltas/theory190/grammar-manifest.json")
    atlas_data = fast_materialize("atlas-deltas/theory190/atlas/manifest.json")
    publication = load("theory190-publication-panel.json")
    atlas_checks = {
        "grammar_digest": digest_value(grammar) == publication["grammar"]["target_digest"],
        "grammar_length": len(grammar) == publication["grammar"]["target"],
        "atlas_digest": digest_value(atlas_data) == publication["atlas"]["target_digest"],
        "atlas_counts": all(len(atlas_data[key]) == value for key, value in publication["atlas"]["target_counts"].items()),
        "five_collections": all(key in atlas_data for key in ("nodes", "edges", "higher_cells", "proof_routes", "residual_signatures")),
        "theory_node_present": any(row["id"] == "t190-theory" for row in atlas_data["nodes"]),
    }
    atlas = seal({
        "schema": "Theory190-atlas-grammar-validation-v1", "grammar_length": len(grammar),
        "atlas_counts": {key: len(atlas_data[key]) for key in ("nodes", "edges", "higher_cells", "proof_routes", "residual_signatures")},
        "checks": atlas_checks, "passed": sum(atlas_checks.values()),
        "failures": sum(not value for value in atlas_checks.values()),
    })

    matrix = load("theory190-benchmark-matrix.json")
    residuals = load("theory190-successor-residuals.json")
    benchmark_checks = {
        "six_benchmarks": len(matrix["rows"]) == 6,
        "zero_claimed_solved": matrix["solved_count"] == 0 and all(not row["solved"] for row in matrix["rows"]),
        "eight_successor_requests": len(residuals["requests"]) == 8,
        "all_advances_named": all(row["advance"] for row in matrix["rows"]),
        "all_residuals_named": all(row["residual"] for row in matrix["rows"]),
        "four_core_global_fronts": {row["benchmark"] for row in matrix["rows"]} >= {"classic Hodge", "categorical Kahler", "discrete-Lie", "condensed-perfectoid"},
    }
    benchmark = seal({
        "schema": "Theory190-closure-benchmark-residuals-v1", "benchmarks": matrix["rows"],
        "successors": residuals["requests"], "checks": benchmark_checks,
        "passed": sum(benchmark_checks.values()), "failures": sum(not value for value in benchmark_checks.values()),
    })

    panel_rows = [load(name) for name in PHASE_PANELS]
    proof_data = load("theory190-proof-ledger.json")
    work_files = [ROOT / f"work-{work}.md" for work in range(14889, 15209)]
    evidence_files = []
    evidence_panel_match = []
    for path in work_files:
        if not path.exists():
            continue
        hits = re.findall(r"\((evidence/[^)]+\.json)\)", path.read_text())
        if hits:
            evidence = ROOT / hits[-1]
            evidence_files.append(evidence)
            if evidence.exists():
                row = load(str(evidence.relative_to(ROOT)))
                evidence_panel_match.append(row.get("panel_digest") == load(row["panel"])["digest"])
    subjects = subprocess.check_output(["git", "log", "--format=%s"], cwd=ROOT, text=True).splitlines()
    expected_subjects = [f"Work {work}" for work in range(15200, 14888, -1)]
    start = subjects.index("Work 15200") if "Work 15200" in subjects else -1
    committed = subjects[start:start + 312] if start >= 0 else []
    proof_checks = {
        "claims_320": len(proof_data["claims"]) == 320,
        "twelve_phases": len({row["phase"] for row in proof_data["claims"]}) == 12,
        "all_320_work_files": sum(path.exists() for path in work_files) == 320,
        "all_320_evidence_addresses": len(evidence_files) == 320,
        "all_evidence_present": len(evidence_files) == 320 and all(path.exists() for path in evidence_files),
        "evidence_panel_digests_match": len(evidence_panel_match) == 320 and all(evidence_panel_match),
        "committed_preclosure_312": committed == expected_subjects,
        "eleven_phase_panels": len(panel_rows) == 11,
        "phase_panels_green": all(row["failures"] == 0 for row in panel_rows),
        "phase_panel_digests_valid": all(valid_digest(row) for row in panel_rows),
        "thirteen_scripts": len(SCRIPTS) == 13 and all((ROOT / path).exists() for path in SCRIPTS),
        "publication_present": (ROOT / "theory190.md").exists() and (ROOT / "atlas-deltas/theory190/atlas/manifest.json").exists(),
    }
    proof = seal({
        "schema": "Theory190-closure-proof-ledger-preflight-v1", "committed_prefix": [14889, 15200],
        "closure_commit_range": [15201, 15208],
        "scripts": [{"path": path, "digest": file_digest(path)} for path in SCRIPTS],
        "checks": proof_checks, "passed": sum(proof_checks.values()),
        "failures": sum(not value for value in proof_checks.values()),
    })

    theorem = load("theory190-integrated-theorem.json")
    negative = load("theory190-integration-negative-ledger.json")
    library = load("theory190-adapter-library.json")
    integrated_checks = {
        "eight_clients": theorem["client_count"] == len(theorem["clients"]) == 8,
        "library_bijection": set(theorem["clients"]) == {row["id"] for row in library["adapters"]},
        "carriers_distinct": not theorem["cross_object_identification"] and not library["mathematical_objects_identified"],
        "eight_negatives": negative["rejected_count"] == 8,
        "eight_successors": len(residuals["requests"]) == 8,
        "zero_auto": library["automatic_promotions"] == 0,
    }
    integrated = seal({
        "schema": "Theory190-closure-integrated-theorem-v1", "name": theorem["name"],
        "hypotheses": theorem["hypotheses"], "conclusion": theorem["conclusion"], "clients": theorem["clients"],
        "checks": integrated_checks, "passed": sum(integrated_checks.values()),
        "failures": sum(not value for value in integrated_checks.values()),
    })

    components = (recon, source, hostile, atlas, benchmark, proof, integrated)
    checks = {
        "reconstruction_green": recon["failures"] == 0,
        "source_green": source["failures"] == 0,
        "hostiles_green": hostile["failures"] == 0,
        "atlas_green": atlas["failures"] == 0,
        "benchmarks_green": benchmark["failures"] == 0,
        "proof_green": proof["failures"] == 0,
        "integrated_green": integrated["failures"] == 0,
        "all_component_digests": all(valid_digest(component) for component in components),
        "three_hundred_twenty_claims": len(proof_data["claims"]) == 320,
        "twelve_phases": len({row["phase"] for row in proof_data["claims"]}) == 12,
        "zero_replays": all(row.get("historical_work_replays", 0) == 0 for row in panel_rows),
        "zero_promotions": all(row.get("automatic_promotions", 0) == 0 for row in panel_rows),
    }
    panel = finalize_panel({
        "schema": "Theory190-actual-closure-panel-v1", "theory": 190,
        "claim_range": [313, 320], "work_range": [15201, 15208],
        "component_digests": {component["schema"]: component["digest"] for component in components},
        "historical_work_replays": 0, "automatic_promotions": 0,
        "conclusion": "Theory190 closes exact two-sided primality verification, locally compact duality clients, filtered Hodge defect, recursive cluster motive shadows, native E2-Thom obstruction, Motzkin-Jacobi reconstruction, K7 response comparison, a rank-one semisimple lattice, and guarded common search at their stated scopes.",
    }, checks)
    return recon, source, hostile, atlas, benchmark, proof, integrated, panel


def write_outputs(values):
    for path, value in zip(OUTPUTS, values, strict=True):
        write_json(path, value)
    write_claims(rows=ROWS, start_claim=313, phase="independent-closure", panel_path=PANEL, panel=values[-1])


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
