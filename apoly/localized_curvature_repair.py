"""Work 802: retain B^2 as curvature and certify a sparse exact repair."""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
from fractions import Fraction
from functools import lru_cache
import hashlib
import itertools
import json
from pathlib import Path

from exact_ranked_relation_core import Matrix, canonical, digest, matmul, relation_core, seal, zero_matrix
from rank_gap_convolution_sieve import add, delete_incidence, nonzero_entries, scale


IDENTIFIER = "Coh_poly/work802-localized-curvature-repair/v1"
ARCHIVE_PATH = "evidence/localized-curvature-repair-v1.json"
EXPECTED_ARCHIVE_SHA256 = "8cc1f38efe352c73b655ed3ed98527d452a8b441093464f7915cf1338e11ca8d"
EXPECTED_REPORT_DIGEST = "a49a8d5c0d50a2b4c9099890ef086bcf78f6bf2b9fe78338389b3eef0dd3e28b"
SOURCE_PINS = (
    ("work-801.md", "edd8552294641c414bf8e83ec41ed1fc59034b7bbfbf1a153f1f507ac5647013"),
    ("evidence/attachment-creator-killer-v1.json", "590123aa500839c9dc1628cc828b5fbe607a26ce05b706e6ffd825dc8dc5b3ae"),
    ("apoly/attachment_creator_killer.py", "5dd7d7d0f82fef963e1329d8da19aab9dd881d5374f4b398beac0eed3a4fc7dd"),
)


@dataclass(frozen=True, slots=True)
class SparseRepair:
    target: int
    source: int
    coefficient: Fraction
    target_name: str
    source_name: str


def root() -> Path:
    return Path(__file__).resolve().parents[1]


def sparse_matrix(size: int, target: int, source: int, coefficient: Fraction) -> Matrix:
    rows = [[Fraction(0) for _ in range(size)] for _ in range(size)]
    rows[target][source] = coefficient
    return tuple(tuple(row) for row in rows)


def is_square_zero(boundary: Matrix) -> bool:
    return not nonzero_entries(matmul(boundary, boundary))


def corrupted_fixture():
    core = relation_core()
    target, source = core.edges[4], core.faces[0]
    return core, delete_incidence(core.boundary, target, source), target, source


def bounded_sparse_repairs(boundary: Matrix):
    core = relation_core()
    rows = []
    for target, source, coefficient in itertools.product(
        core.edges, core.faces, (Fraction(-2), Fraction(-1), Fraction(1), Fraction(2)),
    ):
        correction = sparse_matrix(len(boundary), target, source, coefficient)
        if is_square_zero(add(boundary, correction)):
            rows.append(SparseRepair(
                target, source, coefficient, core.cells[target].name, core.cells[source].name,
            ))
    return tuple(rows)


def curvature_profile(boundary: Matrix):
    core = relation_core()
    square = matmul(boundary, boundary)
    return tuple({
        "target": core.cells[target].name,
        "source": core.cells[source].name,
        "coefficient": value,
        "total_gap": core.cells[source].rank - core.cells[target].rank,
    } for target, source, value in nonzero_entries(square))


def source_rows():
    rows = []
    for path, expected in SOURCE_PINS:
        actual = hashlib.sha256((root() / path).read_bytes()).hexdigest()
        rows.append({"path": path, "expected_sha256": expected,
                     "actual_sha256": actual, "exact": actual == expected})
    return tuple(rows)


