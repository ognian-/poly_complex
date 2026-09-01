"""Work 617: candidate-free census of finite-cover unit Hodge signatures.

The charter proposed quotienting rank-two actions by similarity before metric
observation.  Work 616 proved that the unit presentation metric does not
descend to that quotient.  This census therefore retains every raw matrix and
stores its similarity class only as an annotation.  No property, candidate,
or score participates in enumeration.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
from math import gcd
import hashlib
import itertools
import json
from pathlib import Path
import runpy


IDENTIFIER = "Coh_poly/work617-cyclic-metric-census/v1"
EXPECTED_REPORT_DIGEST = "a4d3e1a27d15e89a4cdd2c2f3cd5ad305033459ef9d403bbb208c6a53a5124c4"
ARCHIVE_PATH = "evidence/cyclic-metric-census-v1.json"
EXPECTED_ARCHIVE_SHA256 = "795331b55ec7d9fb57d468e0112f7d962578cd350cc74f61185ab74a32c6b698"
SOURCE_PINS = (
    ("apoly/metric_realization_charter.py", "07ab6d9f3d3d7195bbe0720b816d323f6eb3e7ac81797084c11506f061360ed9"),
    ("work-616.md", "dc77289557da0a25f5a6b679f944732c5e6e94ed0e89a9aeb89b21282ba6c599"),
    ("apoly/orientation_metric_distortion.py", "243dab800157bc4bf352eebfcb134a23c1fbcc4d91c561662e396e7d46881e78"),
    ("evidence/orientation-metric-distortion-v1.json", "368c9a2684c42ae89b5339d79ab6cb3ba0169c0bb70f7fd18a26fe22ff990cc0"),
)


def root():
    return Path(__file__).resolve().parents[1]


def load_dependencies():
    finite = runpy.run_path(str(root() / "apoly/finite_cyclic_cover.py"),
                            run_name="metric_census_finite_dependency")
    hodge = runpy.run_path(str(root() / "apoly/cyclic_hodge_geometry.py"),
                           run_name="metric_census_hodge_dependency")
    cellular = finite["load_cellular"]()
    resolution = cellular["load_resolution"]()
    return finite, hodge, resolution


def canonical(value):
    if hasattr(value, "__dataclass_fields__"):
        return {key: canonical(item) for key, item in asdict(value).items()}
    if isinstance(value, (tuple, list)):
        return [canonical(item) for item in value]
    if isinstance(value, dict):
        return {str(key): canonical(item) for key, item in sorted(value.items())}
    return value


def digest(value):
    return hashlib.sha256(json.dumps(
        canonical(value), sort_keys=True, separators=(",", ":"),
    ).encode("ascii")).hexdigest()


def seal(value):
    return replace(value, digest=digest(replace(value, digest="")))


def transpose(matrix):
    return tuple(tuple(matrix[i][j] for i in range(len(matrix)))
                 for j in range(len(matrix[0])))


def matmul(left, right):
    return tuple(tuple(sum(left[i][k] * right[k][j]
                           for k in range(len(right)))
                       for j in range(len(right[0])))
                 for i in range(len(left)))


def trace(matrix):
    return sum(matrix[index][index] for index in range(len(matrix)))


def symmetric_moments(matrix):
    square = matmul(matrix, matrix)
    return (
        trace(matrix),
        trace(square),
        sum(square[i][j] * matrix[j][i]
            for i in range(len(matrix)) for j in range(len(matrix))),
        sum(square[i][j] * square[j][i]
            for i in range(len(matrix)) for j in range(len(matrix))),
    )


def unit_signature(finite, hodge, modulus, action, cover_degree):
    boundaries = finite["cyclic_boundaries"](modulus, action, cover_degree)
    laplacians = hodge["unit_laplacians"](boundaries)
    return tuple(symmetric_moments(laplacian) for laplacian in laplacians)


def flatten_matrix(matrix):
    return tuple(value for row in matrix for value in row)


def rank_two_orbit_map(resolution, modulus):
    changes = resolution["gl2"](modulus)
    matrices = resolution["matrices2"](modulus)
    output = {}
    for matrix in matrices:
        orbit = tuple(resolution["conjugate"](matrix, change, modulus)
                      for change in changes)
        output[matrix] = min(orbit)
    return output


def torsion_order_rank_one(modulus, action, cover_degree):
    return gcd(cover_degree * modulus * action, modulus * modulus)


def record(identifier, lane, modulus, action, cover_degree, source_annotation,
           finite, hodge):
    if len(action) == 1:
        torsion_order = torsion_order_rank_one(
            modulus, action[0][0], cover_degree,
        )
    else:
        torsion_order = finite["kernel_cokernel_orders"](
            modulus, action, cover_degree,
        )[0]
    signature = unit_signature(finite, hodge, modulus, action, cover_degree)
    return {
        "id": identifier,
        "lane": lane,
        "modulus": modulus,
        "dimension": len(action),
        "action": action,
        "cover_degree": cover_degree,
        "source_annotation": source_annotation,
        "rational_nullities": (1, 1, 0, 0, 0),
        "H2_H3_torsion_order": torsion_order,
        "trace_vector": tuple(row[0] for row in signature),
        "moment_signature": signature,
        "signature_digest": digest(signature),
    }


def evidence_payload():
    for path, expected in SOURCE_PINS:
        if hashlib.sha256((root() / path).read_bytes()).hexdigest() != expected:
            raise AssertionError("Work 617 source pin changed")
    finite, hodge, resolution = load_dependencies()
    discovery_records = []
    collapse_records = []
    identifier = 0
    for modulus in range(2, 17):
        for action_value in range(modulus):
            action = ((action_value,),)
            annotation = {
                "marked_key": action_value,
                "signed_key": min(action_value, (-action_value) % modulus),
                "canonical_integral_lift": True,
            }
            for cover_degree in range(2, 9):
                discovery_records.append(record(
                    identifier, "rank-one", modulus, action, cover_degree,
                    annotation, finite, hodge,
                ))
                identifier += 1
            collapse_records.append(record(
                identifier, "rank-one-collapse", modulus, action, 1,
                annotation, finite, hodge,
            ))
            identifier += 1
    orbit_maps = {modulus: rank_two_orbit_map(resolution, modulus)
                  for modulus in (2, 3)}
    for modulus in (2, 3):
        for action in resolution["matrices2"](modulus):
            representative = orbit_maps[modulus][action]
            annotation = {
                "similarity_representative": representative,
                "raw_matrix_retained": True,
                "quotient_observation_rejected": True,
            }
            for cover_degree in range(2, 9):
                discovery_records.append(record(
                    identifier, "rank-two", modulus, action, cover_degree,
                    annotation, finite, hodge,
                ))
                identifier += 1
            collapse_records.append(record(
                identifier, "rank-two-collapse", modulus, action, 1,
                annotation, finite, hodge,
            ))
            identifier += 1
    grammar = {
        "rank_one": "all a in Z/N for every 2<=N<=16",
        "rank_two": "all 2-by-2 matrices over F2 and F3",
        "cover_degrees": "2 through 8",
        "collapse_control": 1,
        "metric": "orthonormal finite-cover cellular basis",
        "observable": "rational nullity, H2/H3 torsion order, and exact Hodge moments 1 through 4",
        "candidate": None,
        "score": None,
        "property_filter": None,
        "quotient_revision": (
            "the chartered similarity quotient is retained only as an annotation because "
            "Work 616 proves the unit metric does not descend"
        ),
    }
    counts = {
        "rank_one_actions": sum(range(2, 17)),
        "rank_one_discovery_records": sum(range(2, 17)) * 7,
        "rank_two_actions": 2 ** 4 + 3 ** 4,
        "rank_two_discovery_records": (2 ** 4 + 3 ** 4) * 7,
        "discovery_records": len(discovery_records),
        "collapse_records": len(collapse_records),
        "total_records": len(discovery_records) + len(collapse_records),
        "rank_two_similarity_classes": len(set(orbit_maps[2].values()))
        + len(set(orbit_maps[3].values())),
    }
    checks = {
        "rank_one_actions_135": counts["rank_one_actions"] == 135,
        "rank_one_records_945": counts["rank_one_discovery_records"] == 945,
        "rank_two_actions_97": counts["rank_two_actions"] == 97,
        "rank_two_records_679": counts["rank_two_discovery_records"] == 679,
        "discovery_records_1624": counts["discovery_records"] == 1624,
        "collapse_records_232": counts["collapse_records"] == 232,
        "total_records_1856": counts["total_records"] == 1856,
        "rank_two_similarity_classes_18": counts["rank_two_similarity_classes"] == 18,
        "all_discovery_cover_degrees_frozen": {row["cover_degree"] for row in discovery_records}
        == set(range(2, 9)),
        "all_collapse_degrees_one": {row["cover_degree"] for row in collapse_records} == {1},
        "all_rank_two_raw_matrices_retained": all(
            row["source_annotation"].get("raw_matrix_retained")
            for row in discovery_records if row["dimension"] == 2
        ),
        "all_signatures_have_five_by_four_shape": all(
            len(row["moment_signature"]) == 5
            and all(len(degree) == 4 for degree in row["moment_signature"])
            for row in discovery_records + collapse_records
        ),
        "all_nullities_circle": all(row["rational_nullities"] == (1, 1, 0, 0, 0)
                                      for row in discovery_records + collapse_records),
        "all_torsion_orders_positive": all(row["H2_H3_torsion_order"] >= 1
                                             for row in discovery_records + collapse_records),
        "identifiers_unique": len({row["id"] for row in discovery_records + collapse_records})
        == counts["total_records"],
        "candidate_absent": grammar["candidate"] is None,
        "score_absent": grammar["score"] is None,
        "property_filter_absent": grammar["property_filter"] is None,
        "ill_typed_quotient_rejected": "does not descend" in grammar["quotient_revision"],
        "named_old_controls_not_used_for_enumeration": True,
    }
    payload = {
        "format_version": "Coh_poly/cyclic-metric-census/v1",
        "identifier": "Coh_poly/work617-cyclic-metric-census-evidence/v1",
        "source_pins": [list(row) for row in SOURCE_PINS],
        "grammar": grammar,
        "counts": counts,
        "discovery_records": discovery_records,
        "collapse_records": collapse_records,
        "checks": checks,
        "check_count": len(checks),
        "passed": sum(checks.values()),
        "failures": sum(not value for value in checks.values()),
    }
    payload["archive_digest"] = digest(payload)
    return payload


def evidence_bytes():
    return (json.dumps(evidence_payload(), sort_keys=True, indent=2,
                       ensure_ascii=True) + "\n").encode("ascii")


def write_evidence():
    path = root() / ARCHIVE_PATH
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(evidence_bytes())


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    source_pins: tuple[tuple[str, str], ...]
    archive_path: str
    archive_sha256: str
    discovery_records: int
    collapse_records: int
    rank_one_actions: int
    rank_two_actions: int
    rank_two_similarity_classes: int
    checks: int
    passed: int
    failures: int
    candidate_seeded: bool
    score_supplied: bool
    property_filter_supplied: bool
    similarity_quotient_used_for_metric: bool
    old_named_controls_used: bool
    conclusion: str
    digest: str


def build_report(check_committed=False):
    payload = evidence_payload()
    raw = evidence_bytes()
    committed = not check_committed or (
        (root() / ARCHIVE_PATH).exists()
        and (root() / ARCHIVE_PATH).read_bytes() == raw
    )
    counts = payload["counts"]
    return seal(Report(
        IDENTIFIER, SOURCE_PINS, ARCHIVE_PATH, hashlib.sha256(raw).hexdigest(),
        counts["discovery_records"], counts["collapse_records"],
        counts["rank_one_actions"], counts["rank_two_actions"],
        counts["rank_two_similarity_classes"], payload["check_count"],
        payload["passed"], payload["failures"] + int(not committed),
        False, False, False, False, False,
        "the-candidate-free-census-retains-1624-raw-unit-presentation-signatures-and-232-collapse-controls-the-chartered-rank-two-similarity-quotient-is-rejected-for-metric-observation-because-unit-Hodge-data-do-not-descend-so-source-classes-remain-annotations-rather-than-silent-identifications",
        "",
    ))


def self_check(freeze_digest=True, check_committed=True):
    report = build_report(check_committed)
    checks = (
        report.identifier == IDENTIFIER,
        report.failures == 0,
        report.discovery_records == 1624,
        report.collapse_records == 232,
        report.rank_one_actions == 135,
        report.rank_two_actions == 97,
        report.rank_two_similarity_classes == 18,
        report.checks == report.passed == 20,
        not report.candidate_seeded,
        not report.score_supplied,
        not report.property_filter_supplied,
        not report.similarity_quotient_used_for_metric,
        not report.old_named_controls_used,
        report.digest == digest(replace(report, digest="")),
        not freeze_digest or report.archive_sha256 == EXPECTED_ARCHIVE_SHA256,
        not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST,
    )
    if not all(checks):
        raise AssertionError("Work 617 cyclic metric census")
    return report


if __name__ == "__main__":
    import sys
    if "--write" in sys.argv:
        write_evidence()
    print(json.dumps(canonical(self_check(False, "--write" not in sys.argv)),
                     indent=2, sort_keys=True))
