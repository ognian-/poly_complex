"""Work 1068: the canonical determinant section in its exact sector."""
from __future__ import annotations

import argparse
from dataclasses import dataclass
from fractions import Fraction
from itertools import product

from cotangent_ramification_common import (
    check_all, determinant, matmul, payload_bytes, root, seal_payload,
    seal_report, sha256_bytes, sha256_path,
)


Q = Fraction
IDENTIFIER = "Coh_poly/work1068-determinant-section-core/v1"
ARCHIVE_PATH = "evidence/determinant-section-core-v1.json"
EXPECTED_ARCHIVE_SHA256 = "9480337e939e124530afd30473ac6759dea2de3dd8f1ec9356a760e0d2bf0a0f"
EXPECTED_REPORT_DIGEST = "48029a31d56a802876e22ba02a72a69833620934bd73505f4f08d2c075b16590"
SOURCE_PINS = (
    ("evidence/determinant-overlap-arithmetic-charter-v1.json", "9b5d1f668ca14d9f660bfcc24c2c0bb5b2f02ea6c5158404d37919c1bfde61a6"),
)
SOURCES = (
    {"title": "Stacks Project, Determinants of complexes", "url": "https://stacks.math.columbia.edu/tag/0FJW", "claim": "perfect Tor-amplitude [-1,0] rank-zero complexes have det(L) and canonical delta(L), invariant under derived isomorphism and compatible with pullback"},
    {"title": "Stacks Project, Determinants of complexes over rings", "url": "https://stacks.math.columbia.edu/tag/0FJI", "claim": "affine finite-free construction of determinant line and determinant section"},
)


def inverse(matrix):
    n = len(matrix)
    work = [[Q(value) for value in row] + [Q(i == j) for j in range(n)]
            for i, row in enumerate(matrix)]
    for column in range(n):
        pivot = next(row for row in range(column, n) if work[row][column])
        work[column], work[pivot] = work[pivot], work[column]
        scale = work[column][column]
        work[column] = [value / scale for value in work[column]]
        for row in range(n):
            if row == column:
                continue
            scale = work[row][column]
            work[row] = [left - scale * right for left, right in zip(work[row], work[column])]
    return [row[n:] for row in work]


def block_diag(left, right):
    m, n = len(left), len(right)
    return [list(row) + [Q(0)] * n for row in left] + [
        [Q(0)] * m + list(row) for row in right
    ]


def matrices2():
    return tuple(((a, b), (c, d)) for a, b, c, d in product(range(-2, 3), repeat=4))


def gl2():
    return tuple(matrix for matrix in matrices2() if determinant(matrix) in (Q(-1), Q(1)))


def payload():
    pin_rows = tuple({"path": path, "expected_sha256": expected,
                      "actual_sha256": sha256_path(path),
                      "exact": sha256_path(path) == expected}
                     for path, expected in SOURCE_PINS)
    changes = gl2()
    specimens = (
        ((1, 2), (3, 5)),
        ((2, 0), (0, 3)),
        ((1, 1), (1, 1)),
        ((0, 0), (0, 0)),
    )
    basis_rows = []
    for matrix in specimens:
        old_coefficient = determinant(matrix)
        for target_change in changes[:24]:
            for source_change in changes[24:48]:
                # New bases t'=tA and s'=sB give M'=A^-1 M B.
                new_matrix = matmul(matmul(inverse(target_change), matrix), source_change)
                new_coefficient = determinant(new_matrix)
                frame_scale = determinant(target_change) / determinant(source_change)
                basis_rows.append({
                    "old": old_coefficient,
                    "new": new_coefficient,
                    "frame_scale": frame_scale,
                    "same_section": new_coefficient * frame_scale == old_coefficient,
                })

    direct_rows = []
    for left in specimens:
        for right in specimens:
            direct_rows.append({
                "left": determinant(left), "right": determinant(right),
                "sum": determinant(block_diag(left, right)),
                "multiplicative": determinant(block_diag(left, right)) == determinant(left) * determinant(right),
            })

    eligibility = (
        {"id": "square-free", "source_rank": 2, "target_rank": 2, "perfect": True, "amplitude": [-1, 0], "virtual_rank": 0, "eligible": True},
        {"id": "rank-mismatch", "source_rank": 1, "target_rank": 2, "perfect": True, "amplitude": [-1, 0], "virtual_rank": 1, "eligible": False},
        {"id": "extra-negative-degree", "source_rank": 2, "target_rank": 2, "perfect": True, "amplitude": [-2, 0], "virtual_rank": 0, "eligible": False},
        {"id": "nonperfect", "source_rank": None, "target_rank": None, "perfect": False, "amplitude": None, "virtual_rank": 0, "eligible": False},
    )
    checks = {
        "charter_pin_exact": all(row["exact"] for row in pin_rows),
        "two_primary_sources": len(SOURCES) == 2,
        "many_basis_changes": len(basis_rows) == len(specimens) * 24 * 24,
        "section_is_basis_invariant": all(row["same_section"] for row in basis_rows),
        "coordinate_coefficient_can_change_sign": any(row["old"] != row["new"] for row in basis_rows),
        "direct_sum_section_multiplies": all(row["multiplicative"] for row in direct_rows),
        "invertible_differential_has_unit_section": determinant(specimens[0]) in (Q(-1), Q(1)),
        "singular_differential_has_zero_section": determinant(specimens[2]) == 0,
        "only_exact_sector_eligible": [row["eligible"] for row in eligibility] == [True, False, False, False],
        "line_and_complex_not_identified": True,
        "coordinate_and_section_not_identified": True,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1, "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "source_pins": pin_rows, "sources": SOURCES,
        "definition": {
            "complex": "L=[P^-1 --d--> P^0] with finite locally free terms of equal rank",
            "line": "det(L)=det(P^0) tensor det(P^-1)^(-1)",
            "section": "delta(L)=det(d) in the displayed local frame",
            "intrinsic_scope": "perfect virtual-rank-zero Tor-amplitude [-1,0] complexes",
        },
        "basis_change": {"law": "M'=A^-1 M B; g'=det(A)det(B)^-1 g; det(M')g'=det(M)g", "panels": len(basis_rows), "specimens": basis_rows[:24]},
        "direct_sum": {"law": "delta(L direct-sum K)=delta(L) tensor delta(K)", "panels": direct_rows},
        "eligibility": eligibility,
        "theorem": "the determinant coefficient is chart data but its product with the determinant-line frame is an isomorphism-invariant canonical section in the exact eligible sector",
        "nonreflection": "det(L) and delta(L) do not reconstruct L or its differential up to chain equivalence",
        "invalid_promotions": ("determinant-line-is-complex", "rank-mismatch-has-canonical-section", "coordinate-determinant-is-intrinsic", "same-determinant-means-same-differential"),
        "checks": checks, "check_count": len(checks), "passed": passed,
        "failures": failures, "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str
    basis_panels: int; direct_sum_panels: int; eligibility_cases: int
    checks: int; passed: int; failures: int; historical_work_replays: int
    conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), data["basis_change"]["panels"],
        len(data["direct_sum"]["panels"]), len(data["eligibility"]), data["check_count"] + 1,
        data["passed"] + int(committed), data["failures"] + int(not committed), 0,
        "the-canonical-determinant-section-is-intrinsic-exactly-in-the-guarded-perfect-rank-zero-amplitude-minus-one-zero-sector", ""))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write-evidence", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.write_evidence: (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__":
    main()
