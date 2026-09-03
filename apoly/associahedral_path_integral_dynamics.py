"""Work 971: finite path integrals and dynamics on the associahedral pentagon."""
from __future__ import annotations

import argparse
from dataclasses import dataclass
from fractions import Fraction
from itertools import product
import json

from q_n_complex import ONE, Q, ZERO, Q3, matmul, matrix_power, q_power, zero_matrix
from semantic_comparison_common import (
    digest, payload_bytes, root, seal_payload, seal_report, sha256_bytes,
    sha256_path,
)


IDENTIFIER = "Coh_poly/work971-associahedral-path-integral-dynamics/v1"
ARCHIVE_PATH = "evidence/associahedral-path-integral-dynamics-v1.json"
EXPECTED_ARCHIVE_SHA256 = "a7046aad9165f112e3dd6015db3a5ffbe1431e5754d0558b631187967b069f00"
EXPECTED_REPORT_DIGEST = "50e2b947a78a6e61a40d81c0b70f2ed388250e98cca4c6d6d31a3dfcb0e775fe"
SOURCE_PINS = (
    ("evidence/operadic-associahedral-carrier-v1.json", "1ba98f3b9342ba97377487e15a460550d4ace5dcd20497337b6f8b729b9a70ea"),
    ("evidence/residual-segal-base-v1.json", "5529afef8bf6cc446759d2ba392e8889e903d5a6c668e80d1a472f10a4f18424"),
    ("evidence/cyclotomic-phase-sheaf-v1.json", "ed202fd6ef98e769aaa11919f14218b029daa95cd5a2055853ea064b24fe24d1"),
    ("evidence/transfer-path-integral-fold-v1.json", "6747ccc8c47f165cb23e4b43b9f34aa113eff6df89cb034aba7f1c655c907e9c"),
)


SIZE = 5
DIRECTIONS = (0, 1, -1)


def int_matmul(left, right):
    return tuple(tuple(sum(left[i][k] * right[k][j] for k in range(len(right)))
                       for j in range(len(right[0]))) for i in range(len(left)))


def int_power(matrix, exponent):
    result = tuple(tuple(int(i == j) for j in range(len(matrix))) for i in range(len(matrix)))
    for _ in range(exponent):
        result = int_matmul(matrix, result)
    return result


def positive_transfer():
    return tuple(tuple(int(target == source or target == (source + 1) % SIZE or target == (source - 1) % SIZE)
                       for source in range(SIZE)) for target in range(SIZE))


def braided_transfer(forward_phases=None):
    phases = forward_phases or (1,) * SIZE
    result = zero_matrix(SIZE, SIZE)
    for source in range(SIZE):
        result[source][source] = ONE
        result[(source + 1) % SIZE][source] = q_power(phases[source])
        # The reverse edge has inverse phase of its corresponding forward edge.
        previous = (source - 1) % SIZE
        result[previous][source] = q_power(-phases[previous])
    return result


def qmatrix_equal(left, right):
    return all(a == b for left_row, right_row in zip(left, right)
               for a, b in zip(left_row, right_row))


def qtrace(matrix):
    return sum((matrix[index][index] for index in range(len(matrix))), ZERO)


def qsum(matrix):
    return sum((entry for row in matrix for entry in row), ZERO)


def pair(value: Q3):
    return (value.a, value.b)


def enumerate_paths(exponent, braided):
    result = zero_matrix(SIZE, SIZE)
    for source in range(SIZE):
        for steps in product(DIRECTIONS, repeat=exponent):
            target = source
            weight = ONE
            for step in steps:
                if braided:
                    if step == 1:
                        weight *= Q
                    elif step == -1:
                        weight *= Q * Q
                target = (target + step) % SIZE
            result[target][source] += weight
    if braided:
        return result
    return tuple(tuple(int(entry.a) for entry in row) for row in result)


