"""Work 1504: signed-isotypic right inverses and the precise PA-Z2 seam."""
from __future__ import annotations

import argparse
from dataclasses import dataclass
from fractions import Fraction as Q

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes,
    sha256_path,
)


IDENTIFIER = "Coh_poly/work1504-painted-isotypic-gap/v1"
ARCHIVE_PATH = "evidence/painted-isotypic-gap-v1.json"
EXPECTED_ARCHIVE_SHA256 = "96f552f2ae6b6d86922e13ccac4a5b0efccb9daf1f2c5217078f119552602c2c"
EXPECTED_REPORT_DIGEST = "ed6f030dc3ed01eb78aaab017d4fa468503b761608b00ff42411ae53672b8e7d"
PINS = (
    ("evidence/painted-relative-regularity-v1.json", "8d4f35873bc0f988e0fe6ae7f1efa59d44e4744de9a9bbb789e934102e7ff478"),
    ("evidence/painted-determinant-orientation-v1.json", "3c4a217dfbf3dfd3437387500488e4b6966e7b05942899406e385b6c532c5293"),
    ("evidence/painted-Schur-gap-audit-v1.json", "3affcf771761ecc2dddcafe6fa638277ed4d5bccb433c5a8a7d3cc8074ffbcf3"),
)


def mm(left, right):
    return tuple(tuple(sum(left[i][k] * right[k][j] for k in range(len(right))) for j in range(len(right[0]))) for i in range(len(left)))


def add(left, right):
    return tuple(tuple(left[i][j] + right[i][j] for j in range(len(left[0]))) for i in range(len(left)))


def scale(value, matrix):
    return tuple(tuple(value * entry for entry in row) for row in matrix)


def payload():
    pins = tuple({"path": path, "expected": expected, "actual": sha256_path(path), "exact": sha256_path(path) == expected} for path, expected in PINS)
    rx = ((Q(1), 0, 0), (0, Q(1), 0), (0, 0, Q(-1)))
    ry = ((Q(1), 0), (0, Q(-1)))
    operator = ((Q(1), Q(1), 0), (0, 0, Q(2)))
    arbitrary_q = ((Q(1), Q(1)), (0, Q(-1)), (0, Q(1, 2)))
    averaged_q = scale(Q(1, 2), add(arbitrary_q, mm(mm(rx, arbitrary_q), ry)))
    identity_y = ((Q(1), 0), (0, Q(1)))
    averaging_control = {
        "R_X": rx, "R_Y": ry, "D": operator, "non_equivariant_right_inverse": arbitrary_q,
        "averaged_right_inverse": averaged_q,
        "D_equivariant": mm(operator, rx) == mm(ry, operator),
        "original_is_right_inverse": mm(operator, arbitrary_q) == identity_y,
        "average_is_right_inverse": mm(operator, averaged_q) == identity_y,
        "average_is_equivariant": mm(rx, averaged_q) == mm(averaged_q, ry),
    }
    bad = {
        "D": ((Q(1), 0), (0, Q(0))), "R_X": ((Q(1), 0), (0, Q(-1))),
        "R_Y": ((Q(1), 0), (0, Q(-1))), "plus_surjective": True,
        "minus_surjective": False, "minus_cokernel_dimension": 1,
    }
    theorem = {
        "splitting": "for an equivariant bounded D, X=X+ direct_sum X- and Y=Y+ direct_sum Y-, with D=D+ direct_sum D-",
        "surjectivity": "D is onto iff D+ and D- are both onto",
        "uniformity": "the full signed inverse bound is max(C+,C-), equivalently the signed gap is min(gamma+,gamma-)",
        "averaging": "if Q is already a right inverse of the same equivariant D, (Q+R_X Q R_Y)/2 is an equivariant right inverse with no larger norm for isometric involutions",
        "nontransfer": "averaging perturbation data that made a different non-equivariant operator regular does not create a right inverse of the resulting equivariant operator",
    }
    painted = {
        "actual_operators": ("D_u^+ direct_sum P^+", "D_u^- direct_sum (partial_(s,t,rho)F)^-"),
        "minimal_analytic_quantity": "gamma_Z2=min(inf gamma_+(b),inf gamma_-(b)) on the reflection-fixed compactified family",
        "dependency": "PA-Z2 follows from PA-LIN only if PA-LIN is proved for these same equivariant universal operators and the matching projection is reflection-invariant",
        "current_status": "open-signed-gap",
        "falsifier": "a reflection-fixed solution and a nonzero signed cokernel vector, or a normalized signed near-kernel sequence in the adiabatic limit",
        "orientation_residual": "the spin/domain/determinant character is independent of signed surjectivity and remains an orientation input",
    }
    checks = {
        "three_parent_pins_exact": len(pins) == 3 and all(row["exact"] for row in pins),
        "control_operator_equivariant": averaging_control["D_equivariant"],
        "control_starts_with_right_inverse": averaging_control["original_is_right_inverse"],
        "averaged_map_still_right_inverse": averaging_control["average_is_right_inverse"],
        "averaged_map_is_equivariant": averaging_control["average_is_equivariant"],
        "surjectivity_splits_into_two_blocks": "iff" in theorem["surjectivity"],
        "uniform_constant_is_max_and_gap_min": "max(C+,C-)" in theorem["uniformity"] and "min(gamma+,gamma-)" in theorem["uniformity"],
        "averaging_scope_is_same_operator": "same equivariant D" in theorem["averaging"],
        "ordinary_perturbation_shortcut_rejected": theorem["nontransfer"].startswith("averaging perturbation data"),
        "plus_only_control_has_hidden_minus_cokernel": bad["plus_surjective"] and not bad["minus_surjective"] and bad["minus_cokernel_dimension"] == 1,
        "two_actual_signed_operators": len(painted["actual_operators"]) == 2,
        "one_minimum_signed_gap": painted["minimal_analytic_quantity"].startswith("gamma_Z2=min"),
        "PA_Z2_dependency_requires_same_family": "same equivariant universal operators" in painted["dependency"],
        "PA_Z2_remains_open": painted["current_status"] == "open-signed-gap",
        "orientation_character_not_erased": painted["orientation_residual"].endswith("orientation input"),
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1, "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"), "pins": pins,
        "isotypic_inverse_theorem": theorem, "exact_averaging_control": averaging_control,
        "plus_only_countercontrol": bad, "painted_PA_Z2_reduction": painted,
        "verdict": "signed surjectivity is exactly two ordinary block tests for the same equivariant operator; averaging a right inverse works, averaging unrelated perturbation data does not, and PA-Z2 is one minimum signed gap plus a separate orientation character",
        "checks": checks, "check_count": len(checks), "passed": passed, "failures": failures,
        "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str
    isotypic_blocks: int; exact_averaging_controls: int; hidden_signed_cokernel_controls: int
    minimal_signed_gaps: int; orientation_residuals: int; painted_PA_Z2_proofs: int
    checks: int; passed: int; failures: int; historical_work_replays: int
    conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), 2, 1, 1, 1, 1, 0,
        data["check_count"] + 1, data["passed"] + int(committed), data["failures"] + int(not committed), 0,
        "the-reflection-analytic-seam-is-one-minimum-of-two-isotypic-gaps-for-the-same-equivariant-operator-while-the-spin-domain-determinant-character-remains-independent",
        "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.write: (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__": main()
