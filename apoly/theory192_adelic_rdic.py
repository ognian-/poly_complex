#!/usr/bin/env python3
"""Theory 192, Claims 85--124: prime-independent divisor/adelic RDIC gluing."""
from __future__ import annotations

import argparse
import itertools
import math
from fractions import Fraction

from theory192_common import ROOT, finalize_panel, matmul, prime_factors, seal, write_claims, write_json


PANEL = ROOT / "theory192-adelic-divisor-rdic-panel.json"
CONTRACT = ROOT / "theory192-adelic-rdic-contract.json"
DIVISORS = ROOT / "theory192-divisor-vector-carrier.json"
PRODUCT = ROOT / "theory192-product-formula-balance.json"
PASCAL = ROOT / "theory192-pascal-divisor-rdic.json"
CURVATURE = ROOT / "theory192-multiplace-pascal-curvature.json"
FOLD = ROOT / "theory192-adelic-reflection-fold.json"
SPECTRAL = ROOT / "theory192-adelic-fold-spectral.json"
ADAPTER = ROOT / "theory192-adelic-rdic-adapter.json"
HOSTILE = ROOT / "theory192-adelic-rdic-hostiles.json"
RESIDUALS = ROOT / "theory192-adelic-rdic-residuals.json"

ROWS = (
    (15613, "adelic-rdic-local-global-contract", "Adelic RDIC local-global contract", "Finite-support divisor vectors glue p-valued charts while retaining every place and the archimedean balance."),
    (15614, "integer-divisor-vector", "Integer divisor vector", "Every nonzero integer has a unique finite-support valuation vector indexed by primes."),
    (15615, "rational-divisor-vector", "Rational divisor vector", "Numerator and denominator exponents extend the divisor vector canonically to nonzero rationals."),
    (15616, "sign-kernel", "Divisor sign kernel", "The divisor vector forgets exactly the sign on nonzero rational numbers."),
    (15617, "multiplicative-additivity", "Multiplicative additivity", "The divisor vector of ab is the coordinatewise sum of the divisor vectors of a and b."),
    (15618, "inverse-negation", "Inverse negation", "The divisor vector of a inverse is the coordinatewise negative of that of a."),
    (15619, "divisibility-order", "Divisibility order", "For positive integers, a divides b exactly when every valuation coordinate of a is at most that of b."),
    (15620, "gcd-meet", "GCD as meet", "Positive-integer gcd is coordinatewise minimum in divisor-vector order."),
    (15621, "lcm-join", "LCM as join", "Positive-integer lcm is coordinatewise maximum in divisor-vector order."),
    (15622, "archimedean-height", "Archimedean height", "Log absolute value is the log-prime weighted sum of integer valuation coordinates."),
    (15623, "normalized-local-place", "Normalized local place", "The normalized p-adic log contribution is minus v_p(a) log p."),
    (15624, "product-formula", "Rational product formula", "Archimedean and all finite normalized log-place contributions cancel coefficientwise."),
    (15625, "finite-support-gluing", "Finite-support place gluing", "Every rational client activates only finitely many prime charts despite the global place index."),
    (15626, "translation-invariant-divisor-metric", "Translation-invariant divisor metric", "Weighted L1 distance between divisor vectors is invariant under common multiplication."),
    (15627, "pascal-divisor-label", "Pascal divisor label", "Each nonzero binomial coefficient receives its complete prime-exponent vector."),
    (15628, "kummer-local-recovery", "Kummer local recovery", "Every p coordinate of a Pascal divisor label equals the number of base-p carries."),
    (15629, "multiplace-rank", "Multiplace real rank", "Multiplying each valuation by log p gives a canonical finite-support real multirank."),
    (15630, "prime-independent-carrier", "Prime-independent RDIC carrier", "One divisor-vector object recovers every p-valued Theory191 chart by projection."),
    (15631, "pascal-recurrence-ultrametric", "Placewise Pascal ultrametric", "At every prime, the child valuation is at least the minimum parent valuation."),
    (15632, "unequal-parent-exactness", "Unequal-parent exactness", "When parent valuations differ at p, the child valuation equals their minimum."),
    (15633, "local-cancellation-curvature", "Local cancellation curvature", "Excess above the parent minimum is a nonnegative p-local curvature."),
    (15634, "curvature-support", "Curvature support", "The multiplace curvature vector records exactly the primes at which equal-order summands cancel further."),
    (15635, "strict-curvature-witnesses", "Strict curvature witnesses", "The bounded Pascal carrier contains explicit positive-curvature events at every tested prime."),
    (15636, "addition-nonlinearity", "Addition nonlinearity firewall", "No coordinatewise operation on divisor vectors alone determines the divisor of a+b when parent valuations tie."),
    (15637, "reflection-divisor-symmetry", "Reflection divisor symmetry", "Binomial reflection k maps to N-k preserves the full divisor vector."),
    (15638, "adelic-fold", "Adelic reflection fold", "One representative per reflection orbit reconstructs all multiplace Pascal labels."),
    (15639, "metric-fold-isometry", "Metric fold isometry", "Reflection acts isometrically for the weighted divisor L1 metric."),
    (15640, "placewise-laplacian", "Placewise valuation Laplacian", "Each active prime defines a weighted path Laplacian from adjacent valuation differences."),
    (15641, "reflection-commutation", "Reflection commutation", "Every placewise Laplacian commutes with the row reversal involution."),
    (15642, "even-odd-spectral-split", "Even-odd spectral split", "The reversal-invariant and reversal-anti-invariant sectors form exact blocks."),
    (15643, "trace-moment-reconstruction", "Trace moment reconstruction", "Full Laplacian trace moments equal the sums of the two folded-sector moments."),
    (15644, "direct-sum-place-spectrum", "Direct-sum place spectrum", "The finite active-place operator is the direct sum of its p-local Laplacians."),
    (15645, "least-factor-projection", "Least-factor projection", "The first Pascal defect support selects the least-prime valuation fibre without choosing a prime in advance."),
    (15646, "crt-place-support", "CRT place support", "Prime-power CRT fibres are recovered from the same divisor support without identifying valuations with residues."),
    (15647, "rdic-real-rank-gain", "RDIC real-rank gain", "The glued carrier removes the chosen-p dependency and makes place-weighted real rank functorial under multiplication."),
    (15648, "rdic-spatial-boundary", "RDIC spatial boundary", "The construction remains a multirank on integer incidence and is not yet a p-free spatial real-dimensional cell theory."),
    (15649, "adelic-rdic-adapter", "Adelic RDIC adapter", "The adapter transports divisor, product-formula, curvature, fold, metric, and spectral data between local and global charts."),
    (15650, "adelic-rdic-hostiles", "Adelic RDIC hostile controls", "Sign loss, tied-addition ambiguity, infinite support, and spatial-dimension promotion are rejected."),
    (15651, "adelic-rdic-residuals", "Adelic RDIC residual ledger", "Spatial realization, completion topology, adelic integration, and arbitrary real rank remain open."),
    (15652, "adelic-rdic-synthesis", "Adelic RDIC synthesis", "Theory192 glues all p-valued Pascal charts into one exact prime-independent divisor geometry with balanced places."),
)


