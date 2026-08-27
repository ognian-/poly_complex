"""Independent reconstruction of Work 164 metric fiber geometry."""

from __future__ import annotations

from dataclasses import asdict, dataclass, replace
from fractions import Fraction
import hashlib
import importlib
from itertools import combinations, product
import json
from pathlib import Path

from . import cech_comparison_cells as w163
from . import dependent_fiber_cores as w158
from . import structured_defect_splits as w159


REVIEW_IDENTIFIER = "Coh_poly/work164-metric-fiber-geometry-clean-review/v1"
PUBLIC_MODULE_SHA256 = "ac903c512f03d8db70e2d4585e8ddfa3045690cf64ff9bf77434489dca201a4c"
PUBLIC_REPORT_DIGEST = "defd72359cfc17b7712e3a975009e8585269c74f56e637d98535f4a47b91aa00"
FORMAL_MODULE_SHA256 = "4170f4c2a335e3ee7d404717b37c3c1a4932e3615c788231b7a137c1252ddd7a"
EXPECTED_CLEAN_DIGEST = "07ba761ec9bb5ba082d79525652ff4babe635ee438053a25473a060759a1b2df"
EXPECTED_PUBLIC_DIGEST = "92290dd4bb8c0e56b70a076761c7aa59c3318a773767e11d827f11798d928d81"
EXPECTED_COMBINED_DIGEST = "9ca1227445d69647613504f1ac5b3c3319c19b5c71103a529ea74974842f7aed"
F2 = (0, 1)
F3 = (0, 1, 2)


@dataclass(frozen=True, slots=True)
class CleanMetricSchema:
    identifier: str
    lane: str
    source_count: int
    target_count: int
    fiber_diameter_profile: tuple[tuple[int, int], ...]
    raw_triangle_failures: int
    shortened_ordered_pairs: int
    quotient_distance_profile: tuple[tuple[int, int], ...]
    quotient_axiom_failures: int
    release_nonexpanding_checks: int
    release_nonexpanding_failures: int
    digest: str


@dataclass(frozen=True, slots=True)
class CleanSectionCensus:
    schema_identifier: str
    candidate_count: int
    pair_checks: int
    dilation_profile: tuple[tuple[int, int, int], ...]
    minimum_dilation: tuple[int, int]
    minimum_total_excess: int
    joint_minimizers: tuple[str, ...]
    isometric_count: int
    digest: str


@dataclass(frozen=True, slots=True)
class CleanComparisonGeometry:
    schema_identifier: str
    cell_count: int
    supplied_matches: int
    triangle_failures: int
    slack_profile: tuple[tuple[int, int], ...]
    geodesic_count: int
    bent_count: int
    total_excess: int
    digest: str


@dataclass(frozen=True, slots=True)
class CleanTransport:
    identifier: str
    global_checks: int
    global_changes: int
    maximum_absolute_change: int
    fiber_checks: int
    fiber_changes: int
    globally_isometric: bool
    fiberwise_isometric: bool
    digest: str


@dataclass(frozen=True, slots=True)
class CleanRawControl:
    raw_triangle_checks: int
    raw_triangle_failures: int
    witness_distances: tuple[int, int, int]
    shortened_ordered_pairs: int
    maximum_shortening: int
    closure_triangle_failures: int
    digest: str


@dataclass(frozen=True, slots=True)
class CleanWork164Review:
    identifier: str
    schemas: tuple[CleanMetricSchema, ...]
    sections: tuple[CleanSectionCensus, ...]
    comparisons: tuple[CleanComparisonGeometry, ...]
    transports: tuple[CleanTransport, ...]
    control: CleanRawControl
    release_lane_count: int
    metric_schema_count: int
    section_candidate_count: int
    section_pair_checks: int
    unique_joint_count: int
    isometric_section_count: int
    comparison_evaluations: int
    geodesic_count: int
    bent_count: int
    comparison_total_excess: int
    transport_global_checks: int
    transport_global_changes: int
    transport_fiber_checks: int
    transport_fiber_changes: int
    production_imported: bool
    digest: str


