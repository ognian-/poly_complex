"""Work 679: local Gram geometry, attachment defects, and cone angles."""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
from fractions import Fraction
from itertools import combinations
from math import factorial
import hashlib
import json
from pathlib import Path

from . import quadratic_residual_fold as q675


IDENTIFIER = "Coh_poly/work679-local-metric-geometry/v1"
ARCHIVE_PATH = "evidence/local-metric-geometry-v1.json"
EXPECTED_REPORT_DIGEST = "6a9cb0d6a5631991aa893dc2aab0958a306f741a990eda75970bccb2c3edc37f"
SOURCE_PINS = (
    ("work-678.md", "725ad9b8670caacdaab66ae3ff6c5046e21e168c2521b7356faf983dd9fd996b"),
    ("apoly/polyhedral_metric_response.py", "8c9524be6840354496640ebe5fa6055bab0b2cad1b17d8179dd3dfcc9eaf99cf"),
    ("evidence/polyhedral-metric-response-v1.json", "b3f5c46616f9f3d6eefbe332c5e5604d3cb4a38b74da01f99dc37d5b1b143965"),
    ("work-176.md", "cdc10130cc689780de315d8cce1ac8cadf422070e9c0b39f8b71939f21fbdb38"),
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


def digest(value):
    return hashlib.sha256(json.dumps(
        canonical(value), sort_keys=True, separators=(",", ":"),
    ).encode("ascii")).hexdigest()


def seal(value):
    return replace(value, digest=digest(replace(value, digest="")))


def generated_simplices():
    rows = []
    for dimension in range(1, 6):
        for seed in range(12):
            edges = [[Fraction(0) for _ in range(dimension)] for _ in range(dimension)]
            for i in range(dimension):
                edges[i][i] = 1 + (seed + i) % 3
                for j in range(i + 1, dimension):
                    edges[i][j] = Fraction(((seed + 2 * i + 3 * j) % 5) - 2)
            edges = tuple(tuple(row) for row in edges)
            coordinates = [tuple(Fraction(0) for _ in range(dimension))]
            coordinates.extend(tuple(edges[row][col] for row in range(dimension)) for col in range(dimension))
            rows.append((f"simplex-d{dimension}-s{seed}", tuple(coordinates)))
    return tuple(rows)


def subtract(left, right):
    return tuple(x - y for x, y in zip(left, right))


def dot(left, right):
    return sum((x * y for x, y in zip(left, right)), Fraction(0))


def squared_distances(coordinates):
    return tuple(tuple(dot(subtract(x, y), subtract(x, y)) for y in coordinates) for x in coordinates)


def gram_from_distances(distances, vertices=None):
    if vertices is None:
        vertices = tuple(range(len(distances)))
    base = vertices[0]
    others = vertices[1:]
    return tuple(tuple(
        (distances[base][i] + distances[base][j] - distances[i][j]) / 2
        for j in others
    ) for i in others)


def gram_from_coordinates(coordinates, vertices=None):
    if vertices is None:
        vertices = tuple(range(len(coordinates)))
    base = coordinates[vertices[0]]
    edges = tuple(subtract(coordinates[index], base) for index in vertices[1:])
    return tuple(tuple(dot(left, right) for right in edges) for left in edges)


def cayley_menger(distances):
    n = len(distances)
    rows = [[Fraction(0) for _ in range(n + 1)] for _ in range(n + 1)]
    for i in range(1, n + 1):
        rows[0][i] = rows[i][0] = Fraction(1)
    for i in range(n):
        for j in range(n):
            rows[i + 1][j + 1] = distances[i][j]
    return tuple(tuple(row) for row in rows)


def simplex_volume_squared(gram):
    dimension = len(gram)
    return q675.determinant(gram) / Fraction(factorial(dimension) ** 2)


def cayley_volume_squared(distances):
    dimension = len(distances) - 1
    sign = -1 if (dimension + 1) % 2 else 1
    return Fraction(sign) * q675.determinant(cayley_menger(distances)) / Fraction(2 ** dimension * factorial(dimension) ** 2)


def angle_signature(gram, i, j):
    numerator = gram[i][j]
    square = numerator * numerator / (gram[i][i] * gram[j][j])
    sign = (numerator > 0) - (numerator < 0)
    return sign, square


def shear(n, seed):
    result = [list(row) for row in q675.identity(n)]
    if n > 1:
        result[0][1] = Fraction(1 if seed % 2 else -1)
    return tuple(tuple(row) for row in result)


def attachment_controls():
    rows = []
    for dimension in range(1, 4):
        patterns = [tuple(Fraction(0) for _ in range(dimension))]
        patterns.append(tuple(Fraction(1) for _ in range(dimension)))
        patterns.append(tuple(Fraction(-1) for _ in range(dimension)))
        patterns.append(tuple(Fraction(1 if i % 2 == 0 else -1) for i in range(dimension)))
        if dimension > 1:
            patterns.append(tuple(Fraction(1 if i == 0 else 0) for i in range(dimension)))
        for pattern_index, entries in enumerate(patterns):
            defect = tuple(tuple(entries[i] if i == j else Fraction(0) for j in range(dimension))
                           for i in range(dimension))
            pulled = tuple(tuple(Fraction(5 if i == j else 0) for j in range(dimension))
                           for i in range(dimension))
            interface = q675.msub(pulled, defect)
            change = shear(dimension, pattern_index)
            rows.append((dimension, entries, pulled, interface, defect, change))
    return tuple(rows)


def orthoscheme_gram(dimension):
    return tuple(tuple(Fraction(min(i + 1, j + 1)) for j in range(dimension))
                 for i in range(dimension))


@dataclass(frozen=True, slots=True)
class SimplexWitness:
    identifier: str
    coordinates: tuple
    squared_distances: tuple
    reconstructed_gram: tuple
    angle_sign_and_cosine_square: tuple
    volume_squared: tuple[int, int]
    Cayley_Menger_volume_squared: tuple[int, int]
    Schur_effective: tuple
    Schur_vertical: tuple
    Schur_coupling: tuple
    determinant_factorization_exact: bool
    digest: str


@dataclass(frozen=True, slots=True)
class AttachmentWitness:
    dimension: int
    pulled_metric: tuple
    interface_metric: tuple
    defect: tuple
    defect_rank: int
    defect_inertia: tuple[int, int, int]
    changed_defect: tuple
    changed_rank: int
    exact_attachment: bool
    digest: str


@dataclass(frozen=True, slots=True)
class ConeFan:
    triangles: int
    vertices: int
    edges: int
    Euler_characteristic: int
    common_triangle_gram: tuple
    common_area_squared: tuple[int, int]
    central_angle_units_pi_over_3: int
    central_defect_units_pi_over_3: int
    curvature_sign: int
    digest: str


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    source_pins: tuple[tuple[str, str], ...]
    simplices: int
    dimensions: tuple[int, ...]
    Gram_reconstruction_checks: int
    Gram_reconstruction_failures: int
    face_restriction_checks: int
    face_restriction_failures: int
    angle_checks: int
    angle_failures: int
    volume_checks: int
    volume_failures: int
    Cayley_Menger_checks: int
    Cayley_Menger_failures: int
    Schur_volume_factor_checks: int
    Schur_volume_factor_failures: int
    nonzero_angle_corrections: int
    attachment_controls: int
    exact_attachments: int
    inexact_attachments: int
    attachment_congruence_checks: int
    attachment_congruence_failures: int
    attachment_rank_checks: int
    attachment_rank_failures: int
    scalar_norm_inertia_collision_present: bool
    orthoscheme_dimensions: tuple[int, ...]
    orthoscheme_determinant_failures: int
    orthoscheme_volume_failures: int
    orthoscheme_energy_scales: tuple[int, ...]
    cone_fans: tuple[ConeFan, ...]
    flat_cone_fans: int
    positive_cone_fans: int
    negative_cone_fans: int
    selected_simplex: SimplexWitness
    selected_attachment: AttachmentWitness
    corpus_digest: str
    attachment_defect_called_scalar: bool
    local_metric_alone_called_curvature: bool
    cone_curvature_scope_declared: bool
    failures: int
    conclusion: str
    digest: str


def inertia_from_diagonal(entries):
    return sum(value > 0 for value in entries), sum(value < 0 for value in entries), sum(value == 0 for value in entries)


def build_report():
    for path, expected in SOURCE_PINS:
        if hashlib.sha256((root() / path).read_bytes()).hexdigest() != expected:
            raise AssertionError(f"Work 679 source pin changed: {path}")
    simplices = generated_simplices()
    gram_failures = face_checks = face_failures = angle_checks = angle_failures = 0
    volume_failures = cayley_failures = schur_checks = schur_failures = nonzero_corrections = 0
    selected_simplex = None
    for identifier, coordinates in simplices:
        distances = squared_distances(coordinates)
        gram = gram_from_coordinates(coordinates)
        reconstructed = gram_from_distances(distances)
        gram_failures += reconstructed != gram
        for size in range(2, len(coordinates) + 1):
            for vertices in combinations(range(len(coordinates)), size):
                face_checks += 1
                face_failures += gram_from_distances(distances, vertices) != gram_from_coordinates(coordinates, vertices)
        for i in range(len(gram)):
            for j in range(i + 1, len(gram)):
                sign, square = angle_signature(gram, i, j)
                angle_checks += 1
                angle_failures += not (sign in (-1, 0, 1) and Fraction(0) <= square <= 1)
        volume = simplex_volume_squared(gram)
        cayley = cayley_volume_squared(distances)
        volume_failures += volume <= 0
        cayley_failures += volume != cayley
        if len(gram) > 1:
            for retained in range(1, len(gram)):
                package = q675.quadratic_package(gram, retained)
                schur_checks += 1
                schur_failures += q675.determinant(gram) != q675.determinant(package["effective"]) * q675.determinant(package["gvv"])
                nonzero_corrections += any(value for row in package["correction"] for value in row)
            if selected_simplex is None and len(gram) == 3:
                package = q675.quadratic_package(gram, 2)
                signature = angle_signature(gram, 0, 1)
                selected_simplex = seal(SimplexWitness(
                    identifier=identifier,
                    coordinates=tuple(tuple((x.numerator, x.denominator) for x in point) for point in coordinates),
                    squared_distances=q675.encoded(distances),
                    reconstructed_gram=q675.encoded(reconstructed),
                    angle_sign_and_cosine_square=(signature[0], (signature[1].numerator, signature[1].denominator)),
                    volume_squared=(volume.numerator, volume.denominator),
                    Cayley_Menger_volume_squared=(cayley.numerator, cayley.denominator),
                    Schur_effective=q675.encoded(package["effective"]),
                    Schur_vertical=q675.encoded(package["gvv"]),
                    Schur_coupling=q675.encoded(package["coupling"]),
                    determinant_factorization_exact=q675.determinant(gram) == q675.determinant(package["effective"]) * q675.determinant(package["gvv"]),
                    digest="",
                ))
    attachment_rows = attachment_controls()
    exact_attachments = inexact_attachments = congruence_failures = rank_failures = 0
    attachment_witness = None
    norm_inertia = {}
    collision = False
    for dimension, entries, pulled, interface, defect, change in attachment_rows:
        actual = q675.msub(pulled, interface)
        changed_pulled = q675.matmul(q675.transpose(change), q675.matmul(pulled, change))
        changed_interface = q675.matmul(q675.transpose(change), q675.matmul(interface, change))
        changed_defect = q675.msub(changed_pulled, changed_interface)
        expected_changed = q675.matmul(q675.transpose(change), q675.matmul(defect, change))
        congruence_failures += changed_defect != expected_changed
        rank_failures += q675.rank(defect) != q675.rank(changed_defect)
        exact = not any(value for row in defect for value in row)
        exact_attachments += exact
        inexact_attachments += not exact
        inertia = inertia_from_diagonal(entries)
        frobenius_square = sum((value * value for row in defect for value in row), Fraction(0))
        key = (dimension, q675.rank(defect), frobenius_square)
        if key in norm_inertia and norm_inertia[key] != inertia:
            collision = True
        norm_inertia[key] = inertia
        if attachment_witness is None and inertia[0] and inertia[1]:
            attachment_witness = seal(AttachmentWitness(
                dimension=dimension,
                pulled_metric=q675.encoded(pulled),
                interface_metric=q675.encoded(interface),
                defect=q675.encoded(actual),
                defect_rank=q675.rank(actual),
                defect_inertia=inertia,
                changed_defect=q675.encoded(changed_defect),
                changed_rank=q675.rank(changed_defect),
                exact_attachment=exact,
                digest="",
            ))
    orthoscheme_failures = orthoscheme_volume_failures = 0
    energy_scales = []
    for dimension in range(1, 8):
        gram = orthoscheme_gram(dimension)
        orthoscheme_failures += q675.determinant(gram) != 1
        volume = simplex_volume_squared(gram)
        orthoscheme_volume_failures += volume != Fraction(1, factorial(dimension) ** 2)
        energy_scales.append(factorial(dimension))
    equilateral = q675.matrix(((1, Fraction(1, 2)), (Fraction(1, 2), 1)))
    area = simplex_volume_squared(equilateral)
    fans = tuple(seal(ConeFan(
        triangles=count,
        vertices=count + 1,
        edges=2 * count,
        Euler_characteristic=(count + 1) - 2 * count + count,
        common_triangle_gram=q675.encoded(equilateral),
        common_area_squared=(area.numerator, area.denominator),
        central_angle_units_pi_over_3=count,
        central_defect_units_pi_over_3=6 - count,
        curvature_sign=(6 - count > 0) - (6 - count < 0),
        digest="",
    )) for count in range(3, 9))
    checks = (
        gram_failures == 0,
        face_failures == 0,
        angle_failures == 0,
        volume_failures == 0,
        cayley_failures == 0,
        schur_failures == 0,
        nonzero_corrections > 0,
        congruence_failures == 0,
        rank_failures == 0,
        exact_attachments > 0,
        inexact_attachments > 0,
        collision,
        orthoscheme_failures == 0,
        orthoscheme_volume_failures == 0,
        sum(fan.curvature_sign == 0 for fan in fans) == 1,
        sum(fan.curvature_sign > 0 for fan in fans) > 0,
        sum(fan.curvature_sign < 0 for fan in fans) > 0,
        selected_simplex is not None,
        attachment_witness is not None,
    )
    return seal(Report(
        identifier=IDENTIFIER,
        source_pins=SOURCE_PINS,
        simplices=len(simplices),
        dimensions=tuple(range(1, 6)),
        Gram_reconstruction_checks=len(simplices),
        Gram_reconstruction_failures=gram_failures,
        face_restriction_checks=face_checks,
        face_restriction_failures=face_failures,
        angle_checks=angle_checks,
        angle_failures=angle_failures,
        volume_checks=len(simplices),
        volume_failures=volume_failures,
        Cayley_Menger_checks=len(simplices),
        Cayley_Menger_failures=cayley_failures,
        Schur_volume_factor_checks=schur_checks,
        Schur_volume_factor_failures=schur_failures,
        nonzero_angle_corrections=nonzero_corrections,
        attachment_controls=len(attachment_rows),
        exact_attachments=exact_attachments,
        inexact_attachments=inexact_attachments,
        attachment_congruence_checks=len(attachment_rows),
        attachment_congruence_failures=congruence_failures,
        attachment_rank_checks=len(attachment_rows),
        attachment_rank_failures=rank_failures,
        scalar_norm_inertia_collision_present=collision,
        orthoscheme_dimensions=tuple(range(1, 8)),
        orthoscheme_determinant_failures=orthoscheme_failures,
        orthoscheme_volume_failures=orthoscheme_volume_failures,
        orthoscheme_energy_scales=tuple(energy_scales),
        cone_fans=fans,
        flat_cone_fans=sum(fan.curvature_sign == 0 for fan in fans),
        positive_cone_fans=sum(fan.curvature_sign > 0 for fan in fans),
        negative_cone_fans=sum(fan.curvature_sign < 0 for fan in fans),
        selected_simplex=selected_simplex,
        selected_attachment=attachment_witness,
        corpus_digest=digest(tuple((identifier, coordinates) for identifier, coordinates in simplices)),
        attachment_defect_called_scalar=False,
        local_metric_alone_called_curvature=False,
        cone_curvature_scope_declared=True,
        failures=sum(not check for check in checks),
        conclusion=(
            "local-squared-distances-reconstruct-Gram-angle-and-volume-data-"
            "while-inexact-gluing-produces-a-congruence-covariant-defect-form-"
            "and-two-dimensional-cone-curvature-also-requires-incidence"
        ),
        digest="",
    ))


def evidence_payload():
    report = build_report()
    checks = {
        "Gram_reconstruction_exact": report.Gram_reconstruction_failures == 0,
        "face_restriction_exact": report.face_restriction_failures == 0,
        "angle_signatures_valid": report.angle_failures == 0,
        "volumes_positive": report.volume_failures == 0,
        "Cayley_Menger_exact": report.Cayley_Menger_failures == 0,
        "Schur_volume_factor_exact": report.Schur_volume_factor_failures == 0,
        "attachment_congruence_exact": report.attachment_congruence_failures == 0,
        "attachment_rank_invariant": report.attachment_rank_failures == 0,
        "attachment_scalar_collision_present": report.scalar_norm_inertia_collision_present,
        "orthoscheme_determinants_exact": report.orthoscheme_determinant_failures == 0,
        "orthoscheme_volumes_exact": report.orthoscheme_volume_failures == 0,
        "flat_positive_negative_fans_present": report.flat_cone_fans > 0 and report.positive_cone_fans > 0 and report.negative_cone_fans > 0,
        "defect_not_reduced_to_scalar": not report.attachment_defect_called_scalar,
        "local_metric_not_called_curvature": not report.local_metric_alone_called_curvature,
        "cone_scope_declared": report.cone_curvature_scope_declared,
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
        report.Gram_reconstruction_failures == 0,
        report.Cayley_Menger_failures == 0,
        report.attachment_congruence_failures == 0,
        report.flat_cone_fans == 1,
        report.digest == digest(replace(report, digest="")),
        not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST,
        committed,
    )
    if not all(checks):
        raise AssertionError("Work 679 local metric geometry")
    return report


if __name__ == "__main__":
    import argparse

    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    parser.add_argument("--no-freeze", action="store_true")
    args = parser.parse_args()
    if args.write:
        write_evidence()
    print(json.dumps(canonical(self_check(not args.no_freeze)), indent=2, sort_keys=True))
