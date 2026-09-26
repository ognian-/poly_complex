"""Exact finite companions, not an executable model of the native W.

The two hostile ordinary algebras intentionally disagree on multiplication.
The CLI prints a compact receipt; it does not mutate publication records.
"""

from __future__ import annotations

import argparse
from fractions import Fraction
import hashlib
import itertools
import json
from pathlib import Path
import platform

import sympy as sp


ROOT = Path(__file__).resolve().parents[1]
BASELINE = "1fd7628b9eb45ddcae11f29fe488acfa0f285779"
DESIGN = ROOT / "theory283-solid-design.json"
ADDENDUM = ROOT / "theory283-solid-design-addendum.json"
x, y = sp.symbols("x y")


def file_digest(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def literal_bound(value):
    if type(value) is not int:
        raise TypeError("literal integer required")
    if not 0 <= value <= 5:
        raise ValueError("frozen polynomial degree range is 0..5")
    return value


def _clean(values):
    return {key: Fraction(value) for key, value in values.items() if value}


def _add_dict(left, right):
    result = dict(left)
    for key, value in right.items():
        result[key] = result.get(key, Fraction(0)) + value
    return _clean(result)


def element(scalar=None, tensor=None):
    """Scalar z^i and tensor source^i target^j finite Laurent coordinates."""
    return (_clean(scalar or {}), _clean(tensor or {}))


def add(left, right):
    return (_add_dict(left[0], right[0]), _add_dict(left[1], right[1]))


def neg(value):
    return ({k: -v for k, v in value[0].items()},
            {k: -v for k, v in value[1].items()})


def subtract(left, right):
    return add(left, neg(right))


def multiply(left, right, variant):
    if variant not in ("square_zero", "constant_term_rank_one"):
        raise ValueError("unknown hostile algebra variant")
    scalar, tensor = {}, {}

    def accumulate(target, key, coefficient):
        target[key] = target.get(key, Fraction(0)) + coefficient

    for i, a in left[0].items():
        for j, b in right[0].items():
            accumulate(scalar, i + j, a * b)
        for (j, k), b in right[1].items():
            accumulate(tensor, (j, k + i), a * b)
    for (i, j), a in left[1].items():
        for k, b in right[0].items():
            accumulate(tensor, (i + k, j), a * b)
        if variant == "constant_term_rank_one":
            for (k, ell), b in right[1].items():
                if i + ell == 0:
                    accumulate(tensor, (k, j), a * b)
    return element(scalar, tensor)


def commutator(left, right, variant):
    return subtract(multiply(left, right, variant),
                    multiply(right, left, variant))


def diagonal(tensor):
    result = {}
    for (i, j), value in tensor.items():
        result[i + j] = result.get(i + j, Fraction(0)) + value
    return _clean(result)


def polynomial_packet(bound):
    literal_bound(bound)
    inputs = [(i, j) for i in range(bound + 1) for j in range(bound + 1)]
    polynomials = [x - y, x**2 + x*y + y**2]
    rows = []
    for factor in polynomials:
        degree = sp.Poly(factor, x, y).total_degree()
        outputs = [(i, j) for i in range(bound + degree + 1)
                   for j in range(bound + degree + 1)]
        expanded = [sp.Poly(factor*x**i*y**j, x, y) for i, j in inputs]
        matrix = sp.Matrix([[poly.coeff_monomial(x**i*y**j)
                             for poly in expanded] for i, j in outputs])
        rows.append({"factor": str(factor), "rank": matrix.rank(),
                     "columns": len(inputs), "full_rank": matrix.rank() == len(inputs)})
    truncated = sp.Matrix([[sp.Poly((x-y)*x**i*y**j, x, y)
                            .coeff_monomial(x**a*y**b)
                            for i, j in inputs] for a, b in inputs])
    return {"degree": bound, "polynomials": rows,
            "truncation_hostile_detected": truncated.rank() < len(inputs),
            "diagonal_algebraic_hostile": sp.expand((x-y).subs(x, y)) == 0}


def divided_difference_packet():
    polynomial = []
    for n in range(1, 9):
        dd = sum(x**j*y**(n-1-j) for j in range(n))
        polynomial.append(sp.expand((x-y)*dd-(x**n-y**n)) == 0)
    rational_examples = [1/x, (x**2+1)/(x-1), (x+2)/(x**2+3)]
    rational = []
    for value in rational_examples:
        target = value.subs(x, y)
        difference = sp.cancel((value-target)/(x-y))
        rational.append(sp.cancel((x-y)*difference-value+target) == 0)
    jacobi = [sp.expand((x**a-y**a)*(x**b-y**b)
                        -(x**b-y**b)*(x**a-y**a)) == 0
              for a in range(1, 6) for b in range(1, 6)]
    return {"polynomial_identities": len(polynomial),
            "rational_identities": len(rational),
            "commuting_scalar_jacobi_identities": len(jacobi),
            "all_passed": all(polynomial+rational+jacobi)}


def hostile_packet():
    basis = [element({i: 1}) for i in range(-1, 2)]
    basis += [element(tensor={(i, j): 1})
              for i in range(-1, 2) for j in range(-1, 2)]
    one = element({0: 1})
    tau = element({1: 1})
    q = element(tensor={(-1, 0): 1})
    e = element(tensor={(0, 0): 1})
    f = element(tensor={(-1, 1): 1})
    expected_n = subtract(e, f)
    results = []
    for variant in ("square_zero", "constant_term_rank_one"):
        associativity = all(
            multiply(multiply(a, b, variant), c, variant)
            == multiply(a, multiply(b, c, variant), variant)
            for a, b, c in itertools.product(basis, repeat=3))
        identity = all(multiply(one, a, variant) == a
                       and multiply(a, one, variant) == a for a in basis)
        n = commutator(q, tau, variant)
        independence = all(commutator(add(q, a), tau, variant) == n
                           for a in basis[:3])
        n_squared = multiply(n, n, variant)
        n_cubed = multiply(n_squared, n, variant)
        canonical_diagonal_zero = diagonal(n[1]) == {}
        if variant == "square_zero":
            product_control = n_squared == element()
            unit_control = (multiply(subtract(one, n), add(one, n), variant) == one
                            and multiply(add(one, n), subtract(one, n), variant) == one)
            nonclosure_control = None
        else:
            product_control = n_squared == add(e, f) and n_cubed == n
            unit_control = multiply(subtract(one, n), e, variant) == element() and e != element()
            nonclosure_control = diagonal(n_squared[1]) == {0: Fraction(2)}
        checks = [associativity, identity, n == expected_n, independence,
                  canonical_diagonal_zero, product_control, unit_control]
        if nonclosure_control is not None:
            checks.append(nonclosure_control)
        results.append({
            "variant": variant, "basis_size": len(basis),
            "associativity_triples": len(basis)**3,
            "associative_on_frozen_basis": associativity,
            "identity_on_frozen_basis": identity,
            "canonical_commutator_matches_source_minus_target": n == expected_n,
            "lift_independence": independence,
            "canonical_commutator_has_zero_diagonal": canonical_diagonal_zero,
            "incompatible_product_verified": product_control,
            "unit_or_nonunit_control_verified": unit_control,
            "commutator_nonclosure_control": nonclosure_control,
            "all_passed": all(checks),
        })
    return results


def run_frozen():
    design = json.loads(DESIGN.read_text())
    addendum = json.loads(ADDENDUM.read_text())
    expected_bounds = {
        "polynomial_degree_boxes": [0, 5], "divided_difference_powers": [1, 8],
        "jacobi_scalar_powers": [1, 5], "hostile_basis_laurent_exponents": [-1, 1],
        "hostile_algebra_variants": ["square_zero", "constant_term_rank_one"],
    }
    if design["baseline"] != BASELINE or design["bounds"] != expected_bounds:
        raise ValueError("frozen design mismatch")
    if design["automatic_promotions"] != 0 or addendum["automatic_promotions"] != 0:
        raise ValueError("authority guard mismatch")
    for filename, expected in design["dependency_sha256"].items():
        if file_digest(ROOT / filename) != expected:
            raise ValueError(f"dependency digest changed: {filename}")
    source = ROOT / design["source"]["path"]
    if file_digest(source) != design["source"]["sha256"]:
        raise ValueError("inherited source digest changed")
    polynomials = [polynomial_packet(bound) for bound in range(6)]
    differences = divided_difference_packet()
    hostiles = hostile_packet()
    checks = {
        "polynomial_torsion_free_companions": all(
            all(item["full_rank"] for item in row["polynomials"])
            and row["truncation_hostile_detected"]
            and row["diagonal_algebraic_hostile"] for row in polynomials),
        "divided_differences_and_jacobi": differences["all_passed"],
        "matched_hostile_algebras": all(row["all_passed"] for row in hostiles),
    }
    result = {
        "schema": "Theory283-solid-receipt-v1", "baseline": BASELINE,
        "automatic_promotions": 0, "authority": "computational finite companions only",
        "independent_mathematical_families": 1,
        "design_sha256": file_digest(DESIGN), "addendum_sha256": file_digest(ADDENDUM),
        "environment": {"python": platform.python_version(), "sympy": sp.__version__},
        "artifact_sha256": {name: file_digest(ROOT / name) for name in
            ("apoly/theory283_solid.py", "test_theory283_solid.py", "theory283-solid.md")},
        "checks": checks, "passed": all(checks.values()),
        "polynomials": polynomials, "divided_differences": differences,
        "hostile_algebras": hostiles,
        "native_category_executed": False, "full_native_multiplication_computed": False,
        "source_mirror_mutated": False,
    }
    result["digest"] = hashlib.sha256(json.dumps(result, sort_keys=True,
        separators=(",", ":")).encode()).hexdigest()
    return result


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--run-frozen", action="store_true", required=True)
    parser.parse_args()
    print(json.dumps(run_frozen(), indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
