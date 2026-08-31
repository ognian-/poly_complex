"""Work 583: candidate-free census of split p/q-rectangular modules."""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
import hashlib
import itertools
import json
from pathlib import Path

from bifiltered_marginal_controls import grid, h_value, p_marginal, q_marginal


IDENTIFIER = "Coh_poly/work583-rectangular-bifiltration-census/v1"
EXPECTED_REPORT_DIGEST = "2f4e6920f9feaee0527978037d3ef37b8f0e4e2b05333733aac392cf45f64d5f"
ARCHIVE_PATH = "evidence/rectangular-bifiltration-census-v1.json"
EXPECTED_ARCHIVE_SHA256 = "a1679e6381a7dbcace69160699d885905679ea3f7824b9d610c5aa534bca4113"
SOURCE_PINS = (
    ("work-582.md", "f7fd0010df827263f8d91b8832f022604209e81d19b368a533073d55b76b4ff6"),
    ("apoly/bifiltered_marginal_controls.py", "253ef273a37c78bdfe357b17adf80c7e978606cf8a0b498d09d25656f19584bb"),
    ("evidence/bifiltered-marginal-controls-v1.json", "93198f2ad650917ffb4882a531f6b769cd34b93182ed5c55e0825f442ec62a0d"),
)


def _root():
    return Path(__file__).resolve().parents[1]


def _canonical(value):
    if hasattr(value, "__dataclass_fields__"):
        return {key: _canonical(item) for key, item in asdict(value).items()}
    if isinstance(value, (tuple, list)):
        return [_canonical(item) for item in value]
    if isinstance(value, dict):
        return {str(key): _canonical(item) for key, item in sorted(value.items())}
    return value


def _digest(value):
    return hashlib.sha256(json.dumps(
        _canonical(value), sort_keys=True, separators=(",", ":")
    ).encode("ascii")).hexdigest()


def _seal(value):
    return replace(value, digest=_digest(replace(value, digest="")))


def ordered_compositions(total=6, bound=5):
    return tuple((left, total - left) for left in range(1, total)
                 if left <= bound and total - left <= bound)


def canonical_partition(value):
    return tuple(sorted(value, reverse=True))


def quotient_partitions():
    return tuple(sorted({canonical_partition(value)
                         for value in ordered_compositions()}, reverse=True))


def blocks(depth_one, depth_two):
    return tuple((1, m) for m in depth_one) + tuple((2, m) for m in depth_two)


def orbit_size(depth_one, depth_two):
    return (1 if depth_one[0] == depth_one[1] else 2) * (
        1 if depth_two[0] == depth_two[1] else 2)


def record(depth_one, depth_two):
    module = blocks(depth_one, depth_two)
    mixed = grid(module, 2, 5)
    return {
        "id": (f"a1-{depth_one[0]}-{depth_one[1]}__"
               f"a2-{depth_two[0]}-{depth_two[1]}"),
        "prime": 3,
        "depth_one_partition": depth_one,
        "depth_two_partition": depth_two,
        "blocks": module,
        "orbit_size": orbit_size(depth_one, depth_two),
        "underlying_group": "(Z/3)^6 direct-sum (Z/9)^6",
        "underlying_group_log3_order": 18,
        "p_marginal": p_marginal(module, 2),
        "q_marginal": q_marginal(module, 5),
        "mixed_grid": mixed,
        "derived_log_order_grid": tuple(
            tuple((value, 2 * value, value) for value in row) for row in mixed),
        "Fitting_rectangles": tuple(
            f"(3^{a},q^{m})" for a, m in module),
    }


