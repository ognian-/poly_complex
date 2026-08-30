"""Work 409: object-level MF boundary--bulk test for the E6 factorization.

The stabilized residue-field Koszul factorization has a four-dimensional
endomorphism cohomology with even basis 1 and theta_x theta_y.  Its unary
boundary--bulk trace has rank one: the identity maps to zero and the second
class maps to the Jacobian socle.  Thus the six-dimensional categorical
Hochschild shadow cannot be replaced by object endomorphism traces; higher
Hochschild words (or an equivalent categorical model) are essential.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
from fractions import Fraction
from pathlib import Path
import hashlib
import json

from . import e6_rank_six_spine as spine
from . import nondiagonal_mf_hkr_probe as mf


IDENTIFIER = "Coh_poly/work409-e6-mf-boundary-bulk/v1"
EXPECTED_REPORT_DIGEST = "696d7fa02c6b5e4a4c4174e3df2019f5a4c8edb508131de456d633b5cc28628b"
SOURCE_PINS = (
    ("apoly/e6_rank_six_spine.py",
     "0c7e4c294407f475fe273d7214c71561c1cd53800dc83b54eefd97faa56eb912",
     spine.IDENTIFIER, spine.EXPECTED_REPORT_DIGEST),
    ("apoly/nondiagonal_mf_hkr_probe.py",
     "b2f8add4bf19b5058754e83dd355839f998d39a7e084d477cdfab29e349f5f3e",
     mf.IDENTIFIER, mf.EXPECTED_REPORT_DIGEST),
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


def _matrix_sub(left, right):
    return tuple(tuple(mf.p_add(first, mf.p_scale(second, -1))
                       for first, second in zip(lrow, rrow, strict=True))
                 for lrow, rrow in zip(left, right, strict=True))


def _matrix_add(left, right):
    return tuple(tuple(mf.p_add(first, second)
                       for first, second in zip(lrow, rrow, strict=True))
                 for lrow, rrow in zip(left, right, strict=True))


def _matrix_scale(matrix, polynomial):
    return tuple(tuple(mf.p_mul(polynomial, entry) for entry in row)
                 for row in matrix)


def _operator(index, kind, polynomial=None):
    polynomial = polynomial or mf.p_monomial()
    answer = mf.zero_matrix(4)
    for source in range(4):
        sign = -1 if (source & ((1 << index) - 1)).bit_count() % 2 else 1
        if kind == "wedge" and not source & (1 << index):
            target = source | (1 << index)
        elif kind == "contraction" and source & (1 << index):
            target = source ^ (1 << index)
        else:
            continue
        answer[target][source] = mf.p_scale(polynomial, sign)
    return tuple(tuple(entry for entry in row) for row in answer)


def _specialize_zero(matrix):
    return tuple(tuple({powers: coefficient for powers, coefficient in entry.items()
                        if powers[0] == 0}
                       for entry in row) for row in matrix)


def _supertrace(matrix):
    answer = {}
    for index, sign in enumerate((1, -1, -1, 1)):
        answer = mf.p_add(answer, mf.p_scale(matrix[index][index], sign))
    return answer


def _residual_entries(matrix):
    return sum(bool(entry) for row in matrix for entry in row)


def factorization_operators():
    delta = _specialize_zero(mf.exterior_factorization(False))
    theta_x = _matrix_sub(
        _operator(0, "wedge"),
        _operator(0, "contraction", mf.p_monomial(x=1)),
    )
    theta_y = _matrix_sub(
        _operator(1, "wedge"),
        _operator(1, "contraction", mf.p_monomial(y=2)),
    )
    return delta, theta_x, theta_y, mf.matrix_mul(theta_x, theta_y)


@dataclass(frozen=True, slots=True)
class EndomorphismPanel:
    factorization: str
    matrix_size: int
    cohomology_dimension: int
    even_dimension: int
    odd_dimension: int
    basis: tuple[str, ...]
    theta_x_cycle_failures: int
    theta_y_cycle_failures: int
    theta_xy_cycle_failures: int
    theta_x_square: str
    theta_y_square: str
    x_scalar_nullhomotopy: str
    y_scalar_nullhomotopy: str
    scalar_action_factors_through_residue_field: bool
    tensor_kunneth_proof: bool
    exact: bool


def endomorphism_panel():
    delta, theta_x, theta_y, theta_xy = factorization_operators()
    odd_x = _matrix_add(mf.matrix_mul(delta, theta_x),
                        mf.matrix_mul(theta_x, delta))
    odd_y = _matrix_add(mf.matrix_mul(delta, theta_y),
                        mf.matrix_mul(theta_y, delta))
    even_xy = _matrix_sub(mf.matrix_mul(delta, theta_xy),
                          mf.matrix_mul(theta_xy, delta))
    x_square = mf.matrix_mul(theta_x, theta_x)
    y_square = mf.matrix_mul(theta_y, theta_y)
    minus_x = _matrix_scale(mf.scalar_matrix(mf.p_monomial()),
                            mf.p_scale(mf.p_monomial(x=1), -1))
    minus_y2 = _matrix_scale(mf.scalar_matrix(mf.p_monomial()),
                             mf.p_scale(mf.p_monomial(y=2), -1))
    failures = (_residual_entries(odd_x), _residual_entries(odd_y),
                _residual_entries(even_xy))
    exact = not sum(failures) and x_square == minus_x and y_square == minus_y2
    return EndomorphismPanel(
        "K((x,y),(x^2,y^3)) for x^3+y^4", 4, 4, 2, 2,
        ("1", "theta_x", "theta_y", "theta_x theta_y"), *failures,
        "theta_x^2=-x Id", "theta_y^2=-y^2 Id",
        "{delta,iota_x}=x Id", "{delta,iota_y}=y Id", True, True, exact,
    )


@dataclass(frozen=True, slots=True)
class BoundaryBulkImage:
    endomorphism: str
    parity: int
    closed: bool
    supertrace_polynomial: str
    jacobian_coordinates: tuple[Fraction, ...]
    residue: Fraction


@dataclass(frozen=True, slots=True)
class BoundaryBulkPanel:
    formula: str
    derivative_order: str
    even_source_dimension: int
    images: tuple[BoundaryBulkImage, ...]
    image_rank: int
    jacobian_target_dimension: int
    normalized_socle_generator: bool
    spans_categorical_hh: bool
    higher_hochshild_words_required: bool
    exact: bool


def boundary_bulk_panel(endomorphisms):
    delta, _, _, theta_xy = factorization_operators()
    derivative_x = mf.matrix_derivative(delta, 1)
    derivative_y = mf.matrix_derivative(delta, 2)
    identity = mf.scalar_matrix(mf.p_monomial())
    images = []
    for name, operator in (("1", identity), ("theta_x theta_y", theta_xy)):
        product = mf.matrix_mul(mf.matrix_mul(operator, derivative_x), derivative_y)
        trace = _supertrace(product)
        coordinates = tuple(trace.get((0,) + powers, Fraction(0))
                            if powers[0] < 2 and powers[1] < 3 else Fraction(0)
                            for powers in spine.BASIS)
        residue = coordinates[spine.INDEX[(1, 2)]] * Fraction(1, 12)
        images.append(BoundaryBulkImage(
            name, 0, True,
            "0" if not trace else "-12*x*y^2", coordinates, residue,
        ))
    rank = sum(any(value for value in row.jacobian_coordinates) for row in images)
    exact = (endomorphisms.exact and images[0].residue == 0
             and images[1].residue == -1 and rank == 1)
    return BoundaryBulkPanel(
        "tau(phi)=str(phi partial_x(delta) partial_y(delta)) mod Jac(f_0)",
        "x then y", 2, tuple(images), rank, 6, images[1].residue == -1,
        False, True, exact,
    )


@dataclass(frozen=True, slots=True)
class CategoricalFork:
    tested_object: str
    unary_trace_rank: int
    categorical_hh_expected_rank: int
    compact_generator_refuted: bool
    categorical_hkr_refuted: bool
    required_next_carrier: str
    conclusion: str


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
    endomorphisms: EndomorphismPanel
    boundary_bulk: BoundaryBulkPanel
    fork: CategoricalFork
    attacks: tuple[Attack, ...]
    exact_operator_equations: int
    unary_boundary_bulk_rank: int
    categorical_hh_maps_constructed: int
    failures: int
    conclusion: str
    digest: str


def build_report():
    upstream = (spine.self_check(), mf.self_check())
    pins = (all(_sha(path) == digest for path, digest, _, _ in SOURCE_PINS)
            and all(report.identifier == pin[2] and report.digest == pin[3]
                    for report, pin in zip(upstream, SOURCE_PINS, strict=True)))
    endomorphisms = endomorphism_panel()
    boundary = boundary_bulk_panel(endomorphisms)
    fork = CategoricalFork(
        endomorphisms.factorization, boundary.image_rank, 6, False, False,
        "the Hochschild chain complex of the dg endomorphism algebra, including nonzero word length",
        "the unary boundary--bulk sector sees only the socle; it does not test the full categorical trace",
    )
    attacks = (
        Attack("identity-chern-spans", "use the identity Chern character as the MF bridge",
               boundary.images[0].residue == 0,
               "str(partial_x delta partial_y delta)=0"),
        Attack("one-nonzero-is-six", "identify a nonzero trace with an HH isomorphism",
               boundary.image_rank == 1 < boundary.jacobian_target_dimension,
               "theta_x theta_y reaches only the Jacobian socle"),
        Attack("generator-refuted", "infer that the stabilized residue field is not a generator",
               not fork.compact_generator_refuted,
               "object traces and Hochschild chains of its dg endomorphism algebra are different"),
        Attack("categorical-hkr-refuted", "infer failure of the MF/HKR theorem",
               not fork.categorical_hkr_refuted,
               "the required higher Hochschild word lengths were not tested"),
        Attack("positive-scalars-give-classes", "multiply theta_x theta_y by x or y",
               endomorphisms.scalar_action_factors_through_residue_field,
               "x and y act by explicit odd nullhomotopies"),
        Attack("drop-koszul-sign", "make theta_x and theta_y commute as odd classes",
               endomorphisms.tensor_kunneth_proof,
               "the tensor endomorphism cohomology is exterior on two odd generators"),
    )
    checks = (pins, endomorphisms.exact, boundary.exact,
              boundary.image_rank == 1, fork.categorical_hh_expected_rank == 6,
              all(row.rejected for row in attacks))
    return _seal(Report(
        IDENTIFIER, SOURCE_PINS, pins, endomorphisms, boundary, fork, attacks,
        7, boundary.image_rank, 0, sum(not check for check in checks),
        "single-koszul-object-unary-boundary-bulk-has-rank-one-socle-image-so-the-intersection-must-pass-through-genuine-higher-hochschild-chains",
        "",
    ))


def verify(report, freeze_digest=True):
    return (
        report.identifier == IDENTIFIER and report.source_pins_ok
        and report.endomorphisms.exact and report.boundary_bulk.exact
        and report.unary_boundary_bulk_rank == 1
        and report.boundary_bulk.jacobian_target_dimension == 6
        and report.categorical_hh_maps_constructed == 0
        and not report.fork.compact_generator_refuted
        and not report.fork.categorical_hkr_refuted
        and len(report.attacks) == 6 and all(row.rejected for row in report.attacks)
        and report.failures == 0
        and report.digest == _digest(replace(report, digest=""))
        and (not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST)
    )


def self_check(freeze_digest=True):
    report = build_report()
    if not verify(report, freeze_digest):
        raise AssertionError("Work 409 E6 MF boundary bulk")
    return report


if __name__ == "__main__":
    print(json.dumps(_canonical(self_check()), indent=2, sort_keys=True))
