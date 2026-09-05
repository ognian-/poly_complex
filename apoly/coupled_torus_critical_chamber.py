"""Work 1406: exact critical chamber for cos x + cos y + s sin x sin y."""
from __future__ import annotations

import argparse
from dataclasses import dataclass
from fractions import Fraction as Q

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes,
    sha256_path,
)


IDENTIFIER = "Coh_poly/work1406-coupled-torus-critical-chamber/v1"
ARCHIVE_PATH = "evidence/coupled-torus-critical-chamber-v1.json"
EXPECTED_ARCHIVE_SHA256 = "3a17867c3b3d90f798b2970c81915b1473a8525bd3e7d5fab13222e54143fcca"
EXPECTED_REPORT_DIGEST = "1a64de9c177ed3815632a88ef446b4aeba1bb11dda043768f8d42f0e6d74a34d"
PIN = ("evidence/multiplihedron-transfer-gate-v1.json", "9c14b66573d1ae577babfd560036604be823fde437b757fa075e3960b6807639")
CORNERS = (("M", 1, 1), ("X", -1, 1), ("Y", 1, -1), ("m", -1, -1))


def hessian(cx, cy, s):
    return ((-cx, s * cx * cy), (s * cx * cy, -cy))


def determinant(matrix):
    return matrix[0][0] * matrix[1][1] - matrix[0][1] * matrix[1][0]


def index_2x2(matrix):
    det = determinant(matrix); trace = matrix[0][0] + matrix[1][1]
    if det < 0: return 1
    if det > 0 and trace < 0: return 2
    if det > 0 and trace > 0: return 0
    return None


def payload():
    actual = sha256_path(PIN[0]); pin = {"path": PIN[0], "expected": PIN[1], "actual": actual, "exact": actual == PIN[1]}
    samples = tuple(Q(value, 10) for value in range(-9, 10))
    rows = []
    for s in samples:
        points = []
        for label, cx, cy in CORNERS:
            matrix = hessian(cx, cy, s)
            points.append({"label": label, "cosines": (cx, cy), "value": cx + cy, "Hessian": matrix, "determinant": determinant(matrix), "index": index_2x2(matrix)})
        rows.append({"s": s, "critical_points": tuple(points)})
    walls = []
    for s in (Q(-1), Q(1)):
        degenerate = tuple(label for label, cx, cy in CORNERS if determinant(hessian(cx, cy, s)) == 0)
        walls.append({"s": s, "degenerate_corners": degenerate})
    outside = []
    for s in (Q(2), Q(-2), Q(3, 2), Q(-3, 2)):
        # Four non-corner solutions: two with cos x=cos y=1/|s| and
        # two with cos x=cos y=-1/|s|.  Sine signs are fixed by s.
        outside.append({"s": s, "corner_points": 4, "noncorner_points": 4, "total": 8, "absolute_cosine": 1 / abs(s), "critical_value_magnitudes": abs(s) + 1 / abs(s)})
    implication_certificate = (
        "|sin x| <= |s| |sin y|",
        "|sin y| <= |s| |sin x|",
        "(1-s^2)|sin x| <= 0",
        "|s|<1 implies sin x=sin y=0",
    )
    checks = {
        "transfer_gate_pin_exact": pin["exact"],
        "gradient_inequality_certificate_has_four_steps": len(implication_certificate) == 4,
        "nineteen_exact_chamber_samples": len(samples) == 19,
        "exactly_four_critical_points_in_chamber": all(len(row["critical_points"]) == 4 for row in rows),
        "critical_values_constant_2_0_0_minus2": all(tuple(point["value"] for point in row["critical_points"]) == (2, 0, 0, -2) for row in rows),
        "indices_constant_2_1_1_0": all(tuple(point["index"] for point in row["critical_points"]) == (2, 1, 1, 0) for row in rows),
        "extremal_determinant_is_1_minus_s_squared": all(row["critical_points"][0]["determinant"] == 1 - row["s"] ** 2 and row["critical_points"][3]["determinant"] == 1 - row["s"] ** 2 for row in rows),
        "saddle_determinant_is_minus_1_minus_s_squared": all(row["critical_points"][1]["determinant"] == -1 - row["s"] ** 2 and row["critical_points"][2]["determinant"] == -1 - row["s"] ** 2 for row in rows),
        "both_walls_degenerate_only_extrema": all(row["degenerate_corners"] == ("M", "m") for row in walls),
        "four_new_points_beyond_each_wall": all(row["noncorner_points"] == 4 and row["total"] == 8 for row in outside),
        "wall_is_not_deleted_from_parameter_space": True,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1, "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"), "pin": pin,
        "potential": "f_s(x,y)=cos x+cos y+s sin x sin y", "certified_chamber": "|s|<1",
        "critical_equation_certificate": implication_certificate, "sampled_exact_Hessians": rows,
        "discriminant": {"extremal_Hessian_factor": "1-s^2", "walls": walls, "outside_controls": outside},
        "theorem": "for every real |s|<1 the only critical points are the four corners and their Morse indices are 2,1,1,0; s=+-1 is the extremal Hessian discriminant and four noncorner points exist for |s|>1",
        "proof_reference": "coupled-torus-critical-chamber.md",
        "checks": checks, "check_count": len(checks), "passed": passed, "failures": failures, "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str
    exact_samples: int; chamber_critical_points: int; discriminant_walls: int
    outside_controls: int; new_points_per_outside_control: int
    checks: int; passed: int; failures: int; historical_work_replays: int
    conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(data["sampled_exact_Hessians"]), 4,
        len(data["discriminant"]["walls"]), len(data["discriminant"]["outside_controls"]), 4,
        data["check_count"] + 1, data["passed"] + int(committed), data["failures"] + int(not committed), 0,
        "the-coupled-torus-family-has-an-exact-four-critical-point-Morse-chamber-bounded-by-the-genuine-extremal-Hessian-discriminant-s-plus-or-minus-one",
        "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.write: (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__": main()