@dataclass(frozen=True, slots=True)
class PublicComparison:
    production_sha256: str
    formal_sha256: str
    report_digest: str
    rows: tuple[tuple[str, bool], ...]
    production_attacks: tuple[bool, ...]
    clean_digest: str
    digest: str


@dataclass(frozen=True, slots=True)
class Work164IndependentReview:
    identifier: str
    clean: CleanWork164Review
    public: PublicComparison
    digest: str


def _canonical(value):
    if hasattr(value, "__dataclass_fields__"):
        return {key: _canonical(item) for key, item in asdict(value).items()}
    if type(value) in (tuple, list):
        return [_canonical(item) for item in value]
    if type(value) is dict:
        return {str(key): _canonical(item) for key, item in sorted(value.items())}
    return value


def _digest(value):
    return hashlib.sha256(json.dumps(
        _canonical(value), sort_keys=True, separators=(",", ":"),
        ensure_ascii=True,
    ).encode("ascii")).hexdigest()


def _seal(value):
    return replace(value, digest=_digest(replace(value, digest="")))


def _root():
    return Path(__file__).resolve().parents[1]


def _file_sha(path):
    return hashlib.sha256((_root() / path).read_bytes()).hexdigest()


def _hamming(left, right):
    return sum(a != b for a, b in zip(left, right, strict=True))


def _edit(left, right):
    old = list(range(len(right) + 1))
    for row, a in enumerate(left, 1):
        new = [row]
        for column, b in enumerate(right, 1):
            new.append(min(new[-1] + 1, old[column] + 1,
                           old[column - 1] + (a != b)))
        old = new
    return old[-1]


def _profile(values):
    return tuple((value, values.count(value)) for value in sorted(set(values)))


def _analyze_metric(identifier, lane, points, release, coordinates, distance):
    targets = tuple(sorted(set(map(release, points)), key=repr))
    fibers = {target: tuple(point for point in points if release(point) == target)
              for target in targets}
    raw = {(left, right): (0 if left == right else min(
        distance(coordinates(a), coordinates(b))
        for a in fibers[left] for b in fibers[right]
    )) for left, right in product(targets, repeat=2)}
    raw_failures = sum(raw[left, right] > raw[left, middle] + raw[middle, right]
                       for left, middle, right in product(targets, repeat=3))
    quotient = dict(raw)
    for middle in targets:
        for left in targets:
            for right in targets:
                quotient[left, right] = min(
                    quotient[left, right],
                    quotient[left, middle] + quotient[middle, right])
    shortened = sum(raw[pair] != quotient[pair] for pair in raw)
    axioms = (
        sum(quotient[target, target] != 0 for target in targets)
        + sum(quotient[left, right] != quotient[right, left]
              for left, right in product(targets, repeat=2))
        + sum((left != right) != (quotient[left, right] > 0)
              for left, right in product(targets, repeat=2))
        + sum(quotient[left, right] > quotient[left, middle] + quotient[middle, right]
              for left, middle, right in product(targets, repeat=3))
    )
    release_failures = sum(
        quotient[release(left), release(right)]
        > distance(coordinates(left), coordinates(right))
        for left, right in product(points, repeat=2)
    )
    diameters = tuple(max(distance(coordinates(left), coordinates(right))
                          for left, right in product(fiber, repeat=2))
                      for fiber in fibers.values())
    summary = _seal(CleanMetricSchema(
        identifier, lane, len(points), len(targets), _profile(diameters),
        raw_failures, shortened, _profile(tuple(quotient.values())), axioms,
        len(points) ** 2, release_failures, "",
    ))
    return summary, targets, fibers, quotient


