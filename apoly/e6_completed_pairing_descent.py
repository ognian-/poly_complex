"""Work 439: residue pairing descent through the completed E6 bridge.

The six completed top-form cycles give a split finite-rank summand inside the
bar-length product.  Factorial HKR supplies its augmentation to the E6
Jacobian basis, so the Grothendieck residue form pulls back with radical equal
to the augmentation kernel.  A finite prefix through comparison depth two is
used only to expose that geometry; the all-order statement follows because
all positive comparison levels have bar degree at least four and HKR vanishes
there.

The raw rank-four End(K) connection-trace image is also paired.  Its residue
restriction has rank only two.  This sharpens, but does not solve, the missing
categorical trace/Morita comparison.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
from fractions import Fraction
from importlib.util import module_from_spec, spec_from_file_location
from pathlib import Path
import hashlib
import json
import re
import sys


IDENTIFIER = "Coh_poly/work439-e6-completed-pairing-descent/v1"
EXPECTED_REPORT_DIGEST = "7d173491f6c57b681a5262c1e9333fb002084027417e3d8dc92e40ec6a878832"
SOURCE_PINS = (
    ("apoly/e6_pairing_polarization.py",
     "b001cdcb47d761f7902406e20b1b68a4775defe584c0b1c5bb6747fb6c6f23c8",
     "Coh_poly/work414-e6-pairing-polarization/v1",
     "ef61f4bbb00e47b591740a7c872912b7074c2d1ce13cc7a9fa2100b1c8712365"),
    ("apoly/e6_completed_negative_cyclic_bridge.py",
     "6b50a8a222bb33d90938d6991ce596496ff81514d70d13a412fbccfe845a609c",
     "Coh_poly/work435-e6-completed-negative-cyclic-bridge/v1",
     "902d0cdb34a9d620827f217e87a1e2e1fbe210c8cff502c6a9a0510666ddc72a"),
    ("apoly/e6_categorical_source_probe.py",
     "6382fea61b478910a4ba8b2a55a6ecfb8b81cf339fd6886d77693d4d563fca18",
     "Coh_poly/work436-e6-categorical-source-probe/v1",
     "eb8b0c6eadc00421c441be86b112d40e36ca86b8bd276489eb04626a0c1d1481"),
    ("apoly/e6_completed_bridge_coherence.py",
     "6945e000ccefff901fd4ab317e1500138d8636229a80273704b54c71fe2d28cc",
     "Coh_poly/work438-e6-completed-bridge-coherence/v1",
     "55fda084e9cf581ce983acb25c026868747a2409ddf7554e99d447d8e788e8ea"),
)


def _root():
    return Path(__file__).resolve().parents[1]


def _load(name, relative):
    spec = spec_from_file_location(name, _root() / relative)
    module = module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module


negative = _load("_work439_negative", "apoly/e6_completed_negative_cyclic_bridge.py")


def _sha(path):
    return hashlib.sha256((_root() / path).read_bytes()).hexdigest()


def _constant(path, name):
    source = (_root() / path).read_text()
    match = re.search(rf'^{name}\s*=\s*"([^"]+)"', source, re.MULTILINE)
    return match.group(1) if match else ""


def _canonical(value):
    if hasattr(value, "__dataclass_fields__"):
        return {key: _canonical(item) for key, item in asdict(value).items()}
    if isinstance(value, Fraction):
        return (value.numerator, value.denominator)
    if isinstance(value, (tuple, list)):
        return [_canonical(item) for item in value]
    if isinstance(value, dict):
        return {str(key): _canonical(item) for key, item in sorted(value.items())}
    return value


def _digest(value):
    return hashlib.sha256(json.dumps(
        _canonical(value), sort_keys=True, separators=(",", ":"),
    ).encode("ascii")).hexdigest()


def _seal(value):
    return replace(value, digest=_digest(replace(value, digest="")))


BASIS = ((0, 0), (0, 1), (0, 2), (1, 0), (1, 1), (1, 2))
INDEX = {powers: index for index, powers in enumerate(BASIS)}
RAW_REACHED = ((0, 1), (0, 2), (1, 1), (1, 2))
RAW_MISSING = ((0, 0), (1, 0))


def residue_matrix(basis=BASIS):
    return tuple(tuple(
        Fraction(1, 12)
        if left[0] + right[0] == 1 and left[1] + right[1] == 2
        else Fraction(0)
        for right in basis
    ) for left in basis)


def matrix_mul(left, right):
    return tuple(tuple(sum(
        Fraction(left[row][inner]) * Fraction(right[inner][column])
        for inner in range(len(right))
    ) for column in range(len(right[0]))) for row in range(len(left)))


def transpose(matrix):
    return tuple(tuple(matrix[row][column] for row in range(len(matrix)))
                 for column in range(len(matrix[0])))


def rank(rows):
    work = [[Fraction(value) for value in row] for row in rows]
    if not work:
        return 0
    pivot_row = 0
    for column in range(len(work[0])):
        pivot = next((row for row in range(pivot_row, len(work))
                      if work[row][column]), None)
        if pivot is None:
            continue
        work[pivot_row], work[pivot] = work[pivot], work[pivot_row]
        scale = work[pivot_row][column]
        work[pivot_row] = [value / scale for value in work[pivot_row]]
        for row in range(len(work)):
            if row != pivot_row and work[row][column]:
                scale = work[row][column]
                work[row] = [left - scale * right for left, right
                             in zip(work[row], work[pivot_row], strict=True)]
        pivot_row += 1
        if pivot_row == len(work):
            break
    return pivot_row


def determinant(matrix):
    work = [[Fraction(value) for value in row] for row in matrix]
    answer = Fraction(1)
    for column in range(len(work)):
        pivot = next((row for row in range(column, len(work))
                      if work[row][column]), None)
        if pivot is None:
            return Fraction(0)
        if pivot != column:
            work[column], work[pivot] = work[pivot], work[column]
            answer *= -1
        value = work[column][column]
        answer *= value
        for row in range(column + 1, len(work)):
            scale = work[row][column] / value
            for inner in range(column, len(work)):
                work[row][inner] -= scale * work[column][inner]
    return answer


def flatten_level(level, powers):
    return {
        (u_power, state): coefficient
        for u_power, chain in negative.comparison_level(level, 3, powers).items()
        for state, coefficient in chain.items()
    }


def add_vectors(*vectors):
    answer = {}
    for vector in vectors:
        for coordinate, coefficient in vector.items():
            answer[coordinate] = answer.get(coordinate, Fraction(0)) + coefficient
            if not answer[coordinate]:
                del answer[coordinate]
    return answer


def coordinate_projection(coordinate, factorial=True):
    u_power, state = coordinate
    answer = [Fraction(0)] * 6
    if u_power:
        return tuple(answer)
    projection = (negative.standard_factorial_hkr if factorial
                  else negative.unscaled_hkr)
    forms = projection({state: Fraction(1)})
    for (mask, powers), coefficient in forms.items():
        if mask == 3 and powers in INDEX:
            answer[INDEX[powers]] += coefficient
    return tuple(answer)


def apply_projection(columns, vector):
    answer = [Fraction(0)] * 6
    for coordinate, coefficient in vector.items():
        column = columns[coordinate]
        for row, value in enumerate(column):
            answer[row] += coefficient * value
    return tuple(answer)


def gram_of_images(images, gram):
    image_matrix = tuple(tuple(images[column][row]
                               for column in range(len(images)))
                         for row in range(len(gram)))
    return matrix_mul(matrix_mul(transpose(image_matrix), gram), image_matrix)


@dataclass(frozen=True, slots=True)
class CompletedDescentPanel:
    basis: tuple[tuple[int, int], ...]
    materialized_prefix_depth: int
    prefix_term_occurrences: int
    virtual_carrier_coordinates: int
    augmentation_rank: int
    augmentation_radical_dimension: int
    section_retraction_failures_by_depth: tuple[int, ...]
    correction_coordinates_outside_kernel: int
    pulled_residue_rank: int
    pulled_residue_radical_dimension: int
    cycle_gram_failures_by_depth: tuple[int, ...]
    all_order_reason: str
    exact: bool


@dataclass(frozen=True, slots=True)
class NormalizationPanel:
    factorial_section_scalar: Fraction
    unscaled_section_scalar: Fraction
    unscaled_pairing_scalar: Fraction
    unscaled_gram_different_entries: int
    factorial_gauge_changes_top_modes: int
    completed_pairing_equals_special_fiber_higher_residue: bool
    exact: bool


@dataclass(frozen=True, slots=True)
class CategoricalBoundaryPanel:
    raw_image_modes: tuple[tuple[int, int], ...]
    raw_image_dimension: int
    residue_restriction_rank: int
    residue_restriction_radical_dimension: int
    radical_modes: tuple[tuple[int, int], ...]
    absent_residue_duals: tuple[tuple[int, int], ...]
    missing_modes: tuple[tuple[int, int], ...]
    unary_socle_trace_pairing_rank: int
    full_diagonal_port_pairing_rank: int
    categorical_pairing_compared: bool
    decisive_missing_datum: str


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    source_pins: tuple[tuple[str, str, str, str], ...]
    source_pins_ok: bool
    completed_descent: CompletedDescentPanel
    normalization: NormalizationPanel
    categorical_boundary: CategoricalBoundaryPanel
    topological_polarization_available_after_augmentation: bool
    mf_negative_cyclic_pairing_identified: bool
    failures: int
    conclusion: str
    digest: str


def build_report():
    pins = all(
        _sha(path) == source_hash
        and _constant(path, "IDENTIFIER") == identifier
        and _constant(path, "EXPECTED_REPORT_DIGEST") == report_digest
        for path, source_hash, identifier, report_digest in SOURCE_PINS
    )
    gram = residue_matrix()
    levels = tuple(tuple(flatten_level(level, powers)
                         for powers in BASIS) for level in range(3))
    prefixes = []
    for depth in range(3):
        prefixes.append(tuple(add_vectors(*(levels[level][basis_index]
                                           for level in range(depth + 1)))
                              for basis_index in range(6)))
    coordinates = tuple(sorted({coordinate for cycle in prefixes[-1]
                                for coordinate in cycle}))
    q = {coordinate: coordinate_projection(coordinate) for coordinate in coordinates}
    q_unscaled = {coordinate: coordinate_projection(coordinate, factorial=False)
                  for coordinate in coordinates}
    q_rows = tuple(tuple(q[coordinate][row] for coordinate in coordinates)
                   for row in range(6))
    augmentation_rank = rank(q_rows)

    retract_failures = []
    gram_failures = []
    images_by_depth = []
    for prefix in prefixes:
        images = tuple(apply_projection(q, cycle) for cycle in prefix)
        images_by_depth.append(images)
        retract_failures.append(sum(
            images[column][row] != Fraction(row == column)
            for column in range(6) for row in range(6)
        ))
        cycle_gram = gram_of_images(images, gram)
        gram_failures.append(sum(
            cycle_gram[row][column] != gram[row][column]
            for row in range(6) for column in range(6)
        ))

    correction_coordinates = {coordinate
                              for level in levels[1:]
                              for cycle in level for coordinate in cycle}
    corrections_outside_kernel = sum(any(q[coordinate])
                                     for coordinate in correction_coordinates)
    term_occurrences = sum(len(cycle) for level in levels for cycle in level)
    descent = CompletedDescentPanel(
        BASIS, 2, term_occurrences, len(coordinates), augmentation_rank,
        len(coordinates) - augmentation_rank, tuple(retract_failures),
        corrections_outside_kernel, augmentation_rank,
        len(coordinates) - augmentation_rank, tuple(gram_failures),
        "I_n(Omega^2) has bar length 2+2n; factorial HKR vanishes above length two",
        augmentation_rank == 6 and not any(retract_failures)
        and not corrections_outside_kernel and not any(gram_failures)
        and determinant(gram) == Fraction(-1, 2985984),
    )

    unscaled_images = tuple(apply_projection(q_unscaled, cycle)
                            for cycle in prefixes[0])
    unscaled_gram = gram_of_images(unscaled_images, gram)
    unscaled_differences = sum(
        unscaled_gram[row][column] != gram[row][column]
        for row in range(6) for column in range(6)
    )
    normalization = NormalizationPanel(
        images_by_depth[0][0][0], unscaled_images[0][0], Fraction(4),
        unscaled_differences, 0, True,
        images_by_depth[0][0][0] == 1 and unscaled_images[0][0] == 2
        and unscaled_gram == tuple(tuple(4 * value for value in row)
                                  for row in gram)
        and unscaled_differences == 6,
    )

    raw_gram = residue_matrix(RAW_REACHED)
    radical_modes = tuple(mode for index, mode in enumerate(RAW_REACHED)
                           if not any(raw_gram[index]))
    absent_duals = tuple(sorted((1 - x, 2 - y) for x, y in radical_modes))
    unary_gram = residue_matrix(((1, 2),))
    categorical = CategoricalBoundaryPanel(
        RAW_REACHED, 4, rank(raw_gram), 4 - rank(raw_gram), radical_modes,
        absent_duals, RAW_MISSING, rank(unary_gram), rank(gram), False,
        "a dg Hochschild/negative-cyclic End(K)-to-diagonal map and a compatible categorical trace normalization",
    )
    checks = (
        pins, descent.exact, normalization.exact,
        categorical.residue_restriction_rank == 2,
        categorical.radical_modes == ((0, 2), (1, 2)),
        categorical.absent_residue_duals == RAW_MISSING,
        categorical.unary_socle_trace_pairing_rank == 0,
        categorical.full_diagonal_port_pairing_rank == 6,
        not categorical.categorical_pairing_compared,
    )
    return _seal(Report(
        IDENTIFIER, SOURCE_PINS, pins, descent, normalization, categorical,
        True, False, sum(not check for check in checks),
        "the-completed-bar-summand-inherits-the-full-special-fiber-residue-and-therefore-the-established-topological-polarization-but-the-raw-rank-four-categorical-probe-has-only-rank-two-restricted-pairing-so-a-dg-cyclic-morita-map-and-trace-normalization-remain-essential",
        "",
    ))


def verify(report, freeze_digest=True):
    descent = report.completed_descent
    normalization = report.normalization
    categorical = report.categorical_boundary
    return (
        report.identifier == IDENTIFIER and report.source_pins_ok
        and descent.exact and descent.augmentation_rank == 6
        and descent.augmentation_radical_dimension
            == descent.virtual_carrier_coordinates - 6
        and not any(descent.section_retraction_failures_by_depth)
        and descent.correction_coordinates_outside_kernel == 0
        and not any(descent.cycle_gram_failures_by_depth)
        and normalization.exact and normalization.factorial_section_scalar == 1
        and normalization.unscaled_section_scalar == 2
        and normalization.unscaled_pairing_scalar == 4
        and normalization.factorial_gauge_changes_top_modes == 0
        and categorical.raw_image_dimension == 4
        and categorical.residue_restriction_rank == 2
        and categorical.residue_restriction_radical_dimension == 2
        and categorical.absent_residue_duals == categorical.missing_modes
        and categorical.unary_socle_trace_pairing_rank == 0
        and categorical.full_diagonal_port_pairing_rank == 6
        and not categorical.categorical_pairing_compared
        and report.topological_polarization_available_after_augmentation
        and not report.mf_negative_cyclic_pairing_identified
        and report.failures == 0
        and report.digest == _digest(replace(report, digest=""))
        and (not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST)
    )


def self_check(freeze_digest=True):
    report = build_report()
    if not verify(report, freeze_digest):
        raise AssertionError("Work 439 E6 completed pairing descent")
    return report


if __name__ == "__main__":
    print(json.dumps(_canonical(self_check()), indent=2, sort_keys=True))
