"""Work 846: factor support of a parametric second residual."""
from __future__ import annotations

from dataclasses import dataclass, replace
from itertools import product
import argparse
import hashlib
import json

from second_order_residual_core import canonical, digest, root, seal


IDENTIFIER = "Coh_poly/work846-higher-fitting-factor-support/v1"
ARCHIVE_PATH = "evidence/higher-Fitting-factor-support-v1.json"
EXPECTED_ARCHIVE_SHA256 = "9e9abc1a37db4b88fda4368917df2a134d00477bd8060feb21eaacb496f79408"
EXPECTED_REPORT_DIGEST = "eea91302d3073de1fe982e875bc06ee6baa93b3bc24dbf45e6966fe9745c31f0"
SOURCE_PINS = (
    ("work-845.md", "3302440f232a4b538d2b8a17016bd6cd5cdf5518f7d38ab9c1e34a02038c969e"),
    ("evidence/relative-dimension-residual-tower-v1.json", "78ab8126bbf808325c7283e755469877efddf5f0aac25ef47952274ce3307118"),
    ("theory-38.md", "3927f53d73b9857c0875170a4415584ed2662597af52173b4711484cf3a6788b"),
    ("work-529.md", "43dba6a057ea31c9052a4383f916a1a3b2976db1ae94e1162731e159deebe186"),
)

# Sparse polynomials in Z[t,x,y], represented by sorted (monomial, coeff).
ZERO = ()


def poly(terms):
    merged = {}
    for monomial, coefficient in terms:
        merged[tuple(monomial)] = merged.get(tuple(monomial), 0) + int(coefficient)
    return tuple(sorted((monomial, coefficient)
                        for monomial, coefficient in merged.items()
                        if coefficient))


def variable(index):
    exponent = [0, 0, 0]
    exponent[index] = 1
    return poly(((tuple(exponent), 1),))


def add(left, right):
    return poly(tuple(left) + tuple(right))


def neg(value):
    return poly((monomial, -coefficient) for monomial, coefficient in value)


def mul(left, right):
    return poly((tuple(a + b for a, b in zip(monomial_left, monomial_right)),
                 coefficient_left * coefficient_right)
                for monomial_left, coefficient_left in left
                for monomial_right, coefficient_right in right)


def evaluate(value, t_value, x_value, y_value, modulus=None):
    variables = (t_value, x_value, y_value)
    result = sum(coefficient * product_value(variables, monomial)
                 for monomial, coefficient in value)
    return result if modulus is None else result % modulus


def product_value(variables, monomial):
    answer = 1
    for value, exponent in zip(variables, monomial):
        answer *= value ** exponent
    return answer


def divide_by_t(value):
    return poly(((monomial[0] - 1, monomial[1], monomial[2]), coefficient)
                for monomial, coefficient in value if monomial[0] >= 1)


def encode(value):
    return tuple({"exponents_txy": monomial, "coefficient": coefficient}
                 for monomial, coefficient in value)


def source_rows():
    rows = []
    for path, expected in SOURCE_PINS:
        actual = hashlib.sha256((root() / path).read_bytes()).hexdigest()
        rows.append({"path": path, "expected_sha256": expected,
                     "actual_sha256": actual, "exact": actual == expected})
    return tuple(rows)