def _analyze_sections(schema_id, targets, quotient, choices, coordinates, distance):
    rows = []
    pair_count = len(tuple(combinations(targets, 2)))
    for identifier, section in choices:
        ratios = []
        excesses = []
        for left, right in combinations(targets, 2):
            source_distance = distance(coordinates(section[left]),
                                       coordinates(section[right]))
            ratios.append(Fraction(source_distance, quotient[left, right]))
            excesses.append(source_distance - quotient[left, right])
        rows.append((identifier, max(ratios), sum(excesses),
                     all(value == 0 for value in excesses)))
    dilations = tuple(row[1] for row in rows)
    minimum = min(dilations)
    total_minimum = min(row[2] for row in rows)
    joint = tuple(row[0] for row in rows if row[1] == minimum
                  and row[2] == total_minimum)
    profile = tuple((value.numerator, value.denominator, dilations.count(value))
                    for value in sorted(set(dilations)))
    return _seal(CleanSectionCensus(
        schema_id, len(rows), len(rows) * pair_count, profile,
        (minimum.numerator, minimum.denominator), total_minimum, joint,
        sum(row[3] for row in rows), "",
    ))


def _analyze_cells(schema_id, points, release, point_id, coordinates, distance,
                   panel):
    fibers = {target: tuple(point for point in points if release(point) == target)
              for target in set(map(release, points))}
    supplied = {cell.vertices for cell in panel.cells}
    slacks = []
    matches = 0
    for fiber in fibers.values():
        for a0, a1, a2 in product(fiber, repeat=3):
            matches += int((point_id(a0), point_id(a1), point_id(a2)) in supplied)
            slacks.append(
                distance(coordinates(a0), coordinates(a1))
                + distance(coordinates(a1), coordinates(a2))
                - distance(coordinates(a0), coordinates(a2))
            )
    return _seal(CleanComparisonGeometry(
        schema_id, len(slacks), matches, sum(value < 0 for value in slacks),
        _profile(tuple(slacks)), slacks.count(0), sum(value > 0 for value in slacks),
        sum(slacks), "",
    ))


def _analyze_transport(identifier, points, coordinates, distance, release, top):
    differences = tuple(
        distance(coordinates(top(left)), coordinates(top(right)))
        - distance(coordinates(left), coordinates(right))
        for left, right in product(points, repeat=2)
    )
    fiber_pairs = tuple((left, right) for left, right in product(points, repeat=2)
                        if release(left) == release(right))
    fiber_differences = tuple(
        distance(coordinates(top(left)), coordinates(top(right)))
        - distance(coordinates(left), coordinates(right))
        for left, right in fiber_pairs
    )
    return _seal(CleanTransport(
        identifier, len(differences), sum(value != 0 for value in differences),
        max((abs(value) for value in differences), default=0), len(fiber_differences),
        sum(value != 0 for value in fiber_differences),
        all(value == 0 for value in differences),
        all(value == 0 for value in fiber_differences), "",
    ))


def _raw_control():
    targets = ("A", "B", "C")
    fibers = {"A": (0,), "B": (1, 9), "C": (10,)}
    raw = {(left, right): (0 if left == right else min(
        abs(a - b) for a in fibers[left] for b in fibers[right]
    )) for left, right in product(targets, repeat=2)}
    failures = tuple((left, middle, right) for left, middle, right
                     in product(targets, repeat=3)
                     if raw[left, right] > raw[left, middle] + raw[middle, right])
    quotient = dict(raw)
    for middle in targets:
        for left in targets:
            for right in targets:
                quotient[left, right] = min(
                    quotient[left, right],
                    quotient[left, middle] + quotient[middle, right])
    shortened = tuple(raw[pair] - quotient[pair] for pair in raw
                      if raw[pair] != quotient[pair])
    closure_failures = sum(
        quotient[left, right] > quotient[left, middle] + quotient[middle, right]
        for left, middle, right in product(targets, repeat=3)
    )
    witness = failures[0]
    return _seal(CleanRawControl(
        27, len(failures), (raw[witness[0], witness[2]],
                            raw[witness[0], witness[1]],
                            raw[witness[1], witness[2]]),
        len(shortened), max(shortened), closure_failures, "",
    ))


