"""Work 681: metric-compatible path lifts and closed-face holonomy.

Edges carry a product label (length, reversible isometry).  Lengths add,
while isometries compose.  The resulting path excess and face holonomy are
independent observers of one lifted path object.  A two-face disk also tests
the exact nonabelian gluing law before any curvature terminology is used.
"""
from __future__ import annotations

from collections import Counter, defaultdict
from dataclasses import asdict, dataclass, replace
from fractions import Fraction
from itertools import permutations, product
import hashlib
import json
from pathlib import Path

from . import quadratic_residual_fold as q675


IDENTIFIER = "Coh_poly/work681-metric-holonomy-residual/v1"
ARCHIVE_PATH = "evidence/metric-holonomy-residual-v1.json"
EXPECTED_REPORT_DIGEST = "2b892947b27920c5ec384354ea363c93bd9a464b2f71772bf55ebd2fd77c836e"
SOURCE_PINS = (
    ("work-164.md", "edf54a88f1efb32e5c75e5aa49f34554f43e18240e9d949dbfcd5e7345c2aa84"),
    ("work-483.md", "f99538864107e103983973b9c5024f209f7164d4705ed0445d5305dcd83b768e"),
    ("work-674.md", "37afe7c2c9457d5eb9cf63e45808dbce1e2d1ffd6c20ff3e22c3b502ce5cd954"),
    ("evidence/metric-provenance-transfer-v1.json", "d87436a4cb1781403552d5c184526fa098d197849373e9dd07edfa4d655f60e6"),
    ("work-679.md", "c533eef2837e7a9e5f264b9e675cecc50d9ec3b320d49da80463218451a0e1ca"),
    ("evidence/local-metric-geometry-v1.json", "1700b7c399dec7e0d277a7f2e5e0e4b2cdf76d373e78392c4daf7b0c21a96aa2"),
    ("work-680.md", "c50f280290044995bacd9a685f62ae4eb25aca2506c0b7e637290e636176efd3"),
    ("evidence/factorization-metric-fibres-v1.json", "4dbb7568afd6e1df3399e67cfd29813bb1899f1e686f2435cd940876537dc5c4"),
)


def root() -> Path:
    return Path(__file__).resolve().parents[1]


def canonical(value):
    if isinstance(value, Fraction):
        return [value.numerator, value.denominator]
    if hasattr(value, "__dataclass_fields__"):
        return {key: canonical(item) for key, item in asdict(value).items()}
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


def signed_orthogonal_group():
    rows = set()
    for permutation in permutations(range(2)):
        for signs in product((-1, 1), repeat=2):
            rows.add(q675.matrix(tuple(tuple(
                signs[i] if j == permutation[i] else 0
                for j in range(2)
            ) for i in range(2))))
    return tuple(sorted(rows, key=matrix_key))


def matrix_key(matrix):
    return tuple(value for row in matrix for value in row)


def conjugacy_key(matrix, group):
    return min(matrix_key(q675.matmul(
        q675.matmul(frame, matrix), q675.inverse(frame),
    )) for frame in group)


def local_metric(frame):
    return q675.matmul(q675.transpose(frame), frame)


def edge_transport(source, target, raw_transport, frames):
    return q675.matmul(
        q675.inverse(frames[target]),
        q675.matmul(raw_transport, frames[source]),
    )


def metric_compatible(transport, source_metric, target_metric):
    return q675.matmul(
        q675.transpose(transport),
        q675.matmul(target_metric, transport),
    ) == source_metric


def trace(matrix):
    return sum((matrix[i][i] for i in range(len(matrix))), Fraction(0))


def conjugacy_signature(matrix):
    return (
        trace(matrix),
        q675.determinant(matrix),
        q675.rank(q675.msub(matrix, q675.identity(len(matrix)))),
    )


def triangle_holonomy(edge_01, edge_12, edge_02):
    return q675.matmul(
        q675.inverse(edge_02), q675.matmul(edge_12, edge_01),
    )


FRAMES = tuple(q675.matrix(rows) for rows in (
    ((1, 0), (0, 1)),
    ((1, 1), (0, 1)),
    ((1, 0), (1, 1)),
    ((2, 1), (1, 1)),
))


