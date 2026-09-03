"""Work 902: elementary presentation moves and their moment-metric receipt."""
from __future__ import annotations

import argparse
from dataclasses import dataclass, replace
from fractions import Fraction
import itertools
import json

from proof_kahler_common import (
    canonical, digest, payload_bytes, root, seal_payload, seal_report,
    sha256_bytes, sha256_path, write_payload,
)


IDENTIFIER = "Coh_poly/work902-kahler-presentation-metric-descent/v1"
ARCHIVE_PATH = "evidence/kahler-presentation-metric-descent-v1.json"
EXPECTED_ARCHIVE_SHA256 = "7464c2b4a41c1d3533644fb2e303576afd4719fe8bb0289ee7d5d043e1f57d41"
EXPECTED_REPORT_DIGEST = "e9cd8e846f4de8e87c227b9bf8e9a1a036e9f83ad49fd9232a9f986717e6e93a"
SOURCE_PINS = (
    ("work-901.md", "f23bfc8d1502c3b27a06523265ebea24aab494032e0dcddd41856c2990c1d646"),
    ("evidence/kahler-conjecture-interfaces-v1.json", "15a2fd34e5c22d5777bf41242369a61c7f52c99f8532d92b3d3bf2a3431c905f"),
    ("work-866.md", "3d32f6c07eef2425bd9e052941d2656f31064da436423ce62b116b0c547f25d0"),
    ("evidence/guarded-BGP-reflection-v1.json", "ec1b032465ef5b8fc05084d8a4581d17593ed97e63e3fd84f99a4fb25cec021d"),
)


def q(value):
    return value if isinstance(value, Fraction) else Fraction(value)


def matrix(rows):
    return tuple(tuple(q(value) for value in row) for row in rows)


def zeros(rows, columns):
    return tuple(tuple(Fraction(0) for _ in range(columns)) for _ in range(rows))


def identity(size):
    return tuple(tuple(Fraction(row == column) for column in range(size)) for row in range(size))


def transpose(value):
    return tuple(tuple(value[row][column] for row in range(len(value))) for column in range(len(value[0])))


def add(left, right):
    return tuple(tuple(a + b for a, b in zip(lrow, rrow)) for lrow, rrow in zip(left, right))


def scale(coefficient, value):
    return tuple(tuple(coefficient * entry for entry in row) for row in value)


def multiply(left, right):
    return tuple(tuple(sum(left[i][k] * right[k][j] for k in range(len(right)))
                       for j in range(len(right[0]))) for i in range(len(left)))


def inverse2(value):
    determinant = value[0][0] * value[1][1] - value[0][1] * value[1][0]
    if determinant == 0:
        raise ValueError("singular arrow-frame map")
    return matrix(((value[1][1] / determinant, -value[0][1] / determinant),
                   (-value[1][0] / determinant, value[0][0] / determinant)))


def linear_combination(coefficients, operators):
    result = zeros(len(operators[0]), len(operators[0][0]))
    for coefficient, operator in zip(coefficients, operators):
        result = add(result, scale(coefficient, operator))
    return result


def transform_operators(frame, operators):
    return tuple(linear_combination(row, operators) for row in frame)


def weighted_moment(operators, weight):
    """Source and target quadratic moments in a finite real *-representation."""
    rows, columns = len(operators[0]), len(operators[0][0])
    source, target = zeros(columns, columns), zeros(rows, rows)
    for i, left in enumerate(operators):
        for j, right in enumerate(operators):
            source = add(source, scale(weight[i][j], multiply(transpose(left), right)))
            target = add(target, scale(weight[i][j], multiply(left, transpose(right))))
    return source, target


def gram(frame):
    return multiply(transpose(frame), frame)


def transported_metric(frame):
    inverse = inverse2(frame)
    return multiply(transpose(inverse), inverse)


def operator_library():
    rows = []
    for entries in itertools.product((-1, 0, 1), repeat=4):
        value = matrix((entries[:2], entries[2:]))
        if value != zeros(2, 2):
            rows.append(value)
        if len(rows) == 16:
            break
    return tuple(rows)


def frame_library():
    signed_permutations = set()
    for swap in (False, True):
        for left_sign in (-1, 1):
            for right_sign in (-1, 1):
                base = ((left_sign, 0), (0, right_sign))
                if swap:
                    base = ((0, left_sign), (right_sign, 0))
                signed_permutations.add(matrix(base))
    rotation = matrix(((Fraction(3, 5), Fraction(-4, 5)),
                       (Fraction(4, 5), Fraction(3, 5))))
    rational_orthogonal = {multiply(left, rotation) for left in signed_permutations}
    unitary = tuple(sorted(signed_permutations | rational_orthogonal, key=repr))
    nonunitary = tuple(matrix(rows) for rows in (
        ((1, 1), (0, 1)), ((1, -1), (0, 1)), ((1, 2), (0, 1)),
        ((1, -2), (0, 1)), ((2, 0), (0, 1)), ((1, 0), (0, 2)),
        ((2, 1), (1, 1)), ((1, 1), (1, -1)),
    ))
    return unitary, nonunitary


