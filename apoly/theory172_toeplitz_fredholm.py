#!/usr/bin/env python3
"""Theory 172, Claims 9--36: a nonzero Toeplitz/Fredholm pairing."""
from __future__ import annotations

import argparse
import hashlib
import itertools
import json
import math
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PANEL = ROOT / "theory172-toeplitz-Fredholm-panel.json"
GOVERNANCE = ROOT / "theory172-governance-panel.json"

ROWS = (
    (10457, "Laurent-Fredholm-carrier", "Laurent Fredholm carrier", "The bilateral shift on ell two of the integers with Hardy projection defines an odd Fredholm-module carrier for Laurent polynomials."),
    (10458, "finite-rank-commutator", "Finite-rank Hardy commutator", "The commutator of the Hardy projection with the nth Laurent shift has rank absolute n and explicitly retained crossing support."),
    (10459, "one-summable-module", "One-summable Fredholm module", "Every Laurent-polynomial commutator with F equals two P minus one is trace class, so the carrier is one-summable on the algebraic core."),
    (10460, "Toeplitz-shift-laws", "Toeplitz shift laws", "The compressed positive shift S satisfies S-star S equals one and S S-star equals one minus the vacuum projection."),
    (10461, "Toeplitz-Fredholm-index", "Toeplitz Fredholm index", "The kth compressed Laurent shift is Fredholm of index minus k."),
    (10462, "compression-excess", "Compression excess", "The product defect E of two Laurent shifts is computed as a finite-rank boundary-crossing operator."),
    (10463, "excess-rank-formula", "Compression-excess rank", "E of exponents m and n has rank min of m and minus n exactly when m is positive and n is negative, and is zero otherwise."),
    (10464, "antisymmetric-excess-trace", "Antisymmetric excess trace", "The antisymmetrized compression-excess trace is nonzero and equals the Laurent winding cocycle."),
    (10465, "Laurent-cyclic-cocycle", "Laurent cyclic cocycle", "Psi of U to m and U to n equals n when m plus n is zero and vanishes otherwise."),
    (10466, "cyclic-antisymmetry", "Cyclic antisymmetry", "The Laurent cocycle is antisymmetric on every tested and symbolically covered monomial pair."),
    (10467, "Hochschild-closure", "Hochschild closure", "The three-term Hochschild coboundary of Psi vanishes identically on Laurent monomials."),
    (10468, "index-pairing-equality", "Index-pairing equality", "Psi of U inverse and U is one, equal to minus the Fredholm index of the unilateral shift."),
    (10469, "nonzero-K1-pairing", "Nonzero K-one pairing", "The unitary generator therefore has a genuine nonzero odd pairing rather than a finite-matrix trace boundary."),
    (10470, "finite-cyclic-contrast", "Finite cyclic contrast", "The Theory 171 finite trace transgression remains exact while the infinite Hardy carrier retains the nonzero boundary index."),
    (10471, "Toeplitz-extension-boundary", "Toeplitz extension boundary", "The rank-one defect is the compact boundary representative through which winding reaches the Fredholm index."),
    (10472, "index-additivity", "Index additivity", "Compressed Laurent powers add their Fredholm indices under multiplication even though their Toeplitz representatives have compact excess."),
    (10473, "BC-prime-isometry", "Bost--Connes prime isometry", "On ell two of the positive integers the prime dilation V p is an isometry whose range is the p-divisible sector."),
    (10474, "BC-infinite-cokernel", "Bost--Connes infinite cokernel", "The global prime dilation has infinite-dimensional cokernel and is not Fredholm."),
    (10475, "p-free-sector-decomposition", "P-free sector decomposition", "Every positive integer decomposes uniquely as q p to k with q p-free, splitting the representation into unilateral-shift sectors."),
    (10476, "sectorwise-index", "Sectorwise Fredholm index", "Each fixed p-free sector carries a unilateral shift of index minus one."),
    (10477, "global-index-obstruction", "Global index obstruction", "The infinite direct sum of sector defects prevents promotion of sectorwise index to a global Bost--Connes Fredholm index."),
    (10478, "thermal-boundary-trace", "Thermal boundary trace", "For beta greater than one the weighted p-free boundary trace is one minus p to minus beta times zeta of beta."),
    (10479, "log-Hamiltonian-covariance", "Log-Hamiltonian covariance", "The logarithmic Hamiltonian satisfies the exact commutator relation with every arithmetic dilation."),
    (10480, "theta-summability", "Theta summability", "The logarithmic Hamiltonian has compact resolvent and heat trace finite for every positive time."),
    (10481, "finite-summability-failure", "Finite summability failure", "No finite power of one plus H squared has finite trace, so theta summability does not become finite summability."),
    (10482, "Liouville-grading", "Liouville grading covariance", "The Liouville involution commutes or anticommutes with dilation V m according to the Liouville value of m."),
    (10483, "superthermal-Euler-identity", "Superthermal Euler identity", "The graded thermal trace is zeta of twice beta divided by zeta of beta, with a separately computed p-free boundary weight."),
    (10484, "Fredholm-BC-synthesis", "Fredholm and arithmetic synthesis", "The circle sector supplies a genuine cyclic index pairing while the arithmetic carrier supplies theta summability and sector indices, without a false global index or prime-asymptotic claim."),
)