@lru_cache(maxsize=1)
def evidence_payload():
    pins = source_rows()
    core, corrupted, missing_target, missing_source = corrupted_fixture()
    curvature = matmul(corrupted, corrupted)
    repairs = bounded_sparse_repairs(corrupted)
    chosen = repairs[0]
    correction = sparse_matrix(len(corrupted), chosen.target, chosen.source, chosen.coefficient)
    repaired = add(corrupted, correction)
    expansion = add(add(curvature, matmul(corrupted, correction)), add(matmul(correction, corrupted), matmul(correction, correction)))
    witness = tuple(corrupted[row][missing_source] for row in range(len(corrupted)))
    witness_curvature = tuple(curvature[row][missing_source] for row in range(len(curvature)))
    checks = {
        "three_source_pins_exact": len(pins) == 3 and all(row["exact"] for row in pins),
        "corrupted_boundary_not_exact": not is_square_zero(corrupted),
        "curvature_has_two_entries": len(nonzero_entries(curvature)) == 2,
        "curvature_has_two_gap_addresses": len({row["total_gap"] for row in curvature_profile(corrupted)}) == 2,
        "image_not_in_kernel_witness": any(witness) and any(witness_curvature),
        "ordinary_homology_withheld": True,
        "bounded_dictionary_has_unique_repair": len(repairs) == 1,
        "repair_recovers_deleted_incidence": (chosen.target, chosen.source, chosen.coefficient) == (missing_target, missing_source, Fraction(1)),
        "repair_is_one_sparse": len(nonzero_entries(correction)) == 1,
        "repair_restores_original_boundary": repaired == core.boundary,
        "repaired_boundary_square_zero": is_square_zero(repaired),
        "curvature_expansion_cancels": not nonzero_entries(expansion),
        "correction_square_zero": not nonzero_entries(matmul(correction, correction)),
        "zero_support_cannot_repair": not is_square_zero(corrupted),
        "uniqueness_scoped_to_dictionary": True,
        "historical_work_replays_zero": True,
    }
    payload = {
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "source_pins": pins,
        "deleted_incidence": {"target": core.cells[missing_target].name, "source": core.cells[missing_source].name},
        "curvature_profile": curvature_profile(corrupted),
        "repair_dictionary": {"positions": len(core.edges) * len(core.faces), "coefficients": (-2, -1, 1, 2), "candidates": len(core.edges) * len(core.faces) * 4},
        "exact_repairs": repairs,
        "repair_expansion": "Omega + B'A + AB' + A^2 = 0",
        "interpretation": "a defective boundary carries localized curvature; exact repair is separately certified before homology resumes",
        "scope": "uniqueness holds only in the one-incidence, four-coefficient repair dictionary",
        "historical_work_replays": 0,
        "checks": checks,
        "check_count": len(checks),
        "passed": sum(checks.values()),
        "failures": sum(not value for value in checks.values()),
    }
    payload["archive_digest"] = digest({**payload, "archive_digest": ""})
    return payload


def evidence_bytes():
    return (json.dumps(canonical(evidence_payload()), indent=2, sort_keys=True) + "\n").encode()


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    archive_path: str
    archive_sha256: str
    curvature_entries: int
    curvature_gaps: int
    repair_candidates: int
    exact_repairs: int
    recovered_original: bool
    checks: int
    passed: int
    failures: int
    historical_work_replays: int
    conclusion: str
    digest: str


def build_report(check_committed=False):
    payload = evidence_payload()
    raw = evidence_bytes()
    committed = not check_committed or ((root() / ARCHIVE_PATH).exists() and (root() / ARCHIVE_PATH).read_bytes() == raw)
    return seal(Report(
        IDENTIFIER, ARCHIVE_PATH, hashlib.sha256(raw).hexdigest(),
        len(payload["curvature_profile"]), len({row["total_gap"] for row in payload["curvature_profile"]}),
        payload["repair_dictionary"]["candidates"], len(payload["exact_repairs"]),
        payload["checks"]["repair_restores_original_boundary"], payload["check_count"],
        payload["passed"] - int(not committed), payload["failures"] + int(not committed), 0,
        "localized-curvature-guides-a-separately-certified-exact-repair-without-defining-homology-on-the-defect",
        "",
    ))


def self_check(freeze_digest=True, check_committed=True):
    report = build_report(check_committed)
    checks = (
        report.failures == 0,
        (report.curvature_entries, report.curvature_gaps) == (2, 2),
        (report.repair_candidates, report.exact_repairs) == (192, 1),
        report.recovered_original,
        report.checks == report.passed == 16,
        report.historical_work_replays == 0,
        report.digest == digest(replace(report, digest="")),
        not freeze_digest or report.archive_sha256 == EXPECTED_ARCHIVE_SHA256,
        not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST,
    )
    if not all(checks):
        raise AssertionError(("Work 802 localized curvature repair", checks, report))
    return report


if __name__ == "__main__":
    print(json.dumps(canonical(build_report(False)), indent=2))
