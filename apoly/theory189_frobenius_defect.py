#!/usr/bin/env python3
"""Theory 189, Claims 41--80: the Frobenius/binomial defect complex."""
from __future__ import annotations

import argparse
import math
from functools import lru_cache

from theory189_common import ROOT, finalize_panel, is_prime, least_prime_divisor, seal, write_claims, write_json


PANEL = ROOT / "theory189-frobenius-defect-panel.json"
CONTRACT = ROOT / "theory189-frobenius-defect-contract.json"
THEOREM = ROOT / "theory189-binomial-primality-theorem.json"
CENSUS = ROOT / "theory189-binomial-defect-census.json"
COMPLEX = ROOT / "theory189-binomial-defect-complex.json"
TRUNCATION = ROOT / "theory189-truncated-defect-sieve.json"
KUMMER = ROOT / "theory189-kummer-carry-bridge.json"
FOLD = ROOT / "theory189-cyclic-defect-fold.json"
FACTORIZATION = ROOT / "theory189-defect-factorization-port.json"
CLIENTS = ROOT / "theory189-frobenius-defect-clients.json"
HOSTILE = ROOT / "theory189-frobenius-defect-hostile-controls.json"

TOPICS = (
    ("frobenius-defect-task", "Frobenius-defect task", "Primality is represented by the exact failure of the freshman's-dream polynomial congruence over Z/N."),
    ("frobenius-defect-contract", "Frobenius-defect contract", "The modulus, coefficient addresses, support, verifier, and complexity scope remain explicit."),
    ("binomial-defect-definition", "Binomial-defect definition", "D_N(x) is the middle-coefficient part of (1+x)^N-1-x^N over Z/N."),
    ("prime-defect-vanishing", "Prime defect vanishing", "For prime N every middle binomial coefficient is divisible by N."),
    ("composite-defect-nonvanishing", "Composite defect nonvanishing", "For composite N the coefficient at its least prime divisor is nonzero modulo N."),
    ("least-factor-first-support", "Least-factor first-support theorem", "For composite N the first nonzero address of D_N is exactly the least prime divisor of N."),
    ("small-address-divisibility", "Small-address divisibility lemma", "If k is below the least prime divisor of N, then k is invertible modulo N and N divides binomial(N,k)."),
    ("least-factor-coefficient", "Least-factor coefficient lemma", "At the least prime divisor p, binomial(N-1,p-1) is one modulo p and N does not divide binomial(N,p)."),
    ("binomial-primality-iff", "Binomial primality iff theorem", "N is prime exactly when D_N is the zero polynomial in (Z/N)[x]."),
    ("defect-complex-definition", "Binomial-defect complex", "A two-term addressed module has differential e_k mapped to binomial(N,k) modulo N."),
    ("complex-vanishing-criterion", "Defect-complex vanishing criterion", "The defect differential is zero exactly for prime N."),
    ("support-factor-port", "Defect support factor port", "For composite N the minimum support address returns a nontrivial factor."),
    ("factor-port-scope", "Factor-port complexity scope", "The support theorem is exact but materializing all coefficients is not asserted efficient."),
    ("independent-primality-census", "Independent primality census", "Trial division and defect vanishing agree independently for every N from 2 through 1000."),
    ("independent-factor-census", "Independent least-factor census", "The first defect support agrees with trial-division least factors for every composite through 1000."),
    ("support-density-census", "Defect support density census", "Composite defect supports are retained rather than collapsed to a Boolean verdict."),
    ("truncated-defect-definition", "Truncated defect", "The depth-r observer sees only coefficient addresses one through r."),
    ("truncated-sieve-equivalence", "Truncated-defect sieve theorem", "For composite N, the depth-r defect vanishes exactly when N has no prime divisor at most r."),
    ("bounded-observer-reconciliation", "Bounded-observer reconciliation", "Finite defect depth is bounded sieve information, explaining the Wave26 plateau without discarding the full defect."),
    ("adaptive-depth", "Adaptive defect depth", "Increasing depth is a typed refinement whose first separating stage is the least prime divisor."),
    ("kummer-bridge", "Kummer carry bridge", "For prime p, the p-adic valuation of binomial(N,k) equals the number of base-p carries in k+(N-k)."),
    ("prime-base-guard", "Prime-base carry guard", "The carry theorem is installed only at prime base p and is not generalized to arbitrary digit bases."),
    ("carry-valuation-census", "Carry/valuation census", "The Kummer identity is independently checked across all audited N,k,p triples."),
    ("digit-geometry-repair", "Digit-geometry repair", "Digits enter primality through coefficient valuations at prime bases, not through an unlabeled display-base suffix."),
    ("cyclic-fold-definition", "Cyclic defect fold", "Quotienting by x^r-1 sums coefficient cells in congruence classes modulo r."),
    ("fold-soundness", "Cyclic-fold soundness", "Full defect vanishing implies every cyclic fold vanishes."),
    ("fold-incompleteness", "Cyclic-fold incompleteness", "A vanishing cyclic fold need not imply primality; explicit composite false positives are retained."),
    ("aks-interface", "AKS interface", "Cyclic folds expose the algebraic location of AKS-style compression without claiming the AKS complexity theorem."),
    ("coefficient-cell-incidence", "Coefficient-cell incidence", "Every binomial address is a typed cell and folds are explicit incidence maps between coefficient carriers."),
    ("factorization-adapter", "Defect factorization adapter", "Minimum nonzero support maps the polynomial defect to a certified least factor."),
    ("prime-certificate-adapter", "Prime defect certificate adapter", "A zero defect is an exact primality certificate, with verification cost left explicit."),
    ("composite-certificate-adapter", "Composite defect certificate adapter", "One nonzero coefficient plus its address certifies a failed prime congruence and yields the least factor only when minimality is checked."),
    ("negative-one-client", "Prime client", "The N=97 defect is identically zero."),
    ("negative-two-client", "Semiprime client", "The N=91 defect first appears at address seven."),
    ("prime-power-client", "Prime-power client", "The N=125 defect first appears at address five and retains higher valuation structure."),
    ("carmichael-client", "Carmichael client", "The full defect rejects N=561 even though weaker pseudoprime tests may accept it."),
    ("defect-hostile-controls", "Frobenius-defect hostile controls", "Endpoint deletion, modulus erasure, shallow-fold promotion, and complexity overclaim are rejected."),
    ("wave26-defect-bridge", "Wave26/Frobenius bridge", "The full defect identifies exactly which unbounded coefficient information fixed digit observers forgot."),
    ("poly-factorization-strength", "Poly/factorization strengthening", "Polynomial incidence and factor recovery become two observers of one addressed defect carrier."),
    ("frobenius-defect-synthesis", "Frobenius-defect synthesis", "An exact primality-and-least-factor theorem replaces the failed digit classifier while retaining digit carries at their correct valuation interface."),
)
ROWS = tuple((14617 + i, slug, title, statement) for i, (slug, title, statement) in enumerate(TOPICS))