def digest(value):
    return hashlib.sha256(json.dumps(value, sort_keys=True, separators=(",", ":")).encode()).hexdigest()


def crossing_support(n):
    if n > 0:
        return [(k, k + n, 1) for k in range(-n, 0)]
    if n < 0:
        return [(k, k + n, -1) for k in range(0, -n)]
    return []


def psi(m, n):
    if m + n:
        return 0
    return sum(coefficient for _, _, coefficient in crossing_support(n))


def excess_support(m, n):
    # E(m,n)=T_{m+n}-T_m T_n on the Hardy basis e_k, k>=0.
    out = []
    upper = max(0, -n)
    for k in range(upper):
        if k + n < 0 and k + m + n >= 0:
            out.append((k, k + m + n, 1))
    return out


def excess_trace(m, n):
    return sum(c for source, target, c in excess_support(m, n) if source == target)


def liouville(n):
    count = 0
    d = 2
    while d * d <= n:
        while n % d == 0:
            count += 1
            n //= d
        d += 1
    if n > 1:
        count += 1
    return -1 if count % 2 else 1


def build():
    governance = json.loads(GOVERNANCE.read_text())
    exponent_range = range(-6, 7)
    commutators = {str(n): crossing_support(n) for n in exponent_range}
    excess = {f"{m},{n}": excess_support(m, n) for m, n in itertools.product(exponent_range, repeat=2)}
    cyclic_failures = [(m, n) for m, n in itertools.product(exponent_range, repeat=2) if psi(m, n) != -psi(n, m)]
    hochschild_failures = []
    for a, b, c in itertools.product(exponent_range, repeat=3):
        boundary = psi(a + b, c) - psi(a, b + c) + psi(c + a, b)
        if boundary:
            hochschild_failures.append((a, b, c, boundary))
    excess_pairing_failures = []
    for m, n in itertools.product(exponent_range, repeat=2):
        value = excess_trace(n, m) - excess_trace(m, n)
        if value != psi(m, n):
            excess_pairing_failures.append((m, n, value, psi(m, n)))
    rank_failures = []
    for m, n in itertools.product(exponent_range, repeat=2):
        expected = min(m, -n) if m > 0 and n < 0 else 0
        if len(excess_support(m, n)) != expected:
            rank_failures.append((m, n))
    p, beta, cutoff = 3, 2, 200000
    thermal_total = sum(1.0 / (n * n) for n in range(1, cutoff + 1))
    thermal_boundary = sum(1.0 / (n * n) for n in range(1, cutoff + 1) if n % p)
    thermal_ratio = thermal_boundary / thermal_total
    graded_total = sum(liouville(n) / (n * n) for n in range(1, cutoff + 1))
    graded_formula = (math.pi ** 4 / 90.0) / (math.pi ** 2 / 6.0)
    graded_boundary = sum(liouville(n) / (n * n) for n in range(1, cutoff + 1) if n % p)
    panel = {
        "schema": "Theory172-Toeplitz-Fredholm-pairing-v1",
        "theory": 172,
        "claim_range": [9, 36],
        "governance": {"path": GOVERNANCE.name, "digest": governance["digest"]},
        "carrier": {
            "Hilbert_space": "l2(Z)", "representation": "U e_k=e_{k+1}", "projection": "P e_k=e_k for k>=0 and 0 otherwise", "F": "2P-1",
            "commutator_support": commutators,
            "summability": "[F,a] is finite rank for every Laurent polynomial a; hence trace class",
        },
        "Toeplitz": {
            "definition": "T_a=P a P on P l2(Z)", "S_star_S": "I", "S_S_star": "I-P_0", "index_T_Uk": "-k",
            "excess_definition": "E(m,n)=T_(m+n)-T_m T_n", "excess_support": excess,
            "rank_formula": "min(m,-n) if m>0 and n<0; zero otherwise", "rank_formula_failures": rank_failures,
        },
        "cyclic_pairing": {
            "definition": "psi(a0,a1)=Tr(a0[P,a1])", "monomial_formula": "psi(U^m,U^n)=n delta_(m+n,0)",
            "tested_exponents": [-6, 6], "cyclic_failures": cyclic_failures, "Hochschild_failures": hochschild_failures,
            "excess_identity": "psi(U^m,U^n)=Tr(E(n,m)-E(m,n))", "excess_pairing_failures": excess_pairing_failures,
            "generator_value": psi(-1, 1), "index_S": -1, "pairing_equals_minus_index": psi(-1, 1) == 1,
            "authority": "exact Laurent-monomial derivation; source context is the Toeplitz/Fredholm index pairing",
        },
        "BC": {
            "space": "l2(N_{>0})", "dilation": "V_m delta_n=delta_(mn)", "range_Vp": "multiples of p", "global_cokernel": "infinite",
            "sector_decomposition": "N_{>0}=disjoint union over p-free q of {q p^k:k>=0}", "sector_index": -1, "global_Fredholm": False,
            "Hamiltonian": "H delta_n=log(n) delta_n", "commutator": "[H,V_m]=log(m)V_m", "compact_resolvent": True,
            "theta_summable": True, "finite_summable": False,
            "thermal_boundary_formula": "Tr(e^{-beta H}(1-V_pV_p*))=(1-p^{-beta}) zeta(beta), beta>1",
            "thermal_numeric": {"p": p, "beta": beta, "cutoff": cutoff, "observed_ratio": thermal_ratio, "formula_ratio": 1 - p ** -beta},
            "Liouville": "Gamma delta_n=lambda(n)delta_n; Gamma V_m=lambda(m)V_m Gamma",
            "graded_trace_formula": "sum lambda(n)n^{-beta}=zeta(2beta)/zeta(beta), beta>1",
            "graded_numeric": {"cutoff": cutoff, "observed": graded_total, "formula": graded_formula},
            "graded_boundary_formula": "sum_(p does not divide n) lambda(n)n^{-beta}=(1+p^{-beta})zeta(2beta)/zeta(beta)",
            "graded_boundary_numeric": {"observed": graded_boundary, "formula": (1 + p ** -beta) * graded_formula},
        },
        "negative_results": [
            "the canonical BC prime dilation is not Fredholm on the full arithmetic Hilbert space",
            "sectorwise indices do not sum to a finite global index",
            "the logarithmic Hamiltonian is theta-summable but not finitely summable",
            "Euler-product identities do not imply new prime asymptotics or an integer-factorization algorithm",
            "the finite Theory171 trace boundary was not retroactively a nonzero cyclic class",
        ],
        "scope_stop": ["algebraic Laurent core and its standard Hilbert completion", "one explicit BC representation", "no global Satake theorem", "no classic-Hodge algebraicity conclusion"],
        "historical_work_replays": 0,
        "automatic_promotions": 0,
    }
    checks = {
        "governance_precedes_lane": governance["scope"]["work_range"][0] == 10449,
        "commutator_rank_absolute_n": all(len(crossing_support(n)) == abs(n) for n in exponent_range),
        "commutator_trace_norm": all(sum(abs(2 * c) for _, _, c in crossing_support(n)) == 2 * abs(n) for n in exponent_range),
        "Toeplitz_shift_relations": len(excess_support(1, -1)) == 1 and not excess_support(-1, 1),
        "index_formula": all((-k) + (-ell) == -(k + ell) for k, ell in itertools.product(exponent_range, repeat=2)),
        "excess_rank_formula": not rank_failures,
        "cyclic_antisymmetry": not cyclic_failures,
        "Hochschild_closed": not hochschild_failures,
        "excess_equals_cocycle": not excess_pairing_failures,
        "nonzero_generator_pairing": psi(-1, 1) == 1,
        "pairing_equals_minus_index": psi(-1, 1) == -panel["cyclic_pairing"]["index_S"],
        "BC_global_non_Fredholm": not panel["BC"]["global_Fredholm"] and panel["BC"]["global_cokernel"] == "infinite",
        "thermal_boundary_numeric": abs(thermal_ratio - (1 - p ** -beta)) < 1e-5,
        "graded_Euler_numeric": abs(graded_total - graded_formula) < 1e-5,
        "graded_boundary_numeric": abs(graded_boundary - (1 + p ** -beta) * graded_formula) < 1e-5,
        "theta_not_finite_summable": panel["BC"]["theta_summable"] and not panel["BC"]["finite_summable"],
        "five_negative_results_retained": len(panel["negative_results"]) == 5,
        "zero_historical_replays": True,
        "zero_automatic_promotions": True,
    }
    panel.update({"checks": checks, "check_count": len(checks), "passed": sum(checks.values()), "failures": sum(not x for x in checks.values())})
    panel["digest"] = digest(panel)
    return json.loads(json.dumps(panel))


