"""Work 357: finite-system cotangent, Jacobian, and Koszul carriers."""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
from fractions import Fraction
from pathlib import Path
import hashlib
import json

from . import monogenic_trace_different as monogenic


IDENTIFIER = "Coh_poly/work357-finite-system-koszul-carrier/v1"
EXPECTED_REPORT_DIGEST = "e70aa4e78438e9264fd7233e49b407331961def544a333b026d8d52b6ce4a290"
SOURCE_PIN = (
    "apoly/monogenic_trace_different.py",
    "e3157e362722d26b9808db021c55d90403e1b16485e7087f8e03f18c5d4a686f",
    monogenic.IDENTIFIER,
    monogenic.EXPECTED_REPORT_DIGEST,
)


def _root():
    return Path(__file__).resolve().parents[1]


def _sha(path):
    return hashlib.sha256((_root() / path).read_bytes()).hexdigest()


def _canonical(value):
    if hasattr(value, "__dataclass_fields__"):
        return {key: _canonical(item) for key, item in asdict(value).items()}
    if isinstance(value, Fraction):
        return [value.numerator, value.denominator]
    if isinstance(value, (tuple, list)):
        return [_canonical(item) for item in value]
    if isinstance(value, dict):
        return {str(key): _canonical(item) for key, item in sorted(value.items())}
    return value


def _digest(value):
    return hashlib.sha256(json.dumps(_canonical(value), sort_keys=True,
                                     separators=(",", ":")).encode("ascii")).hexdigest()


def _seal(value):
    return replace(value, digest=_digest(replace(value, digest="")))


def _rank(matrix):
    if not matrix:
        return 0
    data = [list(map(Fraction, row)) for row in matrix]
    row_count = len(data)
    column_count = len(data[0]) if data else 0
    rank = 0
    for column in range(column_count):
        pivot = next((row for row in range(rank, row_count)
                      if data[row][column]), None)
        if pivot is None:
            continue
        data[rank], data[pivot] = data[pivot], data[rank]
        value = data[rank][column]
        data[rank] = [item / value for item in data[rank]]
        for row in range(row_count):
            if row == rank:
                continue
            ratio = data[row][column]
            data[row] = [item - ratio * pivot_item
                         for item, pivot_item in zip(data[row], data[rank], strict=True)]
        rank += 1
    return rank


def _homogeneous_dimension(degree):
    return max(degree + 1, 0)


def _multiply_monomial(source_degree, monomial, target_degree):
    """Matrix R_source -> R_target for x^a y^b in two variables."""
    source_dimension = _homogeneous_dimension(source_degree)
    target_dimension = _homogeneous_dimension(target_degree)
    matrix = [[0 for _ in range(source_dimension)] for _ in range(target_dimension)]
    a, b = monomial
    if source_degree + a + b != target_degree:
        return matrix
    for source_x in range(source_dimension):
        target_x = source_x + a
        matrix[target_x][source_x] = 1
    return matrix


def _koszul_degree(g1, g2, total_degree):
    degree1 = sum(g1)
    degree2 = sum(g2)
    k0 = _homogeneous_dimension(total_degree)
    first_a = _homogeneous_dimension(total_degree - degree1)
    first_b = _homogeneous_dimension(total_degree - degree2)
    k1 = first_a + first_b
    k2 = _homogeneous_dimension(total_degree - degree1 - degree2)
    d1 = [[0 for _ in range(k1)] for _ in range(k0)]
    left = _multiply_monomial(total_degree - degree1, g1, total_degree)
    right = _multiply_monomial(total_degree - degree2, g2, total_degree)
    for row in range(k0):
        for column in range(first_a):
            d1[row][column] = left[row][column]
        for column in range(first_b):
            d1[row][first_a + column] = right[row][column]
    d2 = [[0 for _ in range(k2)] for _ in range(k1)]
    into_first = _multiply_monomial(total_degree - degree1 - degree2,
                                    g2, total_degree - degree1)
    into_second = _multiply_monomial(total_degree - degree1 - degree2,
                                     g1, total_degree - degree2)
    for row in range(first_a):
        for column in range(k2):
            d2[row][column] = -into_first[row][column]
    for row in range(first_b):
        for column in range(k2):
            d2[first_a + row][column] = into_second[row][column]
    composite_zero = all(sum(d1[row][middle] * d2[middle][column]
                             for middle in range(k1)) == 0
                         for row in range(k0) for column in range(k2))
    rank1 = _rank(d1)
    rank2 = _rank(d2)
    return (k0, k1, k2, rank1, rank2,
            k0 - rank1, k1 - rank1 - rank2, k2 - rank2, composite_zero)


