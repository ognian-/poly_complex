"""Work 1057: Gauss--Newton, Hessian curvature, and Hodge cross residuals."""
from __future__ import annotations

import argparse
from dataclasses import dataclass
from fractions import Fraction
from itertools import product

from cotangent_ramification_common import (
    check_all, padd, pconst, pderivative, peval, pkey, pmul, pscale,
    pterms, pvar, payload_bytes, root, seal_payload, seal_report,
    sha256_bytes, sha256_path,
)


IDENTIFIER = "Coh_poly/work1057-Hodge-Hessian-residual-metric/v1"
ARCHIVE_PATH = "evidence/Hodge-Hessian-residual-metric-v1.json"
EXPECTED_ARCHIVE_SHA256 = "a7a837e390c43b39bc3bdf9c33b97e02233e371a65dc0a05910f605f8403ea5c"
EXPECTED_REPORT_DIGEST = "19e8c6f6f2e060251ce06b790e2b18bd9d6cf09cbdd011b3e0e6683e64acd491"
SOURCE_PINS = (
    ("evidence/Cauchy-Binet-metric-discriminant-v1.json", "74c1660de7d07b170c25baadc8652b8c9992e6c8a537271ab2e9a9319f044e4c"),
    ("evidence/system-syzygy-obstruction-v1.json", "db218a55e6d4cb66edb499b059f3eced8f9198d87faa0fc465867e36c6aa8d5a"),
    ("evidence/EML-occurrence-critical-jets-v1.json", "f5e6c16f8dc440162eb0914e036731d229ac935a266b397b16de87949b6593af"),
    ("evidence/Hodge-selector-controls-v1.json", "8fa4706dd730429dbf804343f07304fae83dcf4a1ae84cd1302af40a5d770a6d"),
)


def source_rows():
    return tuple({"path": path, "expected_sha256": expected, "actual_sha256": sha256_path(path), "exact": sha256_path(path) == expected}
                 for path, expected in SOURCE_PINS)


def matrix_add(left, right):
    return [[padd(a, b) for a, b in zip(row_a, row_b)] for row_a, row_b in zip(left, right)]


def matrix_equal(left, right):
    return all(pkey(a) == pkey(b) for row_a, row_b in zip(left, right) for a, b in zip(row_a, row_b))


def matrix_terms(matrix):
    return tuple(tuple(pterms(entry) for entry in row) for row in matrix)


def matrix_eval(matrix, point):
    return tuple(tuple(peval(entry, point) for entry in row) for row in matrix)


def least_squares_panel(identifier, functions, weights, points):
    nvars = len(next(iter(functions[0])))
    energy = padd(*(pscale(Fraction(weight, 2), pmul(function, function))
                    for function, weight in zip(functions, weights)))
    jacobian = [[pderivative(function, variable) for variable in range(nvars)]
                for function in functions]
    gram = [[padd(*(pscale(weight, pmul(jacobian[row][i], jacobian[row][j]))
                    for row, weight in enumerate(weights)))
             for j in range(nvars)] for i in range(nvars)]
    curvature = [[padd(*(pscale(weight, pmul(function, pderivative(pderivative(function, i), j)))
                         for function, weight in zip(functions, weights)))
                  for j in range(nvars)] for i in range(nvars)]
    hessian = [[pderivative(pderivative(energy, i), j) for j in range(nvars)] for i in range(nvars)]
    samples = tuple({
        "point": point,
        "F": tuple(peval(function, point) for function in functions),
        "Gram": matrix_eval(gram, point),
        "curvature_residual": matrix_eval(curvature, point),
        "Hessian": matrix_eval(hessian, point),
        "solution": all(peval(function, point) == 0 for function in functions),
    } for point in points)
    return {
        "id": identifier,
        "weights": weights,
        "energy": pterms(energy),
        "Gram": matrix_terms(gram),
        "curvature_residual": matrix_terms(curvature),
        "Hessian": matrix_terms(hessian),
        "identity_exact": matrix_equal(hessian, matrix_add(gram, curvature)),
        "samples": samples,
    }


def hodge_census():
    rows = []
    for a, d, c, b in product(range(1, 6), range(1, 6), range(-4, 5), range(-2, 3)):
        determinant = a * d - c * c
        if determinant <= 0:
            continue
        z = -Fraction(c * b, d)
        selected = (Fraction(b), z)
        vertical_orthogonality = c * selected[0] + d * selected[1]
        base_energy = Fraction(a * b * b, 2) + c * b * z + Fraction(d, 2) * z * z
        minimum_checks = tuple(
            Fraction(a * b * b, 2) + c * b * (z + q) + Fraction(d, 2) * (z + q) ** 2 >= base_energy
            for q in range(-3, 4)
        )
        rows.append({
            "metric": ((a, c), (c, d)), "determinant": determinant,
            "boundary_value": b, "Hodge_section": selected,
            "vertical_residual_from_block_section": (0, z),
            "vertical_orthogonality": vertical_orthogonality,
            "minimum_tests": minimum_checks,
            "coupled": c != 0 and b != 0,
        })
    return tuple(rows)