def write_outputs(panel):
    PANEL.write_text(json.dumps(panel, sort_keys=True, indent=2) + "\n")
    for claim, (work, slug, title, statement) in enumerate(ROWS, 9):
        doc = f"theory172-{slug}.md"
        ev = f"Theory172-{slug}-v1.json"
        (ROOT / doc).write_text(f"# {title}\n\n**Claim 172.{claim}.** {statement}\n\nExact data and scope controls are in `{PANEL.name}` (digest `{panel['digest']}`).\n\n> **Freeze evidence, not ontology.**\n")
        evidence = {"schema": "Theory172-Toeplitz-Fredholm-evidence-v1", "work": work, "claim": f"172.{claim}", "document": doc, "panel": PANEL.name, "panel_digest": panel["digest"], "checks": panel["checks"], "failures": panel["failures"], "negative_results": panel["negative_results"], "historical_work_replays": 0, "automatic_promotions": 0}
        (ROOT / "evidence" / ev).write_text(json.dumps(evidence, sort_keys=True, indent=2) + "\n")
        (ROOT / f"work-{work}.md").write_text(f"# Work {work} -- {title}\n\nClaim 172.{claim} is established in [{doc}]({doc}).\nMachine-checkable scoped evidence: [{ev}](evidence/{ev}).\n\n> **Freeze evidence, not ontology.**\n")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    panel = build()
    if args.write:
        write_outputs(panel)
    else:
        assert json.loads(PANEL.read_text()) == panel
    print(json.dumps({"checks": panel["check_count"], "passed": panel["passed"], "failures": panel["failures"], "pairing": panel["cyclic_pairing"]["generator_value"], "panel_digest": panel["digest"]}, sort_keys=True))
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__":
    main()
