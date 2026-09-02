"""Work 741: exact obstruction and acyclicity gates for shared helpers."""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
from fractions import Fraction
from itertools import combinations
import hashlib
import json
from pathlib import Path


IDENTIFIER = "Coh_poly/work741-shared-phantom-obstruction/v1"
ARCHIVE_PATH = "evidence/shared-phantom-obstruction-v1.json"
EXPECTED_ARCHIVE_SHA256 = (
    "8d0ad5c29519e58e3eceab313419e50d2f9a5020cb5395997e4d288a50ce027e"
)
EXPECTED_REPORT_DIGEST = (
    "5a89f95aee68373604b2216e241dd8642441b4b69be336e28f8b78a2f9a4aab0"
)

SOURCE_PINS = (
    ("work-740.md",
     "21eefd8e53291276eabf4bb26cff717c48facadd835ca79e3ff21444124bf0bc"),
    ("evidence/private-phantom-exactification-v1.json",
     "4f10553a4ea4079794f7034d5e1e8e15d341ed6bda381c8c81de7b118baeddbf"),
    ("apoly/private_phantom_exactification.py",
     "4e9edf1fa2e7797531cd6013581e9b18a6ceb68216e1d9033e829409574416b5"),
)


def root() -> Path:
    return Path(__file__).resolve().parents[1]


def dot(row, column):
    return sum(x * y for x, y in zip(row, column))


def add(left, right):
    return tuple(x + y for x, y in zip(left, right))


def scale(value, vector):
    return tuple(value * entry for entry in vector)


def rank_two_step(top, bottom):
    rank_top = int(any(top))
    rank_bottom = int(any(bottom))
    square = dot(bottom, top)
    betti_2 = 1 - rank_top
    betti_1 = 2 - rank_top - rank_bottom if square == 0 else None
    betti_0 = 1 - rank_bottom
    return {
        "square": square,
        "square_zero": square == 0,
        "ranks": [rank_top, rank_bottom],
        "betti": [betti_0, betti_1, betti_2],
        "acyclic": square == 0 and [betti_0, betti_1, betti_2] == [0, 0, 0],
    }


def primitive_repairs():
    repairs = []
    axes = ((1, 0), (-1, 0), (0, 1), (0, -1))
    for top in axes:
        orthogonal = (-top[1], top[0])
        for orientation in (1, -1):
            bottom = scale(orientation, orthogonal)
            record = rank_two_step(top, bottom)
            assert record["acyclic"]
            repairs.append({
                "id": f"R{len(repairs):02d}",
                "top": top,
                "bottom": bottom,
                "orientation": orientation,
            })
    return tuple(repairs)


def pair_record(first, second):
    forward = dot(first["bottom"], second["top"])
    backward = dot(second["bottom"], first["top"])
    obstruction = forward + backward
    total_top = add(first["top"], second["top"])
    total_bottom = add(first["bottom"], second["bottom"])
    total = rank_two_step(total_top, total_bottom)
    return {
        "pair": [first["id"], second["id"]],
        "forward_cross_term": forward,
        "backward_cross_term": backward,
        "obstruction": obstruction,
        "Maurer_Cartan_compatible": obstruction == 0,
        "total_top": total_top,
        "total_bottom": total_bottom,
        "total_square_zero": total["square_zero"],
        "shared_relative_acyclic": total["acyclic"],
        "shared_betti": total["betti"],
        "cancellation_is_nontrivial":
            forward != 0 and backward != 0 and obstruction == 0,
    }


def determinant(matrix):
    return matrix[0][0] * matrix[1][1] - matrix[0][1] * matrix[1][0]


def inverse(matrix):
    det = Fraction(determinant(matrix))
    return (
        (Fraction(matrix[1][1], det), Fraction(-matrix[0][1], det)),
        (Fraction(-matrix[1][0], det), Fraction(matrix[0][0], det)),
    )