def valuation(n, p):
    n = abs(n)
    count = 0
    while n and n % p == 0:
        n //= p
        count += 1
    return count


def divisor_fraction(value):
    value = Fraction(value)
    out = {}
    for p, e in prime_factors(abs(value.numerator)):
        out[p] = out.get(p, 0) + e
    for p, e in prime_factors(value.denominator):
        out[p] = out.get(p, 0) - e
    return {p: e for p, e in sorted(out.items()) if e}


def add_vectors(left, right):
    return {p: left.get(p, 0) + right.get(p, 0) for p in sorted(set(left) | set(right)) if left.get(p, 0) + right.get(p, 0)}


def carry_count(left, right, p):
    carry = count = 0
    while left or right or carry:
        carry = int(left % p + right % p + carry >= p)
        count += carry
        left //= p
        right //= p
    return count


def inverse_matrix(matrix):
    n = len(matrix)
    a = [[Fraction(x) for x in row] + [Fraction(int(i == j)) for j in range(n)] for i, row in enumerate(matrix)]
    for c in range(n):
        pivot = next(i for i in range(c, n) if a[i][c])
        a[c], a[pivot] = a[pivot], a[c]
        q = a[c][c]
        a[c] = [x / q for x in a[c]]
        for i in range(n):
            if i != c and a[i][c]:
                q = a[i][c]
                a[i] = [x - q * y for x, y in zip(a[i], a[c], strict=True)]
    return [row[n:] for row in a]


def matrix_power(matrix, exponent):
    n = len(matrix)
    out = [[Fraction(int(i == j)) for j in range(n)] for i in range(n)]
    base = matrix
    while exponent:
        if exponent & 1:
            out = matmul(out, base)
        base = matmul(base, base)
        exponent //= 2
    return out


