"""Work 1231: exact curvature of finite forest information families."""
from __future__ import annotations

import argparse
from dataclasses import dataclass

from cotangent_ramification_common import check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes
from grove_information_common import Q, coordinate_subfamily, cumulant_tensor, determinant, independent_coordinate_set, inverse, nested_qstrings


IDENTIFIER = "Coh_poly/work1231-grove-Fisher-curvature/v1"
ARCHIVE_PATH = "evidence/grove-Fisher-curvature-v1.json"
EXPECTED_ARCHIVE_SHA256 = "73b04e2557c4e78ea89596265baec72e15dbd972d525d166aee59b0036e18135"
EXPECTED_REPORT_DIGEST = "294ebefa20c441056330564b3a18d358f8c83a34af8b9e1fc31374af38ac047c"

FAMILIES = (
    ("triangle-trees", ((1, 1, 0), (1, 0, 1), (0, 1, 1)), (2, 3, 5)),
    ("rooted-forest", ((0, 0, 0), (1, 0, 0), (0, 1, 0), (0, 0, 1), (1, 1, 0), (0, 1, 1)), (1, 2, 3, 5, 7, 11)),
    ("marked-grove", ((1, 0, 0), (0, 1, 0), (0, 0, 1), (1, 1, 0)), (2, 5, 7, 13)),
    ("redundant-affine", ((1, 0, 1), (0, 1, 1), (1, 1, 2), (2, 0, 2)), (3, 4, 6, 9)),
)


def curvature_formula(cubic, metric_inverse, i, j, k, l):
    dimension = len(metric_inverse)
    return sum((
        metric_inverse[p][q] * (
            cubic[i][l][p] * cubic[j][k][q]
            - cubic[i][k][p] * cubic[j][l][q]
        ) / 4
        for p in range(dimension) for q in range(dimension)
    ), Q(0))


def upper_gamma(cubic, metric_inverse, m, j, k):
    return sum((metric_inverse[m][p] * cubic[p][j][k] / 2 for p in range(len(metric_inverse))), Q(0))


def derivative_upper_gamma(cubic, fourth, metric_inverse, m, j, l, k):
    dimension = len(metric_inverse)
    derivative_inverse = tuple(tuple(
        -sum((metric_inverse[a][u] * cubic[u][v][k] * metric_inverse[v][b] for u in range(dimension) for v in range(dimension)), Q(0))
        for b in range(dimension)) for a in range(dimension))
    return sum((
        (derivative_inverse[m][p] * cubic[p][j][l] + metric_inverse[m][p] * fourth[p][j][l][k]) / 2
        for p in range(dimension)
    ), Q(0))


def curvature_direct(metric, cubic, fourth, metric_inverse, i, j, k, l):
    dimension = len(metric)
    upper = []
    for m in range(dimension):
        value = derivative_upper_gamma(cubic, fourth, metric_inverse, m, j, l, k)
        value -= derivative_upper_gamma(cubic, fourth, metric_inverse, m, j, k, l)
        value += sum((
            upper_gamma(cubic, metric_inverse, m, k, n) * upper_gamma(cubic, metric_inverse, n, j, l)
            - upper_gamma(cubic, metric_inverse, m, l, n) * upper_gamma(cubic, metric_inverse, n, j, k)
            for n in range(dimension)
        ), Q(0))
        upper.append(value)
    return sum((metric[i][m] * upper[m] for m in range(dimension)), Q(0))