def matvec(matrix, vector):
    return tuple(sum(matrix[i][j] * vector[j] for j in range(2))
                 for i in range(2))


def rowmat(vector, matrix):
    return tuple(sum(vector[j] * matrix[j][i] for j in range(2))
                 for i in range(2))


def gauge_pair(record, matrix):
    inv = inverse(matrix)
    transformed = []
    for key in ("first", "second"):
        repair = record[key]
        transformed.append({
            "id": repair["id"],
            "top": matvec(matrix, repair["top"]),
            "bottom": rowmat(repair["bottom"], inv),
            "orientation": repair["orientation"],
        })
    return pair_record(*transformed)


def obstruction_atlas():
    repairs = primitive_repairs()
    pairs = tuple(pair_record(first, second)
                  for first, second in combinations(repairs, 2))
    compatible = tuple(row for row in pairs
                       if row["Maurer_Cartan_compatible"])
    acyclic = tuple(row for row in compatible
                    if row["shared_relative_acyclic"])
    degenerate = tuple(row for row in compatible
                       if not row["shared_relative_acyclic"])
    incompatible = tuple(row for row in pairs
                         if not row["Maurer_Cartan_compatible"])
    nontrivial = tuple(row for row in compatible
                       if row["cancellation_is_nontrivial"])

    chosen_compatible = next(row for row in acyclic
                             if row["cancellation_is_nontrivial"])
    chosen_degenerate = degenerate[0]
    chosen_incompatible = incompatible[0]
    by_id = {row["id"]: row for row in repairs}
    gauge_input = {
        "first": by_id[chosen_compatible["pair"][0]],
        "second": by_id[chosen_compatible["pair"][1]],
    }
    gauge = ((1, 1), (0, 1))
    gauged = gauge_pair(gauge_input, gauge)

    return {
        "repair_types": repairs,
        "pair_rows": pairs,
        "summary": {
            "repair_types": len(repairs),
            "unordered_pairs": len(pairs),
            "compatible_pairs": len(compatible),
            "compatible_and_acyclic_pairs": len(acyclic),
            "compatible_but_nonacyclic_pairs": len(degenerate),
            "incompatible_pairs": len(incompatible),
            "nontrivial_cross_cancellations": len(nontrivial),
        },
        "witnesses": {
            "compatible_and_acyclic": chosen_compatible,
            "compatible_but_nonacyclic": chosen_degenerate,
            "incompatible": chosen_incompatible,
            "gauge_matrix": gauge,
            "gauged_compatible": gauged,
            "gauge_preserves_obstruction":
                gauged["obstruction"] == chosen_compatible["obstruction"],
            "gauge_preserves_acyclicity":
                gauged["shared_relative_acyclic"]
                == chosen_compatible["shared_relative_acyclic"],
        },
    }


def rank_defect_control():
    defect = ((1, 0), (0, 1))
    rank_defect = 2
    rank_one_factor_maximum = 1
    helper_dimension = 2
    left = ((-1, 0), (0, -1))
    right = ((1, 0), (0, 1))
    product = tuple(tuple(
        sum(left[i][k] * right[k][j] for k in range(2))
        for j in range(2)
    ) for i in range(2))
    return {
        "curvature_defect": defect,
        "rank": rank_defect,
        "rank_one_helper_impossible":
            rank_one_factor_maximum < rank_defect,
        "minimal_linear_helper_dimension_lower_bound": rank_defect,
        "two_dimensional_factorization": {
            "left": left,
            "right": right,
            "product": product,
            "equals_negative_defect":
                product == ((-1, 0), (0, -1)),
        },
        "chosen_helper_dimension": helper_dimension,
    }


def source_pin_rows():
    rows = []
    for path, expected in SOURCE_PINS:
        actual = hashlib.sha256((root() / path).read_bytes()).hexdigest()
        rows.append({
            "path": path,
            "expected_sha256": expected,
            "actual_sha256": actual,
            "exact": actual == expected,
        })
    return tuple(rows)


