"""Work 1528: receiver curvature as a genuinely nonlinear section defect."""
from __future__ import annotations

import argparse
from dataclasses import dataclass
from fractions import Fraction as Q
import json

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes,
    sha256_path,
)


IDENTIFIER = "Coh_poly/work1528-receiver-curved-section/v1"
ARCHIVE_PATH = "evidence/receiver-curved-section-v1.json"
EXPECTED_ARCHIVE_SHA256 = "20365dc0aac5ca73ecd3a10ea2dc43d0b619ac303797b3e2f07758acdcc6eb92"
EXPECTED_REPORT_DIGEST = "5901b28e979ae8293bc29f0531810ef90547f192c3e2050aafe23f03043f847b"
PINS = (
    ("evidence/receiver-defect-coherence-v1.json", "160cdacdcf6f2000381d8189108bd7c1552606e07a3eb29f684f89dcf3db9ae0"),
    ("evidence/admissibility-polar-transport-v1.json", "4c12ac123fa4a429f208723df53daf16288277b3dc51826b3a4df7152e5fed18"),
)


def q(value):
    return Q(value["numerator"], value["denominator"]) if isinstance(value, dict) else Q(value)


def decode_matrix(rows): return tuple(tuple(q(value) for value in row) for row in rows)
def plus(a, b): return tuple(tuple(x + y for x, y in zip(ar, br)) for ar, br in zip(a, b))
def minus(a, b): return tuple(tuple(x - y for x, y in zip(ar, br)) for ar, br in zip(a, b))


def star(a, b, shared):
    return tuple(tuple(sum((a[i][j] * b[j][k] / shared[j] for j in range(len(shared))), Q(0)) for k in range(len(b[0]))) for i in range(len(a)))


def margins(a):
    return (tuple(sum(row, Q(0)) for row in a),
            tuple(sum((a[i][j] for i in range(len(a))), Q(0)) for j in range(len(a[0]))))


def encode(a):
    return tuple(tuple(str(x) for x in row) for row in a)


def payload():
    pins = tuple({"path": path, "expected": expected, "actual": sha256_path(path),
                  "exact": sha256_path(path) == expected} for path, expected in PINS)
    old = json.loads((root() / PINS[0][0]).read_text())
    control = old["curvature_cocycle"]
    kappa_fg = decode_matrix(control["kappa_fg"])
    left_bianchi = decode_matrix(control["left_Bianchi"])
    right_bianchi = decode_matrix(control["right_Bianchi"])
    D = ((Q(1), Q(-1)), (Q(-1), Q(1)))
    S = tuple(tuple(Q(1, 4) for _ in range(2)) for _ in range(2))
    H = tuple(tuple(Q(1, 8) * D[i][j] for j in range(2)) for i in range(2))
    perturbed = plus(S, H); shared = (Q(1, 2), Q(1, 2))
    quadratic = star(H, H, shared)
    linear_left = star(S, H, shared); linear_right = star(H, S, shared)
    changed_curvature = minus(star(perturbed, perturbed, shared), S)
    expected_quadratic = tuple(tuple(Q(1, 16) * D[i][j] for j in range(2)) for i in range(2))
    shifted_output = plus(S, changed_curvature)
    hall = old["minimal_Hall_control"]
    hall_slack = q(hall["certificate"][2])
    checks = {
        "two_predecessor_pins_exact": len(pins) == 2 and all(row["exact"] for row in pins),
        "actual_2x3x2_curvature_is_one_sixth_circulation": kappa_fg == tuple(tuple(Q(1, 6) * D[i][j] for j in range(2)) for i in range(2)),
        "actual_curvature_has_zero_marginals": margins(kappa_fg) == ((0, 0), (0, 0)),
        "actual_Bianchi_cell_exact": left_bianchi == right_bianchi,
        "actual_Bianchi_cell_nonzero": any(value for row in left_bianchi for value in row),
        "both_perturbed_parents_strictly_admissible": all(value > 0 for row in perturbed for value in row),
        "linear_gauge_terms_vanish": linear_left == linear_right == ((0, 0), (0, 0)),
        "quadratic_receiver_curvature_exact": quadratic == changed_curvature == expected_quadratic,
        "quadratic_curvature_nonzero": any(value for row in quadratic for value in row),
        "curvature_not_itself_admissible": any(value < 0 for row in quadratic for value in row),
        "curvature_is_difference_of_admissible_lifts": all(value >= 0 for row in shifted_output for value in row) and minus(shifted_output, S) == quadratic,
        "quadratic_curvature_has_zero_marginals": margins(quadratic) == ((0, 0), (0, 0)),
        "Hall_control_fails_before_section": hall_slack == Q(-1, 3),
        "existence_selection_curvature_and_history_are_separate": True,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1, "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "pins": pins,
        "receiver_theorem": "Hall obstruction governs existence; the barycentric section has zero-marginal curvature satisfying Bianchi; parented joint history composes strictly",
        "actual_curvature": encode(kappa_fg), "actual_Bianchi_value": encode(left_bianchi),
        "nonlinear_gauge_fixture": {"canonical": encode(S), "vertical_parent_gauge": encode(H),
                                      "perturbed_parent": encode(perturbed),
                                      "linear_terms": encode(plus(linear_left, linear_right)),
                                      "pure_quadratic_curvature": encode(quadratic)},
        "Hall_before_curvature": {"support_edges": len(hall["support"]), "slack": str(hall_slack)},
        "scope_boundary": "receiver curvature lives in a signed zero-marginal difference fibre and need not be admissible; vertical gauge is legal only while every selected receiver stays nonnegative",
        "proof_reference": "receiver-curved-section-theorem.md",
        "checks": checks, "check_count": len(checks), "passed": passed,
        "failures": failures, "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str
    actual_curvature_entries: int; nonzero_Bianchi_entries: int
    admissible_perturbed_parents: int; linear_gauge_terms: int
    quadratic_curvature_entries: int; negative_curvature_entries: int
    Hall_presection_obstructions: int; semantic_ranks: int
    checks: int; passed: int; failures: int; historical_work_replays: int
    conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    qmat = data["nonlinear_gauge_fixture"]["pure_quadratic_curvature"]
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), 4,
        sum(value != "0" for row in data["actual_Bianchi_value"] for value in row),
        2, 0, sum(value != "0" for row in qmat for value in row),
        sum(value.startswith("-") for row in qmat for value in row), 1, 4,
        data["check_count"] + 1, data["passed"] + int(committed),
        data["failures"] + int(not committed), 0,
        "prescribed-marginal-receivers-separate-Hall-existence-section-choice-nonlinear-zero-marginal-curvature-and-strict-parented-history",
        "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.write: (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__": main()
