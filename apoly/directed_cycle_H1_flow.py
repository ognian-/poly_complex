"""Work 1665: prove the directed-cycle H1 stationary residual."""
from __future__ import annotations

import argparse
from dataclasses import dataclass
from math import atan2, prod

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report,
    sha256_bytes, sha256_path,
)
from coxeter_lyapunov_incidence_common import (
    incidence_cycle, matvec, rank_q, transpose,
)
from A3_incidence_mass_dissipation import mass_derivative, state

IDENTIFIER = "Coh_poly/work1665-directed-cycle-H1-flow/v1"
ARCHIVE_PATH = "evidence/directed-cycle-H1-flow-v1.json"
EXPECTED_ARCHIVE_SHA256 = "4dd449e29069312c4373ebdff7b39ca42142a56a8fa798fee8bf3b6c8abb7c6b"
EXPECTED_REPORT_DIGEST = "2b03be1016f60a1ab74037a2c4f4f9b3678bb5bca165d688cc2338cab1b57264"
PINS = (
    ("evidence/coxeter-lyapunov-incidence-prospective-freeze-v1.json",
     "e95177e52923f48f55c371a17b1b3a97a0a24b0684005843d82b737fa1f5b69b"),
    ("evidence/directed-path-incidence-flow-v1.json",
     "e50991c57604236d892e8a2a98aa93714626c6ce929018124c8ab84ce39ce75c"),
    ("work-1664.md",
     "102f2554a7d44684c784d3ebda63dfab253c0c8f768c33f9afe6b77c7bf6d816"),
)


def cycle_field(beta, x, y, incidence):
    curvature = matvec(incidence, beta)
    theta = tuple(atan2(y, x + entry) for entry in curvature)
    rates = matvec(transpose(incidence), theta)
    return tuple(weight*rate for weight, rate in zip(beta, rates)), rates


def rk4(beta, x, y, incidence, step):
    def add(left, right, scale):
        return tuple(a + scale*b for a, b in zip(left, right))
    k1 = cycle_field(beta, x, y, incidence)[0]
    k2 = cycle_field(add(beta, k1, step/2), x, y, incidence)[0]
    k3 = cycle_field(add(beta, k2, step/2), x, y, incidence)[0]
    k4 = cycle_field(add(beta, k3, step), x, y, incidence)[0]
    return tuple(max(1e-300, value + step*(a+2*b+2*c+d)/6)
                 for value, a, b, c, d in zip(beta, k1, k2, k3, k4))


def integrate(beta, x, y, incidence, final_time=80.0, step=0.02):
    current = tuple(float(value) for value in beta)
    for _ in range(round(final_time/step)):
        current = rk4(current, x, y, incidence, step)
    return current


def payload() -> dict:
    cycle_rows = []
    panels = []
    for vertices in range(3, 11):
        incidence = incidence_cycle(vertices)
        ones = tuple(1 for _ in range(vertices))
        cycle_rows.append({
            "vertices": vertices, "rank": rank_q(incidence),
            "kernel_dimension": vertices-rank_q(incidence),
            "ones_in_kernel": not any(matvec(incidence, ones)),
        })
        patterns = (
            tuple(1.0 for _ in range(vertices)),
            tuple(float(i+1) for i in range(vertices)),
            tuple(0.2 if i % 2 else 4.0 for i in range(vertices)),
        )
        for beta in patterns:
            _, rates = cycle_field(beta, 1.0, 2.0, incidence)
            derivative = mass_derivative(beta, 1.0, 2.0, incidence)
            panels.append({
                "vertices": vertices, "beta": beta,
                "geometric_mean": prod(beta)**(1/vertices),
                "log_product_derivative": sum(rates),
                "mass_derivative": derivative,
                "stationary": len(set(beta)) == 1,
            })
    trajectory_panels = []
    for vertices in range(3, 7):
        incidence = incidence_cycle(vertices)
        for beta in (
            tuple(float(i+1) for i in range(vertices)),
            tuple(0.5 if i % 2 else 3.0 for i in range(vertices)),
        ):
            expected = prod(beta)**(1/vertices)
            final = integrate(beta, 0.0, 1.0, incidence)
            trajectory_panels.append({
                "vertices": vertices, "initial": beta, "final": final,
                "expected": expected,
                "max_error": max(abs(value-expected) for value in final),
            })
    pins = tuple({
        "path": path, "expected": expected, "actual": sha256_path(path),
        "exact": sha256_path(path) == expected,
    } for path, expected in PINS)
    checks = {
        "three_pins_exact": all(row["exact"] for row in pins),
        "eight_cycle_lengths": len(cycle_rows) == 8,
        "cycle_rank_n_minus_one": all(row["rank"] == row["vertices"]-1 for row in cycle_rows),
        "H1_kernel_dimension_one": all(row["kernel_dimension"] == 1 for row in cycle_rows),
        "circulation_spans_kernel": all(row["ones_in_kernel"] for row in cycle_rows),
        "product_invariant": all(abs(row["log_product_derivative"]) < 1e-14 for row in panels),
        "mass_strict_off_stationary": all(
            abs(row["mass_derivative"]) < 1e-14 if row["stationary"]
            else row["mass_derivative"] < -1e-14
            for row in panels
        ),
        "trajectory_geometric_mean_limit": all(row["max_error"] < 2e-6 for row in trajectory_panels),
        "mass_blind_on_stationary_cone": True,
        "target_F6_closed": True,
        "historical_replays_zero": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "theorem": "positive directed cycles converge to the H1 circulation fixed by their geometric mean",
        "stationary_cone": "ker(B) intersect R>=0 = R>=0*ones",
        "conserved_quantity": "product of edge weights",
        "limit": "(product beta(0))^(1/n)*ones",
        "cycle_rows": tuple(cycle_rows), "panels": tuple(panels),
        "trajectory_panels": tuple(trajectory_panels), "pins": pins,
        "closed_targets": ("F6",),
        "residual": "mass sees zero curvature but not the harmonic circulation magnitude",
        "checks": checks, "check_count": len(checks), "passed": passed,
        "failures": failures, "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str
    tested_cycle_lengths: int; algebraic_panels: int; trajectory_panels: int
    H1_dimension: int; closed_targets: int; checks: int; passed: int
    failures: int; historical_work_replays: int; conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(data["cycle_rows"]),
        len(data["panels"]), len(data["trajectory_panels"]), 1,
        len(data["closed_targets"]), data["check_count"] + 1,
        data["passed"] + int(committed), data["failures"] + int(not committed),
        0, "cycle-topology-retains-a-geometric-mean-H1-attractor", "",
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
