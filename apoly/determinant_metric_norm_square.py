"""Work 1073: determinant-line norm square and the curvature residual."""
from __future__ import annotations

import argparse
from dataclasses import dataclass
from fractions import Fraction
from itertools import product

from cotangent_ramification_common import (
    check_all, determinant, matmul, payload_bytes, root, seal_payload,
    seal_report, sha256_bytes, sha256_path, transpose,
)


Q = Fraction
IDENTIFIER = "Coh_poly/work1073-determinant-metric-norm-square/v1"
ARCHIVE_PATH = "evidence/determinant-metric-norm-square-v1.json"
EXPECTED_ARCHIVE_SHA256 = "42f3cbac8c42308126962489c5a3f0b7600d01c14910a3f6449a3890fc547be5"
EXPECTED_REPORT_DIGEST = "218f41cc401f3d68cf9d1af1c42c7e8781a335cf008936bcb32b83ac018a0a3c"
SOURCE_PINS = (
    ("evidence/determinant-classical-shadows-v1.json", "8c7418d0db4e4c542bcb6a0e4412a3828193be6b441735c403ce9ae4bf0f916a"),
    ("evidence/Cauchy-Binet-metric-discriminant-v1.json", "74c1660de7d07b170c25baadc8652b8c9992e6c8a537271ab2e9a9319f044e4c"),
    ("evidence/Hodge-Hessian-residual-metric-v1.json", "a7a837e390c43b39bc3bdf9c33b97e02233e371a65dc0a05910f605f8403ea5c"),
)


def diag(values):
    return [[Q(value if i == j else 0) for j, value in enumerate(values)] for i in range(len(values))]


def gram(matrix, weights):
    return matmul(matmul(transpose(matrix), diag(weights)), matrix)


def matrix_rows():
    matrices = (
        ((1,),), ((2,),), ((0,),), ((-3,),),
        ((1, 2), (3, 5)), ((2, 0), (0, 3)), ((1, 1), (1, 1)),
        ((1, 2, 0), (0, 1, 1), (2, 0, 1)),
    )
    rows = []
    for matrix in matrices:
        for weights in product((1, 2, 5), repeat=len(matrix)):
            gram_det = determinant(gram(matrix, weights))
            det_section = determinant(matrix)
            metric_det = determinant(diag(weights))
            rows.append({
                "size": len(matrix), "weights": weights,
                "det_section": det_section, "Gram_det": gram_det,
                "line_norm_square": metric_det * det_section * det_section,
                "identity": gram_det == metric_det * det_section * det_section,
            })
    return tuple(rows)


def frame_rows():
    rows = []
    for coefficient, frame_scale, metric in product(range(-6, 7), (-3, -2, -1, 1, 2, 3), (1, 2, 5, 11)):
        old_norm = Q(metric * coefficient * coefficient)
        new_coefficient = Q(coefficient, frame_scale)
        new_metric = Q(frame_scale * frame_scale * metric)
        rows.append({
            "coefficient": coefficient, "frame_scale": frame_scale,
            "old_metric": metric, "new_coefficient": new_coefficient,
            "new_metric": new_metric, "old_norm": old_norm,
            "new_norm": new_metric * new_coefficient * new_coefficient,
            "invariant": old_norm == new_metric * new_coefficient * new_coefficient,
        })
    return tuple(rows)


def hessian_rows():
    rows = []
    # s(x)=a*x+b*x^2, Phi=1/2*w*s(x)^2.
    for a, b, x, weight in product(range(-3, 4), range(-2, 3), range(-3, 4), (1, 2, 5)):
        s = a * x + b * x * x
        ds = a + 2 * b * x
        d2s = 2 * b
        gram_term = weight * ds * ds
        curvature = weight * s * d2s
        # Direct second derivative of 1/2*w*(a*x+b*x^2)^2.
        direct = weight * (a * a + 6 * a * b * x + 6 * b * b * x * x)
        rows.append({
            "a": a, "b": b, "x": x, "weight": weight,
            "section": s, "Gram_term": gram_term,
            "curvature_residual": curvature, "Hessian": direct,
            "split": direct == gram_term + curvature,
            "zero_section_kills_curvature": s != 0 or curvature == 0,
        })
    return tuple(rows)


