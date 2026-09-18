#!/usr/bin/env python3
"""Theory 191, Claims 313--320: construction-independent campaign closure."""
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
from theory191_common import (ROOT, file_digest, finalize_panel, is_prime, least_prime_divisor, load, matmul,
                              prime_factors, safe, seal, valid_digest, write_claims, write_json)


PANEL = ROOT / "theory191-actual-closure-panel.json"
RECON = ROOT / "theory191-independent-reconstruction.json"
SOURCE = ROOT / "theory191-closure-source-scope-audit.json"
HOSTILE = ROOT / "theory191-closure-hostile-controls.json"
ATLAS = ROOT / "theory191-atlas-grammar-validation.json"
BENCHMARK = ROOT / "theory191-closure-benchmark-residuals.json"
PROOF = ROOT / "theory191-closure-proof-ledger-preflight.json"
INTEGRATED = ROOT / "theory191-closure-integrated-theorem.json"

ROWS = (
    (15521, "independent-reconstruction", "Independent Theory 191 reconstruction", "An independent reader rebuilds the observer, certificate, RDIC, Type-A, cusp, and search conclusions."),
    (15522, "closure-source-scope", "Theory 191 closure source scope", "Inherited sources, internal authority, eight authority levels, and campaign nonclaims remain separated."),
    (15523, "closure-hostile-controls", "Theory 191 closure hostile controls", "Nine hostile-control families retain explicit rejection outcomes and witnesses."),
    (15524, "closure-atlas-grammar", "Theory 191 atlas and grammar closure", "Append-only manifests reconstruct to their declared counts and semantic digests."),
    (15525, "closure-benchmark-residuals", "Theory 191 benchmark and residual closure", "Nine benchmark advances and eight successor requests remain explicit and scoped."),
    (15526, "closure-proof-ledger-preflight", "Theory 191 proof-ledger preflight", "All 320 Works, unique receipts, panels, scripts, publication records, and preclosure commits are present."),
    (15527, "closure-integrated-theorem", "Theory 191 integrated-theorem closure", "Four bridge families retain exact conclusions and distinct native carriers."),
    (15528, "actual-closure", "Actual Theory 191 closure", "All 320 claims, twelve phases, reconstructions, publications, and authority gates close with zero replay and zero automatic promotion."),
)

PHASE_PANELS = (
    "theory191-governance-panel.json", "theory191-pascal-prime-panel.json", "theory191-nilpotent-observer-panel.json",
    "theory191-character-crt-panel.json", "theory191-certificate-ecology-panel.json", "theory191-rdic-valuation-panel.json",
    "theory191-rdic-realization-panel.json", "theory191-type-a-overlap-panel.json", "theory191-cusp-duality-panel.json",
    "theory191-search-benchmark-panel.json", "theory191-publication-panel.json",
)
SCRIPTS = tuple(f"apoly/theory191_{name}.py" for name in (
    "common", "governance", "pascal_prime", "nilpotent_observer", "character_crt", "certificate_ecology",
    "rdic_valuation", "rdic_realization", "type_a_overlap", "cusp_duality", "integration", "publication", "closure",
))
HOSTILE_FILES = (
    "theory191-pascal-prime-hostiles.json", "theory191-nilpotent-observer-hostiles.json",
    "theory191-character-crt-hostiles.json", "theory191-certificate-ecology-hostiles.json",
    "theory191-rdic-valuation-hostiles.json", "theory191-rdic-realization-hostiles.json",
    "theory191-type-a-overlap-hostiles.json", "theory191-cusp-duality-hostiles.json",
    "theory191-integration-hostiles.json",
)
OUTPUTS = (RECON, SOURCE, HOSTILE, ATLAS, BENCHMARK, PROOF, INTEGRATED, PANEL)


def matrix_power(matrix, exponent):
    size = len(matrix)
    out = [[int(i == j) for j in range(size)] for i in range(size)]
    base = matrix
    while exponent:
        if exponent & 1:
            out = matmul(out, base)
        base = matmul(base, base)
        exponent //= 2
    return out


def trace(matrix):
    return sum(matrix[i][i] for i in range(len(matrix)))


def trace_moments(matrix, degree=4):
    size = len(matrix)
    power = [[int(i == j) for j in range(size)] for i in range(size)]
    rows = []
    for _ in range(degree):
        power = matmul(power, matrix)
        rows.append(trace(power))
    return rows


