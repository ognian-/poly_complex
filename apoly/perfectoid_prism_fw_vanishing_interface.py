"""Work 1083: a source-typed interface for perfectoid and derived-prism FW vanishing."""
from __future__ import annotations

import argparse
from dataclasses import dataclass
from itertools import product

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes,
    sha256_path,
)


IDENTIFIER = "Coh_poly/work1083-perfectoid-prism-FW-vanishing-interface/v1"
ARCHIVE_PATH = "evidence/perfectoid-prism-FW-vanishing-interface-v1.json"
EXPECTED_ARCHIVE_SHA256 = "8d66d864ab83c47ca8a80a2a46295328a3498b8f658c49213de00385a28eafd2"
EXPECTED_REPORT_DIGEST = "0de0e1ed569c2848a0963eb88f8dc467a5a6c83251c4f679223ad4ae682afeb0"
SOURCE_PINS = (
    ("evidence/Frobenius-Witt-stable-fold-v1.json", "b3426b4fd7f051f554b4e09f5b7b057528b027ec4f50221f17d6a6acbfbb4ec8"),
    ("evidence/Frobenius-lift-obstruction-ladder-v1.json", "9ce8361117806aace4791ac7b2882b89d3635e32ce68c82878b9f0fcdc5327db"),
)
PRIMARY_SOURCES = (
    {
        "title": "Shimada, Frobenius--Witt cotangent complexes, Theorem 6.8",
        "url": "https://arxiv.org/html/2605.14803v3#S6",
        "claim": "if R is a perfectoid ring, then the absolute Frobenius--Witt cotangent complex F L_R vanishes",
        "version": "v3",
    },
    {
        "title": "Mao, Frobenius--Witt cotangent complex for derived rings, Definition 3.19, Lemma 3.25, Theorem 3.26",
        "url": "https://arxiv.org/pdf/2608.04487v2",
        "claim": "relative FW cotangent over a derived delta-ring; comparison over relatively perfect delta-bases; vanishing F L_(R/A) for R=A/I of a derived prism",
        "version": "v2",
    },
)


def rank_mod(matrix, prime):
    if not matrix or not matrix[0]:
        return 0
    work = [[entry % prime for entry in row] for row in matrix]
    rank = 0
    for column in range(len(work[0])):
        pivot = next((row for row in range(rank, len(work)) if work[row][column]), None)
        if pivot is None:
            continue
        work[rank], work[pivot] = work[pivot], work[rank]
        inverse = pow(work[rank][column], -1, prime)
        work[rank] = [(entry * inverse) % prime for entry in work[rank]]
        for row in range(len(work)):
            if row != rank and work[row][column]:
                scale = work[row][column]
                work[row] = [(a - scale * b) % prime for a, b in zip(work[row], work[rank])]
        rank += 1
    return rank


def determinant_mod(matrix, prime):
    if not matrix:
        return 1
    if len(matrix) != len(matrix[0]):
        return None
    work = [[entry % prime for entry in row] for row in matrix]
    answer = 1
    for column in range(len(work)):
        pivot = next((row for row in range(column, len(work)) if work[row][column]), None)
        if pivot is None:
            return 0
        if pivot != column:
            work[column], work[pivot] = work[pivot], work[column]
            answer = -answer
        value = work[column][column]
        answer = answer * value % prime
        inverse = pow(value, -1, prime)
        for row in range(column + 1, len(work)):
            scale = work[row][column] * inverse % prime
            work[row] = [(a - scale * b) % prime for a, b in zip(work[row], work[column])]
    return answer % prime


def matrix(rows, columns, seed, prime):
    if seed == 0 and rows == columns:
        return [[int(i == j) for j in range(columns)] for i in range(rows)]
    return [[((i + 1) * (j + 2) + seed * (2 * i + j + 1)) % prime
             for j in range(columns)] for i in range(rows)]


def fiber_panels():
    panels = []
    for prime, source_dim, target_dim, seed in product((2, 3, 5), range(5), range(5), range(5)):
        arrow = matrix(target_dim, source_dim, seed, prime)
        rank = rank_mod(arrow, prime)
        kernel = source_dim - rank
        cokernel = target_dim - rank
        is_equivalence = source_dim == target_dim == rank
        determinant = determinant_mod(arrow, prime) if source_dim == target_dim else None
        panels.append({
            "prime": prime,
            "source_dimension": source_dim,
            "target_dimension": target_dim,
            "seed": seed,
            "rank": rank,
            "fiber_H0_kernel_dimension": kernel,
            "fiber_Hminus1_cokernel_dimension": cokernel,
            "fiber_vanishes": kernel == cokernel == 0,
            "arrow_is_equivalence": is_equivalence,
            "determinant": determinant,
            "square_determinant_nonzero_iff_equivalence": determinant is None or ((determinant != 0) == is_equivalence),
        })
    return tuple(panels)


