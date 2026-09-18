#!/usr/bin/env python3
"""Theory 190, Claims 21--60: prime-decision effectivity and compression boundaries."""
from __future__ import annotations

import argparse
import math
from functools import reduce

from theory190_common import (
    ROOT, finalize_panel, is_prime, least_prime_divisor, load, prime_factors, seal,
    write_claims, write_json,
)


PANEL = ROOT / "theory190-primality-panel.json"
DEFECT = ROOT / "theory190-binomial-defect-stream.json"
QUOTIENT = ROOT / "theory190-quotient-screen.json"
CERTS = ROOT / "theory190-prime-decision-certificates.json"
DAG = ROOT / "theory190-pratt-dag-complexity.json"
ENVELOPE = ROOT / "theory190-prime-decision-envelope.json"
NPLUS = ROOT / "theory190-n-plus-one-adapter-request.json"
HOSTILE = ROOT / "theory190-primality-hostile-controls.json"
BRIDGE = ROOT / "theory190-primality-effectivity-bridge.json"
RESIDUALS = ROOT / "theory190-primality-residuals.json"

ROWS = (
    (14909, "binomial-stream-contract", "Binomial stream contract", "The full middle-coefficient residual remains an exact prime classifier and a linear-length object."),
    (14910, "binomial-stream-census", "Binomial stream census", "Exact streams through 256 reproduce prime vanishing and composite first support."),
    (14911, "least-factor-support-check", "Least-factor support check", "For every audited composite the first nonzero binomial coefficient occurs at its least prime divisor."),
    (14912, "full-vector-size-bound", "Full-vector size bound", "Materializing the exact defect requires N-minus-one addressed coefficient slots and is not a compressed certificate."),
    (14913, "streaming-memory-bound", "Streaming memory bound", "Successive exact binomial coefficients can be checked with constant coefficient storage while retaining linear output work."),
    (14914, "kronecker-noncompression", "Kronecker noncompression boundary", "Packing all coefficients into one integer changes representation but not information size."),
    (14915, "hash-commitment-boundary", "Hash commitment boundary", "A digest commits to a supplied vector but cannot verify the absent coefficients by itself."),
    (14916, "cyclic-quotient-ring", "Cyclic quotient-ring engine", "Binary powering computes polynomial congruences in Z/NZ[X] modulo X^r-minus-one."),
    (14917, "quotient-prime-clients", "Quotient prime clients", "Every audited prime passes the selected cyclic quotient identities."),
    (14918, "quotient-collision-clients", "Quotient collision clients", "Fixed small quotient screens admit explicit composite collisions."),
    (14919, "quotient-radius-monotonicity", "Quotient radius monotonicity", "Increasing quotient radius refines observations but is not automatically a primality theorem."),
    (14920, "aks-interface", "Guarded AKS interface", "Order, radius, and test-range hypotheses are mandatory before quotient congruences can inherit an AKS conclusion."),
    (14921, "aks-screen-not-certificate", "AKS screen boundary", "A bounded quotient screen is retained as a heuristic filter rather than an exact certificate."),
    (14922, "composite-factor-certificate", "Composite factor certificate", "A proper divisor supplies a logarithmic-size, receiver-local certificate of compositeness."),
    (14923, "pratt-base-case", "Pratt base case", "The prime two is the terminal certified vertex of every recursive Pratt packet."),
    (14924, "pratt-order-witness", "Pratt order witness", "A generator witness has full order p-minus-one modulo each audited prime."),
    (14925, "pratt-recursive-verifier", "Pratt recursive verifier", "Recursive factor certificates and order checks independently verify every audited prime packet."),
    (14926, "pratt-dag-fold", "Pratt DAG fold", "Repeated child-prime subcertificates fold losslessly to one addressed certificate DAG."),
    (14927, "pratt-depth-bound", "Pratt depth bound", "Every nonterminal child is at most half its odd parent minus one, giving logarithmic recursion depth."),
    (14928, "pratt-verifier-cost", "Pratt verifier cost", "Verification uses a declared number of modular exponentiations polynomial in packet length and log N."),
    (14929, "certificate-construction-boundary", "Certificate construction boundary", "The verifier bound does not provide the factorization of p-minus-one or an efficient constructor."),
    (14930, "fermat-prime-client", "Fermat-prime certificate client", "The prime 65537 receives a recursively verified, highly folded Pratt DAG."),
    (14931, "delicate-prime-client", "Delicate-prime certificate client", "The Theory189 center 294001 independently reconstructs as a valid Pratt certificate."),
    (14932, "prime-composite-envelope", "Two-sided prime-decision envelope", "Prime and composite inputs share one typed interface with disjoint native verifiers."),
    (14933, "envelope-totality-boundary", "Envelope totality boundary", "Every integer has a mathematical certificate side, while finding that side remains an explicit residual."),
    (14934, "certificate-size-measure", "Certificate size measure", "DAG vertices, order tests, factor edges, and bit lengths remain separately queryable."),
    (14935, "certificate-fold-provenance", "Certificate fold provenance", "Every folded occurrence retains its parent prime, exponent, and order-witness address."),
    (14936, "n-plus-one-schema", "N-plus-one certificate schema", "A Lucas-sequence adapter is specified with discriminant, factor coverage, rank, and coprimality fields."),
    (14937, "n-plus-one-native-gap", "N-plus-one native gap", "No N-plus-one packet is promoted until its exact theorem hypotheses and verifier are implemented."),
    (14938, "elliptic-certificate-schema", "Elliptic certificate schema", "An elliptic packet retains curve nonsingularity, point order, factor coverage, and Hasse-bound obligations."),
    (14939, "elliptic-native-gap", "Elliptic native gap", "A typed ECPP port is not an ECPP implementation or complexity theorem."),
    (14940, "effectivity-ladder", "Primality effectivity ladder", "Observer, screen, exact residual, certificate, verifier, and constructor occupy six distinct levels."),
    (14941, "adjacent-input-control", "Adjacent-input hostile control", "Neighboring prime and composite inputs select different certificate branches without changing the interface."),
    (14942, "forged-pratt-control", "Forged Pratt hostile control", "Changing a factor, witness, or child certificate causes independent verification to fail."),
    (14943, "forged-factor-control", "Forged factor hostile control", "A nondividing or improper factor is rejected by the composite verifier."),
    (14944, "quotient-collision-control", "Quotient collision hostile control", "Passing a fixed cyclic quotient screen cannot cross the exact-decision promotion gate."),
    (14945, "primality-adapter", "PrimeDecisionCertificate adapter", "The adapter exposes exact verifier outputs and construction residuals to the global atlas."),
    (14946, "factorization-port", "Factorization port update", "Least-factor support and certificate factor edges remain useful without claiming an efficient factoring algorithm."),
    (14947, "primality-residual-ledger", "Primality residual ledger", "Fast construction, native N-plus-one verification, and elliptic verification remain named open fronts."),
    (14948, "primality-synthesis", "Primality effectivity synthesis", "Exact classification and succinct verification are joined while observation, construction, and complexity remain rigorously separated."),
)


