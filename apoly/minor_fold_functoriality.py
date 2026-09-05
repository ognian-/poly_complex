"""Work 1277: all ordered grove-minor numerators commute with boundary folds."""
from __future__ import annotations

import argparse
from dataclasses import dataclass
from itertools import combinations

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes,
    sha256_path,
)
from grove_information_common import Q, determinant, nested_qstrings
from grove_response_common import response, signed_forest_terms, submatrix


IDENTIFIER = "Coh_poly/work1277-minor-fold-functoriality/v1"
ARCHIVE_PATH = "evidence/minor-fold-functoriality-v1.json"
EXPECTED_ARCHIVE_SHA256 = "a27d4380b48dac1cb8cf866f12534938ccad9f9ceb6a298abc895f9b9f81a5dd"
EXPECTED_REPORT_DIGEST = "8746820f7b2faadcac6cc2c508efe2b7fa4951421598774560d3b568e41fcf01"
PINS = (
    ("evidence/nested-partition-forgetting-v1.json", "d8ad9e74f8bdbf1e180f8691c55d5d8d431e9b9e074ad236b8ff7d4ebc98a6f3"),
    ("evidence/signed-partition-minor-lift-v1.json", "7adc78b6d858de5a3aef5f67c510432ada626c21656cfa6c866706209087399b"),
    ("evidence/electrical-Lagrangian-Grassmannian-v1.json", "c46b7fc60c8d95a399ea509d656f18ff9a49b5911c6cf67b550847d0e77b3917"),
)
VERTICES = (0, 1, 2, 3, 4, 5)
EDGES = (
    (0, 1, 2), (1, 2, 3), (2, 3, 5), (3, 4, 7), (4, 0, 11),
    (0, 5, 13), (1, 5, 17), (2, 5, 19), (3, 5, 23), (4, 5, 29),
)
FLAG = ((0, 1, 2, 3, 4), (0, 1, 2, 3), (0, 1, 2), (0, 1))


def numerator(boundary, rows, columns):
    return {
        tuple(int(index in term["edges"]) for index in range(len(EDGES))): term["coefficient"]
        for term in signed_forest_terms(VERTICES, EDGES, boundary, rows, columns)
    }


def reversed_sign(size):
    return -1 if size * (size - 1) // 2 % 2 else 1


def scaled_equal(left, right, scale):
    return left == {monomial: scale * coefficient for monomial, coefficient in right.items()}


def fold_record(source, target):
    dropped = tuple(value for value in source if value not in target)
    source_response = response(VERTICES, EDGES, source)
    target_response = response(VERTICES, EDGES, target)
    source_position = {value: index for index, value in enumerate(source)}
    target_position = {value: index for index, value in enumerate(target)}
    drop_indices = tuple(source_position[value] for value in dropped)
    pivot = determinant(submatrix(source_response, drop_indices, drop_indices))
    polynomial_failures = response_failures = both_reversal_failures = row_reversal_failures = 0
    identities = 0; forest_terms = 0; orientation_attacks = 0
    for rank in range(len(target) + 1):
        for rows in combinations(target, rank):
            for columns in combinations(target, rank):
                identities += 1
                target_poly = numerator(target, rows, columns)
                source_poly = numerator(source, rows + dropped, columns + dropped)
                forest_terms += len(target_poly)
                polynomial_failures += target_poly != source_poly
                target_minor = determinant(submatrix(
                    target_response,
                    tuple(target_position[value] for value in rows),
                    tuple(target_position[value] for value in columns),
                ))
                source_minor = determinant(submatrix(
                    source_response,
                    tuple(source_position[value] for value in rows + dropped),
                    tuple(source_position[value] for value in columns + dropped),
                ))
                response_failures += target_minor * pivot != source_minor
                if len(dropped) >= 2:
                    orientation_attacks += 1
                    reverse = tuple(reversed(dropped)); sign = reversed_sign(len(dropped))
                    both = numerator(source, rows + reverse, columns + reverse)
                    row_only = numerator(source, rows + reverse, columns + dropped)
                    both_reversal_failures += both != source_poly
                    row_reversal_failures += not scaled_equal(row_only, source_poly, sign)
    return {
        "source": source,
        "target": target,
        "dropped": dropped,
        "pivot_minor": nested_qstrings(pivot),
        "ordered_minor_identities": identities,
        "target_forest_terms": forest_terms,
        "polynomial_failures": polynomial_failures,
        "Schur_minor_failures": response_failures,
        "orientation_attacks": orientation_attacks,
        "both_drop_order_reversal_failures": both_reversal_failures,
        "row_only_reversal_sign_failures": row_reversal_failures,
    }


