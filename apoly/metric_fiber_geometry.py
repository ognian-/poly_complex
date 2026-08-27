"""Work 164: metric release fibers and comparison-cell path excess.

Six coordinate metrics are derived from five frozen release maps.  The target
metric is not chosen independently: it is the shortest-path closure of the
minimum separation between source fibers, hence the release is nonexpanding.
Sections, Work-163 comparison cells, and Work-162 transports are then measured
against that derived metric.

The factor lane deliberately retains two natural coordinate metrics.  Their
different optima are evidence that a metric can select a representative only
relative to its declared schema; no metric ontology is inferred.
"""

from __future__ import annotations

from dataclasses import asdict, dataclass, replace
from fractions import Fraction
from functools import lru_cache
import hashlib
from itertools import combinations, product
import json
from pathlib import Path

from . import cech_comparison_cells as w163
from . import dependent_fiber_cores as w158
from . import fiber_transport_squares as w162
from . import structured_defect_splits as w159


WORK164_IDENTIFIER = "Coh_poly/work164-metric-fiber-geometry/v1"
EXPECTED_REPORT_DIGEST = "defd72359cfc17b7712e3a975009e8585269c74f56e637d98535f4a47b91aa00"
F2 = (0, 1)
F3 = (0, 1, 2)


@dataclass(frozen=True, slots=True)
class ArtifactPin:
    work: int
    path: str
    sha256: str
    report_identifier: str
    report_digest: str


SOURCE_PINS = (
    ArtifactPin(
        158, "apoly/dependent_fiber_cores.py",
        "af3b1901137158a3e23e6c5c74bf83795c5440dcaa26764758815dbf23ebd910",
        "Coh_poly/work158-dependent-fiber-cores/v1",
        "866c679de3eb9f69eccd9c21bdaa90241c657faa94776da4b834f40f53de4b48",
    ),
    ArtifactPin(
        159, "apoly/structured_defect_splits.py",
        "f462ae08fde1fc23826cc2e989ace3e6bd4cd5e23e10972bf7c79f0ea5bcb494",
        "Coh_poly/work159-structured-defect-splits/v1",
        "3aacf3aaaf7603b177b6e6287d4c69c4c494b6498b2d764fd8cea0262491480f",
    ),
    ArtifactPin(
        162, "apoly/fiber_transport_squares.py",
        "f3c30321df501b3313c82d25b1f28e9fce31d79ed900c5aa8373ff244b6bd3d5",
        "Coh_poly/work162-fiber-transport-squares/v1",
        "98bf3296f999260784939659ea17c2de17e2e197652f49c0893bafda1c1b9215",
    ),
    ArtifactPin(
        163, "apoly/cech_comparison_cells.py",
        "0498d2fa58e0eff2510f5bba8bae3824fd4dc4564b7e631b7163b6faa7fb91b0",
        "Coh_poly/work163-cech-comparison-cells/v1",
        "0a6572bd624de2995beb522930268bd728160f74091a1c3fb2fcce517fa10bd5",
    ),
)


@dataclass(frozen=True, slots=True)
class MetricPoint:
    identifier: str
    target: str
    coordinates: tuple[object, ...]


@dataclass(frozen=True, slots=True)
class MetricSchemaSummary:
    identifier: str
    lane: str
    metric_name: str
    source_metric_formula: str
    coordinate_guard: str
    quotient_metric_formula: str
    source_count: int
    target_count: int
    fiber_diameter_profile: tuple[tuple[int, int], ...]
    maximum_fiber_diameter: int
    raw_separation_triangle_checks: int
    raw_separation_triangle_failures: int
    closure_shortened_ordered_pairs: int
    closure_maximum_shortening: int
    quotient_distance_profile: tuple[tuple[int, int], ...]
    quotient_metric_axiom_checks: int
    quotient_metric_axiom_failures: int
    release_nonexpanding_checks: int
    release_nonexpanding_failures: int
    quotient_is_metric: bool
    digest: str


@dataclass(frozen=True, slots=True)
class SectionMetric:
    identifier: str
    section_kind: str
    pair_checks: int
    dilation_numerator: int
    dilation_denominator: int
    total_additive_excess: int
    maximum_additive_excess: int
    isometric_embedding: bool
    digest: str