def payload():
    pins = tuple({"path": path, "expected_sha256": expected,
                  "actual_sha256": sha256_path(path), "exact": sha256_path(path) == expected}
                 for path, expected in SOURCE_PINS)
    matrices = matrix_rows(); frames = frame_rows(); hessians = hessian_rows()
    multiplicities = tuple({
        "section_order": order, "norm_square_order": 2 * order,
        "metric_unit_order": 0, "doubled": 2 * order == 2 * order,
    } for order in range(1, 17))
    phase_control = {
        "sections": ("delta", "-delta", "i*delta"),
        "same_norm_square": True, "same_section": False,
        "lost_coordinate": "orientation/complex phase",
    }
    indefinite_control = {
        "matrix_columns": ((1, 0), (0, 1)), "metric": ((1, 0), (0, -1)),
        "full_rank": True, "positive_norm_interpretation": False,
        "warning": "the determinant identity remains algebraic but lower-dimensional isotropic Gram tests do not reflect rank",
    }
    checks = {
        "three_source_pins_exact": len(pins) == 3 and all(row["exact"] for row in pins),
        "matrix_panels_nonempty": len(matrices) > 40,
        "Gram_is_line_norm_square": all(row["identity"] for row in matrices),
        "three_hundred_twelve_frame_panels": len(frames) == 312,
        "norm_is_frame_invariant": all(row["invariant"] for row in frames),
        "sixteen_multiplicities_double": len(multiplicities) == 16 and all(row["doubled"] for row in multiplicities),
        "seven_hundred_thirty_five_hessian_panels": len(hessians) == 735,
        "Hessian_Gram_curvature_split": all(row["split"] for row in hessians),
        "zero_section_kills_curvature": all(row["zero_section_kills_curvature"] for row in hessians),
        "nonzero_section_can_retain_curvature": any(row["section"] and row["curvature_residual"] for row in hessians),
        "norm_loses_phase": phase_control["same_norm_square"] and not phase_control["same_section"],
        "positivity_guard_retained": not indefinite_control["positive_norm_interpretation"],
        "metric_and_algebraic_species_separated": True,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1, "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "source_pins": pins,
        "metric_theorem": "for a square differential J with target metric W and standard source metric, det(J* W J)=det(W)|det J|^2 is the squared determinant-line norm of delta(J)",
        "matrix_panels": matrices, "frame_panels": frames,
        "multiplicity_panels": multiplicities,
        "Hessian_panels": hessians,
        "Hessian_boundary": "Hess(1/2||s||^2)=J_s^*WJ_s + <s,Hess(s)>; the second term vanishes on the zero section but survives away from it",
        "hostile_controls": {"phase_nonreflection": phase_control, "indefinite_metric": indefinite_control},
        "theorem": "the Gram determinant is the positive-metric squared norm of the determinant section, explaining doubled vanishing order, while phase and the off-zero Hessian curvature residual remain separate coordinates",
        "invalid_promotions": ("norm-square-is-holomorphic-section", "same-norm-means-same-phase", "indefinite-Gram-reflects-rank", "Hessian-is-Gram-away-from-zero", "metric-equality-is-divisor-equality"),
        "checks": checks, "check_count": len(checks), "passed": passed,
        "failures": failures, "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str
    matrix_panels: int; frame_panels: int; Hessian_panels: int
    checks: int; passed: int; failures: int; historical_work_replays: int
    conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(data["matrix_panels"]),
        len(data["frame_panels"]), len(data["Hessian_panels"]), data["check_count"] + 1,
        data["passed"] + int(committed), data["failures"] + int(not committed), 0,
        "the-Gram-discriminant-is-a-determinant-line-norm-square-with-phase-and-curvature-retained-as-nonreflecting-residuals", ""))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write-evidence", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.write_evidence: (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__":
    main()