def build_clean_room_review():
    previous158 = w158.build_work158_dependent_fiber_cores_report()
    previous163 = w163.build_work163_cech_comparison_cells_report()
    root_points = w158.ROOT_POINTS
    path_points = w158.PATH_POINTS
    factor_points = w159.RAW_FRESH_ROWS
    work2_points = tuple(product(F2, repeat=4))
    current_points = tuple(product(F2, repeat=3))
    metric_inputs = (
        ("work164/root-record-hamming", "root-erasure", root_points,
         lambda point: repr(point.target), lambda point: point.coordinates, _hamming),
        ("work164/path-word-edit", "path-sink", path_points,
         lambda point: repr(point.target), lambda point: point.coordinates, _edit),
        ("work164/factor-generator-hamming", "factor", factor_points,
         lambda row: repr(w159.factor_forward(row)[0]), lambda row: row[:4], _hamming),
        ("work164/factor-record-hamming", "factor", factor_points,
         lambda row: repr(w159.factor_forward(row)[0]), lambda row: row, _hamming),
        ("work164/coefficient-work2-hamming", "coefficient-work2", work2_points,
         lambda row: str(row[0]), lambda row: row, _hamming),
        ("work164/coefficient-current-hamming", "coefficient-current", current_points,
         lambda row: str(row[0]), lambda row: row, _hamming),
    )
    built = tuple(_analyze_metric(identifier, lane, points, release, coordinates,
                                  distance)
                  for identifier, lane, points, release, coordinates, distance
                  in metric_inputs)
    schemas = tuple(row[0] for row in built)
    raw_ids = {row: f"factor/{index}/{row}"
               for index, row in enumerate(factor_points)}
    candidate_sets = (
        tuple((f"root/section-{index}",
               {repr(target): next(point for point in root_points
                                   if point.identifier == source)
                for target, source in section.choices})
              for index, section in enumerate(previous158.root.sections)),
        tuple((f"path/section-{index}",
               {repr(target): next(point for point in path_points
                                   if point.identifier == source)
                for target, source in section.choices})
              for index, section in enumerate(previous158.path.sections)),
        tuple((f"factor/constant-defect-{defect}",
               {repr(base): w159.factor_inverse((base, defect))
                for base in w159.NAMED_SUPPORT}) for defect in F3),
        tuple((f"factor/constant-defect-{defect}",
               {repr(base): w159.factor_inverse((base, defect))
                for base in w159.NAMED_SUPPORT}) for defect in F3),
        tuple((f"coefficient-work2/tail-{''.join(map(str, tail))}",
               {"0": (0, 0, 0, 0), "1": (1,) + tail})
              for tail in product(F2, repeat=3)),
        tuple((f"coefficient-current/tail-{''.join(map(str, tail))}",
               {"0": (0, 0, 0), "1": (1,) + tail})
              for tail in product(F2, repeat=2)),
    )
    sections = tuple(_analyze_sections(
        schema.identifier, targets, quotient, candidates, coordinates, distance,
    ) for schema, (_summary, targets, _fibers, quotient), candidates,
      (_identifier, _lane, _points, _release, coordinates, distance)
      in zip(schemas, built, candidate_sets, metric_inputs, strict=True))
    panels = {panel.lane: panel for panel in previous163.panels}
    point_ids = (
        lambda point: point.identifier,
        lambda point: point.identifier,
        lambda row: raw_ids[row], lambda row: raw_ids[row],
        lambda row: f"work2/{''.join(map(str, row))}",
        lambda row: f"current/{''.join(map(str, row))}",
    )
    comparisons = tuple(_analyze_cells(
        schema.identifier, points, release, point_id, coordinates, distance,
        panels[schema.lane],
    ) for schema, point_id,
      (_identifier, _lane, points, release, coordinates, distance)
      in zip(schemas, point_ids, metric_inputs, strict=True))

    def factor_top(row):
        base, defect = w159.factor_forward(row)
        return w159.factor_inverse((base, (defect + 1) % 3))

    def xor(left, right):
        return tuple(a ^ b for a, b in zip(left, right, strict=True))

    def coeff_top(dimension):
        shear = (1,) + (0,) * (dimension - 2)
        return lambda row: ((row[0],) + (xor(row[1:], shear)
                            if row[0] else row[1:]))

    sheets = ((0,), (1,))
    transports = (
        _analyze_transport("factor-generator", factor_points, lambda row: row[:4],
                           _hamming, lambda row: w159.factor_forward(row)[0], factor_top),
        _analyze_transport("factor-record", factor_points, lambda row: row,
                           _hamming, lambda row: w159.factor_forward(row)[0], factor_top),
        _analyze_transport("coefficient-work2", work2_points, lambda row: row,
                           _hamming, lambda row: row[0], coeff_top(4)),
        _analyze_transport("coefficient-current", current_points, lambda row: row,
                           _hamming, lambda row: row[0], coeff_top(3)),
        _analyze_transport("root-upper", sheets, lambda row: row, _hamming,
                           lambda _row: 0, lambda row: row),
        _analyze_transport("root-lower", sheets, lambda row: row, _hamming,
                           lambda _row: 0, lambda row: ((row[0] + 1) % 2,)),
    )
    control = _raw_control()
    return _seal(CleanWork164Review(
        REVIEW_IDENTIFIER, schemas, sections, comparisons, transports, control,
        5, 6, sum(row.candidate_count for row in sections),
        sum(row.pair_checks for row in sections),
        sum(len(row.joint_minimizers) == 1 for row in sections),
        sum(row.isometric_count for row in sections),
        sum(row.cell_count for row in comparisons),
        sum(row.geodesic_count for row in comparisons),
        sum(row.bent_count for row in comparisons),
        sum(row.total_excess for row in comparisons),
        sum(row.global_checks for row in transports),
        sum(row.global_changes for row in transports),
        sum(row.fiber_checks for row in transports),
        sum(row.fiber_changes for row in transports), False, "",
    ))


