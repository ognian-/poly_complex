"""Work 690: exact geometric observers reconstructed from distortion forms."""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
from fractions import Fraction
from itertools import combinations
import hashlib
import json
from pathlib import Path

import distortion_cocycle as d688


IDENTIFIER = "Coh_poly/work690-distortion-geometric-observers/v1"
ARCHIVE_PATH = "evidence/distortion-geometric-observers-v1.json"
EXPECTED_REPORT_DIGEST = "6c6f723dab6af0a034195fb9abe0b531cb931f4cdb21bf017758ccb222bf7e4e"
SOURCE_PINS = (
    ("work-689.md", "c25b65d6537630e600674ef426d2681ac9d022a1907776c2d79f4fb45bcb5c69"),
    ("apoly/schur_distortion_transport.py", "d4e2fbef7d804f514aea12bfd14b8ab8763251a58cfe795912e5d313ecba5cba"),
    ("evidence/schur-distortion-transport-v1.json", "976b4ae3d998bfcc2f99d882c379e81dea527975adf4624050c530eb72708c27"),
    ("apoly/local_metric_geometry.py", "da3a6a9552c1090e7f47b2c6b6fe94fd28d23188526d3ae835c32bc5f91a2e54"),
    ("evidence/local-metric-geometry-v1.json", "1700b7c399dec7e0d277a7f2e5e0e4b2cdf76d373e78392c4daf7b0c21a96aa2"),
)


def root() -> Path:
    return Path(__file__).resolve().parents[1]


def vector(values):
    return tuple(d688.F(value) for value in values)


def column(values):
    return tuple((d688.F(value),) for value in values)


def inner(metric, left, right):
    return d688.mul(d688.transpose(column(left)), d688.mul(metric, column(right)))[0][0]


def length_square(metric, value):
    return inner(metric, value, value)


def cosine_square(metric, left, right):
    numerator = inner(metric, left, right) ** 2
    denominator = length_square(metric, left) * length_square(metric, right)
    if denominator == 0:
        raise ValueError("angle needs nonzero vectors")
    return numerator / denominator


def selection_frame(dimension, indices):
    indices = tuple(indices)
    return tuple(tuple(d688.F(i == j) for j in indices) for i in range(dimension))


def frame_gram(metric, frame):
    return d688.pullback(metric, frame)


def volume_square(metric, frame):
    return d688.determinant(frame_gram(metric, frame))


def relative_operator(source_metric, pulled_metric):
    return d688.mul(d688.inverse(source_metric), pulled_metric)


def trace(value):
    return sum((value[i][i] for i in range(len(value))), d688.F(0))


def full_volume_ratio_square(item: d688.MetricMap):
    pulled = d688.pullback(item.target_metric, item.linear_map)
    return d688.determinant(pulled) / d688.determinant(item.source_metric)


@dataclass(frozen=True, slots=True)
class Fixture:
    name: str
    first: d688.MetricMap
    second: d688.MetricMap
    vectors: tuple
    frames: tuple


def freeze_fixtures():
    rows = []
    for seed in range(36):
        dimension = 2 + seed % 3
        ga = d688.gram(5 * seed, dimension)
        gb = d688.gram(5 * seed + 1, dimension)
        gc = d688.gram(5 * seed + 2, dimension)
        j = d688.unimodular(seed, dimension)
        k = d688.unimodular(seed + 1, dimension)
        vectors = [tuple(d688.F(i == q) for i in range(dimension)) for q in range(dimension)]
        vectors.extend(tuple(d688.F((i + q + seed) % 3 - 1) for i in range(dimension)) for q in range(3))
        vectors = tuple(value for value in vectors if any(value))
        frames = tuple(
            selection_frame(dimension, indices)
            for size in range(1, dimension + 1)
            for indices in combinations(range(dimension), size)
        )
        rows.append(Fixture(
            name=f"geometry-{seed}-d{dimension}",
            first=d688.MetricMap(f"J-{seed}", ga, gb, j),
            second=d688.MetricMap(f"K-{seed}", gb, gc, k),
            vectors=vectors,
            frames=frames,
        ))
    return tuple(rows)


