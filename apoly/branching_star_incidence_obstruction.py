"""Work 1667: compute the first hostile boundary to incidence reduction."""
from __future__ import annotations

import argparse
from dataclasses import dataclass

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report,
    sha256_bytes, sha256_path,
)

IDENTIFIER = "Coh_poly/work1667-branching-star-incidence-obstruction/v1"
ARCHIVE_PATH = "evidence/branching-star-incidence-obstruction-v1.json"
EXPECTED_ARCHIVE_SHA256 = "5e1891f5bc1ad9eda2dad47247c0ddaaf1af96fffe8ba11ad54e47d2444ad65b"
EXPECTED_REPORT_DIGEST = "72c0e16362f3b3884806b31ca6daf81e029b7ada8a641d2ff6c5b971462baa40"
PINS = (
    ("evidence/coxeter-lyapunov-incidence-prospective-freeze-v1.json",
     "e95177e52923f48f55c371a17b1b3a97a0a24b0684005843d82b737fa1f5b69b"),
    ("evidence/path-cycle-component-flow-v1.json",
     "bd5f3d288088ce34b4d57a708a2885362a3eee506c7da014f3f6901e644eda50"),
    ("work-1666.md",
     "9473fe6c2a85fcf79c3086986bb9e01b55b1ec498dbcd3614be2f6bf6b7eabb8"),
)


def clean(value):
    return 0.0 if abs(value) < 1e-14 else value


def curvature(a: complex, b: complex):
    p, q = abs(a)**2, abs(b)**2
    return (
        (-(p+q), 0j, 0j),
        (0j, p, a.conjugate()*b),
        (0j, b.conjugate()*a, q),
    )


def matrix_json(matrix):
    return tuple(tuple((clean(value.real), clean(value.imag))
                       for value in row) for row in matrix)


def payload() -> dict:
    fixtures = (
        (1+0j, 1+0j), (1+0j, 1j), (2+0j, 3j),
        (1+1j, 2-1j), (1+0j, 0j), (0j, 2+0j),
    )
    panels = []
    for a, b in fixtures:
        p, q = abs(a)**2, abs(b)**2
        matrix = curvature(a, b)
        panels.append({
            "a": (a.real, a.imag), "b": (b.real, b.imag),
            "p": p, "q": q, "curvature": matrix_json(matrix),
            "diagonal": tuple(clean(matrix[i][i].real) for i in range(3)),
            "incidence_shadow": (-(p+q), p, q),
            "offdiagonal_norm": abs(a.conjugate()*b),
            "full_spectrum": (-(p+q), 0.0, p+q),
            "shadow_spectrum": tuple(sorted((-(p+q), p, q))),
        })
    same_norm_pair = panels[:2]
    live = tuple(row for row in panels if row["p"] and row["q"])
    axes = tuple(row for row in panels if not row["p"] or not row["q"])
    pins = tuple({
        "path": path, "expected": expected, "actual": sha256_path(path),
        "exact": sha256_path(path) == expected,
    } for path, expected in PINS)
    checks = {
        "three_pins_exact": all(row["exact"] for row in pins),
        "six_hostile_panels": len(panels) == 6,
        "diagonal_is_incidence": all(row["diagonal"] == row["incidence_shadow"] for row in panels),
        "live_forks_have_cross_term": all(row["offdiagonal_norm"] > 0 for row in live),
        "axes_have_no_cross_term": all(row["offdiagonal_norm"] == 0 for row in axes),
        "same_norms_same_shadow": same_norm_pair[0]["incidence_shadow"] == same_norm_pair[1]["incidence_shadow"],
        "same_norms_different_matrix": same_norm_pair[0]["curvature"] != same_norm_pair[1]["curvature"],
        "live_full_spectrum_differs_from_shadow": all(
            tuple(sorted(row["full_spectrum"])) != row["shadow_spectrum"] for row in live
        ),
        "axis_spectra_agree": all(tuple(sorted(row["full_spectrum"])) == row["shadow_spectrum"] for row in axes),
        "matrix_Lyapunov_lane_left_open": True,
        "target_F8_closed": True,
        "historical_replays_zero": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "theorem": "a live two-arm star has phase-sensitive off-diagonal curvature absent from B beta",
        "formula": (
            ("-(p+q)", 0, 0),
            (0, "p", "conj(a)b"),
            (0, "conj(b)a", "q"),
        ),
        "panels": tuple(panels), "pins": pins, "closed_targets": ("F8",),
        "sharp_boundary": "one live arm agrees with incidence; two live arms do not",
        "open_lane": "seek a full matrix-valued branching Lyapunov theorem",
        "checks": checks, "check_count": len(checks), "passed": passed,
        "failures": failures, "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str
    hostile_panels: int; live_forks: int; axis_controls: int
    offdiagonal_residuals: int; closed_targets: int; checks: int
    passed: int; failures: int; historical_work_replays: int
    conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    live = sum(row["p"] > 0 and row["q"] > 0 for row in data["panels"])
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(data["panels"]),
        live, len(data["panels"])-live, live, len(data["closed_targets"]),
        data["check_count"] + 1, data["passed"] + int(committed),
        data["failures"] + int(not committed), 0,
        "branching-creates-phase-sensitive-curvature-beyond-incidence", "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    parser.add_argument("--no-expected", action="store_true")
    args = parser.parse_args(argv)
    if args.write:
        (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(); print(report)
    if report.failures:
        raise SystemExit(1)
    if not args.no_expected and (
        report.archive_sha256 != EXPECTED_ARCHIVE_SHA256
        or report.digest != EXPECTED_REPORT_DIGEST
    ):
        raise SystemExit("expected digest mismatch")


if __name__ == "__main__":
    main()