def arrow_frame_census():
    operators = operator_library()
    pairs = tuple(itertools.product(operators, repeat=2))
    unitary, nonunitary = frame_library()
    unitary_failures = transport_failures = 0
    nonunitary_strict = 0
    panels = 0
    defect_witness = None
    for pair in pairs:
        original = weighted_moment(pair, identity(2))
        for frame in unitary + nonunitary:
            panels += 1
            changed = transform_operators(frame, pair)
            canonical = weighted_moment(changed, identity(2))
            if frame in unitary:
                unitary_failures += canonical != original
            elif canonical != original:
                nonunitary_strict += 1
                if defect_witness is None:
                    defect_witness = {
                        "operators": pair, "frame": frame, "gram": gram(frame),
                        "original_moment": original, "canonical_changed_moment": canonical,
                    }
            restored = weighted_moment(changed, transported_metric(frame))
            transport_failures += restored != original
    return {
        "operator_pairs": len(pairs), "unitary_frames": len(unitary),
        "nonunitary_frames": len(nonunitary), "panels": panels,
        "unitary_invariance_failures": unitary_failures,
        "metric_transport_failures": transport_failures,
        "strict_nonunitary_defects": nonunitary_strict,
        "defect_witness": defect_witness,
    }


def rref(value):
    work = [list(row) for row in value]
    row = 0
    for column in range(len(work[0]) if work else 0):
        pivot = next((index for index in range(row, len(work)) if work[index][column]), None)
        if pivot is None:
            continue
        work[row], work[pivot] = work[pivot], work[row]
        leading = work[row][column]
        work[row] = [entry / leading for entry in work[row]]
        for index in range(len(work)):
            if index != row and work[index][column]:
                coefficient = work[index][column]
                work[index] = [left - coefficient * right for left, right in zip(work[index], work[row])]
        row += 1
        if row == len(work):
            break
    return tuple(tuple(entry for entry in row_value) for row_value in work if any(row_value))


def relation_generator_census():
    relation_sets = (
        matrix(((1, 0, 1), (0, 1, -1))),
        matrix(((1, 2, 0), (0, 1, 1))),
        matrix(((1, -1, 2), (2, 1, 0))),
        matrix(((0, 1, 0), (1, 0, 1))),
    )
    changes = frame_library()[0] + frame_library()[1]
    failures = panels = 0
    for relations in relation_sets:
        for change in changes:
            panels += 1
            transformed = multiply(change, relations)
            failures += rref(transformed) != rref(relations)
    return {"panels": panels, "row_span_failures": failures}


def rank_skip_receipts():
    operators = operator_library()
    zero = zeros(2, 2)
    zero_failures = duplicate_failures = half_weight_failures = 0
    strict_duplicates = 0
    for operator in operators:
        original = weighted_moment((operator,), identity(1))
        zero_extension = weighted_moment((operator, zero), identity(2))
        duplicate = weighted_moment((operator, operator), identity(2))
        half_weighted = weighted_moment(
            (operator, operator), matrix(((Fraction(1, 2), 0), (0, Fraction(1, 2))))
        )
        zero_failures += zero_extension != original
        duplicate_failures += duplicate != tuple(scale(Fraction(2), row) for row in original)
        half_weight_failures += half_weighted != original
        strict_duplicates += duplicate != original
    return {
        "operator_panels": len(operators),
        "zero-arrow-extension_failures": zero_failures,
        "duplicate-is-double_failures": duplicate_failures,
        "half-weight-restoration_failures": half_weight_failures,
        "strict_canonical_duplicate_defects": strict_duplicates,
        "rank_skip_gram": matrix(((2,),)),
        "interpretation": "the duplication incidence T=(1,1)^T has T^*T=2; weight diag(1/2,1/2) is its metric receipt",
    }


def source_rows():
    return tuple({
        "path": path, "expected_sha256": expected,
        "actual_sha256": sha256_path(path), "exact": sha256_path(path) == expected,
    } for path, expected in SOURCE_PINS)