GAUGE_FAMILIES = tuple(tuple(q675.matrix(rows) for rows in family) for family in (
    (
        ((1, 1), (0, 1)), ((1, 0), (-1, 1)),
        ((0, 1), (1, 0)), ((-1, 0), (0, 1)),
    ),
    (
        ((1, 0), (1, 1)), ((0, -1), (1, 0)),
        ((1, -1), (0, 1)), ((1, 0), (1, -1)),
    ),
    (
        ((2, 1), (1, 1)), ((1, 1), (1, 2)),
        ((-1, 1), (0, 1)), ((0, 1), (-1, 0)),
    ),
))


@dataclass(frozen=True, slots=True)
class ScalarHolonomyWitness:
    name: str
    left_lengths: tuple[int, int, int]
    right_lengths: tuple[int, int, int]
    left_path_excess: int
    right_path_excess: int
    left_holonomy: tuple
    right_holonomy: tuple
    same_scalar_excess: bool
    same_holonomy: bool
    digest: str


@dataclass(frozen=True, slots=True)
class FaceGluingWitness:
    edge_01: tuple
    edge_12: tuple
    edge_02: tuple
    edge_23: tuple
    edge_03: tuple
    first_face_holonomy: tuple
    second_face_holonomy: tuple
    outer_boundary_holonomy: tuple
    outer_is_flat: bool
    both_faces_flat: bool
    composition_exact: bool
    digest: str


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    source_pins: tuple[tuple[str, str], ...]
    grammar: dict
    coefficient_group_order: int
    vertex_frames: tuple
    vertex_metrics: tuple
    oriented_edge_metric_compatibility_checks: int
    oriented_edge_metric_compatibility_failures: int
    reverse_transport_checks: int
    reverse_transport_failures: int
    triangle_transport_assignments: int
    triangle_lift_composition_checks: int
    triangle_lift_composition_failures: int
    triangle_holonomy_isometry_checks: int
    triangle_holonomy_isometry_failures: int
    holonomy_conjugacy_classes: int
    holonomy_conjugacy_profile: tuple
    metric_length_triples: int
    scalar_excess_profile: tuple[tuple[int, int], ...]
    scalar_holonomy_joint_samples: int
    scalar_excess_fibres: int
    scalar_excess_fibres_split_by_holonomy: int
    holonomy_fibres: int
    holonomy_fibres_split_by_scalar_excess: int
    gauge_covariance_checks: int
    gauge_covariance_failures: int
    gauge_invariant_signature_checks: int
    gauge_invariant_signature_failures: int
    gauge_raw_holonomy_changes: int
    two_face_transport_assignments: int
    face_gluing_checks: int
    face_gluing_failures: int
    both_faces_flat_assignments: int
    outer_boundary_flat_assignments: int
    outer_flat_but_face_nonflat_assignments: int
    same_scalar_different_holonomy: ScalarHolonomyWitness
    same_holonomy_different_scalar: ScalarHolonomyWitness
    cancelling_face_holonomy: FaceGluingWitness
    edge_compatibility_called_flatness: bool
    path_excess_called_holonomy: bool
    closed_face_holonomy_called_universal_curvature: bool
    face_relations_inferred_without_cells: bool
    failures: int
    conclusion: str
    digest: str


def encode_matrix(matrix):
    return q675.encoded(matrix)


def scalar_witnesses(group):
    identity = q675.identity(2)
    reflection = q675.matrix(((-1, 0), (0, 1)))
    identity_holonomy = triangle_holonomy(identity, identity, identity)
    reflection_holonomy = triangle_holonomy(reflection, identity, identity)
    same_scalar = seal(ScalarHolonomyWitness(
        name="same-scalar-different-holonomy",
        left_lengths=(1, 1, 1),
        right_lengths=(1, 1, 1),
        left_path_excess=1,
        right_path_excess=1,
        left_holonomy=encode_matrix(identity_holonomy),
        right_holonomy=encode_matrix(reflection_holonomy),
        same_scalar_excess=True,
        same_holonomy=conjugacy_key(identity_holonomy, group)
        == conjugacy_key(reflection_holonomy, group),
        digest="",
    ))
    same_holonomy = seal(ScalarHolonomyWitness(
        name="same-holonomy-different-scalar",
        left_lengths=(1, 1, 2),
        right_lengths=(4, 4, 1),
        left_path_excess=0,
        right_path_excess=7,
        left_holonomy=encode_matrix(identity_holonomy),
        right_holonomy=encode_matrix(identity_holonomy),
        same_scalar_excess=False,
        same_holonomy=True,
        digest="",
    ))
    return same_scalar, same_holonomy


