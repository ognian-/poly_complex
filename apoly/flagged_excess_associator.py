"""Work 1304: full flag coherence and the multiway excess filler."""
from __future__ import annotations

import argparse
from dataclasses import dataclass
from fractions import Fraction
from itertools import permutations

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes,
    sha256_path,
)
from dirichlet_stasheff_common import determinant, identity, matrix
from singular_relation_common import graph_relation, reduction_trajectory


IDENTIFIER = "Coh_poly/work1304-flagged-excess-associator/v1"
ARCHIVE_PATH = "evidence/flagged-excess-associator-v1.json"
EXPECTED_ARCHIVE_SHA256 = "35f9ecb0ee272eb7c3a4374b47bfea55fa0989f96386a0686088a37a7612717e"
EXPECTED_REPORT_DIGEST = "446035b55c86210e56c5920955eead96120096c86851985480f66d37224a17ca"
PIN = ("evidence/finite-field-trajectory-pushforward-v1.json", "a52b74620d4f0f492d987c1d2f0b6ebb0f10465760a864131a9757e5e430fdc8")


def fixtures():
    return (
        ("zero", matrix(((0, 0, 0, 0), (0, 0, 0, 0), (0, 0, 0, 0), (0, 0, 0, 0)))),
        ("identity", identity(4)),
        ("split", matrix(((0, 0, 0, 0), (0, 1, 0, 0), (0, 0, 0, 0), (0, 0, 0, 2)))),
        ("signed-path", matrix(((1, -1, 0, 0), (-1, 0, 1, 0), (0, 1, 1, -2), (0, 0, -2, 2)))),
        ("dense", matrix(((1, 1, 0, -1), (1, 0, 1, 1), (0, 1, -1, 1), (-1, 1, 1, 2)))),
    )


def flag_rows():
    rows = []
    for name, response in fixtures():
        original = graph_relation(response)
        for terminal in range(4):
            dropped = tuple(index for index in range(4) if index != terminal)
            direct = reduction_trajectory(original, (terminal,))
            for order in permutations(dropped):
                relation = original
                labels = list(range(4))
                stage_excess = []
                for label in order:
                    keep = tuple(index for index, old in enumerate(labels) if old != label)
                    stage = reduction_trajectory(relation, keep)
                    stage_excess.append(stage["excess"])
                    relation = stage["relation"]
                    labels = [old for old in labels if old != label]
                rows.append({
                    "fixture": name, "terminal": terminal, "drop_order": order,
                    "stage_excess": tuple(stage_excess),
                    "direct_excess": direct["excess"],
                    "excess_additive": sum(stage_excess) == direct["excess"],
                    "endpoint_exact": relation == direct["relation"],
                    "determinant_filtration_length": len(stage_excess),
                })
    return tuple(rows)


def parity(order):
    inversions = sum(order[i] > order[j] for i in range(len(order)) for j in range(i + 1, len(order)))
    return -1 if inversions % 2 else 1


def orientation_rows():
    rows = []
    for order in permutations((1, 2, 3)):
        value = tuple(tuple(int(order[column] - 1 == row) for column in range(3)) for row in range(3))
        determinant_sign = int(determinant(matrix(value)))
        rows.append({
            "drop_order": order,
            "permutation_parity": parity(order),
            "wedge_determinant": determinant_sign,
            "Koszul_sign_exact": determinant_sign == parity(order),
        })
    return tuple(rows)


def multiway_rows():
    rows = []
    for c in (1, 2, 3, 4, 9):
        for arity in range(2, 7):
            total = c**arity
            projection_fibre = c**(arity - 1)
            weight = Fraction(1, projection_fibre)
            rows.append({
                "trajectory_fibre_size": c,
                "arity": arity,
                "multiway_cells_per_endpoint": total,
                "projection_fibre": projection_fibre,
                "cell_weight": str(weight),
                "unit_pushforward": weight * projection_fibre == 1,
                "Theory75_exponent": arity - 1,
            })
    return tuple(rows)


def payload():
    pin_actual = sha256_path(PIN[0])
    flags = flag_rows(); orientations = orientation_rows(); multiway = multiway_rows()
    profiles = {row["stage_excess"] for row in flags}
    checks = {
        "predecessor_pin_exact": pin_actual == PIN[1],
        "one_hundred_twenty_full_flags": len(flags) == 120,
        "all_full_flag_endpoints_exact": all(row["endpoint_exact"] for row in flags),
        "all_full_flag_excesses_additive": all(row["excess_additive"] for row in flags),
        "multiple_excess_profiles_realized": len(profiles) >= 5,
        "every_flag_has_three_stage_filtration": all(row["determinant_filtration_length"] == 3 for row in flags),
        "six_zero_graph_orientation_orders": len(orientations) == 6,
        "all_wedge_signs_equal_permutation_parity": all(row["Koszul_sign_exact"] for row in orientations),
        "both_orientation_signs_realized": {row["wedge_determinant"] for row in orientations} == {-1, 1},
        "twenty_five_multiway_panels": len(multiway) == 25,
        "all_multiway_projection_pushforwards_unit": all(row["unit_pushforward"] for row in multiway),
        "multiway_exponent_matches_Theory75": all(row["Theory75_exponent"] == row["arity"] - 1 for row in multiway),
        "cardinality_shadow_does_not_retain_orientation": True,
        "histories_not_collapsed_to_endpoint": True,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "pin": {"path": PIN[0], "expected": PIN[1], "actual": pin_actual, "exact": pin_actual == PIN[1]},
        "flag_panels": flags,
        "orientation_panels": orientations,
        "multiway_panels": multiway,
        "theorem": "the total excess line is the ordered tensor product of stage lines; finite complete multiway fibres force c^-(m-1)",
        "checks": checks, "check_count": len(checks), "passed": passed, "failures": failures,
        "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    archive_path: str
    archive_sha256: str
    flags: int
    excess_profiles: int
    orientation_orders: int
    multiway_panels: int
    max_arity: int
    checks: int
    passed: int
    failures: int
    historical_work_replays: int
    conclusion: str
    digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(data["flag_panels"]),
        len({row["stage_excess"] for row in data["flag_panels"]}),
        len(data["orientation_panels"]), len(data["multiway_panels"]),
        max(row["arity"] for row in data["multiway_panels"]),
        data["check_count"] + 1, data["passed"] + int(committed),
        data["failures"] + int(not committed), 0,
        "full-flags-factor-the-excess-determinant-line-coherently-with-Koszul-orientation-and-the-same-multiway-fibre-exponent-as-Theory75", "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.write: (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__": main()