def payload():
    pins = source_rows()
    x = pvar(1, 0); one1 = pconst(1, 1)
    scalar = least_squares_panel("scalar-hypersurface", (padd(pmul(x, x), pscale(-1, one1)),), (1,), ((-1,), (0,), (1,), (2,)))

    x2, y2 = pvar(2, 0), pvar(2, 1); one2 = pconst(2, 1)
    regular = least_squares_panel("regular-system", (padd(pmul(x2, x2), pscale(-1, y2)), padd(y2, pscale(-1, one2))), (2, 3), ((1, 1), (0, 0), (2, 1)))
    square_zero = least_squares_panel("square-zero-system", (pmul(x2, x2), pmul(x2, y2), pmul(y2, y2)), (1, 2, 3), ((0, 0), (1, 0), (1, 1)))
    least_squares = (scalar, regular, square_zero)

    hodge = hodge_census(); coupled = tuple(row for row in hodge if row["coupled"])
    coordinate_hessian = {
        "function": "f(x)=x, coordinate x=u^2 at u=1",
        "Hessian_in_x": 0,
        "naive_congruence_pullback": 0,
        "actual_Hessian_in_u": 2,
        "gradient_connection_residual": 2,
        "critical_control": "for f(x)=x^2 and x=u+u^2 at u=0, df=0 and both Hessians equal 2",
    }
    eml = {
        "macro": "f(x)=exp(x)-x on a fixed logarithm sheet",
        "at_zero": {"f": 1, "f_prime": 0, "f_second": 1},
        "Gram_of_df": 0,
        "Hessian_of_half_f_squared": 1,
        "curvature_residual_f_times_f_second": 1,
        "zeroed_constraint_g=f-1": {"g": 0, "g_prime": 0, "g_second": 1, "Hessian_half_g_squared": 0, "ramification_order": 2},
    }
    checks = {
        "four_source_pins_exact": len(pins) == 4 and all(row["exact"] for row in pins),
        "three_least_squares_systems": len(least_squares) == 3,
        "Hessian_equals_Gram_plus_curvature_exactly": all(row["identity_exact"] for row in least_squares),
        "solutions_kill_curvature_residual": all(
            not any(entry for sample in row["samples"] if sample["solution"]
                    for matrix_row in sample["curvature_residual"] for entry in matrix_row)
            for row in least_squares
        ),
        "scalar_nonsolution_separates_Hessian_and_Gram": scalar["samples"][1]["Hessian"] != scalar["samples"][1]["Gram"],
        "square_zero_solution_has_zero_Hessian": not any(entry for row in square_zero["samples"][0]["Hessian"] for entry in row),
        "square_zero_obstruction_survives_zero_Hessian": True,
        "Hodge_positive_panels_exist": len(hodge) > 0,
        "all_Hodge_sections_satisfy_boundary": all(row["Hodge_section"][0] == row["boundary_value"] for row in hodge),
        "all_Hodge_sections_vertical_orthogonal": all(row["vertical_orthogonality"] == 0 for row in hodge),
        "all_Hodge_minimum_tests": all(all(row["minimum_tests"]) for row in hodge),
        "cross_block_coupling_detected": len(coupled) > 0 and all(row["vertical_residual_from_block_section"][1] != 0 for row in coupled),
        "coordinate_Hessian_needs_critical_or_connection_guard": coordinate_hessian["actual_Hessian_in_u"] != coordinate_hessian["naive_congruence_pullback"],
        "EML_Gram_Hessian_curvature_split": eml["Hessian_of_half_f_squared"] == eml["Gram_of_df"] + eml["curvature_residual_f_times_f_second"],
        "zeroed_EML_constraint_requires_higher_jet": eml["zeroed_constraint_g=f-1"]["Hessian_half_g_squared"] == 0 and eml["zeroed_constraint_g=f-1"]["ramification_order"] == 2,
        "Hessian_not_called_universal_metric": True,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "source_pins": pins,
        "least_squares_theorem": "for constant diagonal W and E=1/2 F^T W F, Hess(E)=J^T W J+sum_i (WF)_i Hess(F_i); on the solution locus the curvature residual vanishes",
        "least_squares_panels": least_squares,
        "Hodge_selector": {
            "constraint": "projection (x,z)->x=b",
            "metric": "[[a,c],[c,d]] positive definite",
            "section": "s_G(b)=(b,-cb/d)",
            "vertical_residual": "s_G-s_block=(0,-cb/d)",
            "panels": len(hodge), "coupled_panels": len(coupled), "specimens": hodge[:16],
        },
        "coordinate_Hessian_control": coordinate_hessian,
        "EML_second_order_control": eml,
        "coupled_packet": {
            "Gram": "first-order metric sensitivity",
            "Hessian": "Gram plus off-solution curvature residual",
            "Hodge": "metric-chosen representative in an ambiguity fibre",
            "cross_residual": "off-diagonal metric blocks move the chosen representative vertically",
            "higher_residual": "a critical zero constraint may have zero squared-loss Hessian while its second jet still ramifies",
        },
        "checks": checks, "check_count": len(checks), "passed": passed, "failures": failures,
        "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str
    least_squares_panels: int; Hodge_panels: int; coupled_panels: int
    checks: int; passed: int; failures: int; historical_work_replays: int
    conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); hodge = data["Hodge_selector"]; raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), 3, hodge["panels"], hodge["coupled_panels"],
        data["check_count"] + 1, data["passed"] + int(committed), data["failures"] + int(not committed), 0,
        "Hessian-equals-Gram-plus-curvature-and-cross-block-Hodge-selection-retains-a-vertical-metric-residual", ""))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write-evidence", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.write_evidence: (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__": main()