@dataclass(frozen=True, slots=True)
class SectionMetricCensus:
    identifier: str
    schema_identifier: str
    candidate_family: str
    candidates: tuple[SectionMetric, ...]
    candidate_count: int
    pair_checks: int
    dilation_profile: tuple[tuple[int, int, int], ...]
    minimum_dilation: tuple[int, int]
    dilation_minimizers: tuple[str, ...]
    minimum_total_excess: int
    total_excess_minimizers: tuple[str, ...]
    joint_minimizers: tuple[str, ...]
    isometric_section_count: int
    unique_joint_optimum: bool
    selected_section: str | None
    metric_relative_selection_only: bool
    unqualified_canonical_section_claimed: bool
    digest: str


@dataclass(frozen=True, slots=True)
class ComparisonCellGeometry:
    identifier: str
    schema_identifier: str
    supplied_panel_identifier: str
    cell_count: int
    supplied_cell_matches: int
    triangle_checks: int
    triangle_failures: int
    slack_profile: tuple[tuple[int, int], ...]
    geodesic_cell_count: int
    bent_cell_count: int
    total_path_excess: int
    maximum_path_excess: int
    angle_or_curvature_claimed: bool
    digest: str


@dataclass(frozen=True, slots=True)
class TransportMetricCensus:
    identifier: str
    schema_identifier: str
    transport_formula: str
    source_count: int
    global_pair_checks: int
    global_distance_changes: int
    maximum_absolute_global_change: int
    fiber_pair_checks: int
    fiber_distance_changes: int
    globally_isometric: bool
    fiberwise_isometric: bool
    digest: str


@dataclass(frozen=True, slots=True)
class RawSeparationControl:
    identifier: str
    source_positions: tuple[int, ...]
    release_labels: tuple[str, ...]
    raw_distances: tuple[tuple[str, str, int], ...]
    raw_triangle_checks: int
    raw_triangle_failures: int
    witness: tuple[str, str, str, int, int, int]
    closure_distances: tuple[tuple[str, str, int], ...]
    closure_shortened_ordered_pairs: int
    maximum_shortening: int
    raw_separation_is_metric: bool
    path_closure_is_metric: bool
    digest: str


@dataclass(frozen=True, slots=True)
class Work164MetricFiberGeometryReport:
    identifier: str
    source_pins: tuple[ArtifactPin, ...]
    source_report_digests: tuple[str, ...]
    schemas: tuple[MetricSchemaSummary, ...]
    section_censuses: tuple[SectionMetricCensus, ...]
    comparison_geometries: tuple[ComparisonCellGeometry, ...]
    transports: tuple[TransportMetricCensus, ...]
    raw_separation_control: RawSeparationControl
    release_lane_count: int
    metric_schema_count: int
    natural_metric_candidate_count: int
    section_candidate_count: int
    section_pair_checks: int
    uniquely_selected_schema_count: int
    isometric_section_count: int
    comparison_cell_metric_evaluations: int
    comparison_triangle_failures: int
    geodesic_comparison_cells: int
    bent_comparison_cells: int
    total_comparison_path_excess: int
    transport_schema_count: int
    transport_global_pair_checks: int
    transport_global_distance_changes: int
    transport_fiber_pair_checks: int
    transport_fiber_distance_changes: int
    every_release_nonexpanding: bool
    every_transport_fiberwise_isometric: bool
    one_metric_canonical_across_representations_claimed: bool
    metric_selection_basis_free_claimed: bool
    comparison_slack_called_angle_or_curvature: bool
    formal_declarations: tuple[str, ...]
    promoted_claims: tuple[str, ...]
    retained_nonclaims: tuple[str, ...]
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


def _pins_valid(pins):
    return (
        type(pins) is tuple and pins == SOURCE_PINS
        and all(hashlib.sha256((_root() / row.path).read_bytes()).hexdigest()
                == row.sha256 for row in pins)
    )


def _hamming(left, right):
    return sum(a != b for a, b in zip(left, right, strict=True))


def _edit_distance(left, right):
    previous = list(range(len(right) + 1))
    for row, left_value in enumerate(left, 1):
        current = [row]
        for column, right_value in enumerate(right, 1):
            current.append(min(
                current[-1] + 1,
                previous[column] + 1,
                previous[column - 1] + (left_value != right_value),
            ))
        previous = current
    return previous[-1]


def _profile(values):
    return tuple((value, values.count(value)) for value in sorted(set(values)))