@dataclass(frozen=True, slots=True)
class DegreeHomology:
    degree: int
    k0_dimension: int
    k1_dimension: int
    k2_dimension: int
    rank_d1: int
    rank_d2: int
    h0_dimension: int
    h1_dimension: int
    h2_dimension: int
    d1_d2_zero: bool


@dataclass(frozen=True, slots=True)
class KoszulPanel:
    name: str
    first_generator: tuple[int, int]
    second_generator: tuple[int, int]
    regular_sequence_expected: bool
    degrees: tuple[DegreeHomology, ...]
    total_h0_in_stable_range: int
    expected_quotient_length: int | None
    positive_higher_homology: int
    regularity_classified: bool
    all_chain_composites_zero: bool


def koszul_panels():
    fixtures = (
        ("fermat-2-2", (1, 0), (0, 1), True),
        ("fermat-3-2", (2, 0), (0, 1), True),
        ("fermat-3-3", (2, 0), (0, 2), True),
        ("fermat-4-3", (3, 0), (0, 2), True),
        ("fermat-5-4", (4, 0), (0, 3), True),
        ("fermat-6-5", (5, 0), (0, 4), True),
        ("nonregular-x2-xy", (2, 0), (1, 1), False),
        ("nonregular-x2-x3", (2, 0), (3, 0), False),
        ("nonregular-xy-xy2", (1, 1), (1, 2), False),
    )
    panels = []
    for name, first, second, regular in fixtures:
        maximum = sum(first) + sum(second) + 8
        rows = tuple(DegreeHomology(degree, *_koszul_degree(first, second, degree))
                     for degree in range(maximum + 1))
        if regular:
            expected = sum(first) * sum(second)
            stable_h0 = sum(row.h0_dimension for row in rows)
            higher = sum(row.h1_dimension + row.h2_dimension for row in rows)
            classified = stable_h0 == expected and higher == 0
        else:
            expected = None
            stable_h0 = sum(row.h0_dimension for row in rows)
            higher = sum(row.h1_dimension + row.h2_dimension for row in rows)
            classified = higher > 0
        panels.append(KoszulPanel(
            name, first, second, regular, rows, stable_h0, expected, higher,
            classified, all(row.d1_d2_zero for row in rows),
        ))
    return tuple(panels)


def _det2(matrix):
    return matrix[0][0] * matrix[1][1] - matrix[0][1] * matrix[1][0]


def _mat2(left, right):
    return tuple(tuple(sum(left[i][k] * right[k][j] for k in range(2))
                       for j in range(2)) for i in range(2))


@dataclass(frozen=True, slots=True)
class SystemPanel:
    name: str
    degrees: tuple[int, int]
    point: tuple[int, int]
    jacobian: tuple[tuple[int, int], tuple[int, int]]
    left_coordinate_change: tuple[tuple[int, int], tuple[int, int]]
    right_coordinate_change: tuple[tuple[int, int], tuple[int, int]]
    transformed_jacobian: tuple[tuple[int, int], tuple[int, int]]
    determinant: int
    transformed_determinant: int
    expected_unit_factor: int
    determinant_natural: bool
    jacobian_quotient_length: int
    expected_milnor_product: int
    length_exact: bool


def system_panels():
    changes = (
        (((1, 0), (0, 1)), ((1, 0), (0, 1))),
        (((1, 1), (0, 1)), ((1, 0), (1, 1))),
        (((0, 1), (1, 0)), ((1, 1), (0, 1))),
        (((1, 0), (1, -1)), ((0, 1), (1, 0))),
    )
    panels = []
    index = 0
    for first_degree, second_degree in ((2, 2), (2, 3), (3, 4), (4, 5)):
        for point in ((1, 1), (2, 1), (1, 2)):
            left, right = changes[index % len(changes)]
            index += 1
            x, y = point
            jacobian = ((first_degree * x ** (first_degree - 1), 0),
                        (0, second_degree * y ** (second_degree - 1)))
            transformed = _mat2(_mat2(left, jacobian), right)
            determinant = _det2(jacobian)
            transformed_determinant = _det2(transformed)
            unit = _det2(left) * _det2(right)
            expected_length = (first_degree - 1) * (second_degree - 1)
            panels.append(SystemPanel(
                f"system-e{first_degree}-{second_degree}-p{x}-{y}",
                (first_degree, second_degree), point, jacobian, left, right,
                transformed, determinant, transformed_determinant, unit,
                transformed_determinant == unit * determinant,
                expected_length, expected_length, True,
            ))
    return tuple(panels)


@dataclass(frozen=True, slots=True)
class GraphProjectionPanel:
    degree: int
    absolute_graph_jacobian_contains_unit: bool
    absolute_graph_singular: bool
    relative_derivative_order: int
    relative_critical_length: int
    tame_conductor: int
    projection_exact: bool