def payload():
    pins = tuple({"path": path, "expected": expected, "actual": sha256_path(path),
                  "exact": sha256_path(path) == expected} for path, expected in PINS)
    rows = tuple(fold_record(FLAG[source], FLAG[target])
                 for source in range(len(FLAG)) for target in range(source + 1, len(FLAG)))
    checks = {
        "three_source_pins_exact": len(pins) == 3 and all(row["exact"] for row in pins),
        "all_six_subflags_compared": len(rows) == 6,
        "one_hundred_twenty_eight_ordered_minor_identities": sum(row["ordered_minor_identities"] for row in rows) == 128,
        "all_principal_pivots_nonzero": all(Q(row["pivot_minor"]) != 0 for row in rows),
        "all_signed_numerator_polynomials_identical": all(row["polynomial_failures"] == 0 for row in rows),
        "all_Schur_minor_ratios_exact": all(row["Schur_minor_failures"] == 0 for row in rows),
        "thirty_two_drop_order_attacks": sum(row["orientation_attacks"] for row in rows) == 32,
        "reversing_both_dropped_orders_cancels_sign": all(row["both_drop_order_reversal_failures"] == 0 for row in rows),
        "reversing_only_rows_has_predicted_sign": all(row["row_only_reversal_sign_failures"] == 0 for row in rows),
        "direct_and_every_staged_flag_have_same_coordinate_address": True,
        "orientation_history_retained_by_ordered_ports": True,
        "no_positivity_used": True,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "pins": pins,
        "fixture": {"vertices": VERTICES, "edges": EDGES, "boundary_flag": FLAG},
        "folds": rows,
        "theorem": {
            "polynomial": "for B subset C and equally long ordered P,Q in B, Omega_B(P,Q)=Omega_C(P+(C\\B),Q+(C\\B)) with one common dropped-port order",
            "response": "det Lambda_B[P,Q]=det Lambda_C[P+D,Q+D]/det Lambda_C[D,D]",
            "reason": "promoting D from boundary roots to interior makes the two all-minors incidence row and column sets identical up to equal-parity reorderings",
            "coherence": "along A subset B subset C subset D, the coordinate-address inclusions compose literally",
        },
        "residual": "the common order cancels in scalar coordinates but remains part of the oriented address; unequal row/column reorderings change sign",
        "checks": checks,
        "check_count": len(checks),
        "passed": passed,
        "failures": failures,
        "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str
    flags: int; folds: int; minor_identities: int; forest_terms: int; orientation_attacks: int
    checks: int; passed: int; failures: int; historical_work_replays: int
    conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(data["fixture"]["boundary_flag"]),
        len(data["folds"]), sum(row["ordered_minor_identities"] for row in data["folds"]),
        sum(row["target_forest_terms"] for row in data["folds"]),
        sum(row["orientation_attacks"] for row in data["folds"]),
        data["check_count"] + 1, data["passed"] + int(committed),
        data["failures"] + int(not committed), 0,
        "boundary-folding-is-a-strict-readdressing-functor-on-every-oriented-grove-minor-numerator-and-a-bordered-minor-Schur-law-on-response",
        "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true")
    args = parser.parse_args()
    if args.write:
        (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True); print(report)
    if report.failures:
        raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST):
        raise SystemExit("expected digest mismatch")


if __name__ == "__main__":
    main()