def verify_clean_room_review(report, *, require_frozen_digest=True):
    try:
        if type(report) is not CleanWork164Review:
            return False
        if report != _seal(replace(report, digest="")):
            return False
        if (require_frozen_digest and EXPECTED_CLEAN_DIGEST != "TO_FREEZE"
                and report.digest != EXPECTED_CLEAN_DIGEST):
            return False
        if report != build_clean_room_review():
            return False
        return (
            (report.release_lane_count, report.metric_schema_count,
             report.section_candidate_count, report.section_pair_checks)
                == (5, 6, 42, 3622)
            and (report.unique_joint_count, report.isometric_section_count) == (5, 3)
            and (report.comparison_evaluations, report.geodesic_count,
                 report.bent_count, report.comparison_total_excess)
                == (2726, 1388, 1338, 3376)
            and (report.transport_global_checks, report.transport_global_changes,
                 report.transport_fiber_checks, report.transport_fiber_changes)
                == (13450, 3076, 654, 0)
            and all(row.raw_triangle_failures == row.shortened_ordered_pairs == 0
                    and row.quotient_axiom_failures == 0
                    and row.release_nonexpanding_failures == 0 for row in report.schemas)
            and all(row.triangle_failures == 0 and row.cell_count == row.supplied_matches
                    for row in report.comparisons)
            and all(row.fiberwise_isometric for row in report.transports)
            and (report.control.raw_triangle_checks,
                 report.control.raw_triangle_failures,
                 report.control.witness_distances,
                 report.control.shortened_ordered_pairs,
                 report.control.maximum_shortening,
                 report.control.closure_triangle_failures)
                == (27, 2, (10, 1, 1), 2, 8, 0)
            and not report.production_imported
        )
    except (AssertionError, AttributeError, IndexError, KeyError,
            RuntimeError, TypeError, ValueError, ZeroDivisionError):
        return False