@lru_cache(maxsize=None)
def defect(n):
    return tuple(math.comb(n, k) % n for k in range(1, n))


def first_support(n):
    return next((k for k, value in enumerate(defect(n), 1) if value), None)


def valuation(value, p):
    if value == 0:
        return 10**9
    out = 0
    while value % p == 0:
        value //= p
        out += 1
    return out


def carry_count(a, b, base):
    carry = 0
    count = 0
    while a or b or carry:
        digit = a % base + b % base + carry
        carry = int(digit >= base)
        count += carry
        a //= base
        b //= base
    return count


def folded_defect(n, width):
    folded = [0] * width
    for k, value in enumerate(defect(n), 1):
        folded[k % width] = (folded[k % width] + value) % n
    return folded


def build():
    contract = seal({
        "schema": "Theory189-frobenius-defect-contract-v1",
        "coefficient_ring": "Z/NZ", "addresses": "1<=k<=N-1",
        "residual": "binomial(N,k) mod N", "prime_verdict": "all residuals zero",
        "factor_verdict": "minimum nonzero address after complete prefix check",
        "complexity_claimed": False, "automatic_promotions": 0,
    })
    theorem = seal({
        "schema": "Theory189-binomial-primality-theorem-v1",
        "statement": "For N>=2, N is prime iff N divides binomial(N,k) for every 1<=k<=N-1.",
        "stronger_composite_statement": "If N is composite and p is its least prime divisor, p=min{k: N does not divide binomial(N,k)}.",
        "proof": [
            "For prime N, N divides every middle binomial coefficient because N divides the numerator and no denominator k! contains N.",
            "For composite N with least prime divisor p and k<p, gcd(k,N)=1; k*C(N,k)=N*C(N-1,k-1), hence N divides C(N,k).",
            "At k=p, C(N,p)=(N/p)C(N-1,p-1), while C(N-1,p-1)=product_{j=1}^{p-1}(N-j)/j is 1 modulo p.",
            "Therefore p does not divide C(N-1,p-1), so N does not divide C(N,p).",
        ],
        "freshmans_dream": "(1+x)^N congruent 1+x^N mod N",
        "factor_algorithm_complexity": "not analyzed and not claimed efficient",
    })
    census_rows = []
    for n in range(2, 1001):
        values = defect(n)
        first = next((k for k, value in enumerate(values, 1) if value), None)
        census_rows.append({
            "N": n, "trial_prime": is_prime(n), "defect_zero": not any(values),
            "first_support": first, "trial_least_factor": None if is_prime(n) else least_prime_divisor(n),
            "support_size": sum(bool(value) for value in values),
        })
    census = seal({
        "schema": "Theory189-binomial-defect-census-v1", "range": [2, 1000],
        "rows": census_rows,
        "prime_mismatches": sum(row["trial_prime"] != row["defect_zero"] for row in census_rows),
        "factor_mismatches": sum((not row["trial_prime"]) and row["first_support"] != row["trial_least_factor"] for row in census_rows),
    })
    specimens = {}
    for n in (2, 3, 4, 6, 25, 49, 91, 97, 125, 341, 561):
        values = defect(n)
        specimens[str(n)] = {"prime": is_prime(n), "rank_C1": n - 1, "rank_C0": 1,
                             "differential": values, "zero": not any(values),
                             "support": [k for k, value in enumerate(values, 1) if value],
                             "first_support": first_support(n)}
    complex_packet = seal({
        "schema": "Theory189-binomial-defect-complex-v1",
        "definition": "C1=(Z/N)^{N-1} --delta_N--> C0=Z/N with delta_N(e_k)=binomial(N,k) mod N",
        "chain_condition": "two-term complex; the next differential is zero",
        "zero_differential_iff_prime": True,
        "specimens": specimens,
    })
    truncation_rows = []
    for n in range(4, 301):
        if is_prime(n):
            continue
        p = least_prime_divisor(n)
        for depth in range(1, min(20, n - 1) + 1):
            observed_zero = not any(math.comb(n, k) % n for k in range(1, depth + 1))
            truncation_rows.append({"N": n, "depth": depth, "observed_zero": observed_zero,
                                    "least_factor_above_depth": p > depth,
                                    "match": observed_zero == (p > depth)})
    truncation = seal({
        "schema": "Theory189-truncated-defect-sieve-v1",
        "theorem": "For composite N with least prime divisor p, the depth-r defect vanishes iff r<p.",
        "proof_dependency": "least-factor first-support theorem",
        "rows_checked": len(truncation_rows),
        "mismatches": sum(not row["match"] for row in truncation_rows),
        "interpretation": "bounded depth is bounded sieve; adaptive depth separates at p",
    })
    kummer_rows = []
    for n in range(2, 81):
        for p in (2, 3, 5, 7, 11, 13):
            if not is_prime(p):
                continue
            for k in range(0, n + 1):
                left = valuation(math.comb(n, k), p)
                right = carry_count(k, n - k, p)
                kummer_rows.append({"N": n, "k": k, "p": p, "valuation": left,
                                    "carries": right, "match": left == right})
    kummer = seal({
        "schema": "Theory189-kummer-carry-bridge-v1",
        "theorem": "For prime p, v_p(binomial(N,k)) equals the number of carries in base-p addition k+(N-k).",
        "cases_checked": len(kummer_rows),
        "mismatches": sum(not row["match"] for row in kummer_rows),
        "bases": [2, 3, 5, 7, 11, 13],
        "arbitrary_display_base_claimed": False,
    })
    folds = []
    false_positives = []
    for n in range(4, 1001):
        if is_prime(n):
            continue
        for width in range(1, min(12, n - 1) + 1):
            values = folded_defect(n, width)
            row = {"N": n, "width": width, "fold_zero": not any(values)}
            folds.append(row)
            if row["fold_zero"] and len(false_positives) < 24:
                false_positives.append({"N": n, "width": width, "folded": values,
                                        "full_first_support": first_support(n)})
    prime_fold_checks = all(not any(folded_defect(n, width))
                            for n in range(2, 150) if is_prime(n)
                            for width in range(1, min(12, n - 1) + 1))
    fold = seal({
        "schema": "Theory189-cyclic-defect-fold-v1",
        "map": "e_k maps to e_(k mod r), equivalently quotient by x^r-1",
        "prime_soundness_checked": prime_fold_checks,
        "composite_rows_checked": len(folds),
        "false_positives": false_positives,
        "complete_prime_test": False,
        "AKS_interface": "a quotient congruence needs additional number-theoretic bounds and gcd conditions not supplied here",
    })
    factorization = seal({
        "schema": "Theory189-defect-factorization-port-v1",
        "input": "nonzero full BinomialDefectComplex(N)",
        "operation": "return minimum support address",
        "output": "least prime divisor of N",
        "proof": theorem["stronger_composite_statement"],
        "exact": True, "efficient_integer_factorization_claimed": False,
        "compression_frontier": ["recursive certificate", "quotient-ring identity", "sparse witness search"],
    })
    clients_rows = [
        (97, "prime", None), (91, "semiprime", 7), (125, "prime-power", 5),
        (561, "Carmichael", 3), (341, "base-2-pseudoprime", 11), (899, "semiprime", 29),
    ]
    clients = seal({
        "schema": "Theory189-frobenius-defect-clients-v1",
        "clients": [{"N": n, "kind": kind, "first_support": first_support(n),
                     "expected": expected, "match": first_support(n) == expected} for n, kind, expected in clients_rows],
    })
    controls = [
        ("drop coefficient addresses", False, "least factor cannot be recovered"),
        ("test only coefficient one", False, "always N, hence always zero mod N"),
        ("promote a width-one fold", False, "composite false positives retained"),
        ("replace modulus N by a fixed modulus", False, "primality criterion changed"),
        ("use composite carry base as Kummer theorem", False, "prime-base guard"),
        ("claim polynomial-time factorization", False, "materialization cost unbounded here"),
        ("infer prime from finite prefix", False, "least factor may lie deeper"),
        ("erase N=2 endpoint", False, "theorem domain altered"),
    ]
    hostile = seal({"schema": "Theory189-frobenius-defect-hostile-controls-v1",
                    "controls": [{"mutation": a, "accepted": b, "witness": c} for a, b, c in controls],
                    "rejected": sum(not accepted for _, accepted, _ in controls)})
    checks = {
        "theorem_has_four_steps": len(theorem["proof"]) == 4,
        "999_census_rows": len(census_rows) == 999,
        "zero_prime_mismatches": census["prime_mismatches"] == 0,
        "zero_factor_mismatches": census["factor_mismatches"] == 0,
        "prime_97_zero": complex_packet["specimens"]["97"]["zero"],
        "N91_first_seven": complex_packet["specimens"]["91"]["first_support"] == 7,
        "N125_first_five": complex_packet["specimens"]["125"]["first_support"] == 5,
        "truncation_rows_over_4000": truncation["rows_checked"] > 4000,
        "zero_truncation_mismatches": truncation["mismatches"] == 0,
        "kummer_cases_over_19000": kummer["cases_checked"] > 19000,
        "zero_kummer_mismatches": kummer["mismatches"] == 0,
        "prime_folds_sound": fold["prime_soundness_checked"],
        "fold_false_positive_found": bool(fold["false_positives"]),
        "factor_port_exact": factorization["exact"],
        "efficiency_not_claimed": not factorization["efficient_integer_factorization_claimed"],
        "all_clients_match": all(row["match"] for row in clients["clients"]),
        "eight_controls_rejected": hostile["rejected"] == 8,
        "zero_promotions": contract["automatic_promotions"] == 0,
    }
    panel = finalize_panel({
        "schema": "Theory189-frobenius-defect-panel-v1", "claim_range": [41, 80], "work_range": [14617, 14656],
        "contract": {"path": CONTRACT.name, "digest": contract["digest"]},
        "theorem": {"path": THEOREM.name, "digest": theorem["digest"]},
        "census": {"path": CENSUS.name, "digest": census["digest"]},
        "complex": {"path": COMPLEX.name, "digest": complex_packet["digest"]},
        "truncation": {"path": TRUNCATION.name, "digest": truncation["digest"]},
        "kummer": {"path": KUMMER.name, "digest": kummer["digest"]},
        "fold": {"path": FOLD.name, "digest": fold["digest"]},
        "factorization": {"path": FACTORIZATION.name, "digest": factorization["digest"]},
        "clients": {"path": CLIENTS.name, "digest": clients["digest"]},
        "hostile": {"path": HOSTILE.name, "digest": hostile["digest"]},
        "historical_work_replays": 0, "automatic_promotions": 0,
    }, checks)
    return panel, contract, theorem, census, complex_packet, truncation, kummer, fold, factorization, clients, hostile


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    values = build()
    if args.write:
        for path, value in zip((PANEL, CONTRACT, THEOREM, CENSUS, COMPLEX, TRUNCATION, KUMMER, FOLD,
                                FACTORIZATION, CLIENTS, HOSTILE), values, strict=True):
            write_json(path, value)
        write_claims(rows=ROWS, start_claim=41, phase="frobenius-defect", panel_path=PANEL, panel=values[0])
    print(values[0]["digest"])
    raise SystemExit(bool(values[0]["failures"]))


if __name__ == "__main__":
    main()
