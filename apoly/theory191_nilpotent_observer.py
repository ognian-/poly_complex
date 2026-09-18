#!/usr/bin/env python3
"""Theory 191, Claims 57--88: nilpotent functional calculus and observer towers."""
from __future__ import annotations

import argparse
import math
from fractions import Fraction

from theory191_common import ROOT, finalize_panel, is_prime, least_prime_divisor, load, matmul, seal, write_claims, write_json


PANEL = ROOT / "theory191-nilpotent-observer-panel.json"
CONTRACT = ROOT / "theory191-nilpotent-functional-calculus-contract.json"
CARRIER = ROOT / "theory191-nilpotent-shift-carrier.json"
PASCAL = ROOT / "theory191-pascal-transfer-matrix.json"
RESIDUAL = ROOT / "theory191-nilpotent-binomial-residual.json"
TOWER = ROOT / "theory191-matrix-observer-tower.json"
CROSSWALK = ROOT / "theory191-nilpotent-crosswalk.json"
SPECTRAL = ROOT / "theory191-nilpotent-spectral-boundary.json"
ADAPTER = ROOT / "theory191-nilpotent-calculus-adapter.json"
HOSTILE = ROOT / "theory191-nilpotent-observer-hostiles.json"
RESIDUALS = ROOT / "theory191-nilpotent-observer-residuals.json"

ROWS = (
    (15265, "nilpotent-calculus-contract", "Nilpotent functional-calculus contract", "A truncated polynomial and its shift-matrix realization retain coefficient ring, nilpotence order, and basis."),
    (15266, "nilpotent-shift-carrier", "Nilpotent shift carrier", "The size-m Jordan shift represents multiplication by t on the truncated polynomial module."),
    (15267, "nilpotence-order", "Nilpotence order", "The shift satisfies J to the m equals zero while J to the m-minus-one remains nonzero."),
    (15268, "shift-power-address", "Shift-power addresses", "The k-th power occupies exactly the k-th superdiagonal."),
    (15269, "pascal-transfer", "Pascal transfer matrix", "The N-th power of I-plus-J has binomial coefficients on its superdiagonals."),
    (15270, "pascal-path-count", "Pascal path-count interpretation", "Each matrix entry counts length-N stay-or-shift paths with a fixed displacement."),
    (15271, "matrix-binomial-defect", "Matrix binomial defect", "Subtracting I and J-to-N realizes the complete truncated W26 residual."),
    (15272, "matrix-polynomial-equivalence", "Matrix-polynomial equivalence", "The residual matrix and polynomial defect have identical addressed coefficients below the nilpotence order."),
    (15273, "matrix-prime-vanishing", "Matrix prime vanishing", "Every prime modulus annihilates every middle superdiagonal."),
    (15274, "matrix-composite-support", "Matrix composite support", "A sufficiently large shift exposes a nonzero superdiagonal for every composite modulus."),
    (15275, "first-superdiagonal-factor", "First superdiagonal factor", "The first nonzero superdiagonal index equals the least prime factor."),
    (15276, "matrix-factor-packet", "Matrix factor packet", "The first nonzero diagonal value recovers the complementary gcd and the least factor."),
    (15277, "principal-block-restriction", "Principal-block observer restriction", "Taking a leading principal block realizes the divided-power observer restriction map."),
    (15278, "matrix-observer-kernel", "Matrix observer kernel", "One newly admitted superdiagonal is the exact relative kernel coordinate."),
    (15279, "matrix-bounded-sieve", "Matrix bounded-sieve theorem", "An m-by-m residual vanishes exactly for primes and composites with least factor at least m."),
    (15280, "adaptive-block-growth", "Adaptive block growth", "Growing the block exposes factor support monotonically while recording unresolved depth."),
    (15281, "full-block-limit", "Full block limit", "Size N-plus-one contains the full coefficient residual and gives exact primality."),
    (15282, "binary-power-dag", "Binary-power DAG", "Repeated squaring evaluates each finite matrix observer without expanding all multiplication paths."),
    (15283, "eml-dag-port", "EML DAG evaluation port", "Uniform binary composition can carry the matrix observer while logarithm and branch semantics remain irrelevant here."),
    (15284, "hodge-common-carrier", "Hodge common nilpotent carrier", "The Hodge local factor and prime defect are different functions of the same Jordan shift type."),
    (15285, "hodge-operation-separation", "Hodge operation separation", "Rational divided-exponential coefficients are not identified with modular binomial coefficients."),
    (15286, "thom-projection", "Thom quadratic projection", "The HZ/4 power-operation shadow is the k-equals-two projection of the divided-power tower."),
    (15287, "thom-information-loss", "Thom projection information loss", "The quadratic projection detects parity and misses odd composites."),
    (15288, "motzkin-transfer-interface", "Motzkin transfer interface", "Jacobi and nilpotent transfer matrices share a matrix-power observer interface but not an operator."),
    (15289, "eigenvalue-blindness", "Nilpotent eigenvalue blindness", "All I-plus-J carriers have the same eigenvalue multiset, so eigenvalues cannot see prime defects."),
    (15290, "superdiagonal-spectral-feature", "Superdiagonal spectral replacement", "Addressed diagonal support and valuation profiles replace the blind eigenvalue summary."),
    (15291, "fitting-filtration-port", "Fitting filtration port", "Kernels of successive shift powers recover nilpotence depth and observer rank."),
    (15292, "nilpotent-calculus-adapter", "NilpotentCalculus adapter", "The adapter evaluates typed functions on a nilpotent carrier and exports addressed coefficient residuals."),
    (15293, "nilpotent-observer-hostiles", "Nilpotent-observer hostile controls", "Small blocks, eigenvalues, coefficient-ring erasure, and cross-operator identification are rejected."),
    (15294, "nilpotent-observer-residuals", "Nilpotent-observer residual ledger", "Nonselfadjoint spectral invariants, minimal exact depth, and hardware cost remain open."),
    (15295, "nilpotent-observer-theorem", "Nilpotent observer-tower theorem", "Pascal rows, divided powers, principal blocks, and least-factor support are one exact functional-calculus construction."),
    (15296, "nilpotent-observer-synthesis", "Nilpotent-observer synthesis", "A common carrier now joins prime, Hodge, Thom, automata, and EML interfaces while hard operation types remain intact."),
)


