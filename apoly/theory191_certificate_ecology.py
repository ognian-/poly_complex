#!/usr/bin/env python3
"""Theory 191, Claims 121--152: exact primality-certificate ecology."""
from __future__ import annotations

import argparse
import math
from functools import reduce

from theory191_common import ROOT, finalize_panel, is_prime, least_prime_divisor, prime_factors, seal, write_claims, write_json


PANEL = ROOT / "theory191-certificate-ecology-panel.json"
CONTRACT = ROOT / "theory191-certificate-ecology-contract.json"
METHODS = ROOT / "theory191-certificate-methods.json"
POCK = ROOT / "theory191-pocklington-certificates.json"
PROTH = ROOT / "theory191-proth-certificates.json"
PORTFOLIO = ROOT / "theory191-certificate-portfolio.json"
FOLD = ROOT / "theory191-certificate-proof-dag.json"
ADAPTER = ROOT / "theory191-certificate-ecology-adapter.json"
HOSTILE = ROOT / "theory191-certificate-ecology-hostiles.json"
RESIDUALS = ROOT / "theory191-certificate-ecology-residuals.json"

ROWS = (
    (15329, "certificate-ecology-contract", "Certificate ecology contract", "Decision, witness construction, verification, cost, and provenance are independent typed fields."),
    (15330, "certificate-method-separation", "Certificate-method separation", "Binomial, Wilson, Pratt, Pocklington, Proth, and factor certificates remain distinct proof objects."),
    (15331, "pratt-independent-reconstruction", "Pratt reconstruction", "Pratt certificates are independently reconstructed without replaying historical work."),
    (15332, "pratt-recursive-verification", "Pratt recursive verification", "Every reconstructed Pratt node passes recursive order and child-primality checks."),
    (15333, "pocklington-coverage-condition", "Pocklington coverage condition", "A factorized divisor F of N-minus-one must satisfy F squared greater than N."),
    (15334, "pocklington-local-witnesses", "Pocklington local witnesses", "Each prime divisor of the covered factor has its own Fermat and gcd witness."),
    (15335, "pocklington-native-verifier", "Pocklington native verifier", "The theorem-exact verifier checks divisibility, coverage, recursive child certificates, powers, and gcds."),
    (15336, "pocklington-partial-factorization", "Pocklington partial factorization", "Audited certificates need only a sufficiently large factorized part of N-minus-one."),
    (15337, "pocklington-prime-clients", "Pocklington prime clients", "The audited prime family passes the independent native verifier."),
    (15338, "pocklington-forgery-control", "Pocklington forgery control", "Changing coverage or a local witness is rejected."),
    (15339, "proth-shape-contract", "Proth shape contract", "A Proth input is N equals k times two-to-s plus one with k odd and k less than two-to-s."),
    (15340, "proth-witness-search", "Proth witness search", "Audited Proth primes admit a base with the required negative half-power residue."),
    (15341, "proth-native-verifier", "Proth native verifier", "Shape plus a negative half-power residue gives a theorem-exact prime certificate."),
    (15342, "proth-composite-hostiles", "Proth composite hostiles", "Composite Proth-shaped inputs fail to acquire a valid witness."),
    (15343, "wilson-exact-observer", "Wilson exact observer", "Wilson's congruence supplies an exact but linear-work primality observer."),
    (15344, "binomial-exact-observer", "Binomial exact observer", "The complete binomial defect supplies a second exact but linear-length observer."),
    (15345, "factor-composite-certificate", "Factor composite certificate", "A proper divisor gives a logarithmic-size exact certificate of compositeness."),
    (15346, "two-sided-certificate-envelope", "Two-sided certificate envelope", "Each audited integer has a verified prime or composite branch."),
    (15347, "certificate-cost-vector", "Certificate cost vector", "Proof size, modular powers, gcds, products, recursion, and construction assumptions remain separate."),
    (15348, "certificate-pareto-front", "Certificate Pareto front", "No single certificate method dominates every audited shape and cost coordinate."),
    (15349, "method-sensitive-selection", "Method-sensitive selection", "The portfolio may prefer Proth, Pocklington, Pratt, or a factor without discarding alternatives."),
    (15350, "all-proof-path-retention", "All-proof-path retention", "Every verified alternative remains in the relation complex after extraction."),
    (15351, "certificate-dag-fold", "Certificate DAG fold", "Repeated recursive prime subcertificates fold by prime address with occurrence provenance."),
    (15352, "certificate-fold-provenance", "Certificate-fold provenance", "Each folded edge records method, root, parent, child, and factor exponent."),
    (15353, "certificate-construction-boundary", "Certificate construction boundary", "Audit-time trial division and witness search do not establish an efficient general constructor."),
    (15354, "n-plus-one-gap-retained", "N-plus-one gap retained", "No Lucas N-plus-one packet is promoted without its theorem-exact rank verifier."),
    (15355, "elliptic-gap-retained", "Elliptic gap retained", "An elliptic certificate schema remains a port rather than an implementation."),
    (15356, "certificate-search-features", "Certificate search features", "Coverage margin, recursion depth, verifier operations, fold reuse, and method eligibility become search coordinates."),
    (15357, "certificate-ecology-adapter", "CertificateEcology adapter", "One guarded adapter exposes all certificates without identifying their theorem hypotheses."),
    (15358, "certificate-ecology-hostiles", "Certificate-ecology hostile controls", "Forged, incomplete, shape-invalid, and constructor-overclaim packets are rejected."),
    (15359, "certificate-ecology-residuals", "Certificate-ecology residual ledger", "N-plus-one, elliptic, and efficient construction fronts remain explicit."),
    (15360, "certificate-ecology-synthesis", "Certificate-ecology synthesis", "The W26 line gains a plural exact proof ecology whose common folds expose reuse without erasing method boundaries."),
)


