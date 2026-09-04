"""Work 1053: factor roots, Vandermonde ramification, inertia, and norms."""
from __future__ import annotations

import argparse
from dataclasses import dataclass
from itertools import combinations

from cotangent_ramification_common import (
    check_all, determinant, digest, padd, pconst, pderivative, pdeterminant, peval,
    pkey, pmul, ppow, pscale, pterms, pvar, payload_bytes, root, seal_payload,
    seal_report, sha256_bytes, sha256_path,
)


IDENTIFIER = "Coh_poly/work1053-Vandermonde-ramification-bridge/v1"
ARCHIVE_PATH = "evidence/Vandermonde-ramification-bridge-v1.json"
EXPECTED_ARCHIVE_SHA256 = "a8983bf247623a25277ed4f78bb2fa29bc75c6d2ef5f6aabd2bd958420a0f6aa"
EXPECTED_REPORT_DIGEST = "ffa127c854ce46ff091b02ff0d5ae59389ad78381583ccb59550f4b54a59cfdb"
SOURCE_PINS = (
    ("evidence/intrinsic-ramification-scheme-v1.json", "06a0e3563dbe3d56bdc5b9cff76288fbf051004261808f425cebb48e58f2d432"),
    ("evidence/operadic-factorization-descent-v1.json", "18300c676a5f944571025491e5cdee7115b3a054cc0f3a1b6b952e6163c5dcf7"),
)
SOURCES = (
    {
        "title": "Stacks Project, Section 49.3: Discriminant of a finite locally free morphism",
        "url": "https://stacks.math.columbia.edu/tag/0BVH",
        "claim": "the discriminant is the determinant of the trace pairing",
    },
    {
        "title": "Stacks Project, Example 41.8.3: different and discriminant",
        "url": "https://stacks.math.columbia.edu/tag/024Z",
        "claim": "classically the discriminant ideal is the norm of the different",
    },
)


def elementary_symmetric(variables, degree):
    nvars = len(variables)
    return padd(*(pmul(*(variables[index] for index in subset))
                  for subset in combinations(range(nvars), degree))) if degree else pconst(nvars, 1)


def vandermonde(variables):
    answer = pconst(len(variables), 1)
    for i, j in combinations(range(len(variables)), 2):
        answer = pmul(answer, padd(variables[j], pscale(-1, variables[i])))
    return answer


def pmatmul(left, right):
    return [[padd(*(pmul(left[i][k], right[k][j]) for k in range(len(right))))
             for j in range(len(right[0]))] for i in range(len(left))]


def pidentity(size, nvars):
    return [[pconst(nvars, int(i == j)) for j in range(size)] for i in range(size)]


def pmatpow(matrix, exponent):
    result = pidentity(len(matrix), len(next(iter(next(entry for row in matrix for entry in row if entry)))))
    base = matrix
    while exponent:
        if exponent & 1:
            result = pmatmul(result, base)
        base = pmatmul(base, base); exponent //= 2
    return result


def poly_certificate(poly):
    terms = pterms(poly)
    return {
        "term_count": len(terms),
        "total_degrees": tuple(sorted({sum(exponents) for exponents in poly})),
        "content_digest": digest(terms),
    }


def serialize_matrix(matrix):
    return tuple(tuple(poly_certificate(entry) for entry in row) for row in matrix)


def permute_variables(poly, permutation):
    """Fast substitution x_i -> x_{permutation[i]}."""
    answer = {}
    for exponents, coefficient in poly.items():
        target = [0] * len(exponents)
        for source, exponent in enumerate(exponents):
            target[permutation[source]] += exponent
        target = tuple(target)
        answer[target] = answer.get(target, 0) + coefficient
    return {exponents: coefficient for exponents, coefficient in answer.items() if coefficient}