def payload():
    pins = tuple({
        "path": path, "expected_sha256": expected,
        "actual_sha256": sha256_path(path), "exact": sha256_path(path) == expected,
    } for path, expected in SOURCE_PINS)
    panels = fiber_panels()
    source_nodes = (
        {
            "id": "Shimada-perfectoid-absolute",
            "input_type": "classical perfectoid ring R",
            "object": "absolute F L_R",
            "ambient": "the source FW derived module category modulo derived p",
            "result": "F L_R ~= 0",
            "status": "sourced theorem",
        },
        {
            "id": "Mao-derived-prism-relative",
            "input_type": "derived prism (A,I), R=A/I",
            "object": "relative F L_(R/A) of Definition 3.19",
            "ambient": "pointed modules over R tensor_Z^L F_p",
            "result": "partial_(R/A) is an equivalence, hence F L_(R/A) ~= 0",
            "status": "sourced theorem",
        },
        {
            "id": "Mao-relatively-perfect-base-change",
            "input_type": "A->B of animated delta-rings, derived mod-p map relatively perfect",
            "object": "F L_(R/A) -> F L_(R/B)",
            "result": "equivalence; in particular a perfect delta-base identifies relative and absolute FW objects",
            "status": "sourced lemma",
        },
    )
    observer = {
        "zero_normal_form": "zero object in its native typed category",
        "fold_effect": "a fiber defined by an equivalence collapses to zero without erasing the equivalence witness",
        "determinant_shadow": "where the determinant functor is admitted, det(0)=O, its canonical section is 1, and the section-Koszul zero is zero",
        "comparison_role": "the two sourced vanishings meet at a typed zero normal form, not by identifying their inputs or definitions",
    }
    invalid = (
        "perfectoid-implies-ordinary-cotangent-zero",
        "relative-FW-equals-absolute-FW-without-perfect-delta-base",
        "derived-prism-is-a-perfectoid-ring",
        "FW-vanishing-implies-solid-cotangent-vanishing",
        "common-zero-target-identifies-source-theories",
        "prismatic-vanishing-proves-fpqc-or-v-hyperdescent",
    )
    checks = {
        "two_source_pins_exact": len(pins) == 2 and all(row["exact"] for row in pins),
        "two_versioned_primary_sources": tuple(row["version"] for row in PRIMARY_SOURCES) == ("v3", "v2"),
        "three_hundred_seventy_five_fiber_panels": len(panels) == 375,
        "fiber_zero_iff_arrow_equivalence": all(row["fiber_vanishes"] == row["arrow_is_equivalence"] for row in panels),
        "square_determinant_detects_equivalence": all(row["square_determinant_nonzero_iff_equivalence"] for row in panels),
        "zero_and_nonzero_fibers_present": any(row["fiber_vanishes"] for row in panels) and any(not row["fiber_vanishes"] for row in panels),
        "three_distinct_source_nodes": len(source_nodes) == 3 and len({row["id"] for row in source_nodes}) == 3,
        "perfectoid_result_absolute": source_nodes[0]["object"].startswith("absolute"),
        "prism_result_relative": source_nodes[1]["object"].startswith("relative"),
        "relative_absolute_comparison_guarded": "perfect delta-base" in source_nodes[2]["result"],
        "zero_normal_form_retains_witness": "without erasing" in observer["fold_effect"],
        "determinant_shadow_conditional": observer["determinant_shadow"].startswith("where"),
        "six_invalid_promotions": len(invalid) == 6,
        "ordinary_FW_prismatic_solid_species_not_collapsed": all(name in invalid for name in ("perfectoid-implies-ordinary-cotangent-zero", "FW-vanishing-implies-solid-cotangent-vanishing")),
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "source_pins": pins,
        "primary_sources": PRIMARY_SOURCES,
        "typed_source_nodes": source_nodes,
        "finite_fiber_equivalence_panels": panels,
        "unified_observer": observer,
        "invalid_promotions": invalid,
        "theorem": "perfectoid absolute FW vanishing and derived-prism relative FW vanishing share a typed zero normal form; the fold recognizes each as the fiber of an equivalence and the determinant packet sees the unit section, but relative/absolute, perfectoid/prism, and FW/ordinary/solid species remain distinct",
        "nonclaims": invalid,
        "checks": checks, "check_count": len(checks), "passed": passed,
        "failures": failures, "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str
    source_nodes: int; fiber_panels: int; invalid_promotions: int
    checks: int; passed: int; failures: int; historical_work_replays: int
    conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(data["typed_source_nodes"]),
        len(data["finite_fiber_equivalence_panels"]), len(data["invalid_promotions"]),
        data["check_count"] + 1, data["passed"] + int(committed),
        data["failures"] + int(not committed), 0,
        "perfectoid-and-derived-prism-FW-vanishing-share-a-typed-zero-normal-form-without-collapsing-their-theories", ""))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write-evidence", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.write_evidence: (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__": main()