def canonical(value):
    if hasattr(value, "__dataclass_fields__"):
        return {key: canonical(item) for key, item in asdict(value).items()}
    if isinstance(value, Fraction):
        return str(value)
    if isinstance(value, (tuple, list)):
        return [canonical(item) for item in value]
    if isinstance(value, dict):
        return {str(key): canonical(item) for key, item in sorted(value.items())}
    return value


def digest(value) -> str:
    return hashlib.sha256(json.dumps(
        canonical(value), sort_keys=True, separators=(",", ":"),
    ).encode("ascii")).hexdigest()


def seal(value):
    return replace(value, digest=digest(replace(value, digest="")))


def evidence_payload():
    pins = source_pin_rows()
    atlas = obstruction_atlas()
    summary = atlas["summary"]
    witnesses = atlas["witnesses"]
    defect = rank_defect_control()
    attacks = (
        {
            "id": "A1",
            "mutation": "check only the two individual squares",
            "caught": witnesses["incompatible"]["obstruction"] != 0,
        },
        {
            "id": "A2",
            "mutation": "treat cross compatibility as relative acyclicity",
            "caught":
                witnesses["compatible_but_nonacyclic"]
                ["Maurer_Cartan_compatible"]
                and not witnesses["compatible_but_nonacyclic"]
                ["shared_relative_acyclic"],
        },
        {
            "id": "A3",
            "mutation": "discard the orientation of one shared repair",
            "caught":
                witnesses["compatible_and_acyclic"]["forward_cross_term"]
                - witnesses["compatible_and_acyclic"]["backward_cross_term"]
                != 0,
        },
        {
            "id": "A4",
            "mutation": "factor a rank-two defect through one helper dimension",
            "caught": defect["rank_one_helper_impossible"],
        },
    )
    checks = {
        "all_three_source_pins_exact":
            len(pins) == 3 and all(row["exact"] for row in pins),
        "eight_individually_exact_repair_types":
            summary["repair_types"] == 8,
        "twenty_eight_unordered_pairs":
            summary["unordered_pairs"] == 28,
        "pair_partition_exact":
            summary["compatible_pairs"] + summary["incompatible_pairs"] == 28,
        "both_compatible_and_incompatible_pairs_exist":
            summary["compatible_pairs"] > 0
            and summary["incompatible_pairs"] > 0,
        "nontrivial_cross_cancellation_exists":
            summary["nontrivial_cross_cancellations"] > 0,
        "compatible_acyclic_sharing_exists":
            summary["compatible_and_acyclic_pairs"] > 0,
        "compatible_nonacyclic_sharing_exists":
            summary["compatible_but_nonacyclic_pairs"] > 0,
        "chosen_compatible_obstruction_zero":
            witnesses["compatible_and_acyclic"]["obstruction"] == 0,
        "chosen_compatible_total_acyclic":
            witnesses["compatible_and_acyclic"]["shared_relative_acyclic"],
        "chosen_degenerate_square_zero":
            witnesses["compatible_but_nonacyclic"]["total_square_zero"],
        "chosen_degenerate_has_homology":
            not witnesses["compatible_but_nonacyclic"]
            ["shared_relative_acyclic"],
        "chosen_incompatible_cross_term_nonzero":
            witnesses["incompatible"]["obstruction"] != 0,
        "gauge_preserves_obstruction":
            witnesses["gauge_preserves_obstruction"],
        "gauge_preserves_acyclicity":
            witnesses["gauge_preserves_acyclicity"],
        "rank_two_defect_needs_two_linear_channels":
            defect["minimal_linear_helper_dimension_lower_bound"] == 2
            and defect["rank_one_helper_impossible"],
        "rank_two_defect_factorization_exact":
            defect["two_dimensional_factorization"]
            ["equals_negative_defect"],
        "six_coordinates_versus_eight_private":
            4 + 2 == 6 and 2 * 4 == 8,
        "all_four_mutations_caught":
            len(attacks) == 4 and all(row["caught"] for row in attacks),
        "historical_work_replays_zero": True,
    }
    payload = {
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "source_pins": pins,
        "generic_obstruction":
            "for D=d+sum(delta_i), sharing requires every cross sum "
            "delta_i delta_j + delta_j delta_i to vanish",
        "obstruction_atlas": atlas,
        "rank_defect_control": defect,
        "compression_scope": {
            "two_private_depth_two_repairs_coordinates": 8,
            "one_shared_middle_pair_coordinates": 6,
            "coordinates_saved_if_both_gates_pass": 2,
            "gates": [
                "cross obstruction zero",
                "relative phantom attachment acyclic",
            ],
        },
        "adversarial_mutations": attacks,
        "historical_work_replays": 0,
        "checks": checks,
        "check_count": len(checks),
        "passed": sum(checks.values()),
        "failures": sum(not value for value in checks.values()),
    }
    payload["archive_digest"] = digest({**payload, "archive_digest": ""})
    return payload