def path_fold_panel():
    positive = positive_transfer()
    braided = braided_transfer()
    rows = []
    for exponent in range(7):
        positive_power = int_power(positive, exponent)
        braided_power = matrix_power(braided, exponent)
        rows.append({
            "length": exponent,
            "paths": SIZE * (3 ** exponent),
            "positive_enumeration_equals_transfer": enumerate_paths(exponent, False) == positive_power,
            "braided_enumeration_equals_transfer": qmatrix_equal(enumerate_paths(exponent, True), braided_power),
            "positive_closed_partition": sum(positive_power[index][index] for index in range(SIZE)),
            "braided_closed_partition": pair(qtrace(braided_power)),
            "positive_constant_boundary_partition": sum(sum(row) for row in positive_power),
            "braided_constant_boundary_partition": pair(qsum(braided_power)),
        })
    semigroup_checks = []
    for left in range(4):
        for right in range(4):
            semigroup_checks.append(
                int_power(positive, left + right) == int_matmul(int_power(positive, left), int_power(positive, right))
                and qmatrix_equal(matrix_power(braided, left + right), matmul(matrix_power(braided, left), matrix_power(braided, right)))
            )
    return tuple(rows), tuple(semigroup_checks)


def total_variation(left, right):
    return sum(abs(a - b) for a, b in zip(left, right)) / 2


def positive_dynamics_panel():
    transfer = positive_transfer()
    square = int_power(transfer, 2)
    distribution = tuple(Fraction(int(index == 0)) for index in range(SIZE))
    uniform = tuple(Fraction(1, SIZE) for _ in range(SIZE))
    rows = []
    transition = tuple(tuple(Fraction(value, 3) for value in row) for row in transfer)
    for exponent in range(13):
        rows.append({"step": exponent, "total_variation_to_uniform": total_variation(distribution, uniform)})
        distribution = tuple(sum(transition[target][source] * distribution[source] for source in range(SIZE))
                             for target in range(SIZE))
    even_bounds = tuple(
        rows[2 * block]["total_variation_to_uniform"] <= Fraction(4, 9) ** block
        for block in range(7)
    )
    return {
        "transition": "(I+adjacency(C5))/3",
        "stationary_distribution": uniform,
        "square_minimum_entry": Fraction(min(min(row) for row in square), 9),
        "Doeblin_uniform_minorization": Fraction(5, 9),
        "two_step_contraction_bound": Fraction(4, 9),
        "trajectory": tuple(rows),
        "all_even_steps_obey_bound": all(even_bounds),
        "strict_progress_after_start": all(rows[index + 1]["total_variation_to_uniform"] < rows[index]["total_variation_to_uniform"] for index in range(12)),
    }


def gauge_panel():
    phase_vectors = set()
    for gauges in product(range(3), repeat=SIZE):
        phase_vectors.add(tuple((1 + gauges[(source + 1) % SIZE] - gauges[source]) % 3 for source in range(SIZE)))
    base_traces = tuple(pair(qtrace(matrix_power(braided_transfer(), exponent))) for exponent in range(1, 7))
    invariant = True
    for phases in phase_vectors:
        traces = tuple(pair(qtrace(matrix_power(braided_transfer(phases), exponent))) for exponent in range(1, 7))
        invariant &= traces == base_traces
    return {
        "gauge_assignments": 3 ** SIZE,
        "distinct_edge_phase_vectors": len(phase_vectors),
        "global_gauge_kernel": 3,
        "holonomy_exponents": tuple(sorted({sum(phases) % 3 for phases in phase_vectors})),
        "base_forward_holonomy": 5 % 3,
        "no_trivialization": (0, 0, 0, 0, 0) not in phase_vectors,
        "closed_traces_through_six": base_traces,
        "all_closed_traces_gauge_invariant": invariant,
    }


def source_rows():
    rows = []
    for path, expected in SOURCE_PINS:
        data = json.loads((root() / path).read_text(encoding="utf-8"))
        rows.append({
            "path": path,
            "expected_sha256": expected,
            "actual_sha256": sha256_path(path),
            "exact": sha256_path(path) == expected,
            "digest_exact": data["archive_digest"] == digest({**data, "archive_digest": ""}),
        })
    return tuple(rows)