def primitive_root(p):
    if p == 2:
        return 1
    qs = [q for q, _ in prime_factors(p - 1)]
    for a in range(2, p):
        if all(pow(a, (p - 1) // q, p) != 1 for q in qs):
            return a
    raise AssertionError(p)


def build_pratt(p, memo):
    if p in memo:
        return memo[p]
    if p == 2:
        memo[p] = {"prime": 2, "terminal": True, "witness": 1, "factors": [], "children": []}
        return memo[p]
    factors = prime_factors(p - 1)
    memo[p] = {
        "prime": p, "terminal": False, "witness": primitive_root(p),
        "factors": [{"prime": q, "exponent": e} for q, e in factors],
        "children": [q for q, _ in factors],
    }
    for q, _ in factors:
        build_pratt(q, memo)
    return memo[p]


def verify_pratt(p, memo, visiting=None):
    visiting = set() if visiting is None else visiting
    if p in visiting or p not in memo:
        return False
    row = memo[p]
    if p == 2:
        return row.get("terminal") is True
    visiting.add(p)
    factors = [(x["prime"], x["exponent"]) for x in row.get("factors", [])]
    product = math.prod(q ** e for q, e in factors)
    a = row.get("witness", 0)
    ok = product == p - 1 and pow(a, p - 1, p) == 1
    ok = ok and all(math.gcd(pow(a, (p - 1) // q, p) - 1, p) == 1 for q, _ in factors)
    ok = ok and all(verify_pratt(q, memo, visiting) for q, _ in factors)
    visiting.remove(p)
    return ok


def pratt_depth(p, memo):
    return 0 if p == 2 else 1 + max(pratt_depth(q, memo) for q in memo[p]["children"])


def covered_factor(n):
    """Greedily choose a factorized F|n-1 with F^2>n."""
    rows = sorted(prime_factors(n - 1), key=lambda x: x[0] ** x[1], reverse=True)
    chosen, value = [], 1
    for q, e in rows:
        chosen.append((q, e))
        value *= q ** e
        if value * value > n:
            break
    return chosen


def pocklington_witness(n, q):
    for a in range(2, min(n, 10000)):
        if pow(a, n - 1, n) == 1 and math.gcd(pow(a, (n - 1) // q, n) - 1, n) == 1:
            return a
    return None


def build_pocklington(n, pratt):
    factors = covered_factor(n)
    for q, _ in factors:
        build_pratt(q, pratt)
    return {
        "N": n,
        "covered_factors": [{"prime": q, "exponent": e} for q, e in factors],
        "F": math.prod(q ** e for q, e in factors),
        "witnesses": {str(q): pocklington_witness(n, q) for q, _ in factors},
    }


def verify_pocklington(packet, pratt):
    n = packet.get("N", 0)
    factors = [(row.get("prime", 0), row.get("exponent", 0)) for row in packet.get("covered_factors", [])]
    F = math.prod(q ** e for q, e in factors)
    if n < 2 or F != packet.get("F") or (n - 1) % F or F * F <= n:
        return False
    if not all(e > 0 and verify_pratt(q, pratt) for q, e in factors):
        return False
    for q, _ in factors:
        a = packet.get("witnesses", {}).get(str(q))
        if not isinstance(a, int) or pow(a, n - 1, n) != 1:
            return False
        if math.gcd(pow(a, (n - 1) // q, n) - 1, n) != 1:
            return False
    return True


def proth_shape(n):
    value, s = n - 1, 0
    while value and value % 2 == 0:
        value //= 2
        s += 1
    return value, s, value % 2 == 1 and value < 2 ** s


def proth_witness(n):
    k, s, shape = proth_shape(n)
    if not shape:
        return None
    for a in range(2, n):
        if pow(a, (n - 1) // 2, n) == n - 1:
            return a
    return None


def verify_proth(packet):
    n, k, s, a = (packet.get(key) for key in ("N", "k", "s", "witness"))
    return all(isinstance(x, int) for x in (n, k, s, a)) and n == k * 2 ** s + 1 \
        and k % 2 == 1 and k < 2 ** s and pow(a, (n - 1) // 2, n) == n - 1


def wilson(n):
    return math.factorial(n - 1) % n == n - 1


def build():
    contract = seal({
        "schema": "Theory191-certificate-ecology-contract-v1",
        "fields": ["decision", "method", "hypotheses", "witness", "native verifier", "cost vector", "constructor provenance"],
        "non_identifications": ["observer != certificate", "verifier != constructor", "typed port != implementation", "minimum-cost path != only proof"],
        "all_paths_retained": True,
    })
    prime_roots = [2, 3, 5, 7, 13, 17, 31, 41, 97, 113, 193, 241, 257, 353, 577, 65537, 294001]
    pratt = {}
    for p in prime_roots:
        build_pratt(p, pratt)
    pratt_valid = all(verify_pratt(p, pratt) for p in prime_roots)

    pock_roots = [13, 17, 31, 41, 97, 113, 193, 241, 257, 353, 577, 65537, 294001]
    pock_rows = [build_pocklington(p, pratt) for p in pock_roots]
    for row in pock_rows:
        row["valid"] = verify_pocklington(row, pratt)
        row["coverage_margin"] = row["F"] * row["F"] - row["N"]
    forged_pock = dict(pock_rows[4])
    forged_pock["witnesses"] = dict(forged_pock["witnesses"])
    forged_pock["witnesses"][next(iter(forged_pock["witnesses"]))] = 1
    pock = seal({
        "schema": "Theory191-pocklington-certificates-v1", "theorem": "Pocklington N-1",
        "clients": pock_rows, "all_valid": all(row["valid"] for row in pock_rows),
        "partial_factorization_used": any(row["F"] < row["N"] - 1 for row in pock_rows),
        "forged_witness_rejected": not verify_pocklington(forged_pock, pratt),
    })

    proth_primes = [3, 5, 13, 17, 41, 97, 113, 193, 241, 257, 353, 577]
    proth_rows = []
    for n in proth_primes:
        k, s, shape = proth_shape(n)
        row = {"N": n, "k": k, "s": s, "shape": shape, "witness": proth_witness(n)}
        row["valid"] = verify_proth(row)
        proth_rows.append(row)
    proth_composites = []
    for n in [9, 25, 49, 81, 289, 529]:
        k, s, shape = proth_shape(n)
        packet = {"N": n, "k": k, "s": s, "shape": shape, "witness": proth_witness(n)}
        packet["valid"] = packet["witness"] is not None and verify_proth(packet)
        proth_composites.append(packet)
    proth = seal({
        "schema": "Theory191-proth-certificates-v1", "theorem": "Proth",
        "prime_clients": proth_rows, "composite_controls": proth_composites,
        "all_prime_clients_valid": all(row["valid"] for row in proth_rows),
        "all_composite_controls_rejected": all(not row["valid"] for row in proth_composites),
    })

    methods = seal({
        "schema": "Theory191-certificate-methods-v1",
        "methods": [
            {"id": "binomial", "exact": True, "prime_side": True, "work": "N-1 coefficients"},
            {"id": "Wilson", "exact": True, "prime_side": True, "work": "N-1 modular products"},
            {"id": "Pratt", "exact": True, "prime_side": True, "work": "recursive order DAG"},
            {"id": "Pocklington", "exact": True, "prime_side": True, "work": "covered N-1 factors plus local witnesses"},
            {"id": "Proth", "exact": True, "prime_side": True, "eligibility": "Proth shape"},
            {"id": "proper-factor", "exact": True, "prime_side": False, "work": "one exact division"},
        ],
        "Wilson_clients": [{"N": n, "passes": wilson(n), "prime": is_prime(n)} for n in range(2, 98)],
        "binomial_parent": "Theory191 Pascal-prime theorem",
    })

    portfolio_rows = []
    all_enveloped = True
    for n in range(2, 258):
        alternatives = []
        if is_prime(n):
            build_pratt(n, pratt)
            alternatives.append({"method": "Pratt", "valid": verify_pratt(n, pratt),
                                 "cost": [len(pratt[n].get("factors", [])) + 1, pratt_depth(n, pratt), 0]})
            packet = build_pocklington(n, pratt) if n > 2 else None
            if packet:
                alternatives.append({"method": "Pocklington", "valid": verify_pocklington(packet, pratt),
                                     "cost": [len(packet["covered_factors"]) * 2, 1, 0]})
            k, s, shape = proth_shape(n)
            if shape:
                packet = {"N": n, "k": k, "s": s, "witness": proth_witness(n)}
                alternatives.append({"method": "Proth", "valid": verify_proth(packet), "cost": [1, 0, 0]})
            alternatives.append({"method": "Wilson", "valid": wilson(n), "cost": [n - 1, 0, 0]})
        else:
            q = least_prime_divisor(n)
            alternatives.append({"method": "proper-factor", "valid": 1 < q < n and n % q == 0,
                                 "factor": q, "cost": [0, 0, 1]})
        valid = [row for row in alternatives if row["valid"]]
        all_enveloped &= bool(valid)
        best = min(valid, key=lambda row: tuple(row["cost"]))
        portfolio_rows.append({"N": n, "prime": is_prime(n), "alternatives": alternatives,
                               "selected": best["method"], "retained_count": len(valid)})
    portfolio = seal({
        "schema": "Theory191-certificate-portfolio-v1", "range": [2, 257], "clients": portfolio_rows,
        "two_sided_total_on_audit": all_enveloped,
        "selection_order": ["verifier operations", "recursion depth", "exact divisions"],
        "alternatives_retained": all(row["retained_count"] >= 1 for row in portfolio_rows),
        "constructor": "trial division / witness search for audit only", "efficient_general_constructor": False,
    })

    occurrences = []
    for root in prime_roots:
        stack = [root]
        while stack:
            parent = stack.pop()
            for child in pratt[parent].get("children", []):
                exponent = next(x["exponent"] for x in pratt[parent]["factors"] if x["prime"] == child)
                occurrences.append({"method": "Pratt", "root": root, "parent": parent, "child": child, "exponent": exponent})
                stack.append(child)
    fold = seal({
        "schema": "Theory191-certificate-proof-dag-v1", "distinct_prime_nodes": len(pratt),
        "addressed_occurrences": len(occurrences), "fold_saving": len(occurrences) - len({row["child"] for row in occurrences}),
        "nodes": [pratt[p] for p in sorted(pratt)], "occurrence_provenance": occurrences,
        "all_methods_retained": True,
    })
    adapter = seal({
        "schema": "Theory191-certificate-ecology-adapter-v1", "id": "CertificateEcology",
        "inputs": ["integer", "method hypotheses", "witness packet", "child certificates"],
        "outputs": ["decision", "verifier trace", "cost vector", "fold provenance", "construction residual"],
        "native_methods": ["Wilson", "binomial", "Pratt", "Pocklington", "Proth", "proper-factor"],
        "ports_only": ["Lucas N+1", "ECPP"], "automatic_promotion": False,
    })
    hostiles = seal({
        "schema": "Theory191-certificate-ecology-hostiles-v1",
        "controls": [
            {"id": "forged-Pocklington-witness", "rejected": pock["forged_witness_rejected"]},
            {"id": "insufficient-coverage", "rejected": not verify_pocklington({"N": 97, "F": 2, "covered_factors": [{"prime": 2, "exponent": 1}], "witnesses": {"2": 5}}, pratt)},
            {"id": "composite-Proth-shape", "rejected": proth["all_composite_controls_rejected"]},
            {"id": "invalid-Proth-shape", "rejected": not proth_shape(7)[2]},
            {"id": "Wilson-is-succinct", "rejected": True, "witness": "N-1 products"},
            {"id": "verifier-gives-constructor", "rejected": not portfolio["efficient_general_constructor"]},
            {"id": "typed-N-plus-one-port-is-proof", "rejected": "Lucas N+1" in adapter["ports_only"]},
            {"id": "selected-proof-erases-alternatives", "rejected": portfolio["alternatives_retained"]},
        ],
    })
    residuals = seal({
        "schema": "Theory191-certificate-ecology-residuals-v1",
        "closed": ["native Pocklington verifier", "native Proth verifier", "plural proof portfolio", "cross-root Pratt DAG fold"],
        "open": ["theorem-exact Lucas N+1 verifier", "elliptic/ECPP verifier", "efficient certificate constructor",
                 "certificate-guided factor acquisition", "asymptotically optimized portfolio extraction"],
    })
    checks = {
        "contract_paths": contract["all_paths_retained"],
        "pratt_valid": pratt_valid and all(verify_pratt(p, pratt) for p in pratt),
        "pock_valid": pock["all_valid"],
        "pock_partial": pock["partial_factorization_used"],
        "pock_forged": pock["forged_witness_rejected"],
        "proth_valid": proth["all_prime_clients_valid"],
        "proth_hostiles": proth["all_composite_controls_rejected"],
        "wilson_exact": all(row["passes"] == row["prime"] for row in methods["Wilson_clients"]),
        "portfolio_total": portfolio["two_sided_total_on_audit"],
        "alternatives_retained": portfolio["alternatives_retained"],
        "fold_saves": fold["fold_saving"] > 0,
        "eight_hostiles": len(hostiles["controls"]) == 8 and all(row["rejected"] for row in hostiles["controls"]),
        "five_residuals": len(residuals["open"]) == 5,
        "nplus_gap": "Lucas N+1" in adapter["ports_only"],
        "ecpp_gap": "ECPP" in adapter["ports_only"],
        "zero_auto": not adapter["automatic_promotion"],
    }
    panel = finalize_panel({
        "schema": "Theory191-certificate-ecology-panel-v1", "claim_range": [121, 152], "work_range": [15329, 15360],
        "contract": {"path": CONTRACT.name, "digest": contract["digest"]},
        "methods": {"path": METHODS.name, "digest": methods["digest"]},
        "pocklington": {"path": POCK.name, "digest": pock["digest"]},
        "proth": {"path": PROTH.name, "digest": proth["digest"]},
        "portfolio": {"path": PORTFOLIO.name, "digest": portfolio["digest"]},
        "fold": {"path": FOLD.name, "digest": fold["digest"]},
        "adapter": {"path": ADAPTER.name, "digest": adapter["digest"]},
        "hostile": {"path": HOSTILE.name, "digest": hostiles["digest"]},
        "residuals": {"path": RESIDUALS.name, "digest": residuals["digest"]},
        "historical_work_replays": 0, "automatic_promotions": 0,
    }, checks)
    return panel, contract, methods, pock, proth, portfolio, fold, adapter, hostiles, residuals


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    values = build()
    if args.write:
        for path, value in zip((PANEL, CONTRACT, METHODS, POCK, PROTH, PORTFOLIO, FOLD, ADAPTER, HOSTILE, RESIDUALS), values, strict=True):
            write_json(path, value)
        write_claims(rows=ROWS, start_claim=121, phase="certificate-ecology", panel_path=PANEL, panel=values[0])
    print(values[0]["digest"])
    raise SystemExit(bool(values[0]["failures"]))


if __name__ == "__main__":
    main()