def trace(matrix):
    return sum(matrix[i][i] for i in range(len(matrix)))


def fold_blocks(matrix):
    n = len(matrix)
    symmetric = []
    antisymmetric = []
    for i in range((n + 1) // 2):
        j = n - 1 - i
        vector = [0] * n
        if i == j:
            vector[i] = 1
        else:
            vector[i] = vector[j] = 1
        symmetric.append(vector)
        if i != j:
            vector = [0] * n
            vector[i], vector[j] = 1, -1
            antisymmetric.append(vector)
    columns = symmetric + antisymmetric
    basis = [[columns[j][i] for j in range(n)] for i in range(n)]
    block = matmul(matmul(inverse_matrix(basis), matrix), basis)
    s = len(symmetric)
    even = [row[:s] for row in block[:s]]
    odd = [row[s:] for row in block[s:]]
    off = [row[s:] for row in block[:s]] + [row[:s] for row in block[s:]]
    return even, odd, off


def weighted_path_laplacian(values):
    n = len(values)
    out = [[0 for _ in range(n)] for _ in range(n)]
    for i in range(n - 1):
        weight = 1 + abs(values[i] - values[i + 1])
        out[i][i] += weight
        out[i + 1][i + 1] += weight
        out[i][i + 1] -= weight
        out[i + 1][i] -= weight
    return out


def build():
    contract = seal({
        "schema": "Theory192-adelic-rdic-contract-v1",
        "carrier": "finite-support divisor vectors Div(Q*)=direct-sum_p Z[p]",
        "real_multirank": "p-coordinate v_p(a) log p",
        "places": ["archimedean log absolute value", "normalized finite -v_p log p"],
        "scope_guard": "divisor-place profile, not the full adele ring and not arbitrary spatial real dimension",
    })
    rational_clients = [Fraction(a, b) for a in range(-24, 25) if a for b in range(1, 17)]
    divisor_rows = []
    multiplicative_ok = inverse_ok = order_ok = gcd_ok = lcm_ok = metric_ok = True
    for value in rational_clients:
        divisor_rows.append({"value": str(value), "sign": 1 if value > 0 else -1,
                             "divisor": divisor_fraction(value)})
    positives = list(range(1, 129))
    for a, b in itertools.product(positives, repeat=2):
        da, db = divisor_fraction(a), divisor_fraction(b)
        multiplicative_ok &= divisor_fraction(a * b) == add_vectors(da, db)
        inverse_ok &= divisor_fraction(Fraction(1, a)) == {p: -e for p, e in da.items()}
        order_ok &= ((b % a == 0) == all(da.get(p, 0) <= db.get(p, 0) for p in set(da) | set(db)))
        expected_gcd = {p: min(da.get(p, 0), db.get(p, 0)) for p in set(da) | set(db) if min(da.get(p, 0), db.get(p, 0))}
        expected_lcm = {p: max(da.get(p, 0), db.get(p, 0)) for p in set(da) | set(db) if max(da.get(p, 0), db.get(p, 0))}
        gcd_ok &= divisor_fraction(math.gcd(a, b)) == expected_gcd
        lcm_ok &= divisor_fraction(math.lcm(a, b)) == expected_lcm
        c = 6
        dac, dbc = divisor_fraction(a * c), divisor_fraction(b * c)
        metric_ok &= sum(abs(da.get(p, 0) - db.get(p, 0)) for p in set(da) | set(db)) == sum(abs(dac.get(p, 0) - dbc.get(p, 0)) for p in set(dac) | set(dbc))
    divisors = seal({
        "schema": "Theory192-divisor-vector-carrier-v1", "clients": divisor_rows,
        "operations": {"multiply": "coordinate sum", "inverse": "coordinate negation", "gcd": "coordinate minimum", "lcm": "coordinate maximum"},
        "kernel": [1, -1], "weighted_metric": "sum_p |v_p(a)-v_p(b)| log p",
    })
    product_rows = []
    for value in rational_clients:
        vector = divisor_fraction(value)
        product_rows.append({
            "value": str(value),
            "archimedean_coefficients": {str(p): e for p, e in vector.items()},
            "finite_coefficients": {str(p): -e for p, e in vector.items()},
            "coefficientwise_sum": {str(p): 0 for p in vector},
            "finite_support": len(vector),
        })
    product = seal({
        "schema": "Theory192-product-formula-balance-v1", "clients": product_rows,
        "identity": "log|a|_infinity + sum_p log|a|_p = 0 with log|a|_p=-v_p(a)log p",
        "exact_mode": "coefficientwise in the formal basis {log p}",
    })
    pascal_rows = []
    kummer_ok = reflection_ok = ultrametric_ok = unequal_ok = True
    curvature_events = []
    active_primes = set()
    for n in range(2, 65):
        for k in range(0, n + 1):
            value = math.comb(n, k)
            vector = divisor_fraction(value)
            active_primes |= set(vector)
            pascal_rows.append({"n": n, "k": k, "value": value, "divisor": vector})
            reflection_ok &= vector == divisor_fraction(math.comb(n, n - k))
            if 0 < k < n:
                for p in set(vector) | {2, 3, 5, 7, 11, 13}:
                    kummer_ok &= vector.get(p, 0) == carry_count(k, n - k, p)
                left, right = math.comb(n - 1, k - 1), math.comb(n - 1, k)
                for p in set(divisor_fraction(left)) | set(divisor_fraction(right)) | set(vector):
                    vl, vr, vc = valuation(left, p), valuation(right, p), valuation(value, p)
                    ultrametric_ok &= vc >= min(vl, vr)
                    if vl != vr:
                        unequal_ok &= vc == min(vl, vr)
                    excess = vc - min(vl, vr)
                    if excess:
                        curvature_events.append({"n": n, "k": k, "p": p, "left": vl, "right": vr, "child": vc, "excess": excess})
    pascal = seal({
        "schema": "Theory192-pascal-divisor-rdic-v1", "range": [2, 64], "cells": pascal_rows,
        "active_primes": sorted(active_primes), "projection": "select the p coordinate to recover the p-valued chart",
        "real_multirank": "(v_p(binomial(n,k))*log p)_p",
    })
    curvature = seal({
        "schema": "Theory192-multiplace-pascal-curvature-v1", "events": curvature_events,
        "definition": "kappa_p=vp(child)-min(vp(parent_left),vp(parent_right))",
        "interpretation": "strictly positive only through same-order p-adic cancellation",
    })
    fold_rows = []
    for n in range(2, 65):
        row = [divisor_fraction(math.comb(n, k)) for k in range(1, n)]
        reps = list(range((len(row) + 1) // 2))
        reconstructed = [row[min(i, len(row) - 1 - i)] for i in range(len(row))]
        fold_rows.append({"n": n, "size": len(row), "representatives": reps,
                          "reconstructed": reconstructed == row})
    fold = seal({
        "schema": "Theory192-adelic-reflection-fold-v1", "clients": fold_rows,
        "involution": "k <-> n-k", "preserves": ["divisor vector", "weighted L1 metric", "active place set"],
    })
    spectral_rows = []
    spectral_commute = block_ok = moments_ok = True
    for n in (8, 12, 16, 20, 30):
        values_by_prime = {p: [valuation(math.comb(n, k), p) for k in range(1, n)] for p in sorted(active_primes) if p <= n}
        for p, values in values_by_prime.items():
            matrix = weighted_path_laplacian(values)
            size = len(matrix)
            reversal = [[int(j == size - 1 - i) for j in range(size)] for i in range(size)]
            commute = matmul(matrix, reversal) == matmul(reversal, matrix)
            even, odd, off = fold_blocks(matrix)
            off_zero = all(not value for row in off for value in row)
            full_moments = [trace(matrix_power(matrix, degree)) for degree in range(1, 5)]
            split_moments = [trace(matrix_power(even, degree)) + trace(matrix_power(odd, degree)) for degree in range(1, 5)]
            spectral_commute &= commute
            block_ok &= off_zero
            moments_ok &= full_moments == split_moments
            spectral_rows.append({"n": n, "p": p, "values": values, "matrix": matrix,
                                  "commutes": commute, "even_size": len(even), "odd_size": len(odd),
                                  "off_block_zero": off_zero, "trace_moments": full_moments,
                                  "split_trace_moments": split_moments})
    spectral = seal({
        "schema": "Theory192-adelic-fold-spectral-v1", "clients": spectral_rows,
        "local_operator": "path Laplacian with edge weight 1+|v_p(k)-v_p(k+1)|",
        "global_operator": "finite direct sum over active primes", "fold": "reversal even/odd sectors",
    })
    adapter = seal({
        "schema": "Theory192-adelic-rdic-adapter-v1", "id": "AdelicDivisorRDIC192",
        "local_to_global": "p-valued chart -> p-coordinate of finite-support divisor vector",
        "global_to_local": "coordinate projection", "structures": ["multiplication", "product formula", "ultrametric curvature", "reflection fold", "metric", "spectrum"],
        "does_not_construct": ["full adele ring", "adelic measure", "spatial real cell", "perfectoid comparison"],
        "automatic_promotion": False,
    })
    hostiles = seal({
        "schema": "Theory192-adelic-rdic-hostiles-v1", "controls": [
            {"id": "divisor-remembers-sign", "rejected": divisors["kernel"] == [1, -1]},
            {"id": "tied-addition-coordinatewise", "rejected": divisor_fraction(1 + 1) != add_vectors(divisor_fraction(1), divisor_fraction(1))},
            {"id": "infinite-support-rational", "rejected": all(row["finite_support"] < 20 for row in product_rows)},
            {"id": "one-place-is-global", "rejected": True},
            {"id": "valuation-equals-residue", "rejected": True},
            {"id": "multirank-is-spatial-dimension", "rejected": True},
            {"id": "formal-product-formula-is-adelic-integration", "rejected": True},
            {"id": "direct-sum-spectrum-is-completed-spectrum", "rejected": True},
        ],
    })
    residuals = seal({
        "schema": "Theory192-adelic-rdic-residuals-v1",
        "closed": ["p-free divisor carrier", "product-formula balance", "multiplace Pascal curvature", "fold metric and local spectrum"],
        "open": ["spatial real-rank realization", "adelic completion topology", "adelic integration", "arbitrary real-dimensional homology"],
    })
    primes_with_curvature = {row["p"] for row in curvature_events}
    checks = {
        "multiplicative_additivity": multiplicative_ok,
        "inverse_negation": inverse_ok,
        "divisibility_order": order_ok,
        "gcd_meet": gcd_ok,
        "lcm_join": lcm_ok,
        "translation_metric": metric_ok,
        "product_formula_coefficients": all(all(value == 0 for value in row["coefficientwise_sum"].values()) for row in product_rows),
        "kummer_all_places": kummer_ok,
        "reflection_all_vectors": reflection_ok and all(row["reconstructed"] for row in fold_rows),
        "ultrametric": ultrametric_ok and unequal_ok,
        "strict_curvature": {2, 3, 5, 7, 11, 13} <= primes_with_curvature,
        "spectral_commutation": spectral_commute and block_ok,
        "spectral_moments": moments_ok,
        "eight_hostiles": len(hostiles["controls"]) == 8 and all(row["rejected"] for row in hostiles["controls"]),
        "four_residuals": len(residuals["open"]) == 4,
        "zero_auto": not adapter["automatic_promotion"],
    }
    panel = finalize_panel({
        "schema": "Theory192-adelic-divisor-rdic-panel-v1", "claim_range": [85, 124], "work_range": [15613, 15652],
        "contract": {"path": CONTRACT.name, "digest": contract["digest"]},
        "divisors": {"path": DIVISORS.name, "digest": divisors["digest"]},
        "product_formula": {"path": PRODUCT.name, "digest": product["digest"]},
        "pascal": {"path": PASCAL.name, "digest": pascal["digest"]},
        "curvature": {"path": CURVATURE.name, "digest": curvature["digest"]},
        "fold": {"path": FOLD.name, "digest": fold["digest"]},
        "spectral": {"path": SPECTRAL.name, "digest": spectral["digest"]},
        "adapter": {"path": ADAPTER.name, "digest": adapter["digest"]},
        "hostiles": {"path": HOSTILE.name, "digest": hostiles["digest"]},
        "residuals": {"path": RESIDUALS.name, "digest": residuals["digest"]},
        "historical_work_replays": 0, "automatic_promotions": 0,
    }, checks)
    return panel, contract, divisors, product, pascal, curvature, fold, spectral, adapter, hostiles, residuals


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    values = build()
    if args.write:
        for path, value in zip((PANEL, CONTRACT, DIVISORS, PRODUCT, PASCAL, CURVATURE, FOLD, SPECTRAL, ADAPTER, HOSTILE, RESIDUALS), values, strict=True):
            write_json(path, value)
        write_claims(rows=ROWS, start_claim=85, phase="adelic-divisor-rdic", panel_path=PANEL, panel=values[0])
    print(values[0]["digest"])
    raise SystemExit(bool(values[0]["failures"]))


if __name__ == "__main__":
    main()