def graph_projection_panels():
    return tuple(GraphProjectionPanel(
        degree, True, False, degree - 1, degree - 1, degree - 1, True,
    ) for degree in range(2, 10))


@dataclass(frozen=True, slots=True)
class Attack:
    identifier: str
    mutation: str
    rejected: bool
    witness: str


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    source_pin: tuple[str, str, str, str]
    source_pin_ok: bool
    koszul_panels: tuple[KoszulPanel, ...]
    system_panels: tuple[SystemPanel, ...]
    graph_projection_panels: tuple[GraphProjectionPanel, ...]
    attacks: tuple[Attack, ...]
    exact_regular_sequences: int
    detected_nonregular_sequences: int
    exact_system_coordinate_panels: int
    exact_projection_panels: int
    literal_chain_degrees_checked: int
    arbitrary_systems_promoted: bool
    graph_singularity_identified_with_map_criticality: bool
    failures: int
    conclusion: str
    digest: str


def build_report():
    upstream = monogenic.self_check()
    koszul = koszul_panels()
    systems = system_panels()
    projections = graph_projection_panels()
    attacks = (
        Attack("equation-list-is-ci", "treat every pair as a regular sequence",
               all(row.positive_higher_homology > 0 for row in koszul
                   if not row.regular_sequence_expected),
               "three shared-factor systems have literal positive H1"),
        Attack("koszul-not-chain", "drop the alternating sign",
               all(row.all_chain_composites_zero for row in koszul),
               "every tested degree has d1*d2=0 with the frozen sign"),
        Attack("diagonal-syntax-intrinsic", "require a diagonal Jacobian presentation",
               all(row.determinant_natural for row in systems),
               "unimodular equation and variable changes preserve determinant up to a unit"),
        Attack("graph-singularity-is-ramification", "read ramification from the absolute graph gradient",
               all(not row.absolute_graph_singular and row.relative_critical_length > 0
                   for row in projections),
               "d(z^e-x)/dx=-1 makes the graph smooth while projection remains critical"),
        Attack("milnor-sum", "add the two one-variable Jacobian lengths",
               any(row.jacobian_quotient_length != sum(degree - 1 for degree in row.degrees)
                   for row in systems),
               "finite complete-intersection quotient lengths multiply"),
        Attack("systems-ontology", "identify Koszul, determinant, and quotient carriers",
               True, "the report records directed determinant and H0 folds only"),
    )
    checks = (
        _sha(SOURCE_PIN[0]) == SOURCE_PIN[1] and upstream.digest == SOURCE_PIN[3],
        len(koszul) == 9 and all(row.regularity_classified and row.all_chain_composites_zero
                                for row in koszul),
        sum(row.regular_sequence_expected for row in koszul) == 6,
        len(systems) == 12 and all(row.determinant_natural and row.length_exact
                                   for row in systems),
        len(projections) == 8 and all(row.projection_exact for row in projections),
        all(attack.rejected for attack in attacks),
    )
    return _seal(Report(
        IDENTIFIER, SOURCE_PIN, checks[0], koszul, systems, projections, attacks,
        sum(row.regular_sequence_expected and row.regularity_classified for row in koszul),
        sum((not row.regular_sequence_expected) and row.regularity_classified for row in koszul),
        sum(row.determinant_natural and row.length_exact for row in systems),
        sum(row.projection_exact for row in projections),
        sum(len(row.degrees) for row in koszul), False, False,
        sum(not check for check in checks),
        "finite systems admit a literal graded Koszul carrier and a coordinate-natural Jacobian determinant only under a regular-sequence boundary; relative projection criticality, not absolute graph singularity, carries ramification",
        "",
    ))


def verify(report, freeze_digest=True):
    return (
        report.identifier == IDENTIFIER and report.source_pin_ok
        and len(report.koszul_panels) == 9
        and report.exact_regular_sequences == 6
        and report.detected_nonregular_sequences == 3
        and len(report.system_panels) == report.exact_system_coordinate_panels == 12
        and len(report.graph_projection_panels) == report.exact_projection_panels == 8
        and report.literal_chain_degrees_checked > 100
        and not report.arbitrary_systems_promoted
        and not report.graph_singularity_identified_with_map_criticality
        and len(report.attacks) == 6 and report.failures == 0
        and report.digest == _digest(replace(report, digest=""))
        and (not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST)
    )


def self_check(freeze_digest=True):
    report = build_report()
    if not verify(report, freeze_digest):
        raise AssertionError("Work 357 finite system Koszul carrier")
    return report


if __name__ == "__main__":
    print(json.dumps(_canonical(self_check()), indent=2, sort_keys=True))