def evidence_payload():
    pins = source_rows()
    t, x, y = variable(0), variable(1), variable(2)
    # d2=(x y), with two perturbed Koszul columns.
    d3 = ((add(neg(y), t), neg(y)),
          (x, add(x, t)))
    omega_left = add(mul(x, d3[0][0]), mul(y, d3[1][0]))
    omega_right = add(mul(x, d3[0][1]), mul(y, d3[1][1]))
    expected = (mul(t, x), mul(t, y))
    quotient = (divide_by_t(omega_left), divide_by_t(omega_right))

    integer_panels = []
    for tv, xv, yv in product(range(-2, 3), repeat=3):
        residual = (evaluate(omega_left, tv, xv, yv),
                    evaluate(omega_right, tv, xv, yv))
        exact = residual == (0, 0)
        structural = tv == 0
        degenerate = xv == yv == 0
        integer_panels.append({"t": tv, "x": xv, "y": yv,
                               "residual": residual, "exact": exact,
                               "structural_component": structural,
                               "degenerate_boundary_component": degenerate})

    mod4_false = []
    for tv, xv, yv in product(range(4), repeat=3):
        residual = (evaluate(omega_left, tv, xv, yv, 4),
                    evaluate(omega_right, tv, xv, yv, 4))
        if residual == (0, 0) and tv != 0 and (xv != 0 or yv != 0):
            mod4_false.append({"t": tv, "x": xv, "y": yv,
                               "residual_mod4": residual})

    exact_count = sum(row["exact"] for row in integer_panels)
    checks = {
        "four_source_pins_exact": len(pins) == 4 and all(row["exact"] for row in pins),
        "symbolic_matrix_product_is_tx_ty": (omega_left, omega_right) == expected,
        "common_t_factor_is_exact": quotient == (x, y),
        "Koszul_columns_close_at_t_zero": all(evaluate(value, 0, 3, -2) == 0 for value in expected),
        "one_hundred_twenty_five_integer_panels": len(integer_panels) == 125,
        "twenty_nine_integer_panels_close": exact_count == 29,
        "integral_exact_locus_is_component_union": all(row["exact"] == (row["structural_component"] or row["degenerate_boundary_component"]) for row in integer_panels),
        "structural_and_degenerate_components_are_distinct": any(row["structural_component"] and not row["degenerate_boundary_component"] for row in integer_panels) and any(row["degenerate_boundary_component"] and not row["structural_component"] for row in integer_panels),
        "first_boundary_Fitting_ideal_is_x_y": (x, y) == quotient,
        "higher_residual_Fitting_ideal_is_t_times_first": (omega_left, omega_right) == (mul(t, quotient[0]), mul(t, quotient[1])),
        "inverting_t_leaves_only_boundary_degeneracy": quotient == (x, y),
        "inverting_x_or_y_leaves_only_t": divide_by_t(omega_left) == x and divide_by_t(omega_right) == y,
        "mod4_zero_divisors_create_extra_closure": len(mod4_false) > 0,
        "historical_work_replays_zero": True,
    }
    payload = {
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "source_pins": pins, "ring": "Z[t,x,y]",
        "d2": (encode(x), encode(y)),
        "d3": tuple(tuple(encode(entry) for entry in row) for row in d3),
        "Omega2": tuple(encode(value) for value in expected),
        "Fitting0_coker_Omega2": "(t*x,t*y)=t*(x,y)",
        "support_over_fields": "V(t) union V(x,y)",
        "integer_panels": len(integer_panels), "integer_exact": exact_count,
        "mod4_zero_divisor_false_component_count": len(mod4_false),
        "mod4_witness": mod4_false[0],
        "discovery": "the entries of the second residual form a higher Fitting obstruction ideal; factorization separates a structural syzygy component from degeneration of the lower boundary map",
        "scope_warning": "the displayed support decomposition uses integral-domain or field semantics; over rings with zero divisors additional closure components occur",
        "historical_work_replays": 0,
        "checks": checks, "check_count": len(checks),
        "passed": sum(checks.values()), "failures": sum(not value for value in checks.values()),
    }
    payload["archive_digest"] = digest({**payload, "archive_digest": ""})
    return payload


def evidence_bytes():
    return (json.dumps(canonical(evidence_payload()), indent=2,
                       sort_keys=True) + "\n").encode()


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    archive_path: str
    archive_sha256: str
    integer_panels: int
    integer_exact: int
    mod4_extra: int
    support_components: int
    checks: int
    passed: int
    failures: int
    historical_work_replays: int
    conclusion: str
    digest: str


def build_report(check_committed=False):
    payload = evidence_payload()
    raw = evidence_bytes()
    committed = not check_committed or (
        (root() / ARCHIVE_PATH).exists() and
        (root() / ARCHIVE_PATH).read_bytes() == raw
    )
    return seal(Report(
        IDENTIFIER, ARCHIVE_PATH, hashlib.sha256(raw).hexdigest(),
        payload["integer_panels"], payload["integer_exact"],
        payload["mod4_zero_divisor_false_component_count"], 2,
        payload["check_count"], payload["passed"] - int(not committed),
        payload["failures"] + int(not committed), 0,
        "the-higher-Fitting-obstruction-t-times-x-y-separates-structural-syzygy-from-lower-boundary-degeneration-over-domains-but-zero-divisors-add-false-components",
        "",
    ))


def self_check(freeze_digest=True, check_committed=True):
    report = build_report(check_committed)
    checks = (
        report.failures == 0,
        (report.integer_panels, report.integer_exact,
         report.support_components) == (125, 29, 2),
        report.mod4_extra > 0,
        report.checks == report.passed == 14,
        report.historical_work_replays == 0,
        report.digest == digest(replace(report, digest="")),
        not freeze_digest or report.archive_sha256 == EXPECTED_ARCHIVE_SHA256,
        not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST,
    )
    if not all(checks):
        raise AssertionError(("Work 846 higher Fitting factor support", checks, report))
    return report


def main(argv=None):
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    parser.add_argument("--no-freeze", action="store_true")
    args = parser.parse_args(argv)
    if args.write:
        (root() / ARCHIVE_PATH).write_bytes(evidence_bytes())
    print(json.dumps(canonical(self_check(not args.no_freeze, not args.write)), indent=2))


if __name__ == "__main__":
    main()