def build_report() -> Report:
    for path, expected in SOURCE_PINS:
        if hashlib.sha256((root() / path).read_bytes()).hexdigest() != expected:
            raise AssertionError(f"Work 681 source pin changed: {path}")

    group = signed_orthogonal_group()
    identity = q675.identity(2)
    metrics = tuple(local_metric(frame) for frame in FRAMES)
    edges = ((0, 1), (1, 2), (0, 2), (2, 3), (0, 3))
    compatibility_checks = compatibility_failures = 0
    reverse_checks = reverse_failures = 0
    all_frame_families = (FRAMES,) + tuple(
        tuple(q675.matmul(FRAMES[v], gauges[v]) for v in range(4))
        for gauges in GAUGE_FAMILIES
    )
    for frames in all_frame_families:
        frame_metrics = tuple(local_metric(frame) for frame in frames)
        for source, target in edges:
            for raw in group:
                forward = edge_transport(source, target, raw, frames)
                backward = edge_transport(target, source, q675.inverse(raw), frames)
                for transport, u, v in (
                    (forward, source, target), (backward, target, source),
                ):
                    compatibility_checks += 1
                    compatibility_failures += not metric_compatible(
                        transport, frame_metrics[u], frame_metrics[v],
                    )
                reverse_checks += 1
                reverse_failures += backward != q675.inverse(forward)

    triangle_count = lift_failures = holonomy_isometry_failures = 0
    holonomy_profile = Counter()
    triangle_rows = []
    for edge_01, edge_12, edge_02 in product(group, repeat=3):
        triangle_count += 1
        raw_holonomy = triangle_holonomy(edge_01, edge_12, edge_02)
        lifted = triangle_holonomy(
            edge_transport(0, 1, edge_01, FRAMES),
            edge_transport(1, 2, edge_12, FRAMES),
            edge_transport(0, 2, edge_02, FRAMES),
        )
        expected = q675.matmul(
            q675.inverse(FRAMES[0]), q675.matmul(raw_holonomy, FRAMES[0]),
        )
        lift_failures += lifted != expected
        holonomy_isometry_failures += not metric_compatible(
            lifted, metrics[0], metrics[0],
        )
        holonomy_class = conjugacy_key(raw_holonomy, group)
        holonomy_profile[holonomy_class] += 1
        triangle_rows.append((edge_01, edge_12, edge_02, lifted))

    length_rows = tuple(
        (left, right, direct, left + right - direct)
        for left, right, direct in product(range(1, 5), repeat=3)
        if abs(left - right) <= direct <= left + right
    )
    excess_profile = Counter(row[3] for row in length_rows)
    scalar_to_holonomy = defaultdict(set)
    holonomy_to_scalar = defaultdict(set)
    for excess in excess_profile:
        for holonomy_class in holonomy_profile:
            scalar_to_holonomy[excess].add(holonomy_class)
            holonomy_to_scalar[holonomy_class].add(excess)

    gauge_checks = gauge_failures = signature_checks = signature_failures = 0
    raw_holonomy_changes = 0
    for gauges in GAUGE_FAMILIES:
        changed_frames = tuple(
            q675.matmul(FRAMES[v], gauges[v]) for v in range(4)
        )
        for edge_01, edge_12, edge_02, old_holonomy in triangle_rows:
            new_holonomy = triangle_holonomy(
                edge_transport(0, 1, edge_01, changed_frames),
                edge_transport(1, 2, edge_12, changed_frames),
                edge_transport(0, 2, edge_02, changed_frames),
            )
            expected = q675.matmul(
                q675.inverse(gauges[0]),
                q675.matmul(old_holonomy, gauges[0]),
            )
            gauge_checks += 1
            gauge_failures += new_holonomy != expected
            signature_checks += 1
            signature_failures += (
                conjugacy_signature(new_holonomy)
                != conjugacy_signature(old_holonomy)
            )
            raw_holonomy_changes += new_holonomy != old_holonomy

    disk_count = gluing_failures = both_flat = outer_flat = cancellation = 0
    cancellation_options = []
    for edge_01, edge_12, edge_02, edge_23, edge_03 in product(
            group, repeat=5):
        disk_count += 1
        first = triangle_holonomy(edge_01, edge_12, edge_02)
        second = triangle_holonomy(edge_02, edge_23, edge_03)
        outer = q675.matmul(
            q675.inverse(edge_03),
            q675.matmul(edge_23, q675.matmul(edge_12, edge_01)),
        )
        composed = q675.matmul(second, first)
        gluing_failures += composed != outer
        faces_are_flat = first == identity and second == identity
        boundary_is_flat = outer == identity
        both_flat += faces_are_flat
        outer_flat += boundary_is_flat
        cancellation += boundary_is_flat and not faces_are_flat
        if boundary_is_flat and not faces_are_flat:
            cancellation_options.append((
                edge_01, edge_12, edge_02, edge_23, edge_03,
                first, second, outer,
            ))
    selected = min(cancellation_options, key=lambda row: tuple(
        value for matrix in row[:5] for value in matrix_key(matrix)
    ))
    cancelling_witness = seal(FaceGluingWitness(
        edge_01=encode_matrix(selected[0]),
        edge_12=encode_matrix(selected[1]),
        edge_02=encode_matrix(selected[2]),
        edge_23=encode_matrix(selected[3]),
        edge_03=encode_matrix(selected[4]),
        first_face_holonomy=encode_matrix(selected[5]),
        second_face_holonomy=encode_matrix(selected[6]),
        outer_boundary_holonomy=encode_matrix(selected[7]),
        outer_is_flat=selected[7] == identity,
        both_faces_flat=selected[5] == identity and selected[6] == identity,
        composition_exact=q675.matmul(selected[6], selected[5]) == selected[7],
        digest="",
    ))
    same_scalar, same_holonomy = scalar_witnesses(group)
    checks = (
        len(group) == 8,
        all(q675.leading_positive(metric) for metric in metrics),
        compatibility_failures == 0,
        reverse_failures == 0,
        triangle_count == 512,
        lift_failures == 0,
        holonomy_isometry_failures == 0,
        len(holonomy_profile) == 5,
        len(length_rows) == 52,
        tuple(sorted(excess_profile)) == tuple(range(8)),
        all(len(values) == 5 for values in scalar_to_holonomy.values()),
        all(len(values) == 8 for values in holonomy_to_scalar.values()),
        gauge_failures == 0,
        signature_failures == 0,
        raw_holonomy_changes > 0,
        disk_count == 32768,
        gluing_failures == 0,
        both_flat == 512,
        outer_flat == 4096,
        cancellation == 3584,
        same_scalar.same_scalar_excess and not same_scalar.same_holonomy,
        same_holonomy.same_holonomy and not same_holonomy.same_scalar_excess,
        cancelling_witness.outer_is_flat and not cancelling_witness.both_faces_flat,
    )
    return seal(Report(
        identifier=IDENTIFIER,
        source_pins=SOURCE_PINS,
        grammar={
            "carriers": "oriented triangle and two-triangle disk",
            "edge_lengths": "all integer metric triangle side triples in [1,4]",
            "edge_lifts": "all 2x2 signed orthogonal transports",
            "vertex_metrics": "four declared unimodular pullbacks of the Euclidean metric",
            "gauge_controls": "three independent integral vertex-frame changes",
            "candidate": None,
            "score": None,
            "target_property": None,
        },
        coefficient_group_order=len(group),
        vertex_frames=tuple(encode_matrix(frame) for frame in FRAMES),
        vertex_metrics=tuple(encode_matrix(metric) for metric in metrics),
        oriented_edge_metric_compatibility_checks=compatibility_checks,
        oriented_edge_metric_compatibility_failures=compatibility_failures,
        reverse_transport_checks=reverse_checks,
        reverse_transport_failures=reverse_failures,
        triangle_transport_assignments=triangle_count,
        triangle_lift_composition_checks=triangle_count,
        triangle_lift_composition_failures=lift_failures,
        triangle_holonomy_isometry_checks=triangle_count,
        triangle_holonomy_isometry_failures=holonomy_isometry_failures,
        holonomy_conjugacy_classes=len(holonomy_profile),
        holonomy_conjugacy_profile=tuple(sorted(
            (tuple((value.numerator, value.denominator) for value in key), count)
            for key, count in holonomy_profile.items()
        )),
        metric_length_triples=len(length_rows),
        scalar_excess_profile=tuple(sorted(excess_profile.items())),
        scalar_holonomy_joint_samples=len(length_rows) * triangle_count,
        scalar_excess_fibres=len(scalar_to_holonomy),
        scalar_excess_fibres_split_by_holonomy=sum(
            len(values) > 1 for values in scalar_to_holonomy.values()
        ),
        holonomy_fibres=len(holonomy_to_scalar),
        holonomy_fibres_split_by_scalar_excess=sum(
            len(values) > 1 for values in holonomy_to_scalar.values()
        ),
        gauge_covariance_checks=gauge_checks,
        gauge_covariance_failures=gauge_failures,
        gauge_invariant_signature_checks=signature_checks,
        gauge_invariant_signature_failures=signature_failures,
        gauge_raw_holonomy_changes=raw_holonomy_changes,
        two_face_transport_assignments=disk_count,
        face_gluing_checks=disk_count,
        face_gluing_failures=gluing_failures,
        both_faces_flat_assignments=both_flat,
        outer_boundary_flat_assignments=outer_flat,
        outer_flat_but_face_nonflat_assignments=cancellation,
        same_scalar_different_holonomy=same_scalar,
        same_holonomy_different_scalar=same_holonomy,
        cancelling_face_holonomy=cancelling_witness,
        edge_compatibility_called_flatness=False,
        path_excess_called_holonomy=False,
        closed_face_holonomy_called_universal_curvature=False,
        face_relations_inferred_without_cells=False,
        failures=sum(not check for check in checks),
        conclusion=(
            "metric-compatible-path-lifts-carry-independent-additive-length-"
            "and-compositional-transport-observers-while-closed-face-"
            "holonomy-glues-nonabelianly-and-transforms-by-gauge-conjugacy"
        ),
        digest="",
    ))