def _metric_schema(identifier, lane, metric_name, formula, guard, points, distance):
    by_id = {point.identifier: point for point in points}
    targets = tuple(sorted({point.target for point in points}))
    fibers = {target: tuple(point.identifier for point in points
                            if point.target == target) for target in targets}
    raw = {}
    for left, right in product(targets, repeat=2):
        raw[left, right] = 0 if left == right else min(
            distance(by_id[a].coordinates, by_id[b].coordinates)
            for a in fibers[left] for b in fibers[right]
        )
    raw_triangle_failures = sum(
        raw[left, right] > raw[left, middle] + raw[middle, right]
        for left, middle, right in product(targets, repeat=3)
    )
    quotient = dict(raw)
    for middle in targets:
        for left in targets:
            for right in targets:
                quotient[left, right] = min(
                    quotient[left, right],
                    quotient[left, middle] + quotient[middle, right],
                )
    shortened = tuple(
        raw[left, right] - quotient[left, right]
        for left, right in product(targets, repeat=2)
        if raw[left, right] != quotient[left, right]
    )
    reflexive_failures = sum(quotient[target, target] != 0 for target in targets)
    symmetry_failures = sum(
        quotient[left, right] != quotient[right, left]
        for left, right in product(targets, repeat=2)
    )
    positive_failures = sum(
        (left != right) != (quotient[left, right] > 0)
        for left, right in product(targets, repeat=2)
    )
    triangle_failures = sum(
        quotient[left, right] > quotient[left, middle] + quotient[middle, right]
        for left, middle, right in product(targets, repeat=3)
    )
    release_failures = sum(
        quotient[left.target, right.target]
        > distance(left.coordinates, right.coordinates)
        for left, right in product(points, repeat=2)
    )
    diameters = tuple(max(
        distance(by_id[left].coordinates, by_id[right].coordinates)
        for left, right in product(fiber, repeat=2)
    ) for fiber in fibers.values())
    axiom_checks = len(targets) + 2 * len(targets) ** 2 + len(targets) ** 3
    axiom_failures = (reflexive_failures + symmetry_failures
                      + positive_failures + triangle_failures)
    summary = _seal(MetricSchemaSummary(
        identifier, lane, metric_name, formula, guard,
        "shortest-path closure of minimum inter-fiber source distance",
        len(points), len(targets), _profile(diameters), max(diameters),
        len(targets) ** 3, raw_triangle_failures, len(shortened),
        max(shortened, default=0), _profile(tuple(quotient.values())),
        axiom_checks, axiom_failures, len(points) ** 2, release_failures,
        axiom_failures == 0, "",
    ))
    return summary, by_id, fibers, quotient, distance


def _section_census(identifier, schema, by_id, quotient, distance,
                    family, candidates):
    targets = tuple(sorted({point.target for point in by_id.values()}))
    rows = []
    for section_id, section_kind, choices in candidates:
        ratios = []
        excesses = []
        for left, right in combinations(targets, 2):
            source_distance = distance(
                by_id[choices[left]].coordinates, by_id[choices[right]].coordinates,
            )
            target_distance = quotient[left, right]
            ratios.append(Fraction(source_distance, target_distance))
            excesses.append(source_distance - target_distance)
        dilation = max(ratios, default=Fraction(1, 1))
        rows.append(_seal(SectionMetric(
            section_id, section_kind, len(ratios), dilation.numerator,
            dilation.denominator, sum(excesses), max(excesses, default=0),
            all(excess == 0 for excess in excesses), "",
        )))
    dilation_values = tuple(Fraction(row.dilation_numerator, row.dilation_denominator)
                            for row in rows)
    minimum_dilation = min(dilation_values)
    minimum_total = min(row.total_additive_excess for row in rows)
    dilation_minimizers = tuple(row.identifier for row, value in zip(
        rows, dilation_values, strict=True) if value == minimum_dilation)
    total_minimizers = tuple(row.identifier for row in rows
                             if row.total_additive_excess == minimum_total)
    joint = tuple(identifier for identifier in dilation_minimizers
                  if identifier in total_minimizers)
    distinct_dilations = sorted(set(dilation_values))
    dilation_profile = tuple((value.numerator, value.denominator,
                              dilation_values.count(value))
                             for value in distinct_dilations)
    return _seal(SectionMetricCensus(
        identifier, schema.identifier, family, tuple(rows), len(rows),
        sum(row.pair_checks for row in rows), dilation_profile,
        (minimum_dilation.numerator, minimum_dilation.denominator),
        dilation_minimizers, minimum_total, total_minimizers, joint,
        sum(row.isometric_embedding for row in rows), len(joint) == 1,
        joint[0] if len(joint) == 1 else None, True, False, "",
    ))


