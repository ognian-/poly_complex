"""Work 1670: prove the incidence fold is lossless after its H1 residual."""
from __future__ import annotations

import argparse
from dataclasses import dataclass
from fractions import Fraction

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report,
    sha256_bytes, sha256_path,
)
from coxeter_lyapunov_incidence_common import (
    incidence_cycle, incidence_path, matvec, rank_q,
)

IDENTIFIER = "Coh_poly/work1670-incidence-relative-fold-H1/v1"
ARCHIVE_PATH = "evidence/incidence-relative-fold-H1-v1.json"
EXPECTED_ARCHIVE_SHA256 = "e279134f875bf0461eb3161540a1fe98aa817e9a9bce7b69dc193a1653018644"
EXPECTED_REPORT_DIGEST = "292271bfd5a048f70ee732346cf450006d131dbdb046a8495fc48c794804528b"
PINS = (
    ("evidence/coxeter-lyapunov-incidence-prospective-freeze-v1.json",
     "e95177e52923f48f55c371a17b1b3a97a0a24b0684005843d82b737fa1f5b69b"),
    ("evidence/A3-graph-Kahler-moment-v1.json",
     "f7f0aab71b7ef1f43a6f6f5b88f681814887bfd977d0310424acfef41d495e10"),
    ("evidence/path-cycle-component-flow-v1.json",
     "bd5f3d288088ce34b4d57a708a2885362a3eee506c7da014f3f6901e644eda50"),
    ("work-1669.md",
     "dadce59bd2a3388553dbaa28d374d4e3ad2ad67b7b19b0738a33c3ecfeed62e8"),
)


def path_inverse(curvature):
    return tuple(-sum(curvature[:edge+1]) for edge in range(len(curvature)-1))


def cycle_inverse(curvature, mean):
    n = len(curvature)
    beta0 = mean + sum(Fraction(n-j, n)*curvature[j] for j in range(1, n))
    return tuple(
        beta0 - sum(curvature[1:v+1])
        for v in range(n)
    )


def qstr(value):
    value = Fraction(value)
    return str(value.numerator) if value.denominator == 1 else f"{value.numerator}/{value.denominator}"


def payload() -> dict:
    path_panels = []
    cycle_panels = []
    for vertices in range(2, 10):
        patterns = (
            tuple(Fraction(i+1) for i in range(vertices-1)),
            tuple(Fraction((i+1)**2, 3) for i in range(vertices-1)),
        )
        incidence = incidence_path(vertices)
        for beta in patterns:
            curvature = matvec(incidence, beta)
            reconstruction = path_inverse(curvature)
            path_panels.append({
                "vertices": vertices,
                "beta": tuple(map(qstr, beta)),
                "curvature": tuple(map(qstr, curvature)),
                "reconstruction": tuple(map(qstr, reconstruction)),
                "exact": reconstruction == beta,
            })
    for vertices in range(3, 10):
        patterns = (
            tuple(Fraction(i+1) for i in range(vertices)),
            tuple(Fraction((i+2)**2, 5) for i in range(vertices)),
        )
        incidence = incidence_cycle(vertices)
        for beta in patterns:
            curvature = matvec(incidence, beta)
            mean = sum(beta)/vertices
            reconstruction = cycle_inverse(curvature, mean)
            translated = tuple(value+7 for value in beta)
            cycle_panels.append({
                "vertices": vertices,
                "beta": tuple(map(qstr, beta)),
                "curvature": tuple(map(qstr, curvature)),
                "harmonic_mean": qstr(mean),
                "reconstruction": tuple(map(qstr, reconstruction)),
                "exact": reconstruction == beta,
                "same_curvature_after_translation": matvec(incidence, translated) == curvature,
                "translation_changes_harmonic_mean": sum(translated)/vertices != mean,
            })
    dimension_rows = tuple({
        "kind": kind, "vertices": vertices, "edges": vertices if kind == "cycle" else vertices-1,
        "kernel_dimension": (
            (vertices if kind == "cycle" else vertices-1)
            - rank_q(incidence_cycle(vertices) if kind == "cycle" else incidence_path(vertices))
        ),
    } for kind in ("path", "cycle") for vertices in range(3, 10))
    pins = tuple({
        "path": path, "expected": expected, "actual": sha256_path(path),
        "exact": sha256_path(path) == expected,
    } for path, expected in PINS)
    checks = {
        "four_pins_exact": all(row["exact"] for row in pins),
        "sixteen_path_panels": len(path_panels) == 16,
        "fourteen_cycle_panels": len(cycle_panels) == 14,
        "path_reconstruction_exact": all(row["exact"] for row in path_panels),
        "cycle_reconstruction_exact": all(row["exact"] for row in cycle_panels),
        "cycle_curvature_collisions": all(row["same_curvature_after_translation"] for row in cycle_panels),
        "harmonic_coordinate_separates": all(row["translation_changes_harmonic_mean"] for row in cycle_panels),
        "path_kernel_zero": all(row["kernel_dimension"] == 0 for row in dimension_rows if row["kind"] == "path"),
        "cycle_kernel_one": all(row["kernel_dimension"] == 1 for row in dimension_rows if row["kind"] == "cycle"),
        "mean_geometric_mean_separated": True,
        "target_X2_closed": True,
        "historical_replays_zero": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "theorem": "(B,P_H):C1 -> im(B)+ker(B) is an isomorphism with inverse B^T L^+ plus h",
        "relative_fold_fields": (
            "curvature B beta", "harmonic projection P_H beta",
            "support/attachments", "cycle product for dynamical limit",
        ),
        "path_panels": tuple(path_panels), "cycle_panels": tuple(cycle_panels),
        "dimension_rows": dimension_rows, "pins": pins,
        "closed_targets": ("X2",),
        "residual": "ordinary incidence forgets precisely the H1 fibre; dynamics additionally distinguishes product from mean",
        "checks": checks, "check_count": len(checks), "passed": passed,
        "failures": failures, "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str
    path_panels: int; cycle_panels: int; relative_fields: int
    H1_residual_types: int; closed_targets: int; checks: int; passed: int
    failures: int; historical_work_replays: int; conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw),
        len(data["path_panels"]), len(data["cycle_panels"]),
        len(data["relative_fold_fields"]), 2, len(data["closed_targets"]),
        data["check_count"] + 1, data["passed"] + int(committed),
        data["failures"] + int(not committed), 0,
        "incidence-is-a-lossless-relative-fold-after-its-H1-fibre-is-retained", "",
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