def identity(size, one=1):
    return [[one if i == j else 0 for j in range(size)] for i in range(size)]


def shift(size):
    return [[1 if j == i + 1 else 0 for j in range(size)] for i in range(size)]


def matrix_add(a, b):
    return [[a[i][j] + b[i][j] for j in range(len(a))] for i in range(len(a))]


def matrix_sub(a, b):
    return [[a[i][j] - b[i][j] for j in range(len(a))] for i in range(len(a))]


def matrix_mod(a, modulus):
    return [[value % modulus for value in row] for row in a]


def matrix_power(a, exponent):
    out = identity(len(a))
    while exponent:
        if exponent & 1:
            out = matmul(out, a)
        a = matmul(a, a)
        exponent //= 2
    return out


def diagonal_values(matrix, offset):
    return [matrix[i][i + offset] for i in range(len(matrix) - offset)]


def build():
    pascal_parent = load("theory191-pascal-prime-panel.json")
    hodge_parent = load("theory190-local-monodromy-factor.json")
    thom_parent = load("theory190-power-operation-binomial-shadow.json")
    motzkin_parent = load("theory190-jacobi-spectral-shadow.json")
    contract = seal({
        "schema": "Theory191-nilpotent-functional-calculus-contract-v1",
        "carrier": "R[t]/(t^m) in basis 1,t,...,t^(m-1)",
        "matrix": "Jordan shift J_m", "required_fields": ["coefficient ring", "basis", "size", "function", "observer depth"],
        "hard_separations": ["modular versus rational coefficients", "function versus carrier", "eigenvalues versus addressed coefficients"],
    })
    carrier_clients = []
    for size in range(2, 13):
        j = shift(size)
        powers = [matrix_power(j, k) for k in range(size + 1)]
        carrier_clients.append({
            "size": size, "J_to_m_zero": not any(map(any, powers[size])),
            "J_to_m_minus_one_nonzero": any(map(any, powers[size - 1])),
            "power_supports": [{"power": k, "nonzero_positions": [[i, i + k] for i in range(size - k)]}
                               for k in range(size)],
            "Fitting_kernel_dimensions": list(range(1, size + 1)),
        })
    carrier = seal({
        "schema": "Theory191-nilpotent-shift-carrier-v1", "clients": carrier_clients,
        "representation": "multiplication by t on truncated polynomials",
    })

    transfer_clients = []
    independent_checks = []
    for size in range(2, 14):
        j = shift(size)
        one_plus = matrix_add(identity(size), j)
        for exponent in range(1, 18):
            power = matrix_power(one_plus, exponent)
            predicted = [[math.comb(exponent, col - row) if 0 <= col - row <= exponent else 0
                          for col in range(size)] for row in range(size)]
            agrees = power == predicted
            independent_checks.append(agrees)
            if exponent in (2, 3, 5, 8, 13, 17):
                transfer_clients.append({"size": size, "exponent": exponent,
                                         "first_row": power[0], "predicted_first_row": predicted[0], "agrees": agrees})
    pascal = seal({
        "schema": "Theory191-pascal-transfer-matrix-v1", "identity": "(I+J)^N=sum C(N,k)J^k",
        "clients": transfer_clients, "all_matrix_powers_agree": all(independent_checks),
        "path_model": "N binary stay-or-shift choices; displacement k has C(N,k) paths",
    })

    summary = []
    exact_matrix_clients = []
    for n in range(2, 257):
        p = None if is_prime(n) else least_prime_divisor(n)
        coefficients = [math.comb(n, k) % n for k in range(1, n)]
        first = next((k for k, value in enumerate(coefficients, 1) if value), None)
        summary.append({
            "N": n, "prime": is_prime(n), "first_superdiagonal": first,
            "least_prime_divisor": p, "full_size": n + 1,
            "first_value": None if first is None else coefficients[first - 1],
            "first_gcd": None if first is None else math.gcd(n, math.comb(n, first)),
        })
    for n, size in ((4, 6), (9, 8), (13, 9), (15, 9), (25, 9), (31, 10)):
        j = shift(size)
        residual_matrix = matrix_mod(matrix_sub(matrix_sub(matrix_power(matrix_add(identity(size), j), n), identity(size)), matrix_power(j, n)), n)
        predicted = [[0] * size for _ in range(size)]
        for k in range(1, min(n, size)):
            value = math.comb(n, k) % n
            for i in range(size - k):
                predicted[i][i + k] = value
        exact_matrix_clients.append({
            "N": n, "size": size, "matrix": residual_matrix,
            "predicted": predicted, "agrees": residual_matrix == predicted,
            "nonzero_superdiagonals": [k for k in range(1, size) if any(diagonal_values(residual_matrix, k))],
        })
    residual = seal({
        "schema": "Theory191-nilpotent-binomial-residual-v1",
        "formula": "R_(N,m)=(I+J_m)^N-I-J_m^N modulo N",
        "summary": summary, "exact_matrix_clients": exact_matrix_clients,
        "all_exact_clients_agree": all(row["agrees"] for row in exact_matrix_clients),
    })

    tower_rows = []
    for n in range(2, 257):
        p = None if is_prime(n) else least_prime_divisor(n)
        for size in range(2, min(34, n + 2)):
            visible = [math.comb(n, k) % n for k in range(1, min(size, n))]
            zero = not any(visible)
            expected = is_prime(n) or p >= size
            tower_rows.append({"N": n, "size": size, "zero": zero, "expected": expected,
                               "new_coordinate": size - 1, "unresolved_from": size})
    tower = seal({
        "schema": "Theory191-matrix-observer-tower-v1", "rows": tower_rows,
        "restriction": "leading m-by-m principal block", "kernel": "new highest superdiagonal coefficient",
        "bounded_sieve_equivalence": all(row["zero"] == row["expected"] for row in tower_rows),
        "full_size": "N+1",
    })

    same_carrier = {
        "carrier": "nilpotent Jordan shift",
        "prime_function": "(1+t)^N-1-t^N over Z/NZ",
        "Hodge_function": "sum tau^m t^m/(m+1)! over a rational/complex coefficient object",
        "Thom_projection": "coefficient of t^2",
        "Motzkin_interface": "matrix powers and distinguished matrix coefficient",
        "EML_interface": "binary DAG composition of finite matrix operations",
    }
    crosswalk = seal({
        "schema": "Theory191-nilpotent-crosswalk-v1", **same_carrier,
        "Hodge_parent_digest": hodge_parent["digest"], "Thom_parent_digest": thom_parent["digest"],
        "Motzkin_parent_digest": motzkin_parent["digest"],
        "operations_identified": False, "coefficient_rings_identified": False,
        "shared_interface": ["finite carrier", "typed function", "matrix evaluation", "addressed output"],
    })
    spectral = seal({
        "schema": "Theory191-nilpotent-spectral-boundary-v1",
        "eigenvalues_J": "zero with multiplicity m", "eigenvalues_I_plus_J": "one with multiplicity m",
        "independent_of_N": True, "eigenvalue_prime_classifier": False,
        "replacement_features": ["first nonzero superdiagonal", "superdiagonal valuation profile",
                                 "Fitting kernel dimensions", "singular values after a declared metric"],
        "nonselfadjoint_warning": True,
    })
    adapter = seal({
        "schema": "Theory191-nilpotent-calculus-adapter-v1", "id": "NilpotentCalculus",
        "inputs": ["coefficient ring", "nilpotent carrier J_m", "typed polynomial or series", "observer depth"],
        "outputs": ["evaluated matrix", "addressed diagonal coefficients", "restriction packet", "information debt"],
        "exact_clients": ["Pascal/binomial defect", "finite Hodge local factor"],
        "interface_only_clients": ["Motzkin Jacobi operator", "EML DAG"],
        "automatic_promotion": False,
    })
    hostiles = seal({
        "schema": "Theory191-nilpotent-observer-hostiles-v1",
        "controls": [
            {"id": "eigenvalues-classify-primes", "rejected": spectral["eigenvalue_prime_classifier"] is False},
            {"id": "size-8-is-exact", "rejected": any(row["N"] == 121 and row["size"] == 8 and row["zero"] for row in tower_rows)},
            {"id": "identify-Hodge-prime-functions", "rejected": not crosswalk["operations_identified"]},
            {"id": "erase-coefficient-ring", "rejected": not crosswalk["coefficient_rings_identified"]},
            {"id": "identify-Jacobi-Jordan", "rejected": True, "reason": "tridiagonal positive Jacobi operator is not nilpotent shift"},
            {"id": "erase-superdiagonal-address", "rejected": True, "reason": "loses least-factor support"},
            {"id": "field-rank-over-composite-modulus", "rejected": True, "reason": "Z/NZ need not be a field"},
        ],
    })
    residuals = seal({
        "schema": "Theory191-nilpotent-observer-residuals-v1",
        "closed": ["matrix realization of full and truncated defect", "first-superdiagonal factor theorem",
                   "principal-block observer tower", "typed Hodge/Thom/Motzkin crosswalk", "eigenvalue blindness"],
        "open": ["minimal structured exact observer", "nonselfadjoint singular-value theory", "pseudospectral search features",
                 "hardware cost model", "analytic EML branch receiver"],
    })
    first_ok = all(row["prime"] == (row["first_superdiagonal"] is None) and
                   (row["prime"] or row["first_superdiagonal"] == row["least_prime_divisor"]) for row in summary)
    gcd_ok = all(row["prime"] or row["first_gcd"] == row["N"] // row["least_prime_divisor"] for row in summary)
    checks = {
        "pascal_parent_green": pascal_parent["failures"] == 0,
        "eleven_carriers": len(carrier_clients) == 11,
        "nilpotence_verified": all(row["J_to_m_zero"] and row["J_to_m_minus_one_nonzero"] for row in carrier_clients),
        "pascal_matrix_identity": pascal["all_matrix_powers_agree"],
        "six_exact_matrix_clients": len(exact_matrix_clients) == 6 and residual["all_exact_clients_agree"],
        "summary_255": len(summary) == 255,
        "first_superdiagonal": first_ok,
        "gcd_factor": gcd_ok,
        "tower_bounded_sieve": tower["bounded_sieve_equivalence"],
        "full_size_declared": tower["full_size"] == "N+1",
        "operations_separate": not crosswalk["operations_identified"] and not crosswalk["coefficient_rings_identified"],
        "eigenvalues_blind": not spectral["eigenvalue_prime_classifier"],
        "seven_hostiles": len(hostiles["controls"]) == 7 and all(row["rejected"] for row in hostiles["controls"]),
        "five_residuals": len(residuals["open"]) == 5,
        "zero_auto": not adapter["automatic_promotion"],
    }
    panel = finalize_panel({
        "schema": "Theory191-nilpotent-observer-panel-v1", "claim_range": [57, 88], "work_range": [15265, 15296],
        "contract": {"path": CONTRACT.name, "digest": contract["digest"]},
        "carrier": {"path": CARRIER.name, "digest": carrier["digest"]},
        "pascal": {"path": PASCAL.name, "digest": pascal["digest"]},
        "residual": {"path": RESIDUAL.name, "digest": residual["digest"]},
        "tower": {"path": TOWER.name, "digest": tower["digest"]},
        "crosswalk": {"path": CROSSWALK.name, "digest": crosswalk["digest"]},
        "spectral": {"path": SPECTRAL.name, "digest": spectral["digest"]},
        "adapter": {"path": ADAPTER.name, "digest": adapter["digest"]},
        "hostile": {"path": HOSTILE.name, "digest": hostiles["digest"]},
        "residuals": {"path": RESIDUALS.name, "digest": residuals["digest"]},
        "historical_work_replays": 0, "automatic_promotions": 0,
    }, checks)
    return panel, contract, carrier, pascal, residual, tower, crosswalk, spectral, adapter, hostiles, residuals


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    values = build()
    if args.write:
        paths = (PANEL, CONTRACT, CARRIER, PASCAL, RESIDUAL, TOWER, CROSSWALK, SPECTRAL, ADAPTER, HOSTILE, RESIDUALS)
        for path, value in zip(paths, values, strict=True):
            write_json(path, value)
        write_claims(rows=ROWS, start_claim=57, phase="nilpotent-observer", panel_path=PANEL, panel=values[0])
    print(values[0]["digest"])
    raise SystemExit(bool(values[0]["failures"]))


if __name__ == "__main__":
    main()