def _comparison_geometry(identifier, schema, by_id, fibers, distance, panel):
    supplied = {cell.vertices for cell in panel.cells}
    slacks = []
    matches = failures = 0
    for fiber in fibers.values():
        for a0, a1, a2 in product(fiber, repeat=3):
            matches += int((a0, a1, a2) in supplied)
            slack = (
                distance(by_id[a0].coordinates, by_id[a1].coordinates)
                + distance(by_id[a1].coordinates, by_id[a2].coordinates)
                - distance(by_id[a0].coordinates, by_id[a2].coordinates)
            )
            failures += int(slack < 0)
            slacks.append(slack)
    return _seal(ComparisonCellGeometry(
        identifier, schema.identifier, panel.identifier, len(slacks), matches,
        len(slacks), failures, _profile(tuple(slacks)), slacks.count(0),
        sum(slack > 0 for slack in slacks), sum(slacks), max(slacks, default=0),
        False, "",
    ))


def _transport(identifier, schema_identifier, formula, points, distance,
               release, top):
    global_differences = tuple(
        distance(top(left), top(right)) - distance(left, right)
        for left, right in product(points, repeat=2)
    )
    fiber_pairs = tuple((left, right) for left, right in product(points, repeat=2)
                        if release(left) == release(right))
    fiber_differences = tuple(
        distance(top(left), top(right)) - distance(left, right)
        for left, right in fiber_pairs
    )
    return _seal(TransportMetricCensus(
        identifier, schema_identifier, formula, len(points),
        len(global_differences), sum(value != 0 for value in global_differences),
        max((abs(value) for value in global_differences), default=0),
        len(fiber_differences), sum(value != 0 for value in fiber_differences),
        all(value == 0 for value in global_differences),
        all(value == 0 for value in fiber_differences), "",
    ))


def _points():
    root = tuple(MetricPoint(point.identifier, repr(point.target), point.coordinates)
                 for point in w158.ROOT_POINTS)
    path = tuple(MetricPoint(point.identifier, repr(point.target), point.coordinates)
                 for point in w158.PATH_POINTS)
    factor_generator = tuple(MetricPoint(
        f"factor/{index}/{row}", repr(w159.factor_forward(row)[0]), row[:4],
    ) for index, row in enumerate(w159.RAW_FRESH_ROWS))
    factor_record = tuple(MetricPoint(
        f"factor/{index}/{row}", repr(w159.factor_forward(row)[0]), row,
    ) for index, row in enumerate(w159.RAW_FRESH_ROWS))
    work2 = tuple(MetricPoint(
        f"work2/{''.join(map(str, row))}", str(row[0]), row,
    ) for row in product(F2, repeat=4))
    current = tuple(MetricPoint(
        f"current/{''.join(map(str, row))}", str(row[0]), row,
    ) for row in product(F2, repeat=3))
    return root, path, factor_generator, factor_record, work2, current


def _section_candidates(previous158):
    root = tuple((
        f"root/section-{index}", "all set-theoretic root sections",
        {repr(target): source for target, source in section.choices},
    ) for index, section in enumerate(previous158.root.sections))
    path = tuple((
        f"path/section-{index}", "all set-theoretic path sections",
        {repr(target): source for target, source in section.choices},
    ) for index, section in enumerate(previous158.path.sections))
    factor_identifiers = {
        row: f"factor/{index}/{row}"
        for index, row in enumerate(w159.RAW_FRESH_ROWS)
    }
    factor = tuple((
        f"factor/constant-defect-{defect}", "three constant-defect affine sections",
        {repr(base): factor_identifiers[w159.factor_inverse((base, defect))]
         for base in w159.NAMED_SUPPORT},
    ) for defect in F3)
    work2 = tuple((
        f"coefficient-work2/tail-{''.join(map(str, tail))}",
        "all linear sections of the selected Work2 head map",
        {"0": "work2/0000", "1": f"work2/1{''.join(map(str, tail))}"},
    ) for tail in product(F2, repeat=3))
    current = tuple((
        f"coefficient-current/tail-{''.join(map(str, tail))}",
        "all linear sections of the selected current head map",
        {"0": "current/000", "1": f"current/1{''.join(map(str, tail))}"},
    ) for tail in product(F2, repeat=2))
    return root, path, factor, work2, current


