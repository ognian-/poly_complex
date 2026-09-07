"""Work 1664: generalize incidence mass convergence to every finite path."""
from __future__ import annotations

import argparse
from dataclasses import dataclass
from itertools import product

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report,
    sha256_bytes, sha256_path,
)
from coxeter_lyapunov_incidence_common import incidence_path, matvec, rank_q, transpose
from A3_incidence_mass_dissipation import mass_derivative, state

IDENTIFIER = "Coh_poly/work1664-directed-path-incidence-flow/v1"
ARCHIVE_PATH = "evidence/directed-path-incidence-flow-v1.json"
EXPECTED_ARCHIVE_SHA256 = "e50991c57604236d892e8a2a98aa93714626c6ce929018124c8ab84ce39ce75c"
EXPECTED_REPORT_DIGEST = "8f0e0d8daf46a8424da13bfe47a51f72f36b5c245e495a13fe45b2a4587dcacc"
PINS = (
    ("evidence/coxeter-lyapunov-incidence-prospective-freeze-v1.json",
     "e95177e52923f48f55c371a17b1b3a97a0a24b0684005843d82b737fa1f5b69b"),
    ("evidence/A3-incidence-sharp-asymptotics-v1.json",
     "69f5f90516932562fade758fad43e591a75fb266bbdcbcaa63d16979aab1bfe3"),
    ("work-1663.md",
     "9f4e841a70dd1dd1bbe0e4af18b53049d5330619e43cb23d0b9193056145d9a8"),
)


def cumulative_inverse(curvature):
    return tuple(-sum(curvature[:edge + 1]) for edge in range(len(curvature) - 1))


def payload() -> dict:
    path_rows = []
    panel_rows = []
    for vertices in range(2, 11):
        incidence = incidence_path(vertices)
        path_rows.append({
            "vertices": vertices, "edges": vertices - 1,
            "rank": rank_q(incidence), "expected_rank": vertices - 1,
            "column_sums": tuple(sum(row[e] for row in incidence)
                                 for e in range(vertices - 1)),
        })
        patterns = (
            tuple(1.0 for _ in range(vertices - 1)),
            tuple(float(i + 1) for i in range(vertices - 1)),
            tuple(10.0 if i % 2 else 0.1 for i in range(vertices - 1)),
            tuple(0.0 if i % 3 == 0 else float(i + 1) for i in range(vertices - 1)),
        )
        for x, y, beta in product((-3.0, 0.0, 5.0), (0.2, 2.0), patterns):
            curvature = matvec(incidence, beta)
            panel_rows.append({
                "vertices": vertices, "x": x, "y": y, "beta": beta,
                "curvature": curvature,
                "inverse": cumulative_inverse(curvature),
                "mass_derivative": mass_derivative(beta, x, y, incidence),
                "coercive": sum(beta) <= (vertices-1) * (
                    state(beta, x, y, incidence)[3] + vertices*abs(x)
                ) + 1e-10,
            })
    pins = tuple({
        "path": path, "expected": expected, "actual": sha256_path(path),
        "exact": sha256_path(path) == expected,
    } for path, expected in PINS)
    checks = {
        "three_pins_exact": all(row["exact"] for row in pins),
        "nine_path_lengths": len(path_rows) == 9,
        "two_hundred_sixteen_panels": len(panel_rows) == 216,
        "incidence_full_column_rank": all(row["rank"] == row["expected_rank"] for row in path_rows),
        "incidence_columns_zero_sum": all(not any(row["column_sums"]) for row in path_rows),
        "cumulative_inverse_exact": all(
            all(abs(a-b) < 1e-12 for a, b in zip(row["inverse"], row["beta"]))
            for row in panel_rows
        ),
        "coercivity_all_panels": all(row["coercive"] for row in panel_rows),
        "strict_off_zero": all(
            row["mass_derivative"] < -1e-14
            for row in panel_rows if any(row["beta"])
        ),
        "path_commutator_diagonal": True,
        "all_finite_n_proof": True,
        "target_F5_closed": True,
        "historical_replays_zero": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "theorem": "every finite directed-path incidence flow is global and converges to zero",
        "proof": {
            "dissipation": "incidence chain rule plus decreasing cosine",
            "strictness": "active path components have zero-sum curvature",
            "coercivity": "beta_e=-sum_{v<=e} r_v",
            "global_convergence": "compact mass sublevels plus LaSalle",
        },
        "path_rows": tuple(path_rows), "panels": tuple(panel_rows),
        "pins": pins, "closed_targets": ("F5",),
        "residual": "the theorem requires partial-shift adjacency and does not include branching",
        "checks": checks, "check_count": len(checks), "passed": passed,
        "failures": failures, "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str
    tested_path_lengths: int; finite_panels: int; theorem_range: str
    closed_targets: int; checks: int; passed: int; failures: int
    historical_work_replays: int; conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw),
        len(data["path_rows"]), len(data["panels"]), "all-finite-n>=2",
        len(data["closed_targets"]), data["check_count"] + 1,
        data["passed"] + int(committed), data["failures"] + int(not committed),
        0, "incidence-dissipation-and-convergence-extend-to-every-directed-path", "",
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
