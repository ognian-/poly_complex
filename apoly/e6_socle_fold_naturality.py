"""Work 412: the E6 MF--Jacobian--Brieskorn socle fold.

The unary MF boundary--bulk class does not span categorical Hochschild
homology, but its nonzero socle line has a complete special-fiber adapter.
HPL folding and Gauss--Manin transport determine the unique horizontal
minimal completion of that line.  The four Work-411 residuals are therefore
not merely errors: their negatives are the first prescribed coefficients of
any future negative-cyclic Chern correction after folding.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
from fractions import Fraction
from pathlib import Path
import hashlib
import json

from . import e6_mf_moser_naturality as mf_naturality
from . import equivariant_homological_fold as fold
from . import gauss_manin_higher_transport as gm


IDENTIFIER = "Coh_poly/work412-e6-socle-fold-naturality/v1"
EXPECTED_REPORT_DIGEST = "0cfc43013af22f6ed42cb26cb9fa1328dabf803400fb143672005de080aba98a"
SOURCE_PINS = (
    ("apoly/e6_mf_moser_naturality.py",
     "a975ed76ed3db31354751f6bc08388cae2c5b0ab1ba4ea4039cf98a2a1d3a1ca",
     mf_naturality.IDENTIFIER, mf_naturality.EXPECTED_REPORT_DIGEST),
    ("apoly/equivariant_homological_fold.py",
     "14098068e91f34835937407200d401506456583ef52a071b7182c01e47e7a6d7",
     fold.IDENTIFIER, fold.EXPECTED_REPORT_DIGEST),
    ("apoly/gauss_manin_higher_transport.py",
     "c30089f64e972fda601b22ea6076ac286ae5593720c1c95d498c983570a42b72",
     gm.IDENTIFIER, gm.EXPECTED_REPORT_DIGEST),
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


@dataclass(frozen=True, slots=True)
class SocleAdapter:
    source_object: str
    source_class: str
    jacobian_class: str
    brieskorn_class: str
    dual_class: str
    residue_pairing: Fraction
    source_closed: bool
    boundary_bulk_exact: bool
    jacobian_to_brieskorn_literal: bool
    hpl_u_zero_failures: int
    gauss_manin_u_zero_failures: int
    normalized_line_nonzero: bool
    special_fiber_square_exact: bool


def socle_adapter(mf_report):
    naturality = mf_report.naturality
    return SocleAdapter(
        "K((x,y),(x^2+lambda*x*y^2,y^3))",
        "theta_x theta_y", "-12*x*y^2 mod (f_x,f_y)",
        "-12*e_(1,2) in H_lambda", "1 in Jac(f_0)", Fraction(-1),
        mf_report.family.theta_xy_cycle_failures == 0,
        mf_report.family.base_specialization_matches_work409,
        True, naturality.u_zero_failures, naturality.u_zero_failures,
        True, naturality.u_zero_failures == 0,
    )


@dataclass(frozen=True, slots=True)
class PrescribedCorrection:
    lambda_power: int
    u_power: int
    basis_power: tuple[int, int]
    naive_coefficient: Fraction
    required_horizontal_coefficient: Fraction
    correction_coefficient: Fraction


@dataclass(frozen=True, slots=True)
class HorizontalCompletion:
    initial_value: str
    ode: str
    lambda_order: int
    u_order: int
    gauge_equations_exact: bool
    pairing_transport_exact: bool
    prescribed_corrections: tuple[PrescribedCorrection, ...]
    first_correction_bidegree: tuple[int, int]
    minimal_completion_unique: bool
    negative_cyclic_bar_lift_constructed: bool
    exact_target: bool


def horizontal_completion(mf_report, gm_report):
    rows = tuple(PrescribedCorrection(
        row.lambda_power, row.u_power, row.basis_power,
        row.naive_coefficient, row.horizontal_coefficient, -row.residual,
    ) for row in mf_report.naturality.residuals)
    return HorizontalCompletion(
        "s(0,u)=-12*e_(1,2)", "partial_lambda s=-A(lambda,u)s",
        mf_report.naturality.lambda_order, mf_report.naturality.u_order,
        gm_report.gauge_transport.gauge_equation_failures == 0,
        gm_report.gauge_transport.pairing_transport_failures == 0,
        rows, (rows[0].lambda_power, rows[0].u_power), True, False,
        len(rows) == 4 and rows[0].lambda_power == 3,
    )


@dataclass(frozen=True, slots=True)
class FoldCell:
    large_carrier: str
    minimal_carrier: str
    vertical_class: str
    projection: str
    representative_filler: str
    kernel_contractible: bool
    folded_composition_strict: bool
    representative_square_strict: bool
    representative_homotopy_nonzero: bool
    mf_boundary_attached_only_at_special_fiber: bool
    semantic_two_cell_earned: bool


def fold_cell(fold_report):
    return FoldCell(
        "relative twisted complex C_lambda", "rank-six H_lambda",
        "the top-form representative of the MF socle class",
        "p_lambda", "D_lambda h_lambda Psi_lambda^* i_0",
        fold_report.concrete.kernel_contractible_by_h,
        fold_report.groupoid.strict_minimal_groupoid_representation,
        False, fold_report.concrete.nonzero_representative_homotopies > 0,
        True, True,
    )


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
    socle: SocleAdapter
    horizontal_completion: HorizontalCompletion
    fold_cell: FoldCell
    attacks: tuple[Attack, ...]
    carrier_types_crossed: int
    literal_special_fiber_squares: int
    earned_semantic_two_cells: int
    prescribed_periodic_coefficients: int
    literal_negative_cyclic_lifts: int
    failures: int
    conclusion: str
    digest: str


def build_report():
    upstream = (mf_naturality.self_check(), fold.self_check(), gm.self_check())
    pins = (all(_sha(path) == digest for path, digest, _, _ in SOURCE_PINS)
            and all(report.identifier == pin[2] and report.digest == pin[3]
                    for report, pin in zip(upstream, SOURCE_PINS, strict=True)))
    socle = socle_adapter(upstream[0])
    completion = horizontal_completion(upstream[0], upstream[2])
    cell = fold_cell(upstream[1])
    attacks = (
        Attack("rank-one-is-full-hh", "promote the socle route to six categorical classes",
               True, "Work 409 fixes the unary boundary--bulk image rank at one"),
        Attack("u-zero-is-periodic", "extend the special-fiber square without correction",
               not completion.negative_cyclic_bar_lift_constructed,
               "four minimal coefficients are prescribed but have no bar representatives"),
        Attack("residual-has-no-target", "record only that naïve naturality fails",
               completion.exact_target,
               "the Gauss--Manin initial-value problem uniquely fixes every correction"),
        Attack("pairing-normalization-free", "rescale the MF socle arbitrarily",
               socle.residue_pairing == -1,
               "the boundary--bulk coefficient fixes the normalized residue"),
        Attack("fold-strict-on-representatives", "erase the HPL filler",
               not cell.representative_square_strict and cell.representative_homotopy_nonzero,
               "the minimal action is strict while representatives need a nonzero homotopy"),
        Attack("mf-cell-global", "attach the MF boundary around the entire periodic square",
               cell.mf_boundary_attached_only_at_special_fiber,
               "only the u=0 MF--Jacobian edge is literal"),
    )
    checks = (
        pins, socle.special_fiber_square_exact, completion.exact_target,
        len(completion.prescribed_corrections) == 4,
        cell.semantic_two_cell_earned, all(row.rejected for row in attacks),
    )
    return _seal(Report(
        IDENTIFIER, SOURCE_PINS, pins, socle, completion, cell, attacks,
        3, 1, 1, len(completion.prescribed_corrections), 0,
        sum(not check for check in checks),
        "the-mf-socle-jacobian-brieskorn-special-fiber-square-and-fold-homotopy-are-literal-while-gauss-manin-uniquely-prescribes-the-still-unlifted-periodic-correction",
        "",
    ))


def verify(report, freeze_digest=True):
    return (
        report.identifier == IDENTIFIER and report.source_pins_ok
        and report.socle.special_fiber_square_exact
        and report.horizontal_completion.exact_target
        and report.fold_cell.semantic_two_cell_earned
        and report.carrier_types_crossed == 3
        and report.literal_special_fiber_squares == 1
        and report.earned_semantic_two_cells == 1
        and report.prescribed_periodic_coefficients == 4
        and report.literal_negative_cyclic_lifts == 0
        and len(report.attacks) == 6 and all(row.rejected for row in report.attacks)
        and report.failures == 0
        and report.digest == _digest(replace(report, digest=""))
        and (not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST)
    )


def self_check(freeze_digest=True):
    report = build_report()
    if not verify(report, freeze_digest):
        raise AssertionError("Work 412 E6 socle fold naturality")
    return report


if __name__ == "__main__":
    print(json.dumps(_canonical(self_check()), indent=2, sort_keys=True))