def _raw_separation_control():
    positions = (0, 1, 9, 10)
    labels = ("A", "B", "B", "C")
    targets = ("A", "B", "C")
    fibers = {target: tuple(positions[index] for index, label in enumerate(labels)
                            if label == target) for target in targets}
    raw = {(left, right): (0 if left == right else min(
        abs(a - b) for a in fibers[left] for b in fibers[right]
    )) for left, right in product(targets, repeat=2)}
    failures = tuple((left, middle, right) for left, middle, right
                     in product(targets, repeat=3)
                     if raw[left, right] > raw[left, middle] + raw[middle, right])
    closure = dict(raw)
    for middle in targets:
        for left in targets:
            for right in targets:
                closure[left, right] = min(
                    closure[left, right],
                    closure[left, middle] + closure[middle, right],
                )
    shortened = tuple(raw[pair] - closure[pair] for pair in raw
                      if raw[pair] != closure[pair])
    witness = failures[0]
    return _seal(RawSeparationControl(
        "work164/control/disconnected-middle-fiber", positions, labels,
        tuple((left, right, raw[left, right]) for left, right
              in product(targets, repeat=2)), len(targets) ** 3, len(failures),
        (witness[0], witness[1], witness[2], raw[witness[0], witness[2]],
         raw[witness[0], witness[1]], raw[witness[1], witness[2]]),
        tuple((left, right, closure[left, right]) for left, right
              in product(targets, repeat=2)), len(shortened), max(shortened),
        False, True, "",
    ))