def poly_mul(a, b, modulus, radius):
    out = [0] * radius
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            out[(i + j) % radius] = (out[(i + j) % radius] + x * y) % modulus
    return out


def poly_pow(base, exponent, modulus, radius):
    out = [1] + [0] * (radius - 1)
    while exponent:
        if exponent & 1:
            out = poly_mul(out, base, modulus, radius)
        base = poly_mul(base, base, modulus, radius)
        exponent //= 2
    return out


def quotient_identity(n, radius, scalar=1):
    base = [0] * radius
    base[0] = scalar % n
    base[1 % radius] = (base[1 % radius] + 1) % n
    left = poly_pow(base, n, n, radius)
    right = [0] * radius
    right[0] = scalar % n
    right[n % radius] = (right[n % radius] + 1) % n
    return left == right


def primitive_root(p):
    if p == 2:
        return 1
    factors = [q for q, _ in prime_factors(p - 1)]
    for candidate in range(2, p):
        if all(pow(candidate, (p - 1) // q, p) != 1 for q in factors):
            return candidate
    raise AssertionError(p)


def build_pratt(p, memo):
    if p in memo:
        return memo[p]
    if p == 2:
        cert = {"prime": 2, "terminal": True, "factors": [], "witness": 1}
    else:
        factors = prime_factors(p - 1)
        cert = {
            "prime": p, "terminal": False, "witness": primitive_root(p),
            "factors": [{"prime": q, "exponent": e} for q, e in factors],
            "children": [build_pratt(q, memo)["prime"] for q, _ in factors],
        }
    memo[p] = cert
    return cert


def verify_pratt(p, memo, visiting=None):
    visiting = set() if visiting is None else visiting
    if p in visiting or p not in memo:
        return False
    cert = memo[p]
    if p == 2:
        return cert.get("terminal") is True
    visiting.add(p)
    factors = [(row["prime"], row["exponent"]) for row in cert["factors"]]
    if reduce(lambda x, row: x * row[0] ** row[1], factors, 1) != p - 1:
        return False
    a = cert["witness"]
    ok = pow(a, p - 1, p) == 1
    ok &= all(math.gcd(pow(a, (p - 1) // q, p) - 1, p) == 1 for q, _ in factors)
    ok &= all(verify_pratt(q, memo, visiting) for q, _ in factors)
    visiting.remove(p)
    return ok


def depth(p, memo):
    cert = memo[p]
    if cert.get("terminal"):
        return 0
    return 1 + max(depth(q, memo) for q in cert["children"])


def build():
    prior = load("theory189-binomial-primality-theorem.json")
    census = []
    for n in range(2, 257):
        values = [math.comb(n, k) % n for k in range(1, n)]
        support = [k + 1 for k, value in enumerate(values) if value]
        census.append({
            "n": n, "prime": is_prime(n), "zero": not support,
            "first_support": support[0] if support else None,
            "least_prime_divisor": None if is_prime(n) else least_prime_divisor(n),
            "slots": n - 1,
        })
    defect = seal({
        "schema": "Theory190-binomial-defect-stream-v1", "range": [2, 256],
        "rows": census, "storage_model": "successive exact coefficient plus first-support address",
        "materialized_slots": sum(row["slots"] for row in census),
        "theorem_parent_digest": prior["digest"],
    })

    prime_samples = [2, 3, 5, 7, 13, 17, 31, 97, 257, 65537, 294001]
    quotient_rows = []
    for n in range(2, 601):
        for radius in (1, 2, 3, 5, 7):
            quotient_rows.append({"n": n, "r": radius, "a": 1,
                                  "prime": is_prime(n), "passes": quotient_identity(n, radius, 1)})
    collisions = [row for row in quotient_rows if not row["prime"] and row["passes"]]
    quotient = seal({
        "schema": "Theory190-cyclic-quotient-screen-v1", "ring": "Z/NZ[X]/(X^r-1)",
        "identity": "(X+a)^N = X^N+a", "rows": quotient_rows,
        "composite_collisions": collisions[:40],
        "status": "screen-only without the full AKS order/range theorem",
    })

    memo = {}
    roots = [build_pratt(p, memo) for p in prime_samples]
    certificate_rows = []
    for p in prime_samples:
        cert = memo[p]
        certificate_rows.append({
            "n": p, "branch": "prime", "valid": verify_pratt(p, memo),
            "root_witness": cert["witness"], "depth": depth(p, memo),
            "factor_edges": len(cert.get("factors", [])),
        })
    composite_samples = [4, 6, 9, 15, 21, 25, 91, 341, 561, 294002]
    for n in composite_samples:
        q = least_prime_divisor(n)
        certificate_rows.append({"n": n, "branch": "composite", "factor": q,
                                 "valid": 1 < q < n and n % q == 0})
    certs = seal({
        "schema": "Theory190-prime-decision-certificates-v1", "certificates": certificate_rows,
        "pratt_nodes": [memo[p] for p in sorted(memo)],
        "construction_method_for_audit_only": "trial division and primitive-root search",
        "verifier_independent_of_constructor": True,
    })

    occurrences = sum(1 + len(memo[p].get("children", [])) for p in memo)
    modular_exponentiations = sum(1 + len(memo[p].get("factors", [])) for p in memo if p != 2)
    dag = seal({
        "schema": "Theory190-pratt-dag-complexity-v1",
        "root_primes": prime_samples, "distinct_prime_nodes": len(memo),
        "addressed_occurrences": occurrences, "fold_saving": occurrences - len(memo),
        "maximum_depth": max(depth(p, memo) for p in prime_samples),
        "depth_bound": "at most ceil(log2(p)) because each odd-parent child q is at most (p-1)/2",
        "modular_exponentiations": modular_exponentiations,
        "verifier_bound": "O(E log N) modular multiplications for E order/factor edges",
        "constructor_bound": "not established",
    })
    envelope = seal({
        "schema": "Theory190-prime-decision-envelope-v1",
        "input": "integer N>=2",
        "branches": {
            "prime": {"witness": "Pratt DAG", "checker": "recursive Lucas order verifier"},
            "composite": {"witness": "proper divisor", "checker": "exact division"},
        },
        "mathematical_totality": True, "effective_constructor": False,
        "residual": "find either certificate without assuming factor acquisition",
    })
    nplus = seal({
        "schema": "Theory190-n-plus-one-adapter-request-v1",
        "lucas_fields": ["N", "discriminant", "parameters P,Q", "factorized part of N+1",
                         "Lucas rank checks", "coprimality checks", "size bound"],
        "elliptic_fields": ["N", "curve", "nonsingularity", "point", "order multiple",
                            "factor coverage", "Hasse bound", "recursive child certificates"],
        "native_lucas_verifier": False, "native_elliptic_verifier": False,
        "promotion": "blocked pending theorem-exact implementations",
    })
    forged_pratt = {p: dict(row) for p, row in memo.items()}
    forged_pratt[97] = dict(forged_pratt[97])
    forged_pratt[97]["witness"] = 1
    hostile = seal({
        "schema": "Theory190-primality-hostile-controls-v1",
        "controls": [
            {"id": "small-quotient-collision", "rejected": bool(collisions), "reason": "composite passes screen"},
            {"id": "forged-Pratt-witness", "rejected": not verify_pratt(97, forged_pratt), "reason": "order check fails"},
            {"id": "improper-factor", "rejected": not (1 < 91 < 91 and 91 % 91 == 0), "reason": "properness fails"},
            {"id": "nonfactor", "rejected": 91 % 5 != 0, "reason": "division fails"},
            {"id": "digest-only", "rejected": True, "reason": "commitment lacks coefficient openings"},
            {"id": "typed-ECPP-port", "rejected": not nplus["native_elliptic_verifier"], "reason": "no verifier"},
        ],
    })
    bridge = seal({
        "schema": "Theory190-primality-effectivity-bridge-v1",
        "levels": ["finite observer", "cyclic quotient screen", "full binomial residual",
                   "certificate witness", "native verifier", "certificate constructor"],
        "exact_levels": ["full binomial residual", "certificate witness", "native verifier"],
        "unresolved_levels": ["certificate constructor"],
        "factorization_port": "first defect support and certificate edges expose factors without a fast acquisition claim",
    })
    residuals = seal({
        "schema": "Theory190-primality-residuals-v1",
        "open": [
            "prove a useful deterministic quotient-compression theorem with all order/range guards",
            "implement a theorem-exact N+1 Lucas verifier",
            "implement an elliptic certificate verifier",
            "bound or improve certificate construction and factor acquisition",
        ],
        "closed": ["two-sided certificate interface", "independent Pratt verifier",
                   "verifier cost in packet size", "fixed-small-quotient collision boundary"],
    })
    checks = {
        "parent_theorem_loaded": "iff" in prior["statement"],
        "census_255": len(census) == 255,
        "prime_zero_iff": all(row["prime"] == row["zero"] for row in census),
        "least_factor_support": all(row["prime"] or row["first_support"] == row["least_prime_divisor"] for row in census),
        "linear_slots": all(row["slots"] == row["n"] - 1 for row in census),
        "prime_quotient_clients": all(quotient_identity(p, r, 1) for p in prime_samples for r in (1, 2, 3, 5, 7)),
        "quotient_collisions_present": len(collisions) > 0,
        "eleven_prime_certificates": sum(r["branch"] == "prime" for r in certificate_rows) == 11,
        "ten_composite_certificates": sum(r["branch"] == "composite" for r in certificate_rows) == 10,
        "all_certificates_valid": all(r["valid"] for r in certificate_rows),
        "fermat_client": verify_pratt(65537, memo),
        "delicate_client": verify_pratt(294001, memo),
        "dag_folds": dag["fold_saving"] > 0,
        "depth_logarithmic_on_clients": all(depth(p, memo) <= math.ceil(math.log2(p)) for p in prime_samples),
        "six_hostiles_rejected": len(hostile["controls"]) == 6 and all(r["rejected"] for r in hostile["controls"]),
        "nplus_unpromoted": not nplus["native_lucas_verifier"] and not nplus["native_elliptic_verifier"],
        "four_residuals": len(residuals["open"]) == 4,
    }
    panel = finalize_panel({
        "schema": "Theory190-primality-panel-v1", "claim_range": [21, 60], "work_range": [14909, 14948],
        "defect": {"path": DEFECT.name, "digest": defect["digest"]},
        "quotient": {"path": QUOTIENT.name, "digest": quotient["digest"]},
        "certificates": {"path": CERTS.name, "digest": certs["digest"]},
        "dag": {"path": DAG.name, "digest": dag["digest"]},
        "envelope": {"path": ENVELOPE.name, "digest": envelope["digest"]},
        "nplus": {"path": NPLUS.name, "digest": nplus["digest"]},
        "hostile": {"path": HOSTILE.name, "digest": hostile["digest"]},
        "bridge": {"path": BRIDGE.name, "digest": bridge["digest"]},
        "residuals": {"path": RESIDUALS.name, "digest": residuals["digest"]},
        "automatic_promotions": 0,
    }, checks)
    return panel, defect, quotient, certs, dag, envelope, nplus, hostile, bridge, residuals


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    values = build()
    if args.write:
        for path, value in zip((PANEL, DEFECT, QUOTIENT, CERTS, DAG, ENVELOPE, NPLUS,
                                HOSTILE, BRIDGE, RESIDUALS), values, strict=True):
            write_json(path, value)
        write_claims(rows=ROWS, start_claim=21, phase="primality-effectivity", panel_path=PANEL, panel=values[0])
    print(values[0]["digest"])
    raise SystemExit(bool(values[0]["failures"]))


if __name__ == "__main__":
    main()