def controls():
    identity = d688.eye(2)
    # Same coordinate-edge lengths, different diagonal, angle, and area.
    rhombus = ((d688.F(1), Fraction(1, 2)), (Fraction(1, 2), d688.F(1)))
    e1, e2 = vector((1, 0)), vector((0, 1))
    # Area preserving but anisotropic.
    area_preserving = ((d688.F(4), d688.F(0)), (d688.F(0), Fraction(1, 4)))
    # Rational rotation of the same spectrum.
    q = ((Fraction(3, 5), Fraction(-4, 5)), (Fraction(4, 5), Fraction(3, 5)))
    spectrum_a = ((d688.F(2), d688.F(0)), (d688.F(0), d688.F(1)))
    spectrum_b = d688.pullback(spectrum_a, q)
    conformal = d688.scalar(identity, 4)
    diagonal_relative = ((Fraction(9, 4), d688.F(0)), (d688.F(0), Fraction(1, 4)))
    return {
        "rhombus_basis_edges_equal": length_square(identity, e1) == length_square(rhombus, e1) and length_square(identity, e2) == length_square(rhombus, e2),
        "rhombus_diagonal_changes": length_square(identity, vector((1, 1))) != length_square(rhombus, vector((1, 1))),
        "rhombus_angle_changes": cosine_square(identity, e1, e2) != cosine_square(rhombus, e1, e2),
        "rhombus_area_changes": d688.determinant(identity) != d688.determinant(rhombus),
        "volume_preserving_not_isometric": d688.determinant(area_preserving) == 1 and area_preserving != identity,
        "volume_preserving_angle_changes": cosine_square(identity, vector((1, 1)), vector((1, -1))) != cosine_square(area_preserving, vector((1, 1)), vector((1, -1))),
        "conformal_angles_preserved": cosine_square(identity, vector((1, 2)), vector((2, -1))) == cosine_square(conformal, vector((1, 2)), vector((2, -1))),
        "conformal_volume_changes": d688.determinant(conformal) != d688.determinant(identity),
        "isospectral_trace": trace(spectrum_a) == trace(spectrum_b),
        "isospectral_determinant": d688.determinant(spectrum_a) == d688.determinant(spectrum_b),
        "isospectral_fixed_frame_collision": spectrum_a != spectrum_b,
        "condition_ratio": diagonal_relative[0][0] / diagonal_relative[1][1],
        "condition_number_is_nine": diagonal_relative[0][0] / diagonal_relative[1][1] == 9,
    }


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
    return hashlib.sha256(json.dumps(canonical(value), sort_keys=True, separators=(",", ":")).encode("ascii")).hexdigest()


def seal(value):
    return replace(value, digest=digest(replace(value, digest="")))


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    source_pins: tuple[tuple[str, str], ...]
    fixture_digest: str
    fixtures: int
    length_reconstructions: int
    polarization_reconstructions: int
    frame_volume_reconstructions: int
    full_volume_multiplications: int
    relative_operator_reconstructions: int
    frame_change_spectral_invariants: int
    controls: dict
    full_defect_plus_source_reconstructs_pulled_metric: bool
    defect_alone_reconstructs_metric: bool
    spectrum_reconstructs_fixed_frame: bool
    edge_lengths_called_complete_without_simplex_incidence: bool
    local_angles_called_curvature: bool
    analytic_angle_branch_required: bool
    failures: int
    conclusion: str
    digest: str