@lru_cache(maxsize=1)
def _assemble():
    previous158 = w158.build_work158_dependent_fiber_cores_report()
    previous159 = w159.build_work159_structured_defect_splits_report()
    previous162 = w162.build_work162_fiber_transport_squares_report()
    previous163 = w163.build_work163_cech_comparison_cells_report()
    root, path, factor_gen, factor_record, work2, current = _points()
    metric_inputs = (
        ("work164/root-record-hamming", "root-erasure", "record Hamming",
         "number of unequal (chart,sample,amplitude,phase,sheet) fields",
         "the frozen root record schema and its categorical coordinates", root,
         _hamming),
        ("work164/path-word-edit", "path-sink", "word edit distance",
         "unit insertion, deletion, or substitution of path vertices",
         "the frozen ordered path word", path, _edit_distance),
        ("work164/factor-generator-hamming", "factor", "generator Hamming",
         "number of unequal free (xL,y,xR,z) inputs",
         "only the four independently assigned factor inputs", factor_gen, _hamming),
        ("work164/factor-record-hamming", "factor", "full record Hamming",
         "number of unequal seven-field raw computation records",
         "free inputs plus the three derived multiplication/output fields",
         factor_record, _hamming),
        ("work164/coefficient-work2-hamming", "coefficient-work2",
         "coordinate Hamming", "number of unequal coordinates in F2^4",
         "the pinned Work2 coefficient basis", work2, _hamming),
        ("work164/coefficient-current-hamming", "coefficient-current",
         "coordinate Hamming", "number of unequal coordinates in F2^3",
         "the pinned current coefficient basis", current, _hamming),
    )
    built = tuple(_metric_schema(*row) for row in metric_inputs)
    schemas = tuple(row[0] for row in built)
    root_sections, path_sections, factor_sections, work2_sections, current_sections = (
        _section_candidates(previous158)
    )
    candidate_sets = (
        root_sections, path_sections, factor_sections, factor_sections,
        work2_sections, current_sections,
    )
    family_names = (
        "all 16 root sections", "all 8 path sections",
        "three constant-defect factor sections",
        "three constant-defect factor sections",
        "all 8 Work2 linear sections", "all 4 current linear sections",
    )
    section_censuses = tuple(_section_census(
        f"{schema.identifier}/sections", schema, by_id, quotient, distance,
        family, candidates,
    ) for schema, (_summary, by_id, _fibers, quotient, distance), family, candidates
      in zip(schemas, built, family_names, candidate_sets, strict=True))
    panel_by_lane = {panel.lane: panel for panel in previous163.panels}
    comparison = tuple(_comparison_geometry(
        f"{schema.identifier}/comparison-slack", schema, by_id, fibers, distance,
        panel_by_lane[schema.lane],
    ) for schema, (_summary, by_id, fibers, _quotient, distance)
      in zip(schemas, built, strict=True))

    factor_rows = w159.RAW_FRESH_ROWS
    factor_gen_coords = {row: row[:4] for row in factor_rows}
    factor_record_coords = {row: row for row in factor_rows}

    def factor_top(row):
        base, defect = w159.factor_forward(row)
        return w159.factor_inverse((base, (defect + 1) % 3))

    def factor_release(row):
        return w159.factor_forward(row)[0]

    def xor(left, right):
        return tuple(a ^ b for a, b in zip(left, right, strict=True))

    def coefficient_transport(dimension):
        points = tuple(product(F2, repeat=dimension))
        shear = (1,) + (0,) * (dimension - 2)

        def top(value):
            return ((value[0],) + (xor(value[1:], shear)
                    if value[0] else value[1:]))

        return points, top

    work2_rows, work2_top = coefficient_transport(4)
    current_rows, current_top = coefficient_transport(3)
    sheet_rows = ((0,), (1,))
    transports = (
        _transport(
            "work164/transport/factor-generator", schemas[2].identifier,
            "delta |-> delta+1", factor_rows,
            lambda a, b: _hamming(factor_gen_coords[a], factor_gen_coords[b]),
            factor_release, factor_top,
        ),
        _transport(
            "work164/transport/factor-record", schemas[3].identifier,
            "delta |-> delta+1", factor_rows,
            lambda a, b: _hamming(factor_record_coords[a], factor_record_coords[b]),
            factor_release, factor_top,
        ),
        _transport(
            "work164/transport/coefficient-work2", schemas[4].identifier,
            "(b,k) |-> (b,k+b*(1,0,0))", work2_rows, _hamming,
            lambda value: value[0], work2_top,
        ),
        _transport(
            "work164/transport/coefficient-current", schemas[5].identifier,
            "(b,k) |-> (b,k+b*(1,0))", current_rows, _hamming,
            lambda value: value[0], current_top,
        ),
        _transport(
            "work164/transport/root-upper", "work164/root-sheet-hamming",
            "sheet s |-> s", sheet_rows, _hamming, lambda _value: 0,
            lambda value: value,
        ),
        _transport(
            "work164/transport/root-lower", "work164/root-sheet-hamming",
            "sheet s |-> s+1", sheet_rows, _hamming, lambda _value: 0,
            lambda value: ((value[0] + 1) % 2,),
        ),
    )
    # Consume the pinned reports at their public boundary, not through a bulk replay.
    source_digests = (previous158.digest, previous159.digest,
                      previous162.digest, previous163.digest)
    return _seal(Work164MetricFiberGeometryReport(
        WORK164_IDENTIFIER, SOURCE_PINS, source_digests, schemas, section_censuses,
        comparison, transports, _raw_separation_control(), 5, len(schemas),
        len(schemas), sum(row.candidate_count for row in section_censuses),
        sum(row.pair_checks for row in section_censuses),
        sum(row.unique_joint_optimum for row in section_censuses),
        sum(row.isometric_section_count for row in section_censuses),
        sum(row.cell_count for row in comparison),
        sum(row.triangle_failures for row in comparison),
        sum(row.geodesic_cell_count for row in comparison),
        sum(row.bent_cell_count for row in comparison),
        sum(row.total_path_excess for row in comparison), len(transports),
        sum(row.global_pair_checks for row in transports),
        sum(row.global_distance_changes for row in transports),
        sum(row.fiber_pair_checks for row in transports),
        sum(row.fiber_distance_changes for row in transports),
        all(row.release_nonexpanding_failures == 0 for row in schemas),
        all(row.fiberwise_isometric for row in transports), False, False, False,
        (
            "EnvLean.MetricFiberGeometry.Nonexpanding",
            "EnvLean.MetricFiberGeometry.section_noncontracting",
            "EnvLean.MetricFiberGeometry.section_isometry_of_nonexpanding",
        ),
        (
            "shortest-path closure of fiber separation gives six positive finite quotient metrics",
            "each of the six release maps is nonexpanding for its derived quotient metric",
            "nonexpanding releases force every right-inverse section to be noncontracting",
            "all six Work-162 finite transports are isometries within each release fiber",
            "Work-163 comparison cells carry an exact broken-path excess for every declared metric schema",
        ),
        (
            "no one metric is canonical across the five representations",
            "metric-relative uniqueness is not a basis-free or symmetry-invariant section",
            "the factor generator and full-record metrics are not identified",
            "broken-path slack is not named an angle or curvature invariant",
            "minimum inter-fiber separation is not assumed to satisfy the triangle inequality",
            "no metric is supplied for the P4 chain tower in this work",
        ), "",
    ))