def evidence_payload():
    report = build_report()
    checks = {
        "candidate_free": report.grammar["candidate"] is None,
        "edge_lifts_metric_compatible": report.oriented_edge_metric_compatibility_failures == 0,
        "edge_lifts_reversible": report.reverse_transport_failures == 0,
        "path_lifts_compose": report.triangle_lift_composition_failures == 0,
        "holonomy_is_metric_isometry": report.triangle_holonomy_isometry_failures == 0,
        "scalar_does_not_classify_holonomy": report.scalar_excess_fibres_split_by_holonomy == report.scalar_excess_fibres,
        "holonomy_does_not_classify_scalar": report.holonomy_fibres_split_by_scalar_excess == report.holonomy_fibres,
        "gauge_covariance_exact": report.gauge_covariance_failures == 0,
        "gauge_signatures_exact": report.gauge_invariant_signature_failures == 0,
        "face_gluing_exact": report.face_gluing_failures == 0,
        "outer_flatness_not_facewise_flatness": report.outer_flat_but_face_nonflat_assignments > 0,
        "compatibility_not_called_flatness": not report.edge_compatibility_called_flatness,
        "excess_not_called_holonomy": not report.path_excess_called_holonomy,
        "holonomy_not_called_universal_curvature": not report.closed_face_holonomy_called_universal_curvature,
        "no_inferred_face_relations": not report.face_relations_inferred_without_cells,
        "internal_checks": report.failures == 0,
    }
    payload = {
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "report": canonical(report),
        "checks": checks,
        "check_count": len(checks),
        "passed": sum(checks.values()),
        "failures": sum(not value for value in checks.values()),
    }
    payload["archive_digest"] = digest({**payload, "archive_digest": ""})
    return payload


def evidence_bytes():
    return (json.dumps(evidence_payload(), indent=2, sort_keys=True) + "\n").encode()


def write_evidence():
    (root() / ARCHIVE_PATH).write_bytes(evidence_bytes())


def self_check(freeze_digest=True, check_committed=True):
    report = build_report()
    committed = not check_committed or (
        (root() / ARCHIVE_PATH).exists()
        and (root() / ARCHIVE_PATH).read_bytes() == evidence_bytes()
    )
    checks = (
        report.failures == 0,
        report.oriented_edge_metric_compatibility_failures == 0,
        report.gauge_covariance_failures == 0,
        report.face_gluing_failures == 0,
        report.outer_flat_but_face_nonflat_assignments == 3584,
        report.digest == digest(replace(report, digest="")),
        not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST,
        committed,
    )
    if not all(checks):
        raise AssertionError("Work 681 metric holonomy residual")
    return report


if __name__ == "__main__":
    import argparse

    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    parser.add_argument("--no-freeze", action="store_true")
    args = parser.parse_args()
    if args.write:
        write_evidence()
    print(json.dumps(canonical(self_check(not args.no_freeze)), indent=2,
                     sort_keys=True))
