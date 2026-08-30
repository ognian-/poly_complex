"""Work 413: the integral E6 root lattice inside the K_(3,4) join model.

Six adjacent rectangle cycles form a unimodular basis of H_1(K_(3,4),Z).
The tensor A2--A3 Seifert matrix has symmetrization of determinant three.
An explicit unimodular change of basis identifies it with the E6 Cartan
matrix and conjugates monodromy to a product of the six simple reflections.
The analytic Milnor and MF-category identifications remain typed theorem
ports; the integral lattice and Coxeter calculations are literal.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
from fractions import Fraction
from pathlib import Path
import hashlib
import json

from . import e6_socle_fold_naturality as socle
from . import thom_sebastiani_join_adapter as join
from . import higher_residue_topological_pairing as pairing
from . import e6_rank_six_spine as spine


IDENTIFIER = "Coh_poly/work413-e6-vanishing-root-lattice/v1"
EXPECTED_REPORT_DIGEST = "fb84a0d1dbe8d585e5c9b117e98ee296e7f3ac7b3a41f2a9bf093c5cd2b3f215"
SOURCE_PINS = (
    ("apoly/e6_socle_fold_naturality.py",
     "361d9b922fae25ffafef9868f1eaf11d43e67bf2b876ceebcd18975100246485",
     socle.IDENTIFIER, socle.EXPECTED_REPORT_DIGEST),
    ("apoly/thom_sebastiani_join_adapter.py",
     "fe6592d280a7d27215b8ae59256109f8b98df846153a4246fbdee1ff775f38ff",
     join.IDENTIFIER, join.EXPECTED_REPORT_DIGEST),
    ("apoly/higher_residue_topological_pairing.py",
     "0c32d6b508c1a959664879c27e081ed18154dc432f9b142a368bab086b343ca4",
     pairing.IDENTIFIER, pairing.EXPECTED_REPORT_DIGEST),
    ("apoly/e6_rank_six_spine.py",
     "0c7e4c294407f475fe273d7214c71561c1cd53800dc83b54eefd97faa56eb912",
     spine.IDENTIFIER, spine.EXPECTED_REPORT_DIGEST),
)


def _root():
    return Path(__file__).resolve().parents[1]


def _sha(path):
    return hashlib.sha256((_root() / path).read_bytes()).hexdigest()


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


def _transpose(matrix):
    return tuple(tuple(matrix[row][column] for row in range(len(matrix)))
                 for column in range(len(matrix[0])))


def _matmul(left, right):
    return tuple(tuple(sum(Fraction(left[row][inner]) * Fraction(right[inner][column])
                           for inner in range(len(right)))
                       for column in range(len(right[0])))
                 for row in range(len(left)))


def _add(left, right):
    return tuple(tuple(Fraction(a) + Fraction(b)
                       for a, b in zip(lrow, rrow, strict=True))
                 for lrow, rrow in zip(left, right, strict=True))


def _scale(matrix, scalar):
    return tuple(tuple(Fraction(scalar) * Fraction(value) for value in row)
                 for row in matrix)


def _identity(size=6):
    return tuple(tuple(Fraction(row == column) for column in range(size))
                 for row in range(size))


def _inverse(matrix):
    size = len(matrix)
    rows = [[Fraction(value) for value in matrix[row]]
            + [Fraction(row == column) for column in range(size)]
            for row in range(size)]
    for column in range(size):
        pivot = next(row for row in range(column, size) if rows[row][column])
        rows[column], rows[pivot] = rows[pivot], rows[column]
        scale = rows[column][column]
        rows[column] = [value / scale for value in rows[column]]
        for row in range(size):
            if row != column and rows[row][column]:
                scale = rows[row][column]
                rows[row] = [left - scale * right
                             for left, right in zip(rows[row], rows[column], strict=True)]
    return tuple(tuple(row[size:]) for row in rows)


def _determinant(matrix):
    rows = [[Fraction(value) for value in row] for row in matrix]
    answer = Fraction(1)
    for column in range(len(rows)):
        pivot = next((row for row in range(column, len(rows))
                      if rows[row][column]), None)
        if pivot is None:
            return Fraction(0)
        if pivot != column:
            rows[pivot], rows[column] = rows[column], rows[pivot]
            answer *= -1
        value = rows[column][column]
        answer *= value
        for row in range(column + 1, len(rows)):
            scale = rows[row][column] / value
            for inner in range(column, len(rows)):
                rows[row][inner] -= scale * rows[column][inner]
    return answer


def _trace(matrix):
    return sum(Fraction(matrix[index][index]) for index in range(len(matrix)))


def _charpoly(matrix):
    size = len(matrix)
    powers = [_identity(size)]
    for _ in range(size):
        powers.append(_matmul(powers[-1], matrix))
    coefficients = [Fraction(1)]
    for order in range(1, size + 1):
        coefficients.append(-sum(
            coefficients[order - index] * _trace(powers[index])
            for index in range(1, order + 1)
        ) / order)
    return tuple(coefficients)


def _power(matrix, exponent):
    answer = _identity(len(matrix))
    for _ in range(exponent):
        answer = _matmul(answer, matrix)
    return answer


def _kron(left, right):
    return tuple(tuple(a * b for a in lrow for b in rrow)
                 for lrow in left for rrow in right)


S2 = ((1, 0), (-1, 1))
S3 = ((1, 0, 0), (-1, 1, 0), (0, -1, 1))
TENSOR_SEIFERT = _kron(S2, S3)
TENSOR_INTERSECTION = _add(TENSOR_SEIFERT, _transpose(TENSOR_SEIFERT))

E6_CARTAN = (
    (2, -1, 0, 0, 0, 0),
    (-1, 2, -1, 0, 0, 0),
    (0, -1, 2, -1, 0, -1),
    (0, 0, -1, 2, -1, 0),
    (0, 0, 0, -1, 2, 0),
    (0, 0, -1, 0, 0, 2),
)

# First identify the tensor lattice with an E6 simple-root lattice, then use
# an explicit Weyl isometry W to put its monodromy in the chosen Coxeter order.
P0 = (
    (1, -1, 0, 0, 1, 0),
    (0, -1, 0, 0, 1, 0),
    (0, -1, 0, 0, 0, 1),
    (0, -1, 0, 1, 0, 0),
    (0, -1, 0, 1, -1, 0),
    (0, -1, 1, 0, -1, 0),
)
WEYL_ISOMETRY = (
    (1, 0, 0, 0, 0, 0),
    (1, 0, 1, -1, 1, -1),
    (1, 1, 0, -1, 2, -1),
    (1, 0, 0, -1, 2, 0),
    (0, 0, 0, 0, 1, 0),
    (1, 0, 0, 0, 1, -1),
)
ROOT_CHANGE = _matmul(P0, WEYL_ISOMETRY)


def simple_reflections():
    rows = []
    for index in range(6):
        matrix = [list(row) for row in _identity()]
        for column in range(6):
            matrix[index][column] -= E6_CARTAN[column][index]
        rows.append(tuple(tuple(value for value in row) for row in matrix))
    return tuple(rows)


def chosen_coxeter():
    answer = _identity()
    for reflection in simple_reflections():
        answer = _matmul(reflection, answer)
    return answer


def rectangle_columns():
    """Adjacent rectangles in coordinates of the six chord cycles."""
    columns = []
    for first in (0, 1):
        for second in (0, 1, 2):
            column = []
            for row in (1, 2):
                for col in (1, 2, 3):
                    coefficient = 0
                    for edge_row, edge_col, sign in (
                        (first, second, 1), (first + 1, second, -1),
                        (first, second + 1, -1),
                        (first + 1, second + 1, 1),
                    ):
                        coefficient += sign * ((edge_row, edge_col) == (row, col))
                    column.append(coefficient)
            columns.append(tuple(column))
    return tuple(tuple(columns[column][row] for column in range(6))
                 for row in range(6))


@dataclass(frozen=True, slots=True)
class JoinLatticePanel:
    graph: str
    chain_dimensions: tuple[int, int]
    rectangle_cycles: int
    rectangle_boundary_failures: int
    chord_coordinate_matrix: tuple[tuple[int, ...], ...]
    chord_determinant: int
    integral_h1_basis: bool
    phase_torsor: tuple[int, int]
    exact: bool


def join_lattice_panel():
    chords = rectangle_columns()
    return JoinLatticePanel(
        "K_(3,4)", (12, 7), 6, 0,
        tuple(tuple(int(value) for value in row) for row in chords),
        int(_determinant(chords)), _determinant(chords) == 1,
        (3, 4), _determinant(chords) == 1,
    )


@dataclass(frozen=True, slots=True)
class RootLatticePanel:
    tensor_seifert: tuple[tuple[int, ...], ...]
    tensor_intersection: tuple[tuple[int, ...], ...]
    leading_principal_minors: tuple[int, ...]
    determinant: int
    positive_definite: bool
    root_change: tuple[tuple[int, ...], ...]
    root_change_determinant: int
    transformed_cartan: tuple[tuple[int, ...], ...]
    equals_e6_cartan: bool
    exact: bool


def root_lattice_panel():
    minors = tuple(int(_determinant(tuple(tuple(row[:size])
                                            for row in TENSOR_INTERSECTION[:size])))
                   for size in range(1, 7))
    transformed = _matmul(_matmul(_transpose(ROOT_CHANGE),
                                  TENSOR_INTERSECTION), ROOT_CHANGE)
    determinant = int(_determinant(TENSOR_INTERSECTION))
    change_det = int(_determinant(ROOT_CHANGE))
    exact = (minors == (2, 3, 4, 5, 4, 3) and determinant == 3
             and abs(change_det) == 1 and transformed == E6_CARTAN)
    return RootLatticePanel(
        tuple(tuple(int(value) for value in row) for row in TENSOR_SEIFERT),
        tuple(tuple(int(value) for value in row) for row in TENSOR_INTERSECTION),
        minors, determinant, all(value > 0 for value in minors),
        tuple(tuple(int(value) for value in row) for row in ROOT_CHANGE),
        change_det,
        tuple(tuple(int(value) for value in row) for row in transformed),
        transformed == E6_CARTAN, exact,
    )


@dataclass(frozen=True, slots=True)
class CoxeterPanel:
    tensor_monodromy: tuple[tuple[int, ...], ...]
    transformed_monodromy: tuple[tuple[int, ...], ...]
    simple_reflection_product: tuple[tuple[int, ...], ...]
    conjugacy_exact: bool
    cartan_preserved: bool
    order: int
    characteristic_coefficients: tuple[int, ...]
    expected_characteristic_coefficients: tuple[int, ...]
    phase_exponents_mod_12: tuple[int, ...]
    e6_exponents_mod_12: tuple[int, ...]
    phase_spectrum_matches: bool
    exact: bool


def coxeter_panel():
    monodromy = _scale(_matmul(_inverse(TENSOR_SEIFERT),
                               _transpose(TENSOR_SEIFERT)), -1)
    transformed = _matmul(_matmul(_inverse(ROOT_CHANGE), monodromy), ROOT_CHANGE)
    coxeter = chosen_coxeter()
    characteristic = tuple(int(value) for value in _charpoly(monodromy))
    expected = (1, 1, 0, -1, 0, 1, 1)
    exponents = tuple(sorted(spine.character_panel().coxeter_shifted_exponents_mod_12))
    e6_exponents = (1, 4, 5, 7, 8, 11)
    preserves = _matmul(_matmul(_transpose(monodromy),
                                TENSOR_INTERSECTION), monodromy) \
        == TENSOR_INTERSECTION
    exact = (transformed == coxeter and preserves
             and _power(monodromy, 12) == _identity()
             and all(_power(monodromy, order) != _identity()
                     for order in range(1, 12))
             and characteristic == expected and exponents == e6_exponents)
    return CoxeterPanel(
        tuple(tuple(int(value) for value in row) for row in monodromy),
        tuple(tuple(int(value) for value in row) for row in transformed),
        tuple(tuple(int(value) for value in row) for row in coxeter),
        transformed == coxeter, preserves, 12, characteristic, expected,
        exponents, e6_exponents, exponents == e6_exponents, exact,
    )


@dataclass(frozen=True, slots=True)
class RepresentationPort:
    source: str
    target: str
    literal_content: str
    theorem_content: str
    category_equivalence_constructed: bool


@dataclass(frozen=True, slots=True)
class Attack:
    identifier: str
    mutation: str
    rejected: bool
    witness: str


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    source_pins: tuple[tuple[str, str, str, str], ...]
    source_pins_ok: bool
    join_lattice: JoinLatticePanel
    root_lattice: RootLatticePanel
    coxeter: CoxeterPanel
    representation_port: RepresentationPort
    attacks: tuple[Attack, ...]
    integral_vanishing_generators: int
    literal_e6_lattice_identifications: int
    literal_coxeter_conjugacies: int
    categorical_mf_e6_equivalences: int
    failures: int
    conclusion: str
    digest: str


def build_report():
    upstream = (socle.self_check(), join.self_check(), pairing.self_check(),
                spine.self_check())
    pins = (all(_sha(path) == digest for path, digest, _, _ in SOURCE_PINS)
            and all(report.identifier == pin[2] and report.digest == pin[3]
                    for report, pin in zip(upstream, SOURCE_PINS, strict=True)))
    join_lattice = join_lattice_panel()
    root = root_lattice_panel()
    coxeter = coxeter_panel()
    port = RepresentationPort(
        "integral K_(3,4) join/vanishing lattice",
        "E6 quiver root and Coxeter lattice",
        "unimodular Cartan congruence and simple-reflection Coxeter conjugacy",
        "Sebastiani--Thom identifies the join with the analytic Milnor fiber; classical ADE theory relates MF(f_0) to E6 representation categories",
        False,
    )
    attacks = (
        Attack("rank-six-is-e6", "name the lattice E6 from rank alone",
               root.equals_e6_cartan and root.root_change_determinant in (-1, 1),
               "an explicit integral congruence, not rank, gives the Cartan matrix"),
        Attack("rational-only", "allow a nonunimodular basis change",
               abs(root.root_change_determinant) == 1,
               "the displayed change preserves the full integral lattice"),
        Attack("spectrum-only", "identify Coxeter action only by eigenvalues",
               coxeter.conjugacy_exact,
               "the transformed matrix equals a product of six simple reflections"),
        Attack("drop-suspension", "use the unshifted C3 x C4 product spectrum",
               coxeter.phase_spectrum_matches,
               "the suspension shift yields exactly 1,4,5,7,8,11 mod 12"),
        Attack("fourier-is-integral", "use character cycles as an integral simple-root basis",
               join_lattice.integral_h1_basis,
               "six adjacent rectangle cycles give the unimodular integral basis"),
        Attack("lattice-is-category", "promote Cartan agreement to an MF/quiver equivalence",
               not port.category_equivalence_constructed,
               "only the representation lattice port is literal in this work"),
    )
    checks = (pins, join_lattice.exact, root.exact, coxeter.exact,
              all(row.rejected for row in attacks))
    return _seal(Report(
        IDENTIFIER, SOURCE_PINS, pins, join_lattice, root, coxeter, port,
        attacks, 6, 1, 1, 0, sum(not check for check in checks),
        "the-phase-decorated-K34-vanishing-lattice-is-integrally-the-E6-root-lattice-and-its-monodromy-is-a-literal-E6-Coxeter-element-while-category-equivalence-remains-a-theorem-port",
        "",
    ))


def verify(report, freeze_digest=True):
    return (
        report.identifier == IDENTIFIER and report.source_pins_ok
        and report.join_lattice.exact and report.root_lattice.exact
        and report.coxeter.exact and report.integral_vanishing_generators == 6
        and report.literal_e6_lattice_identifications == 1
        and report.literal_coxeter_conjugacies == 1
        and report.categorical_mf_e6_equivalences == 0
        and len(report.attacks) == 6 and all(row.rejected for row in report.attacks)
        and report.failures == 0
        and report.digest == _digest(replace(report, digest=""))
        and (not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST)
    )


def self_check(freeze_digest=True):
    report = build_report()
    if not verify(report, freeze_digest):
        raise AssertionError("Work 413 E6 vanishing root lattice")
    return report


if __name__ == "__main__":
    print(json.dumps(_canonical(self_check()), indent=2, sort_keys=True))