def build_work164_metric_fiber_geometry_report():
    report = _assemble()
    if not verify_work164_metric_fiber_geometry_report(
        report, replay_sources=False, require_frozen_digest=False,
    ):
        raise AssertionError("invalid Work164 metric report")
    return report


def verify_work164_metric_fiber_geometry_report(
    report, *, replay_sources=True, require_frozen_digest=True,
):
    try:
        if type(report) is not Work164MetricFiberGeometryReport:
            return False
        if report != _seal(replace(report, digest="")) or report != _assemble():
            return False
        if (require_frozen_digest and EXPECTED_REPORT_DIGEST != "TO_FREEZE"
                and report.digest != EXPECTED_REPORT_DIGEST):
            return False
        if report.identifier != WORK164_IDENTIFIER or report.source_pins != SOURCE_PINS:
            return False
        if replay_sources and not _pins_valid(report.source_pins):
            return False
        if report.source_report_digests != tuple(pin.report_digest for pin in SOURCE_PINS):
            return False
        expected_schemas = (
            ("root-erasure", 18, 14, ((0, 10), (1, 2), (2, 2)),
             ((0, 14), (2, 54), (3, 48), (4, 64), (5, 16))),
            ("path-sink", 8, 4, ((0, 2), (1, 1), (2, 1)),
             ((0, 4), (1, 12))),
            ("factor", 81, 27, ((1, 27),),
             ((0, 27), (1, 162), (2, 324), (3, 216))),
            ("factor", 81, 27, ((1, 9), (3, 18)),
             ((0, 27), (1, 90), (2, 108), (3, 144), (4, 216), (5, 144))),
            ("coefficient-work2", 16, 2, ((3, 2),), ((0, 2), (1, 2))),
            ("coefficient-current", 8, 2, ((2, 2),), ((0, 2), (1, 2))),
        )
        for schema, expected in zip(report.schemas, expected_schemas, strict=True):
            lane, source, target, diameters, distances = expected
            if not (
                (schema.lane, schema.source_count, schema.target_count,
                 schema.fiber_diameter_profile, schema.quotient_distance_profile)
                == (lane, source, target, diameters, distances)
                and schema.raw_separation_triangle_failures == 0
                and schema.closure_shortened_ordered_pairs == 0
                and schema.quotient_metric_axiom_failures == 0
                and schema.release_nonexpanding_failures == 0
                and schema.release_nonexpanding_checks == source ** 2
                and schema.quotient_is_metric
            ):
                return False
        expected_sections = (
            (16, ((2, 1, 16),), (2, 1), 18, 1, 0),
            (8, ((1, 1, 1), (2, 1, 5), (3, 1, 2)), (1, 1), 0, 1, 1),
            (3, ((2, 1, 3),), (2, 1), 243, 3, 0),
            (3, ((4, 1, 3),), (4, 1), 459, 1, 0),
            (8, ((1, 1, 1), (2, 1, 3), (3, 1, 3), (4, 1, 1)),
             (1, 1), 0, 1, 1),
            (4, ((1, 1, 1), (2, 1, 2), (3, 1, 1)), (1, 1), 0, 1, 1),
        )
        for census, expected in zip(report.section_censuses,
                                    expected_sections, strict=True):
            count, profile, minimum, total, joint_count, isometric = expected
            if not (
                census.candidate_count == len(census.candidates) == count
                and census.dilation_profile == profile
                and census.minimum_dilation == minimum
                and census.minimum_total_excess == total
                and len(census.joint_minimizers) == joint_count
                and census.isometric_section_count == isometric
                and census.unique_joint_optimum == (joint_count == 1)
                and (census.selected_section is not None) == (joint_count == 1)
                and census.metric_relative_selection_only
                and not census.unqualified_canonical_section_claimed
            ):
                return False
        expected_slack = (
            (42, ((0, 34), (2, 4), (4, 4)), 24),
            (74, ((0, 40), (1, 10), (2, 18), (3, 2), (4, 4)), 68),
            (729, ((0, 405), (1, 162), (2, 162)), 486),
            (729, ((0, 405), (1, 54), (2, 54), (3, 108), (6, 108)), 1134),
            (1024, ((0, 432), (2, 432), (4, 144), (6, 16)), 1536),
            (128, ((0, 72), (2, 48), (4, 8)), 128),
        )
        for geometry, expected in zip(report.comparison_geometries,
                                      expected_slack, strict=True):
            cells, profile, total = expected
            if not (
                geometry.cell_count == geometry.supplied_cell_matches == cells
                and geometry.triangle_checks == cells
                and geometry.triangle_failures == 0
                and geometry.slack_profile == profile
                and geometry.geodesic_cell_count + geometry.bent_cell_count == cells
                and geometry.total_path_excess == total
                and not geometry.angle_or_curvature_claimed
            ):
                return False
        transport_expected = (
            (6561, 0, 243, 0, True), (6561, 2916, 243, 0, False),
            (256, 128, 128, 0, False), (64, 32, 32, 0, False),
            (4, 0, 4, 0, True), (4, 0, 4, 0, True),
        )
        if not all(
            (row.global_pair_checks, row.global_distance_changes,
             row.fiber_pair_checks, row.fiber_distance_changes,
             row.globally_isometric) == expected
            and row.fiberwise_isometric
            for row, expected in zip(report.transports, transport_expected, strict=True)
        ):
            return False
        control = report.raw_separation_control
        return (
            (control.raw_triangle_checks, control.raw_triangle_failures,
             control.closure_shortened_ordered_pairs, control.maximum_shortening)
                == (27, 2, 2, 8)
            and control.witness[3:] == (10, 1, 1)
            and not control.raw_separation_is_metric and control.path_closure_is_metric
            and (report.release_lane_count, report.metric_schema_count,
                 report.natural_metric_candidate_count) == (5, 6, 6)
            and (report.section_candidate_count, report.section_pair_checks,
                 report.uniquely_selected_schema_count, report.isometric_section_count)
                == (42, 3622, 5, 3)
            and (report.comparison_cell_metric_evaluations,
                 report.comparison_triangle_failures,
                 report.geodesic_comparison_cells, report.bent_comparison_cells,
                 report.total_comparison_path_excess)
                == (2726, 0, 1388, 1338, 3376)
            and (report.transport_schema_count, report.transport_global_pair_checks,
                 report.transport_global_distance_changes,
                 report.transport_fiber_pair_checks,
                 report.transport_fiber_distance_changes)
                == (6, 13450, 3076, 654, 0)
            and report.every_release_nonexpanding
            and report.every_transport_fiberwise_isometric
            and not report.one_metric_canonical_across_representations_claimed
            and not report.metric_selection_basis_free_claimed
            and not report.comparison_slack_called_angle_or_curvature
            and len(report.formal_declarations) == 3
            and len(report.promoted_claims) == 5
            and len(report.retained_nonclaims) == 6
        )
    except (AssertionError, AttributeError, IndexError, KeyError,
            RuntimeError, TypeError, ValueError, ZeroDivisionError):
        return False