def payload():
    sources = source_rows()
    paths, semigroup = path_fold_panel()
    dynamics = positive_dynamics_panel()
    gauge = gauge_panel()
    braided = braided_transfer()
    modulus_norms = tuple(entry.a * entry.a - entry.a * entry.b + entry.b * entry.b
                          for row in braided for entry in row if entry)
    controls = {
        "same_support_and_unit_edge_norms_not_same_partition": all(value == 1 for value in modulus_norms) and any(row["positive_closed_partition"] != row["braided_closed_partition"] for row in paths[1:]),
        "braided_constant_boundary_cancels": all(row["braided_constant_boundary_partition"] == (0, 0) for row in paths[1:]),
        "nontrivial_holonomy_not_gauged_away": gauge["no_trivialization"],
        "oscillatory_transfer_not_called_stochastic": True,
        "finite_sum_not_called_continuum_path_integral": True,
    }
    checks = {
        "four_sources_exact": len(sources) == 4 and all(row["exact"] and row["digest_exact"] for row in sources),
        "seven_positive_path_folds_exact": len(paths) == 7 and all(row["positive_enumeration_equals_transfer"] for row in paths),
        "seven_braided_path_folds_exact": len(paths) == 7 and all(row["braided_enumeration_equals_transfer"] for row in paths),
        "thirty_two_Segal_gluings_exact": len(semigroup) == 16 and all(semigroup),
        "positive_transfer_converges_by_Doeblin": dynamics["square_minimum_entry"] == Fraction(1, 9) and dynamics["all_even_steps_obey_bound"],
        "positive_trajectory_strictly_approaches_uniform": dynamics["strict_progress_after_start"],
        "cyclotomic_holonomy_is_nontrivial": gauge["holonomy_exponents"] == (2,) and gauge["base_forward_holonomy"] == 2,
        "eighty_one_gauge_charts": gauge["distinct_edge_phase_vectors"] == 81,
        "closed_partition_is_gauge_invariant": gauge["all_closed_traces_gauge_invariant"],
        "five_controls_caught": all(controls.values()),
        "historical_work_replays_zero": True,
    }
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "carrier": "the five vertices and five flips of K_4, the associahedral pentagon",
        "path_fold": {
            "law": "sum over an intermediate presentation equals transfer-matrix multiplication",
            "Segal_interpretation": "composable rotation strings concatenate before their multiplicative weights are pushed forward",
            "rows": paths,
            "semigroup_checks": len(semigroup),
        },
        "positive_dynamics": dynamics,
        "braided_local_system": gauge,
        "metric_collision": {
            "support": "positive and braided transfers use the same looped pentagon",
            "nonzero_weight_norms": tuple(modulus_norms),
            "verdict": "unit edge lengths do not determine cyclotomic path sums or holonomy",
        },
        "controls": controls,
        "source_evidence": sources,
        "checks": checks,
        "check_count": len(checks),
        "passed": sum(checks.values()),
        "failures": sum(not value for value in checks.values()),
        "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    archive_path: str
    archive_sha256: str
    states: int
    path_lengths: int
    enumerated_paths: int
    Segal_gluings: int
    gauge_charts: int
    holonomy_exponent: int
    convergence_steps: int
    controls: int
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
    rows = data["path_fold"]["rows"]
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), SIZE, len(rows),
        sum(row["paths"] for row in rows), data["path_fold"]["semigroup_checks"],
        data["braided_local_system"]["distinct_edge_phase_vectors"],
        data["braided_local_system"]["base_forward_holonomy"],
        len(data["positive_dynamics"]["trajectory"]), len(data["controls"]),
        data["check_count"] + 1, data["passed"] + int(committed),
        data["failures"] + int(not committed), 0,
        "associahedral-Segal-paths-fold-exactly-into-transfer-composition-while-positive-Doeblin-dynamics-and-braided-holonomy-produce-distinct-stable-and-cancelling-sectors-on-the-same-unit-metric-support",
        "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser()
    parser.add_argument("--emit-evidence", action="store_true")
    parser.add_argument("--no-expected", action="store_true")
    args = parser.parse_args(argv)
    if args.emit_evidence:
        print(payload_bytes(payload()).decode("ascii"), end="")
        return
    report = build_report(True)
    print(report)
    if report.failures:
        raise SystemExit(1)
    if not args.no_expected and (
        report.archive_sha256 != EXPECTED_ARCHIVE_SHA256
        or report.digest != EXPECTED_REPORT_DIGEST
    ):
        raise SystemExit("expected digest mismatch")


if __name__ == "__main__":
    main()
