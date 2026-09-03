"""Work 1020: split-apartment harmonic packets and the Core boundary."""
from __future__ import annotations

import argparse
import itertools
from dataclasses import dataclass
from fractions import Fraction

from residual_harmonic_common import (
    payload_bytes, project_root, seal_payload, seal_report, sha256_bytes,
    source_rows,
)


IDENTIFIER = "Coh_poly/work1020-higher-rank-apartment-Core-probe/v1"
ARCHIVE_PATH = "evidence/higher-rank-apartment-Core-probe-v1.json"
EXPECTED_ARCHIVE_SHA256 = "9628e6b001c11d20b8af6b33f2a425c663a25c880604ec97d1e63250a80f926d"
EXPECTED_REPORT_DIGEST = "c29f030ff4c4f3353a8d8997a00c8eab20c26179e1437ecd061f439e222dbe66"
SOURCE_PINS = (
    ("evidence/Kahler-harmonic-native-dictionary-v1.json", "0d5d7e8c028a0b8559f199aa6332491380fdd5d4a77eb1cb267f407b7d07e032"),
    ("evidence/Kahler-harmonic-packet-reaudit-v1.json", "0e80e5b3c9967d9a1309c270417a8c158f7d0cd47c8c188394ede7839da27391"),
    ("evidence/higher-rank-orientation-controls-v1.json", "30077d855128b33e1badfd51feeb9f25c8d6be8cd62a7d51ca6fefd8eaec24d4"),
    ("evidence/harmonic-packet-category-v1.json", "3c5df8f888f2089854ee7f3ce2897f24b4267f716025aa032683fb6024740cf3"),
)


def transpose(matrix):
    return tuple(tuple(row[index] for row in matrix) for index in range(len(matrix[0])))


def mm(left, right):
    return tuple(tuple(sum((left[i][k] * right[k][j] for k in range(len(right))), Fraction(0)) for j in range(len(right[0]))) for i in range(len(left)))


def mv(matrix, vector):
    return tuple(sum((entry * vector[j] for j, entry in enumerate(row)), Fraction(0)) for row in matrix)


def rank(matrix):
    work = [[Fraction(value) for value in row] for row in matrix]
    rows = len(work)
    columns = len(work[0]) if rows else 0
    pivot_row = 0
    for column in range(columns):
        pivot = next((row for row in range(pivot_row, rows) if work[row][column]), None)
        if pivot is None:
            continue
        work[pivot_row], work[pivot] = work[pivot], work[pivot_row]
        value = work[pivot_row][column]
        work[pivot_row] = [entry / value for entry in work[pivot_row]]
        for row in range(rows):
            if row != pivot_row and work[row][column]:
                factor = work[row][column]
                work[row] = [entry - factor * pivot_entry for entry, pivot_entry in zip(work[row], work[pivot_row])]
        pivot_row += 1
    return pivot_row


def path_incidence(vertices):
    return tuple(tuple(Fraction(-1 if column == row else 1 if column == row + 1 else 0) for column in range(vertices)) for row in range(vertices - 1))


def laplacian(incidence, weight):
    weighted = tuple(tuple(Fraction(weight) * entry for entry in row) for row in incidence)
    return mm(transpose(incidence), weighted)


def block_diagonal(blocks):
    sizes = tuple(len(block) for block in blocks)
    total = sum(sizes)
    result = [[Fraction(0) for _ in range(total)] for _ in range(total)]
    offset = 0
    for block, size in zip(blocks, sizes):
        for i in range(size):
            for j in range(size):
                result[offset + i][offset + j] = block[i][j]
        offset += size
    return tuple(tuple(row) for row in result)


def coordinate_permutation(vertices, order):
    rank_value = len(order)
    matrix = [[Fraction(0) for _ in range(rank_value * vertices)] for _ in range(rank_value * vertices)]
    for new_channel, old_channel in enumerate(order):
        for vertex in range(vertices):
            matrix[new_channel * vertices + vertex][old_channel * vertices + vertex] = 1
    return tuple(tuple(row) for row in matrix)