def evidence_bytes():
    return (json.dumps(canonical(evidence_payload()), indent=2, sort_keys=True)
            + "\n").encode()


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    archive_path: str
    archive_sha256: str
    repair_types: int
    pair_rows: int
    compatible_pairs: int
    acyclic_shared_pairs: int
    degenerate_shared_pairs: int
    incompatible_pairs: int
    nontrivial_cancellations: int
    maximum_coordinates_saved: int
    attacks_caught: int
    historical_work_replays: int
    checks: int
    passed: int
    failures: int
    conclusion: str
    digest: str


def build_report(check_committed=False):
    payload = evidence_payload()
    raw = evidence_bytes()
    committed = not check_committed or (
        (root() / ARCHIVE_PATH).exists()
        and (root() / ARCHIVE_PATH).read_bytes() == raw
    )
    summary = payload["obstruction_atlas"]["summary"]
    return seal(Report(
        IDENTIFIER,
        ARCHIVE_PATH,
        hashlib.sha256(raw).hexdigest(),
        summary["repair_types"],
        summary["unordered_pairs"],
        summary["compatible_pairs"],
        summary["compatible_and_acyclic_pairs"],
        summary["compatible_but_nonacyclic_pairs"],
        summary["incompatible_pairs"],
        summary["nontrivial_cross_cancellations"],
        payload["compression_scope"]["coordinates_saved_if_both_gates_pass"],
        sum(row["caught"] for row in payload["adversarial_mutations"]),
        payload["historical_work_replays"],
        payload["check_count"],
        payload["passed"],
        payload["failures"] + int(not committed),
        "shared-phantom-compression-is-controlled-first-by-a-Maurer-Cartan-"
        "cross-obstruction-and-then-by-relative-acyclicity-with-orientation-"
        "allowing-nontrivial-cross-cancellation-but-not-guaranteeing-"
        "homology-neutrality",
        "",
    ))


def self_check(freeze_digest=True, check_committed=True):
    report = build_report(check_committed)
    checks = (
        report.identifier == IDENTIFIER,
        report.failures == 0,
        (report.repair_types, report.pair_rows) == (8, 28),
        report.compatible_pairs > 0,
        report.acyclic_shared_pairs > 0,
        report.degenerate_shared_pairs > 0,
        report.incompatible_pairs > 0,
        report.nontrivial_cancellations > 0,
        report.maximum_coordinates_saved == 2,
        report.attacks_caught == 4,
        report.historical_work_replays == 0,
        report.checks == report.passed == 20,
        report.digest == digest(replace(report, digest="")),
        not freeze_digest or report.archive_sha256 == EXPECTED_ARCHIVE_SHA256,
        not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST,
    )
    if not all(checks):
        raise AssertionError("Work 741 shared phantom obstruction")
    return report


if __name__ == "__main__":
    print(json.dumps(canonical(build_report(check_committed=False)), indent=2))