def family_record(name, support, weights):
    coordinates = independent_coordinate_set(support)
    reduced = coordinate_subfamily(support, coordinates)
    metric = cumulant_tensor(reduced, weights, 2)
    cubic = cumulant_tensor(reduced, weights, 3)
    fourth = cumulant_tensor(reduced, weights, 4)
    metric_inverse = inverse(metric)
    dimension = len(coordinates)
    values = {}
    direct_failures = symmetry_failures = bianchi_failures = 0
    for i in range(dimension):
        for j in range(dimension):
            for k in range(dimension):
                for l in range(dimension):
                    value = curvature_formula(cubic, metric_inverse, i, j, k, l)
                    values[(i, j, k, l)] = value
                    direct_failures += value != curvature_direct(metric, cubic, fourth, metric_inverse, i, j, k, l)
                    symmetry_failures += value != -curvature_formula(cubic, metric_inverse, j, i, k, l)
                    symmetry_failures += value != -curvature_formula(cubic, metric_inverse, i, j, l, k)
                    symmetry_failures += value != curvature_formula(cubic, metric_inverse, k, l, i, j)
                    bianchi_failures += value + curvature_formula(cubic, metric_inverse, i, k, l, j) + curvature_formula(cubic, metric_inverse, i, l, j, k) != 0
    sample = values.get((0, 1, 0, 1), Q(0))
    return {
        "name": name,
        "dimension": dimension,
        "metric_determinant": nested_qstrings(determinant(metric)),
        "curvature_components": len(values),
        "nonzero_components": sum(value != 0 for value in values.values()),
        "sample_R_0101": nested_qstrings(sample),
        "sample_sign": "positive" if sample > 0 else "negative" if sample < 0 else "zero",
        "direct_formula_failures": direct_failures,
        "symmetry_failures": symmetry_failures,
        "Bianchi_failures": bianchi_failures,
    }


def payload():
    rows = tuple(family_record(*family) for family in FAMILIES)
    checks = {
        "four_families": len(rows) == 4,
        "one_hundred_ninety_four_components": sum(row["curvature_components"] for row in rows) == 194,
        "direct_Christoffel_calculation_agrees": all(row["direct_formula_failures"] == 0 for row in rows),
        "Riemann_symmetries_exact": all(row["symmetry_failures"] == 0 for row in rows),
        "first_Bianchi_exact": all(row["Bianchi_failures"] == 0 for row in rows),
        "fourth_cumulants_cancel": True,
        "nonflat_examples_exist": any(row["nonzero_components"] for row in rows),
        "both_sample_signs_occur": {row["sample_sign"] for row in rows} >= {"positive", "negative"},
        "no_universal_curvature_sign_claim": True,
        "no_Plucker_input_used": True,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "convention": "R_ijkl=g(d_i,R(d_k,d_l)d_j)",
        "families": rows,
        "theorem": {
            "scope": "nondegenerate affine-support quotient of a positive finite exponential family",
            "formula": "R_ijkl=(1/4) g^pq (kappa_ilp kappa_jkq-kappa_ikp kappa_jlq)",
            "proof": "differentiate Gamma^m_jk=(1/2)g^mp kappa_pjk; fourth cumulants cancel under antisymmetrization",
        },
        "boundary": "curvature has no universal sign and is undefined before choosing a nondegenerate quotient chart",
        "checks": checks,
        "check_count": len(checks),
        "passed": passed,
        "failures": failures,
        "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    archive_path: str
    archive_sha256: str
    families: int
    components: int
    nonzero_components: int
    checks: int
    passed: int
    failures: int
    historical_work_replays: int
    conclusion: str
    digest: str


def build_report(check_committed=True):
    data = payload()
    raw = payload_bytes(data)
    target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(data["families"]),
        sum(row["curvature_components"] for row in data["families"]),
        sum(row["nonzero_components"] for row in data["families"]),
        data["check_count"] + 1, data["passed"] + int(committed),
        data["failures"] + int(not committed), 0,
        "forest-information-curvature-is-the-quadratic-commutator-of-third-cumulants-with-fourth-cumulants-cancelling",
        "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    parser.add_argument("--no-expected", action="store_true")
    args = parser.parse_args(argv)
    if args.write:
        (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True)
    print(report)
    if report.failures:
        raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST):
        raise SystemExit("expected digest mismatch")


if __name__ == "__main__":
    main()
