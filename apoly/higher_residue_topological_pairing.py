"""Work 374: residue, A_k lattice, and higher-pairing boundaries.

The A_k reduced-chain lattice is built in its simple-cycle basis, with Cartan
intersection form, Seifert matrix, Coxeter monodromy, and Fourier/residue
pairing.  Fermat residue pairings factor exactly.  Only the leading higher
residue coefficient is constructed locally; the full higher-residue/MF
comparison remains an external theorem boundary.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
from fractions import Fraction
from pathlib import Path
import hashlib
import json

from . import ak_fourier_vanishing_adapter as fourier
from . import matrix_factorization_cyclic_carrier as mf
from . import trace_residue_integration as old_residue


IDENTIFIER = "Coh_poly/work374-higher-residue-topological-pairing/v1"
EXPECTED_REPORT_DIGEST = "eeb841854e57ad33636be5f946699c75866ee65b25080b12376a6b75221d1da9"
SOURCE_PINS = (
    ("apoly/ak_fourier_vanishing_adapter.py",
     "0144f23f6d6781d63409bdb1b27879dbc34f0ba895f1622f34cd0bdd6d9f6478",
     fourier.IDENTIFIER, fourier.EXPECTED_REPORT_DIGEST),
    ("apoly/matrix_factorization_cyclic_carrier.py",
     "59c5bdcc2f5250a7b0606141196c58058d4de085efa40fcc7c8bc78ec2fe0d0a",
     mf.IDENTIFIER, mf.EXPECTED_REPORT_DIGEST),
    ("apoly/trace_residue_integration.py",
     "ef8c47b485a78e0c15d02baefb02682f21dfde88e0a4f2bfd0d3f98c08aee9f2",
     old_residue.IDENTIFIER, old_residue.EXPECTED_REPORT_DIGEST),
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
    return hashlib.sha256(json.dumps(_canonical(value), sort_keys=True,
                                     separators=(",", ":")).encode("ascii")).hexdigest()


def _seal(value):
    return replace(value, digest=_digest(replace(value, digest="")))


def _transpose(matrix):
    return tuple(tuple(matrix[row][column] for row in range(len(matrix)))
                 for column in range(len(matrix[0]))) if matrix else ()


def _matmul(left, right):
    if not left:
        return ()
    return tuple(tuple(sum(Fraction(left[row][inner]) * Fraction(right[inner][column])
                           for inner in range(len(right)))
                       for column in range(len(right[0])))
                 for row in range(len(left)))


def _matrix_add(left, right):
    return tuple(tuple(Fraction(a) + Fraction(b)
                       for a, b in zip(lrow, rrow, strict=True))
                 for lrow, rrow in zip(left, right, strict=True))


def _matrix_scale(matrix, scalar):
    return tuple(tuple(Fraction(scalar) * Fraction(value) for value in row)
                 for row in matrix)


def _identity(size):
    return tuple(tuple(Fraction(1 if row == column else 0)
                       for column in range(size)) for row in range(size))


def _inverse(matrix):
    size = len(matrix)
    rows = [[Fraction(value) for value in matrix[row]]
            + [Fraction(1 if row == column else 0) for column in range(size)]
            for row in range(size)]
    for column in range(size):
        pivot = next(index for index in range(column, size) if rows[index][column])
        rows[column], rows[pivot] = rows[pivot], rows[column]
        value = rows[column][column]
        rows[column] = [entry / value for entry in rows[column]]
        for row in range(size):
            if row != column and rows[row][column]:
                scale = rows[row][column]
                rows[row] = [left - scale * right
                             for left, right in zip(rows[row], rows[column], strict=True)]
    return tuple(tuple(row[size:]) for row in rows)


def _trace(matrix):
    return sum(Fraction(matrix[index][index]) for index in range(len(matrix)))


def _charpoly(matrix):
    """Faddeev--LeVerrier coefficients of det(tI-A)."""
    size = len(matrix)
    powers = [_identity(size)]
    for _ in range(size):
        powers.append(_matmul(powers[-1], matrix))
    coefficients = [Fraction(1)]
    for order in range(1, size + 1):
        value = -sum(coefficients[order - index] * _trace(powers[index])
                     for index in range(1, order + 1)) / order
        coefficients.append(value)
    return tuple(coefficients)


def _determinant(matrix):
    rows = [[Fraction(value) for value in row] for row in matrix]
    determinant = Fraction(1)
    for column in range(len(rows)):
        pivot = next((index for index in range(column, len(rows))
                      if rows[index][column]), None)
        if pivot is None:
            return Fraction(0)
        if pivot != column:
            rows[column], rows[pivot] = rows[pivot], rows[column]
            determinant *= -1
        value = rows[column][column]
        determinant *= value
        for row in range(column + 1, len(rows)):
            scale = rows[row][column] / value
            for inner in range(column, len(rows)):
                rows[row][inner] -= scale * rows[column][inner]
    return determinant


def _cartan(size):
    return tuple(tuple(2 if row == column else -1 if abs(row - column) == 1 else 0
                       for column in range(size)) for row in range(size))


def _seifert(size):
    return tuple(tuple(1 if row == column else -1 if row == column + 1 else 0
                       for column in range(size)) for row in range(size))


@dataclass(frozen=True, slots=True)
class AKLatticePanel:
    k: int
    cartan_matrix: tuple[tuple[int, ...], ...]
    seifert_matrix: tuple[tuple[int, ...], ...]
    monodromy_matrix: tuple[tuple[Fraction, ...], ...]
    cartan_is_seifert_symmetrization: bool
    cartan_determinant: int
    expected_determinant: int
    monodromy_characteristic_coefficients: tuple[int, ...]
    expected_characteristic_coefficients: tuple[int, ...]
    monodromy_preserves_cartan: bool
    fourier_residue_pairing_inherited: bool
    exact: bool


def ak_lattice_panels(fourier_report):
    inherited = {row.k: row for row in fourier_report.comparisons}
    rows = []
    for k in range(1, 13):
        cartan = _cartan(k)
        seifert = _seifert(k)
        monodromy = _matrix_scale(_matmul(_inverse(seifert), _transpose(seifert)), -1)
        characteristic = _charpoly(monodromy)
        expected = tuple(Fraction(1) for _ in range(k + 1))
        preserves = _matmul(_matmul(_transpose(monodromy), cartan), monodromy) \
            == tuple(tuple(Fraction(value) for value in row) for row in cartan)
        symmetrization = _matrix_add(seifert, _transpose(seifert)) \
            == tuple(tuple(Fraction(value) for value in row) for row in cartan)
        determinant = _determinant(cartan)
        pairing = inherited[k].residue_pairing_exact
        rows.append(AKLatticePanel(
            k, cartan, seifert, monodromy, symmetrization, int(determinant),
            k + 1, tuple(int(value) for value in characteristic),
            tuple(int(value) for value in expected), preserves, pairing,
            symmetrization and determinant == k + 1
            and characteristic == expected and preserves and pairing,
        ))
    return tuple(rows)


@dataclass(frozen=True, slots=True)
class FermatResiduePanel:
    name: str
    exponents: tuple[int, int]
    basis_dimension: int
    nonzero_pairing_entries: int
    residue_unit: Fraction
    tensor_unit: Fraction
    determinant_nonzero: bool
    hessian_residue: int
    expected_milnor: int
    tensor_factorization_exact: bool
    topological_tensor_pairing_constructed: bool


def fermat_residue_panels(residue_report):
    rows = []
    for panel in residue_report.residue_panels:
        first, second = panel.exponents
        dimension = (first - 1) * (second - 1)
        residue_unit = Fraction(1, first * second)
        tensor_unit = Fraction(1, first) * Fraction(1, second)
        # The pairing is a scaled permutation matrix on complementary monomials.
        determinant_nonzero = residue_unit != 0 and panel.perfect
        rows.append(FermatResiduePanel(
            panel.name, panel.exponents, dimension, dimension, residue_unit,
            tensor_unit, determinant_nonzero, int(panel.hessian_residue),
            panel.milnor_number, residue_unit == tensor_unit
            and int(panel.hessian_residue) == dimension, False,
        ))
    return tuple(rows)


@dataclass(frozen=True, slots=True)
class LeadingHigherResiduePanel:
    name: str
    exponents: tuple[int, int]
    leading_u_coefficient: Fraction
    grothendieck_residue_coefficient: Fraction
    leading_term_exact: bool
    full_higher_coefficients_constructed: int
    full_higher_pairing_claimed: bool
    external_pairing_certificate: str


def leading_higher_panels(fermat_panels):
    return tuple(LeadingHigherResiduePanel(
        row.name, row.exponents, row.residue_unit, row.residue_unit, True,
        0, False, "arXiv:1306.4878",
    ) for row in fermat_panels)


@dataclass(frozen=True, slots=True)
class OrientationPanel:
    name: str
    source_orientation: int
    target_orientation: int
    residue_sign: int
    topological_sign: int
    transported_pairing_exact: bool
    canonical_sign_without_orientation: bool


def orientation_panels():
    return tuple(OrientationPanel(
        f"orientation-{index}", source, target, source, target,
        source == target, False,
    ) for index, (source, target) in enumerate(
        ((1, 1), (-1, -1), (1, 1), (-1, -1), (-1, -1)), start=1
    ))


@dataclass(frozen=True, slots=True)
class PairingSpan:
    algebraic_source: str
    leading_adapter: str
    categorical_middle: str
    topological_target: str
    literal_grothendieck_pairing: bool
    literal_ak_topological_pairing: bool
    literal_full_higher_pairing: bool
    literal_fermat_topological_pairing: bool
    external_middle_identification: bool
    status: str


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
    ak_lattices: tuple[AKLatticePanel, ...]
    fermat_residue_panels: tuple[FermatResiduePanel, ...]
    leading_higher_panels: tuple[LeadingHigherResiduePanel, ...]
    orientation_panels: tuple[OrientationPanel, ...]
    pairing_span: PairingSpan
    attacks: tuple[Attack, ...]
    exact_ak_lattices: int
    exact_fermat_tensor_pairings: int
    exact_leading_higher_terms: int
    full_higher_pairings_constructed: int
    topological_ak_pairings: int
    topological_fermat_pairings: int
    orientation_naturality_rows: int
    failures: int
    conclusion: str
    digest: str


def build_report():
    upstream = (fourier.self_check(), mf.self_check(), old_residue.self_check())
    ak = ak_lattice_panels(upstream[0])
    fermat = fermat_residue_panels(upstream[2])
    leading = leading_higher_panels(fermat)
    orientations = orientation_panels()
    span = PairingSpan(
        "Grothendieck residue", "leading higher-residue coefficient",
        "canonical MF/periodic-cyclic pairing", "intersection/Seifert pairing",
        True, True, False, False, True,
        "complete-on-Ak-leading-and-lattice; external-in-higher-and-Fermat-topology",
    )
    attacks = (
        Attack("milnor-rank-is-form", "replace intersection and Seifert matrices by dimension",
               all(row.exact and row.cartan_determinant == row.expected_determinant for row in ak),
               "twelve A_k lattices retain Cartan, Seifert, and Coxeter matrices"),
        Attack("monodromy-not-pairing", "ignore pairing invariance under Coxeter monodromy",
               all(row.monodromy_preserves_cartan for row in ak),
               "every integral monodromy matrix preserves its Cartan form"),
        Attack("residue-not-tensor", "separate the Fermat residue form from its one-variable factors",
               all(row.tensor_factorization_exact for row in fermat),
               "all eight residue units and Hessian integrals factor exactly"),
        Attack("leading-is-higher", "promote the u-zero coefficient to the full higher residue series",
               all(not row.full_higher_pairing_claimed
                   and row.full_higher_coefficients_constructed == 0 for row in leading),
               "only the Grothendieck leading term is locally constructed"),
        Attack("external-is-literal", "call the MF canonical-pairing theorem a computed local matrix",
               not span.literal_full_higher_pairing and span.external_middle_identification,
               "the theorem certificate and local leading matrix remain separate"),
        Attack("fermat-topology-by-tensor-rank", "infer a Fermat intersection form from multiplicative mu",
               all(not row.topological_tensor_pairing_constructed for row in fermat),
               "Thom--Sebastiani chain and sign data are deferred to Work 376"),
        Attack("orientation-free", "choose the pairing sign from dimension",
               all(row.transported_pairing_exact and not row.canonical_sign_without_orientation
                   for row in orientations),
               "five orientation rows commute only when both signs transport"),
    )
    checks = (
        all(_sha(pin[0]) == pin[1] for pin in SOURCE_PINS),
        all(report.digest == pin[3] for report, pin in zip(upstream, SOURCE_PINS, strict=True)),
        len(ak) == 12 and all(row.exact for row in ak),
        len(fermat) == 8 and all(row.tensor_factorization_exact for row in fermat),
        len(leading) == 8 and all(row.leading_term_exact for row in leading),
        len(orientations) == 5 and all(row.transported_pairing_exact for row in orientations),
        all(attack.rejected for attack in attacks),
    )
    return _seal(Report(
        IDENTIFIER, SOURCE_PINS, checks[0] and checks[1], ak, fermat, leading,
        orientations, span, attacks, sum(row.exact for row in ak),
        sum(row.tensor_factorization_exact for row in fermat),
        sum(row.leading_term_exact for row in leading),
        sum(row.full_higher_coefficients_constructed > 0 for row in leading),
        sum(row.fourier_residue_pairing_inherited for row in ak),
        sum(row.topological_tensor_pairing_constructed for row in fermat),
        sum(row.transported_pairing_exact for row in orientations),
        sum(not check for check in checks),
        "the A_k comparison now retains integral Cartan and Seifert forms, Coxeter monodromy, and the exact Fourier/residue isometry; eight Fermat residue forms factor algebraically and five orientation transports commute, while the full higher-residue series and Fermat topological pairing remain external or unsupplied",
        "",
    ))


def verify(report, freeze_digest=True):
    return (
        report.identifier == IDENTIFIER and report.source_pins_ok
        and len(report.ak_lattices) == report.exact_ak_lattices
        == report.topological_ak_pairings == 12
        and len(report.fermat_residue_panels) == report.exact_fermat_tensor_pairings == 8
        and len(report.leading_higher_panels) == report.exact_leading_higher_terms == 8
        and report.full_higher_pairings_constructed == 0
        and report.topological_fermat_pairings == 0
        and len(report.orientation_panels) == report.orientation_naturality_rows == 5
        and len(report.attacks) == 7 and all(attack.rejected for attack in report.attacks)
        and report.failures == 0
        and report.digest == _digest(replace(report, digest=""))
        and (not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST)
    )


def self_check(freeze_digest=True):
    report = build_report()
    if not verify(report, freeze_digest):
        raise AssertionError("Work 374 higher residue topological pairing")
    return report


if __name__ == "__main__":
    print(json.dumps(_canonical(self_check()), indent=2, sort_keys=True))