def _load_public():
    return importlib.import_module("apoly.metric_fiber_geometry")


def review_public_artifacts(clean=None):
    clean = clean or build_clean_room_review()
    if not verify_clean_room_review(clean, require_frozen_digest=False):
        raise AssertionError("invalid clean Work164 review")
    public = _load_public()
    report = public.build_work164_metric_fiber_geometry_report()
    public_schemas = tuple((row.identifier, row.lane, row.source_count,
                            row.target_count, row.fiber_diameter_profile,
                            row.raw_separation_triangle_failures,
                            row.closure_shortened_ordered_pairs,
                            row.quotient_distance_profile,
                            row.quotient_metric_axiom_failures,
                            row.release_nonexpanding_checks,
                            row.release_nonexpanding_failures)
                           for row in report.schemas)
    clean_schemas = tuple((row.identifier, row.lane, row.source_count,
                           row.target_count, row.fiber_diameter_profile,
                           row.raw_triangle_failures, row.shortened_ordered_pairs,
                           row.quotient_distance_profile, row.quotient_axiom_failures,
                           row.release_nonexpanding_checks,
                           row.release_nonexpanding_failures)
                          for row in clean.schemas)
    public_sections = tuple((row.schema_identifier, row.candidate_count,
                             row.pair_checks, row.dilation_profile,
                             row.minimum_dilation, row.minimum_total_excess,
                             row.joint_minimizers, row.isometric_section_count)
                            for row in report.section_censuses)
    clean_sections = tuple((row.schema_identifier, row.candidate_count,
                            row.pair_checks, row.dilation_profile,
                            row.minimum_dilation, row.minimum_total_excess,
                            row.joint_minimizers, row.isometric_count)
                           for row in clean.sections)
    public_comparisons = tuple((row.schema_identifier, row.cell_count,
                                row.supplied_cell_matches, row.triangle_failures,
                                row.slack_profile, row.geodesic_cell_count,
                                row.bent_cell_count, row.total_path_excess)
                               for row in report.comparison_geometries)
    clean_comparisons = tuple((row.schema_identifier, row.cell_count,
                               row.supplied_matches, row.triangle_failures,
                               row.slack_profile, row.geodesic_count,
                               row.bent_count, row.total_excess)
                              for row in clean.comparisons)
    rows = (
        ("identifier", report.identifier == public.WORK164_IDENTIFIER),
        ("digest", report.digest == PUBLIC_REPORT_DIGEST),
        ("schemas", public_schemas == clean_schemas),
        ("sections", public_sections == clean_sections),
        ("comparisons", public_comparisons == clean_comparisons),
        ("release lanes", report.release_lane_count == clean.release_lane_count),
        ("metric schemas", report.metric_schema_count == clean.metric_schema_count),
        ("section candidates", report.section_candidate_count
         == clean.section_candidate_count),
        ("section checks", report.section_pair_checks == clean.section_pair_checks),
        ("unique selections", report.uniquely_selected_schema_count
         == clean.unique_joint_count),
        ("isometric sections", report.isometric_section_count
         == clean.isometric_section_count),
        ("comparison evaluations", report.comparison_cell_metric_evaluations
         == clean.comparison_evaluations),
        ("geodesic", report.geodesic_comparison_cells == clean.geodesic_count),
        ("bent", report.bent_comparison_cells == clean.bent_count),
        ("comparison excess", report.total_comparison_path_excess
         == clean.comparison_total_excess),
        ("transport global checks", report.transport_global_pair_checks
         == clean.transport_global_checks),
        ("transport global changes", report.transport_global_distance_changes
         == clean.transport_global_changes),
        ("transport fiber checks", report.transport_fiber_pair_checks
         == clean.transport_fiber_checks),
        ("transport fiber changes", report.transport_fiber_distance_changes
         == clean.transport_fiber_changes),
        ("nonexpanding", report.every_release_nonexpanding),
        ("fiberwise isometry", report.every_transport_fiberwise_isometric),
        ("metric ontology", not report.one_metric_canonical_across_representations_claimed),
        ("basis boundary", not report.metric_selection_basis_free_claimed),
        ("curvature boundary", not report.comparison_slack_called_angle_or_curvature),
        ("formal anchors", len(report.formal_declarations) == 3),
        ("claims", len(report.promoted_claims) == 5),
        ("nonclaims", len(report.retained_nonclaims) == 6),
        ("source digests", report.source_report_digests
         == tuple(pin.report_digest for pin in report.source_pins)),
    )
    comparison = _seal(PublicComparison(
        _file_sha("apoly/metric_fiber_geometry.py"),
        _file_sha("env-lean/EnvLean/MetricFiberGeometry.lean"), report.digest,
        rows, public.focused_attacks(report), clean.digest, "",
    ))
    return _seal(Work164IndependentReview(
        f"{REVIEW_IDENTIFIER}/combined", clean, comparison, "",
    ))