def focused_attacks(report):
    attacks = (
        replace(report, every_release_nonexpanding=False),
        replace(report, metric_selection_basis_free_claimed=True),
        replace(report, comparison_slack_called_angle_or_curvature=True),
        replace(report, comparison_triangle_failures=1),
        replace(report, transports=report.transports[:-1]),
        replace(report, schemas=report.schemas[:-1]),
        replace(report, raw_separation_control=replace(
            report.raw_separation_control, raw_separation_is_metric=True)),
        replace(report, section_censuses=report.section_censuses[:-1] + (replace(
            report.section_censuses[-1], selected_section=None),)),
        replace(report, comparison_geometries=report.comparison_geometries[:-1] + (
            replace(report.comparison_geometries[-1], angle_or_curvature_claimed=True),)),
        replace(report, transport_fiber_distance_changes=1),
    )
    return tuple(not verify_work164_metric_fiber_geometry_report(
        attack, replay_sources=False, require_frozen_digest=False,
    ) for attack in attacks)


def self_check():
    report = build_work164_metric_fiber_geometry_report()
    if not verify_work164_metric_fiber_geometry_report(report):
        raise AssertionError("Work164 verification failed")
    if not all(focused_attacks(report)):
        raise AssertionError("Work164 focused attack accepted")
    return report


if __name__ == "__main__":
    result = self_check()
    print(result.identifier)
    print(result.digest)