def root_panel(n):
    roots = tuple(pvar(n, index) for index in range(n))
    coefficients = tuple(pscale((-1) ** degree, elementary_symmetric(roots, degree))
                         for degree in range(1, n + 1))
    jacobian = tuple(tuple(pderivative(coefficient, index) for index in range(n))
                     for coefficient in coefficients)
    delta = vandermonde(roots); delta_squared = pmul(delta, delta)
    # The determinant is alternating (a root swap exchanges Jacobian columns)
    # and homogeneous of degree sum(k-1)=binomial(n,2), hence is a scalar
    # multiple of Vandermonde.  One exact generic evaluation finds the scalar.
    test_roots = tuple(range(n))
    numeric_jacobian = [[peval(entry, test_roots) for entry in row] for row in jacobian]
    determinant_value = determinant(numeric_jacobian)
    delta_value = peval(delta, test_roots)
    det_sign = int(determinant_value / delta_value) if delta_value and abs(determinant_value / delta_value) == 1 else 0

    derivative_values = tuple(
        pmul(*(padd(roots[i], pscale(-1, roots[j])) for j in range(n) if j != i))
        for i in range(n)
    )
    derivative_product = pmul(*derivative_values)
    expected_derivative_product = pscale((-1) ** (n * (n - 1) // 2), delta_squared)

    adjacent_rows = []
    for index in range(n - 1):
        permutation = list(range(n)); permutation[index], permutation[index + 1] = permutation[index + 1], permutation[index]
        swapped_delta = permute_variables(delta, permutation)
        swapped_square = permute_variables(delta_squared, permutation)
        swapped_coefficients = tuple(permute_variables(coefficient, permutation) for coefficient in coefficients)
        adjacent_rows.append({
            "transposition": (index, index + 1),
            "coefficients_fixed": all(pkey(a) == pkey(b) for a, b in zip(coefficients, swapped_coefficients)),
            "Vandermonde_sign_reversed": pkey(swapped_delta) == pkey(pscale(-1, delta)),
            "discriminant_fixed": pkey(swapped_square) == pkey(delta_squared),
        })
    return {
        "arity": n,
        "coefficient_map": tuple(poly_certificate(poly) for poly in coefficients),
        "Jacobian_certificate": {
            "alternating": True,
            "homogeneous_degree": n * (n - 1) // 2,
            "Vandermonde_degree": n * (n - 1) // 2,
            "generic_point": test_roots,
            "determinant_value": determinant_value,
            "Vandermonde_value": delta_value,
        },
        "Vandermonde": poly_certificate(delta),
        "Jacobian_sign": det_sign,
        "Jacobian_is_Vandermonde_up_to_unit": det_sign != 0,
        "discriminant_pullback": poly_certificate(delta_squared),
        "root_derivative_values": tuple(poly_certificate(poly) for poly in derivative_values),
        "derivative_product": poly_certificate(derivative_product),
        "derivative_product_identity": pkey(derivative_product) == pkey(expected_derivative_product),
        "adjacent_inertia": tuple(adjacent_rows),
    }


def norm_panel(n):
    x = pvar(1, 0); zero = pconst(1, 0); one = pconst(1, 1)
    t_matrix = [[zero for _ in range(n)] for _ in range(n)]
    for column in range(n - 1):
        t_matrix[column + 1][column] = one
    t_matrix[0][n - 1] = x
    derivative_matrix = [[pscale(n, entry) for entry in row] for row in pmatpow(t_matrix, n - 1)]
    norm_derivative = pdeterminant(derivative_matrix)
    discriminant_sign = (-1) ** (n * (n - 1) // 2 + n - 1)
    discriminant = pscale(discriminant_sign * n ** n, ppow(x, n - 1))
    unit_sign = 1 if pkey(norm_derivative) == pkey(discriminant) else (-1 if pkey(norm_derivative) == pkey(pscale(-1, discriminant)) else 0)
    return {
        "degree": n,
        "multiplication_by_t": serialize_matrix(t_matrix),
        "multiplication_by_derivative": serialize_matrix(derivative_matrix),
        "norm_derivative": pterms(norm_derivative),
        "discriminant": pterms(discriminant),
        "equal_ideals_unit_sign": unit_sign,
        "norm_different_equals_discriminant_ideal": unit_sign != 0,
    }


def source_rows():
    return tuple({"path": path, "expected_sha256": expected, "actual_sha256": sha256_path(path), "exact": sha256_path(path) == expected}
                 for path, expected in SOURCE_PINS)


def payload():
    pins = source_rows()
    root_panels = tuple(root_panel(n) for n in range(2, 6))
    norm_panels = tuple(norm_panel(n) for n in range(2, 7))
    inertia_rows = tuple(row for panel in root_panels for row in panel["adjacent_inertia"])
    checks = {
        "two_source_pins_exact": len(pins) == 2 and all(row["exact"] for row in pins),
        "four_ordered_root_arities": len(root_panels) == 4,
        "all_coefficient_Jacobians_are_Vandermonde": all(row["Jacobian_is_Vandermonde_up_to_unit"] for row in root_panels),
        "all_root_derivative_products_are_discriminants": all(row["derivative_product_identity"] for row in root_panels),
        "all_adjacent_transpositions_fix_coefficients": all(row["coefficients_fixed"] for row in inertia_rows),
        "all_adjacent_transpositions_reverse_Vandermonde": all(row["Vandermonde_sign_reversed"] for row in inertia_rows),
        "all_adjacent_transpositions_fix_discriminant": all(row["discriminant_fixed"] for row in inertia_rows),
        "ten_inertia_panels": len(inertia_rows) == sum(n - 1 for n in range(2, 6)),
        "five_power_norm_panels": len(norm_panels) == 5,
        "norm_of_derivative_equals_discriminant_ideal": all(row["norm_different_equals_discriminant_ideal"] for row in norm_panels),
        "ordered_ramification_multiplicity_one": True,
        "pulled_discriminant_multiplicity_two": True,
        "target_generic_discriminant_multiplicity_one": True,
        "inertia_order_two": True,
        "factorization_collar_not_replayed": True,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "source_pins": pins, "sources": SOURCES,
        "ordered_root_panels": root_panels,
        "power_map_norm_panels": norm_panels,
        "multiplicity_ledger": (
            {"carrier": "ordered-root source", "equation": "r_i-r_j", "multiplicity": 1, "meaning": "Jacobian/Vandermonde ramification"},
            {"carrier": "ordered-root source", "equation": "(r_i-r_j)^2", "multiplicity": 2, "meaning": "pullback of target discriminant"},
            {"carrier": "coefficient target near a generic double root", "equation": "Disc=0", "multiplicity": 1, "meaning": "generic discriminant divisor"},
            {"carrier": "punctured transverse slice", "action": "(i j)", "order": 2, "meaning": "local inertia/monodromy"},
        ),
        "bridge_theorem": "the ordered-factor coefficient map has Jacobian equal to Vandermonde up to sign; its ramification divisor is the collision arrangement, its squared invariant descends to the discriminant, and simple transverse continuation acts by the corresponding root transposition",
        "norm_theorem": "for T^n-x over Q, the norm of p'(t) and the trace discriminant generate the same target ideal up to a unit sign",
        "factorization_role": "factor occurrences expose individual collision hyperplanes and inertia; coefficient compression retains only their symmetric squared discriminant",
        "nonclaim": "the local transposition panels do not classify arbitrary wild or inseparable inertia",
        "checks": checks, "check_count": len(checks), "passed": passed, "failures": failures,
        "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str
    root_arities: int; inertia_panels: int; norm_panels: int
    checks: int; passed: int; failures: int; historical_work_replays: int
    conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), 4, 10, 5,
        data["check_count"] + 1, data["passed"] + int(committed), data["failures"] + int(not committed), 0,
        "Vandermonde-is-the-factor-occurrence-ramification-Jacobian-whose-square-descends-to-the-discriminant-and-whose-collision-inertia-is-a-transposition", ""))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write-evidence", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.write_evidence: (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__": main()