def verify_work164_independent_review(report, *, require_frozen_digest=True):
    try:
        if type(report) is not Work164IndependentReview:
            return False
        if report != _seal(replace(report, digest="")):
            return False
        if (require_frozen_digest and EXPECTED_COMBINED_DIGEST != "TO_FREEZE"
                and report.digest != EXPECTED_COMBINED_DIGEST):
            return False
        if not verify_clean_room_review(
            report.clean, require_frozen_digest=require_frozen_digest,
        ):
            return False
        public = report.public
        if public != _seal(replace(public, digest="")):
            return False
        if (require_frozen_digest and EXPECTED_PUBLIC_DIGEST != "TO_FREEZE"
                and public.digest != EXPECTED_PUBLIC_DIGEST):
            return False
        return (
            report == review_public_artifacts(report.clean)
            and public.production_sha256 == PUBLIC_MODULE_SHA256
            and public.formal_sha256 == FORMAL_MODULE_SHA256
            and public.report_digest == PUBLIC_REPORT_DIGEST
            and public.clean_digest == report.clean.digest
            and len(public.rows) == 28 and all(value for _label, value in public.rows)
            and len(public.production_attacks) == 10
            and all(public.production_attacks)
        )
    except (AssertionError, AttributeError, IndexError, KeyError,
            RuntimeError, TypeError, ValueError):
        return False


def focused_attacks(report):
    attacks = (
        ("clean schema", replace(report, clean=replace(
            report.clean, metric_schema_count=5))),
        ("clean section", replace(report, clean=replace(
            report.clean, isometric_section_count=0))),
        ("clean fiber transport", replace(report, clean=replace(
            report.clean, transport_fiber_changes=1))),
        ("public hash", replace(report, public=replace(
            report.public, production_sha256="0" * 64))),
        ("public row", replace(report, public=replace(
            report.public, rows=report.public.rows[:-1] + (("tamper", False),)))),
        ("control", replace(report, clean=replace(
            report.clean, control=replace(report.clean.control,
                                          raw_triangle_failures=0)))),
    )
    return tuple((label, not verify_work164_independent_review(
        attack, require_frozen_digest=False,
    )) for label, attack in attacks)


def self_check():
    clean = build_clean_room_review()
    if not verify_clean_room_review(clean):
        raise AssertionError("Work164 clean review failed")
    report = review_public_artifacts(clean)
    if not verify_work164_independent_review(report):
        raise AssertionError("Work164 combined review failed")
    if not all(result for _label, result in focused_attacks(report)):
        raise AssertionError("Work164 review attack accepted")
    return report


if __name__ == "__main__":
    result = self_check()
    print(result.clean.digest)
    print(result.public.digest)
    print(result.digest)