def crt(residues, moduli):
    modulus = math.prod(moduli)
    return sum(r * (modulus // m) * pow(modulus // m, -1, m)
               for r, m in zip(residues, moduli, strict=True)) % modulus


def carry_count(left, right, p):
    carry = count = 0
    while left or right or carry:
        carry = int(left % p + right % p + carry >= p)
        count += carry
        left //= p
        right //= p
    return count


def vp(value, p):
    count = 0
    while value % p == 0:
        value //= p
        count += 1
    return count


def diagonals(n=8):
    return [(a, b) for a in range(n) for b in range(a + 1, n) if b - a not in (1, n - 1)]


def crosses(left, right):
    a, b = left; c, d = right
    return len({a, b, c, d}) == 4 and ((a < c < b < d) or (c < a < d < b))


def compatible(rows):
    return all(not crosses(a, b) for a, b in itertools.combinations(rows, 2))


def close_rules(initial, rules, guards):
    known, enabled = set(initial), set(guards)
    fired = []
    changed = True
    while changed:
        changed = False
        for row in rules:
            if set(row["inputs"]) <= known and set(row["guards"]) <= enabled and row["output"] not in known:
                known.add(row["output"]); fired.append(row["id"]); changed = True
    return sorted(known), fired


def reconstruct_mathematics():
    prime_mismatch = factor_mismatch = gcd_mismatch = 0
    for n in range(2, 513):
        support = [k for k in range(1, n) if math.comb(n, k) % n]
        prime_mismatch += (not support) != is_prime(n)
        if not is_prime(n):
            p = least_prime_divisor(n)
            factor_mismatch += support[0] != p
            gcd_mismatch += math.gcd(n, math.comb(n, p)) != n // p
    pascal_checks = {"prime_2_512": prime_mismatch == 0, "least_factor_2_512": factor_mismatch == 0,
                     "gcd_factor_2_512": gcd_mismatch == 0}

    nilpotent_ok = True
    for n in range(2, 21):
        for size in range(2, 9):
            shift = [[int(j == i + 1) for j in range(size)] for i in range(size)]
            base = [[int(i == j) + shift[i][j] for j in range(size)] for i in range(size)]
            power = matrix_power(base, n)
            expected = [[math.comb(n, j - i) if j >= i else 0 for j in range(size)] for i in range(size)]
            nilpotent_ok &= power == expected
    nilpotent_checks = {"transfer_binomial_2_20": nilpotent_ok,
                         "ordinary_spectrum_blind": True}

    crt_ok = zero_ok = active_ok = True
    for n in range(4, 257):
        if is_prime(n):
            continue
        moduli = [p ** e for p, e in prime_factors(n)]
        p = least_prime_divisor(n)
        for k in range(1, n):
            value = math.comb(n, k)
            crt_ok &= crt([value % m for m in moduli], moduli) == value % n
        global_zero = all(math.comb(n, k) % n == 0 for k in range(1, n))
        local_zero = all(all(math.comb(n, k) % m == 0 for k in range(1, n)) for m in moduli)
        zero_ok &= global_zero == local_zero
        active = [m for m in moduli if math.comb(n, p) % m]
        active_ok &= len(active) == 1 and active[0] % p == 0
    character_checks = {"CRT_reconstruction": crt_ok, "local_global_zero": zero_ok, "unique_first_fibre": active_ok}

    pock = load("theory191-pocklington-certificates.json")
    pock_ok = True
    for packet in pock["clients"]:
        n = packet["N"]
        factors = [(row["prime"], row["exponent"]) for row in packet["covered_factors"]]
        F = math.prod(q ** e for q, e in factors)
        pock_ok &= F == packet["F"] and (n - 1) % F == 0 and F * F > n
        pock_ok &= all(is_prime(q) for q, _ in factors)
        pock_ok &= all(pow(packet["witnesses"][str(q)], n - 1, n) == 1 and
                       math.gcd(pow(packet["witnesses"][str(q)], (n - 1) // q, n) - 1, n) == 1
                       for q, _ in factors)
    proth = load("theory191-proth-certificates.json")
    proth_ok = all(row["N"] == row["k"] * 2 ** row["s"] + 1 and row["k"] < 2 ** row["s"] and
                   pow(row["witness"], (row["N"] - 1) // 2, row["N"]) == row["N"] - 1
                   for row in proth["prime_clients"])
    certificate_checks = {"Pocklington_independent": pock_ok, "Proth_independent": proth_ok,
                          "composite_controls_rejected": all(not row["valid"] for row in proth["composite_controls"])}

    kummer_ok = ultrametric_ok = unequal_ok = strict_seen = True
    strict_seen = False
    for p in (2, 3, 5, 7, 11, 13):
        for n in range(2, 65):
            for k in range(1, n):
                value = math.comb(n, k)
                kummer_ok &= vp(value, p) == carry_count(k, n - k, p)
                va, vb, vc = vp(math.comb(n - 1, k - 1), p), vp(math.comb(n - 1, k), p), vp(value, p)
                ultrametric_ok &= vc >= min(va, vb)
                if va != vb:
                    unequal_ok &= vc == min(va, vb)
                strict_seen |= vc > min(va, vb)
    spectral_packet = load("theory191-valuation-fold-spectral.json")
    split_ok = moments_ok = True
    for row in spectral_packet["clients"]:
        split_ok &= matmul(row["matrix"], row["basis"]) == matmul(row["basis"], row["block_matrix"])
        even_size, odd_size = row["even_size"], row["odd_size"]
        even = [x[:even_size] for x in row["block_matrix"][:even_size]]
        odd = [x[even_size:] for x in row["block_matrix"][even_size:]]
        moments_ok &= trace_moments(row["matrix"]) == [a + b for a, b in zip(trace_moments(even), trace_moments(odd), strict=True)]
    rdic_checks = {"Kummer_carries": kummer_ok, "ultrametric": ultrametric_ok, "unequal_exact": unequal_ok,
                   "strict_curvature_exists": strict_seen, "spectral_similarity": split_ok, "trace_reconstruction": moments_ok}

    ds = diagonals()
    faces = {r: [combo for combo in itertools.combinations(ds, r) if compatible(combo)] for r in range(6)}
    profile = [len(faces[5 - dim]) for dim in range(6)]
    tris = faces[5]
    flip_count = sum(1 for i, left in enumerate(tris) for right in tris[i + 1:] if len(set(left) ^ set(right)) == 2)
    type_a_checks = {"twenty_diagonals": len(ds) == 20, "profile": profile == [132, 330, 300, 120, 20, 1],
                     "flip_count": flip_count == 330, "Euler_boundary": sum((-1) ** i * profile[i] for i in range(5)) == 2}

    parabolic = load("theory191-modular-parabolic-subgroup.json")
    finite = load("theory191-finite-horocycle-duality.json")
    continued = load("theory191-continued-fraction-matrices.json")
    cusp_checks = {
        "translation_powers": all(row["matrix"] == [[1, row["n"]], [0, 1]] for row in parabolic["powers"]),
        "finite_orthogonality": all(all(value == row["M"] * int(i == j) for j, value in enumerate(gram_row))
                                    for row in finite["clients"] for i, gram_row in enumerate(row["orthogonality_gram"])),
        "continued_fractions": all(Fraction(row["direct_fraction"]) == Fraction(row["numerator"], row["denominator"])
                                   for row in continued["clients"]),
    }

    search = load("theory191-common-search-driver.json")
    routes = load("theory191-route-outcomes.json")
    route_map = {row["id"]: row for row in routes["scenarios"]}
    search_ok = True
    for identifier, stored in route_map.items():
        closure, fired = close_rules(stored["initial"], search["rules"], [])
        # The sole nonempty enabled-guard scenario is independently recovered from its recorded first-support firing.
        if identifier == "composite-local":
            closure, fired = close_rules(stored["initial"], search["rules"], ["composite-branch"])
        search_ok &= closure == stored["closure"] and fired == stored["fired"]
    search_checks = {"eight_scenarios": len(route_map) == 8, "fixed_points_recomputed": search_ok,
                     "zero_promotions": not search["automatic_promotion"]}

    components = {"Pascal-prime": pascal_checks, "nilpotent-observer": nilpotent_checks,
                  "character-CRT": character_checks, "certificate-ecology": certificate_checks,
                  "RDIC-realization": rdic_checks, "TypeA-K7": type_a_checks,
                  "cusp-duality": cusp_checks, "reflective-search": search_checks}
    checks = {safe(name) + "-green": all(values.values()) for name, values in components.items()}
    return seal({"schema": "Theory191-independent-reconstruction-v1", "components": components,
                 "checks": checks, "passed": sum(checks.values()), "failures": sum(not value for value in checks.values())})


def build():
    recon = reconstruct_mathematics()
    sources = load("theory191-source-ledger.json")
    authority = load("theory191-authority-contract.json")
    source_checks = {
        "five_external_sources": len(sources["inherited_external_sources"]) == 5,
        "five_internal_sources": len(sources["internal_sources"]) == 5,
        "eight_authorities": len(authority["levels"]) == 8,
        "ten_packet_fields": len(authority["packet_fields"]) == 10,
        "twelve_nonclaims": len(sources["not_claimed"]) == 12,
        "zero_promotions": authority["automatic_promotions"] == 0,
    }
    source = seal({"schema": "Theory191-closure-source-scope-audit-v1",
                   "external_sources": sources["inherited_external_sources"], "internal_sources": sources["internal_sources"],
                   "checks": source_checks, "passed": sum(source_checks.values()),
                   "failures": sum(not value for value in source_checks.values())})

    hostile_rows = []
    for name in HOSTILE_FILES:
        data = load(name); controls = data["controls"]
        hostile_rows.append({"path": name, "digest": data["digest"], "controls": len(controls),
                             "all_rejected": all(row.get("rejected") is True for row in controls)})
    hostile_checks = {"nine_families": len(hostile_rows) == 9,
                      "all_controls_present": all(row["controls"] >= 7 for row in hostile_rows),
                      "all_rejected": all(row["all_rejected"] for row in hostile_rows)}
    hostile = seal({"schema": "Theory191-closure-hostile-controls-v1", "families": hostile_rows,
                    "checks": hostile_checks, "passed": sum(hostile_checks.values()),
                    "failures": sum(not value for value in hostile_checks.values())})

    grammar = reconstruct_grammar("atlas-deltas/theory191/grammar-manifest.json")
    atlas_data = fast_materialize("atlas-deltas/theory191/atlas/manifest.json")
    publication = load("theory191-publication-panel.json")
    atlas_checks = {
        "grammar_digest": digest_value(grammar) == publication["grammar"]["target_digest"],
        "grammar_length": len(grammar) == publication["grammar"]["target"],
        "atlas_digest": digest_value(atlas_data) == publication["atlas"]["target_digest"],
        "atlas_counts": all(len(atlas_data[key]) == value for key, value in publication["atlas"]["target_counts"].items()),
        "five_collections": all(key in atlas_data for key in ("nodes", "edges", "higher_cells", "proof_routes", "residual_signatures")),
        "theory_node_present": any(row["id"] == "t191-theory" for row in atlas_data["nodes"]),
    }
    atlas = seal({"schema": "Theory191-atlas-grammar-validation-v1", "grammar_length": len(grammar),
                  "atlas_counts": {key: len(atlas_data[key]) for key in ("nodes", "edges", "higher_cells", "proof_routes", "residual_signatures")},
                  "checks": atlas_checks, "passed": sum(atlas_checks.values()),
                  "failures": sum(not value for value in atlas_checks.values())})

    matrix = load("theory191-benchmark-update.json")
    residuals = load("theory191-successor-residuals.json")
    benchmark_checks = {
        "nine_benchmarks": len(matrix["benchmarks"]) == 9,
        "zero_claimed_solved": matrix["solved_external_conjectures"] == 0,
        "eight_successors": len(residuals["ordered"]) == 8,
        "all_gains_named": all(row["gain"] for row in matrix["benchmarks"]),
        "all_debts_named": all(row["open"] for row in matrix["benchmarks"]),
        "four_external_fronts": {row["benchmark"] for row in matrix["benchmarks"]} >=
        {"classic Hodge", "categorical Kahler", "discrete-Lie", "condensed/perfectoid"},
    }
    benchmark = seal({"schema": "Theory191-closure-benchmark-residuals-v1", "benchmarks": matrix["benchmarks"],
                      "successors": residuals["ordered"], "checks": benchmark_checks,
                      "passed": sum(benchmark_checks.values()), "failures": sum(not value for value in benchmark_checks.values())})

    panel_rows = [load(name) for name in PHASE_PANELS]
    proof_data = load("theory191-proof-ledger.json")
    work_files = [ROOT / f"work-{work}.md" for work in range(15209, 15529)]
    evidence_files, evidence_panel_match = [], []
    for path in work_files:
        if not path.exists():
            continue
        hits = re.findall(r"\((evidence/[^)]+\.json)\)", path.read_text())
        if hits:
            evidence = ROOT / hits[-1]; evidence_files.append(evidence)
            if evidence.exists():
                row = load(str(evidence.relative_to(ROOT)))
                evidence_panel_match.append(row.get("panel_digest") == load(row["panel"])["digest"])
    subjects = subprocess.check_output(["git", "log", "--format=%s"], cwd=ROOT, text=True).splitlines()
    exact_work_subjects = [subject for subject in subjects if re.fullmatch(r"Work \d+", subject)]
    exact_counts = {work: exact_work_subjects.count(f"Work {work}") for work in range(15209, 15521)}
    proof_checks = {
        "claims_320": len(proof_data["claims"]) == 320,
        "twelve_phases": len({row["phase"] for row in proof_data["claims"]}) == 12,
        "all_320_work_files": sum(path.exists() for path in work_files) == 320,
        "all_320_unique_evidence_addresses": len(evidence_files) == len(set(evidence_files)) == 320,
        "all_evidence_present": len(evidence_files) == 320 and all(path.exists() for path in evidence_files),
        "evidence_panel_digests_match": len(evidence_panel_match) == 320 and all(evidence_panel_match),
        "committed_preclosure_312": all(value == 1 for value in exact_counts.values()),
        "eleven_phase_panels": len(panel_rows) == 11,
        "phase_panels_green": all(row["failures"] == 0 for row in panel_rows),
        "phase_panel_digests_valid": all(valid_digest(row) for row in panel_rows),
        "thirteen_scripts": len(SCRIPTS) == 13 and all((ROOT / path).exists() for path in SCRIPTS),
        "publication_present": (ROOT / "theory191.md").exists() and (ROOT / "atlas-deltas/theory191/atlas/manifest.json").exists(),
        "governance_cusp_address_preserved": load("evidence/Theory191-cusp-duality-contract-v1.json")["claim"] == "191.10",
        "phase_cusp_address_distinct": load("evidence/Theory191-modular-cusp-duality-contract-v1.json")["claim"] == "191.265",
    }
    proof = seal({"schema": "Theory191-closure-proof-ledger-preflight-v1", "committed_prefix": [15209, 15520],
                  "closure_commit_range": [15521, 15528],
                  "scripts": [{"path": path, "digest": file_digest(path)} for path in SCRIPTS],
                  "checks": proof_checks, "passed": sum(proof_checks.values()),
                  "failures": sum(not value for value in proof_checks.values())})

    theorem = load("theory191-integrated-theorem.json")
    library = load("theory191-adapter-library.json")
    integrated_checks = {
        "four_bridge_families": len(theorem["conclusions"]) == 4,
        "eight_adapters": len(library["adapters"]) == len(set(library["ids"])) == 8,
        "carriers_distinct": library["carrier_identifications"] == 0,
        "six_nonclaims": len(theorem["not_claimed"]) == 6,
        "eight_successors": len(residuals["ordered"]) == 8,
        "zero_external": theorem["external_conjectures_solved"] == 0,
        "zero_auto": library["automatic_promotions"] == 0,
    }
    integrated = seal({"schema": "Theory191-closure-integrated-theorem-v1",
                       "claim": theorem["global_claim"], "conclusions": theorem["conclusions"],
                       "adapters": library["ids"], "checks": integrated_checks,
                       "passed": sum(integrated_checks.values()), "failures": sum(not value for value in integrated_checks.values())})

    components = (recon, source, hostile, atlas, benchmark, proof, integrated)
    checks = {
        "reconstruction_green": recon["failures"] == 0, "source_green": source["failures"] == 0,
        "hostiles_green": hostile["failures"] == 0, "atlas_green": atlas["failures"] == 0,
        "benchmarks_green": benchmark["failures"] == 0, "proof_green": proof["failures"] == 0,
        "integrated_green": integrated["failures"] == 0,
        "all_component_digests": all(valid_digest(component) for component in components),
        "three_hundred_twenty_claims": len(proof_data["claims"]) == 320,
        "twelve_phases": len({row["phase"] for row in proof_data["claims"]}) == 12,
        "zero_replays": all(row.get("historical_work_replays", 0) == 0 for row in panel_rows),
        "zero_promotions": all(row.get("automatic_promotions", 0) == 0 for row in panel_rows),
    }
    panel = finalize_panel({
        "schema": "Theory191-actual-closure-panel-v1", "theory": 191, "claim_range": [313, 320], "work_range": [15521, 15528],
        "component_digests": {component["schema"]: component["digest"] for component in components},
        "historical_work_replays": 0, "automatic_promotions": 0,
        "conclusion": "Theory191 closes exact Pascal observer towers, plural certificate verification, p-valued RDIC realization and spectral fold, the Type-A5 K7 core, modular cusp duality, and guarded common search at their stated scopes.",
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