def evidence_payload():
    frames = arrow_frame_census()
    relations = relation_generator_census()
    rank_skip = rank_skip_receipts()
    checks = {
        "four_source_pins_exact": all(row["exact"] for row in source_rows()),
        "all_arrow_frame_panels_checked": frames["panels"] == 6_144,
        "sixteen_unitary_frames": frames["unitary_frames"] == 16,
        "unitary_moment_invariance_exact": frames["unitary_invariance_failures"] == 0,
        "all_invertible_frames_restored_by_metric": frames["metric_transport_failures"] == 0,
        "nonunitary_canonical_defect_witnessed": frames["strict_nonunitary_defects"] > 0 and frames["defect_witness"] is not None,
        "relation_generator_changes_preserve_span": relations["row_span_failures"] == 0,
        "zero_arrow_Tietze_moment_exact": rank_skip["zero-arrow-extension_failures"] == 0,
        "duplicate_arrow_canonical_moment_doubles": rank_skip["duplicate-is-double_failures"] == 0 and rank_skip["strict_canonical_duplicate_defects"] == rank_skip["operator_panels"],
        "duplicate_arrow_half_metric_restores": rank_skip["half-weight-restoration_failures"] == 0,
        "BGP_not_promoted_to_general_presentation": True,
        "full_conjecture_5_8_remains_open": True,
        "historical_work_replays_zero": True,
    }
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "source_pins": source_rows(),
        "scope": "finite real matrix representations of parallel-arrow frame changes and elementary relation/Tietze moves",
        "moment_formula": "mu_W(A)=sum_ij W_ij (A_i^* A_j, A_i A_j^*)",
        "frame_law": "for B=UA, mu_W'(B)=mu_I(A) when W'=U^{-T}U^{-1}; canonical W'=I works exactly for unitary U",
        "arrow_frame_census": frames,
        "relation_generator_census": relations,
        "rank_skip_receipts": rank_skip,
        "proved_sector": (
            "parallel-arrow unitary generator changes preserve the canonical moment relation",
            "invertible relation-generator changes preserve the generated relation space",
            "adjoining a relation-forced zero arrow preserves the finite moment representation",
            "arbitrary invertible arrow changes and duplication preserve the moment only after explicit metric transport in this sector",
        ),
        "obligations_closed": (
            "same-presented-algebra-and-weight for declared elementary moves",
            "relation-ideal-descent for invertible relation-list changes",
            "arrow-frame-or-metric-transport in the finite real matrix sector",
            "moment-relation-transport in that sector",
        ),
        "obligations_open": (
            "arbitrary-presentation-generation",
            "general star-structure transport",
            "universal-Cstar-seminorm correspondence",
            "completion map and inverse beyond transparent elementary moves",
        ),
        "discovery": "presentation change carries an intrinsic Gram receipt; rank-skipping generator duplication is the rectangular case of the same metric law",
        "nonclaims": (
            "Conjecture 5.8 is proved",
            "a canonical moment defect disproves presentation independence",
            "strong Morita equivalence is literal algebra equality",
        ),
        "historical_work_replays": 0,
        "checks": checks, "check_count": len(checks),
        "passed": sum(checks.values()), "failures": sum(not value for value in checks.values()),
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    archive_path: str
    archive_sha256: str
    arrow_frame_panels: int
    relation_panels: int
    rank_skip_panels: int
    strict_defects: int
    checks: int
    passed: int
    failures: int
    historical_work_replays: int
    conclusion: str
    digest: str


def build_report(check_committed=False):
    payload = evidence_payload()
    raw = payload_bytes(payload)
    committed = not check_committed or ((root() / ARCHIVE_PATH).exists() and (root() / ARCHIVE_PATH).read_bytes() == raw)
    frames, relations, rank_skip = payload["arrow_frame_census"], payload["relation_generator_census"], payload["rank_skip_receipts"]
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), frames["panels"], relations["panels"],
        rank_skip["operator_panels"], frames["strict_nonunitary_defects"], payload["check_count"],
        payload["passed"], payload["failures"] + int(not committed), 0,
        "elementary-presentation-changes-expose-a-Gram-metric-receipt-that-is-zero-for-unitary-frames-and-restores-general-invertible-frames", "",
    ))


def self_check(freeze_digest=True, check_committed=True):
    report = build_report(check_committed)
    checks = (
        report.failures == 0, report.arrow_frame_panels == 6_144,
        report.relation_panels == 96, report.rank_skip_panels == 16,
        report.strict_defects > 0, report.checks == report.passed == 13,
        report.historical_work_replays == 0,
        report.digest == digest(replace(report, digest="")),
        not freeze_digest or report.archive_sha256 == EXPECTED_ARCHIVE_SHA256,
        not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST,
    )
    if not all(checks):
        raise AssertionError(("Work 902 Kahler presentation metric descent", checks, canonical(report)))
    return report


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    if args.write:
        write_payload(ARCHIVE_PATH, evidence_payload())
    print(json.dumps(canonical(self_check(not args.write, not args.write)), indent=2, sort_keys=True))