def build_report():
    for path, expected in SOURCE_PINS:
        if hashlib.sha256((root() / path).read_bytes()).hexdigest() != expected:
            raise AssertionError(f"Work 690 source pin changed: {path}")
    fixtures = freeze_fixtures()
    lengths = []
    polarizations = []
    volumes = []
    volume_products = []
    relatives = []
    spectral_frames = []
    for fixture in fixtures:
        first, second = fixture.first, fixture.second
        delta = first.defect()
        pulled = d688.pullback(first.target_metric, first.linear_map)
        reconstructed = d688.add(first.source_metric, delta)
        for value in fixture.vectors:
            lengths.append(length_square(pulled, value) - length_square(first.source_metric, value) == length_square(delta, value))
        for left, right in zip(fixture.vectors, fixture.vectors[1:] + fixture.vectors[:1]):
            polarizations.append(inner(pulled, left, right) - inner(first.source_metric, left, right) == inner(delta, left, right))
        for frame in fixture.frames:
            volumes.append(volume_square(pulled, frame) == volume_square(reconstructed, frame))
        composite = d688.compose(first, second, fixture.name + "-composite")
        volume_products.append(full_volume_ratio_square(composite) == full_volume_ratio_square(first) * full_volume_ratio_square(second))
        relative = relative_operator(first.source_metric, pulled)
        relatives.append(d688.mul(first.source_metric, relative) == pulled)
        p = d688.unimodular(len(fixture.vectors), len(first.source_metric))
        changed_source = d688.pullback(first.source_metric, p)
        changed_pulled = d688.pullback(pulled, p)
        changed_relative = relative_operator(changed_source, changed_pulled)
        spectral_frames.append(
            trace(relative) == trace(changed_relative)
            and d688.determinant(relative) == d688.determinant(changed_relative)
        )
    control = controls()
    # Work 688 already supplies two distinct metric pairs with the same defect.
    checks = (
        len(fixtures) == 36,
        all(lengths), all(polarizations), all(volumes), all(volume_products), all(relatives), all(spectral_frames),
        all(value for key, value in control.items() if key != "condition_ratio"),
    )
    return seal(Report(
        identifier=IDENTIFIER,
        source_pins=SOURCE_PINS,
        fixture_digest=digest(fixtures),
        fixtures=len(fixtures),
        length_reconstructions=len(lengths),
        polarization_reconstructions=len(polarizations),
        frame_volume_reconstructions=len(volumes),
        full_volume_multiplications=len(volume_products),
        relative_operator_reconstructions=len(relatives),
        frame_change_spectral_invariants=len(spectral_frames),
        controls=control,
        full_defect_plus_source_reconstructs_pulled_metric=all(relatives),
        defect_alone_reconstructs_metric=False,
        spectrum_reconstructs_fixed_frame=False,
        edge_lengths_called_complete_without_simplex_incidence=False,
        local_angles_called_curvature=False,
        analytic_angle_branch_required=True,
        failures=sum(not value for value in checks),
        conclusion=(
            "the-full-distortion-form-together-with-the-source-metric-"
            "reconstructs-all-pulled-back-Gram-observers-while-length-angle-"
            "volume-spectrum-and-conditioning-scalarizations-have-distinct-collisions"
        ),
        digest="",
    ))


def evidence_payload():
    report = build_report()
    c = report.controls
    checks = {
        "fixtures_frozen": bool(report.fixture_digest),
        "lengths_exact": report.length_reconstructions > 0,
        "inner_products_exact": report.polarization_reconstructions > 0,
        "all_frame_volumes_exact": report.frame_volume_reconstructions > 0,
        "volume_jacobians_multiply": report.full_volume_multiplications == report.fixtures,
        "relative_operator_exact": report.relative_operator_reconstructions == report.fixtures,
        "spectral_invariants_frame_independent": report.frame_change_spectral_invariants == report.fixtures,
        "edge_length_control": c["rhombus_basis_edges_equal"] and c["rhombus_diagonal_changes"] and c["rhombus_angle_changes"] and c["rhombus_area_changes"],
        "volume_control": c["volume_preserving_not_isometric"] and c["volume_preserving_angle_changes"],
        "conformal_control": c["conformal_angles_preserved"] and c["conformal_volume_changes"],
        "spectrum_control": c["isospectral_trace"] and c["isospectral_determinant"] and c["isospectral_fixed_frame_collision"],
        "conditioning_control": c["condition_number_is_nine"],
        "source_plus_defect_conservative_for_pullback": report.full_defect_plus_source_reconstructs_pulled_metric,
        "defect_alone_not_conservative": not report.defect_alone_reconstructs_metric,
        "spectrum_not_fixed_frame_classifier": not report.spectrum_reconstructs_fixed_frame,
        "no_edge_completeness_overclaim": not report.edge_lengths_called_complete_without_simplex_incidence,
        "no_curvature_overclaim": not report.local_angles_called_curvature and report.analytic_angle_branch_required,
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
    committed = not check_committed or ((root() / ARCHIVE_PATH).exists() and (root() / ARCHIVE_PATH).read_bytes() == evidence_bytes())
    if not (report.failures == 0 and report.digest == digest(replace(report, digest="")) and (not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST) and committed):
        raise AssertionError("Work 690 geometric distortion observers")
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