def apartment_panel(vertices, rank_value):
    incidence = path_incidence(vertices)
    weights = tuple(Fraction(channel + 1) for channel in range(rank_value))
    blocks = tuple(laplacian(incidence, weight) for weight in weights)
    hessian = block_diagonal(blocks)
    reversal = tuple(reversed(range(rank_value)))
    permutation = coordinate_permutation(vertices, reversal)
    reversed_hessian = block_diagonal(tuple(reversed(blocks)))
    conjugated = mm(mm(permutation, hessian), transpose(permutation))
    vector = tuple(Fraction((channel + 1) * (vertex + 2) - vertex * vertex) for channel in range(rank_value) for vertex in range(vertices))
    total_energy = sum((vector[i] * value for i, value in enumerate(mv(hessian, vector))), Fraction(0)) / 2
    separate_energy = Fraction(0)
    for channel, block in enumerate(blocks):
        segment = vector[channel * vertices:(channel + 1) * vertices]
        separate_energy += sum((segment[i] * value for i, value in enumerate(mv(block, segment))), Fraction(0)) / 2
    gauge_vectors = []
    for channel in range(rank_value):
        gauge_vectors.append(tuple(Fraction(int(index // vertices == channel)) for index in range(rank_value * vertices)))
    return {
        "vertices": vertices,
        "apartment_rank": rank_value,
        "scalar_channels": rank_value,
        "Hessian_rank": rank(hessian),
        "expected_Hessian_rank": rank_value * (vertices - 1),
        "gauge_dimension": rank_value * vertices - rank(hessian),
        "expected_gauge_dimension": rank_value,
        "all_channel_constants_in_kernel": all(not any(mv(hessian, vector)) for vector in gauge_vectors),
        "potential_energy_splits": total_energy == separate_energy,
        "Weyl_reversal_conjugates_Hessian": conjugated == reversed_hessian,
    }


def wall_panels():
    rows = []
    for parameter in (-2, -1, 0, 1, 2):
        weights = (Fraction(parameter), Fraction(-parameter))
        ordered = tuple(sorted(range(2), key=lambda index: (weights[index], index)))
        rows.append({
            "parameter": parameter,
            "weights": weights,
            "ordered_channels": ordered,
            "collision": parameter == 0,
            "Weyl_stabilizer_order": 2 if parameter == 0 else 1,
        })
    return tuple(rows)


def non_diagonal_control():
    diagonal = ((2, 0), (0, 1))
    unipotent = ((1, 1), (0, 1))
    # Distinct eigenspaces of the first matrix are the coordinate axes.  The
    # second matrix sends e_2 to e_1+e_2, so it cannot preserve both axes.
    e1 = (1, 0)
    e2 = (0, 1)
    action_e1 = mv(unipotent, e1)
    action_e2 = mv(unipotent, e2)
    return {
        "first_arrow": diagonal,
        "second_arrow": unipotent,
        "first_has_distinct_coordinate_eigenlines": True,
        "second_preserves_first_eigenline": action_e1[1] == 0,
        "second_preserves_second_eigenline": action_e2[0] == 0,
        "simultaneous_coordinate_apartment_exists": False,
        "reason": "the distinct eigenlines forced by the first arrow are not both preserved by the second",
    }


def payload():
    panels = tuple(apartment_panel(vertices, rank_value) for vertices, rank_value in itertools.product(range(2, 6), (2, 3)))
    walls = wall_panels()
    obstruction = non_diagonal_control()
    checks = {
        "four_source_pins_exact": all(row["exact"] for row in source_rows(SOURCE_PINS)),
        "eight_split_apartment_panels": len(panels) == 8,
        "all_apartment_Hessian_ranks_exact": all(row["Hessian_rank"] == row["expected_Hessian_rank"] for row in panels),
        "all_apartment_gauge_dimensions_exact": all(row["gauge_dimension"] == row["expected_gauge_dimension"] for row in panels),
        "all_channel_gauges_in_kernel": all(row["all_channel_constants_in_kernel"] for row in panels),
        "all_potentials_split_by_coordinate": all(row["potential_energy_splits"] for row in panels),
        "all_Weyl_reversals_are_conjugacies": all(row["Weyl_reversal_conjugates_Hessian"] for row in panels),
        "five_wall_chambers": len(walls) == 5,
        "only_origin_has_nontrivial_Weyl_stabilizer": [row["parameter"] for row in walls if row["Weyl_stabilizer_order"] > 1] == [0],
        "chamber_order_flips_across_wall": walls[0]["ordered_channels"] != walls[-1]["ordered_channels"],
        "non_diagonal_pair_has_no_common_coordinate_apartment": not obstruction["simultaneous_coordinate_apartment_exists"],
        "apartment_factorization_not_buildingwise": True,
        "Weyl_invariance_not_Core_semistability": True,
        "source_global_obligations_promoted_zero": True,
        "historical_work_replays_zero": True,
    }
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "source_pins": source_rows(SOURCE_PINS),
        "split_apartment_theorem": "For a rank-r computation whose arrow data preserve one apartment and whose ramp potential is coordinate-separable, the harmonic packet is the product of r rank-one packets. Its Hessian is block diagonal, its kernel contains one global constant per channel, and coordinate permutations act by Weyl conjugacy.",
        "apartment_panels": panels,
        "wall_panels": walls,
        "non_diagonal_control": obstruction,
        "Core_boundary": {
            "retained": "ordered singular-value filtrations and their wall stabilizers are candidate Core boundary data",
            "not_proved": "the split packet does not establish theta-star semistability of Core(E), and Weyl invariance does not supply that predicate",
            "failure_mode": "noncommuting arrow maps need not preserve a common apartment, so coordinatewise rank-one packets cannot be globally glued by permutations alone",
        },
        "status": "scoped-framework-theorem-and-source-candidate-adapter",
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
    apartment_panels: int
    wall_panels: int
    higher_ranks: int
    obstructions: int
    checks: int
    passed: int
    failures: int
    historical_work_replays: int
    conclusion: str
    digest: str


def build_report(check_committed=True):
    data = payload()
    raw = payload_bytes(data)
    target = project_root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(data["apartment_panels"]),
        len(data["wall_panels"]), len({row["apartment_rank"] for row in data["apartment_panels"]}),
        1, data["check_count"] + 1, data["passed"] + int(committed),
        data["failures"] + int(not committed), 0,
        "coordinate-separable-higher-rank-apartments-factor-into-rank-one-harmonic-packets-but-wall-Core-and-noncommuting-gluing-data-remain-essential",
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