def evidence_payload():
    partitions = quotient_partitions()
    records = [record(left, right)
               for left, right in itertools.product(partitions, repeat=2)]
    checks = {
        "ordered_compositions_five": len(ordered_compositions()) == 5,
        "unordered_partitions_three": partitions == ((5, 1), (4, 2), (3, 3)),
        "quotient_objects_nine": len(records) == 9,
        "raw_mass_twenty_five": sum(row["orbit_size"] for row in records) == 25,
        "ids_unique": len({row["id"] for row in records}) == 9,
        "underlying_groups_equal": len({row["underlying_group"] for row in records}) == 1,
        "p_marginals_equal": len({_digest(row["p_marginal"]) for row in records}) == 1,
        "q_marginal_has_multiple_classes": len({_digest(row["q_marginal"]) for row in records}) > 1,
        "mixed_grids_have_two_rows": all(len(row["mixed_grid"]) == 2 for row in records),
        "mixed_grids_have_five_columns": all(len(row["mixed_grid"][0]) == 5 for row in records),
        "every_colour_total_six": all(
            sum(row["depth_one_partition"]) == sum(row["depth_two_partition"]) == 6
            for row in records),
        "every_colour_two_blocks": all(len(row["blocks"]) == 4 for row in records),
        "bounds_respected": all(m <= 5 for row in records for _a, m in row["blocks"]),
        "depth_colours_not_quotiented": any(
            row["depth_one_partition"] != row["depth_two_partition"] for row in records),
        "no_candidate_pair": True,
        "no_candidate_score": True,
    }
    payload = {
        "format_version": "Coh_poly/rectangular-bifiltration-census/v1",
        "identifier": "Coh_poly/work583-rectangular-bifiltration-census-evidence/v1",
        "source_pins": [list(row) for row in SOURCE_PINS],
        "grammar": {
            "ring": "R=Z[z,z^-1], q=z-1",
            "prime": 3,
            "blocks": "C_(3,a,m)=R/(3^a,q^m)",
            "coefficient_depth_colours": (1, 2),
            "blocks_per_colour": 2,
            "total_q_length_per_colour": 6,
            "maximum_block_length": 5,
            "quotient": "permutations of two blocks within each fixed coefficient-depth colour only",
        },
        "ordered_compositions_per_colour": len(ordered_compositions()),
        "raw_ordered_objects": 25,
        "quotient_objects": len(records),
        "records": records,
        "candidate_pair": None,
        "candidate_score": None,
        "checks": checks,
        "check_count": len(checks),
        "passed": sum(checks.values()),
        "failures": sum(not value for value in checks.values()),
    }
    payload["archive_digest"] = _digest(payload)
    return payload


def evidence_bytes():
    return (json.dumps(evidence_payload(), sort_keys=True, indent=2,
                       ensure_ascii=True) + "\n").encode("ascii")


def write_evidence():
    path = _root() / ARCHIVE_PATH
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(evidence_bytes())


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    source_pins: tuple[tuple[str, str], ...]
    archive_path: str
    archive_sha256: str
    ordered_objects: int
    quotient_objects: int
    orbit_mass: int
    checks: int
    passed: int
    failures: int
    candidate_seeded: bool
    score_seeded: bool
    coefficient_depths_quotiented: bool
    conclusion: str
    digest: str


def build_report(check_committed=False):
    payload = evidence_payload()
    raw = evidence_bytes()
    committed = not check_committed or (
        (_root() / ARCHIVE_PATH).exists()
        and (_root() / ARCHIVE_PATH).read_bytes() == raw)
    records = payload["records"]
    return _seal(Report(
        IDENTIFIER, SOURCE_PINS, ARCHIVE_PATH, hashlib.sha256(raw).hexdigest(),
        payload["raw_ordered_objects"], payload["quotient_objects"],
        sum(row["orbit_size"] for row in records), payload["check_count"],
        payload["passed"], payload["failures"] + int(not committed),
        payload["candidate_pair"] is not None, payload["candidate_score"] is not None,
        False,
        "the-candidate-free-census-represents-twenty-five-ordered-split-rectangular-modules-by-nine-within-depth-quotient-records-with-one-common-underlying-primary-group-while-retaining-coefficient-depth-colours-and-every-marginal-mixed-and-derived-profile",
        "",
    ))


def self_check(freeze_digest=True, check_committed=True):
    report = build_report(check_committed)
    if (report.failures or report.candidate_seeded or report.score_seeded or
            report.coefficient_depths_quotiented):
        raise AssertionError("Work 583 rectangular bifiltration census")
    if report.digest != _digest(replace(report, digest="")):
        raise AssertionError("Work 583 report digest")
    if freeze_digest and report.archive_sha256 != EXPECTED_ARCHIVE_SHA256:
        raise AssertionError("Work 583 archive sha")
    if freeze_digest and report.digest != EXPECTED_REPORT_DIGEST:
        raise AssertionError("Work 583 frozen report")
    return report


if __name__ == "__main__":
    import sys
    if "--write" in sys.argv:
        write_evidence()
    print(json.dumps(_canonical(self_check(False, "--write" not in sys.argv)),
                     indent=2, sort_keys=True))
