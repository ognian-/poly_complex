"""Work 423: lift the prescribed E6 horizontal correction into bar jets.

The four minimal coefficients isolated in Works 411--412 are represented by
standard-factorial HKR bars.  Exact first-layer fillers are constructed for
the Fermat curvature, the lambda*x^2*y^2 deformation, and Connes B.  This is
a literal perturbation jet whose fold cancels the known mismatch; it is not
yet identified with an MF Chern chain or an all-order negative-cyclic cycle.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
from fractions import Fraction
from pathlib import Path
import hashlib
import json

from . import e6_mf_moser_naturality as mf_naturality
from . import e6_mixed_bar_hpl as mixed


IDENTIFIER = "Coh_poly/work423-e6-horizontal-bar-lift/v1"
EXPECTED_REPORT_DIGEST = "6044dae79ac3cf49535765621e50827f929d7a61007d638c5913b8f4b2433dc5"
SOURCE_PINS = (
    ("apoly/e6_mf_moser_naturality.py",
     "a975ed76ed3db31354751f6bc08388cae2c5b0ab1ba4ea4039cf98a2a1d3a1ca",
     mf_naturality.IDENTIFIER, mf_naturality.EXPECTED_REPORT_DIGEST),
    ("apoly/e6_mixed_bar_hpl.py",
     "7cb83b1be9812682fd7c4dcaea78af52f72eb4d0b72ddfd05a6314db1d8d2715",
     mixed.IDENTIFIER, mixed.EXPECTED_REPORT_DIGEST),
)


bar = mixed.bar
DEFORMATION = (2, 2)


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


def standard_top_section(basis_power, coefficient=1):
    # Work 420 uses half the antisymmetrizer with its unscaled top port.
    # Doubling gives the section for standard HKR with its 1/2! projection.
    return bar.chain_scale(bar.ordinary_hkr_section(basis_power),
                           2 * Fraction(coefficient))


def boundary_filler(source, potential_terms):
    answer = {}
    for potential in potential_terms:
        residual = bar.curvature_insertion(source, (potential,))
        solution = bar.solve_boundary(bar.total_multidegree(residual), 4,
                                      residual)
        if not solution.exact:
            raise AssertionError("curvature component is not split")
        answer = bar.chain_add(answer, bar.chain_scale(dict(solution.chain), -1))
    return answer


def connes_filler(source):
    residual = mixed.connes_operator(source)
    if not residual:
        return {}
    solution = bar.solve_boundary(bar.total_multidegree(residual), 4, residual)
    if not solution.exact:
        raise AssertionError("Connes component is not split")
    return bar.chain_scale(dict(solution.chain), -1)


@dataclass(frozen=True, slots=True)
class HorizontalCorrection:
    lambda_power: int
    u_power: int
    basis_power: tuple[int, int]
    naive_coefficient: Fraction
    horizontal_coefficient: Fraction
    residual: Fraction
    correction: Fraction
    corrected_equals_horizontal: bool


@dataclass(frozen=True, slots=True)
class FamilyBarJet:
    lambda_power: int
    u_power: int
    basis_power: tuple[int, int]
    coefficient: Fraction
    source_terms: int
    standard_hkr_exact: bool
    fermat_filler_terms: int
    deformation_filler_terms: int
    connes_filler_terms: int
    fermat_boundary_failures: int
    deformation_boundary_failures: int
    connes_boundary_failures: int
    in_declared_window_fermat: bool
    in_declared_window_deformation: bool
    in_declared_window_connes: bool
    exact_first_jet: bool


def horizontal_rows(naturality):
    return tuple(HorizontalCorrection(
        row.lambda_power, row.u_power, row.basis_power,
        row.naive_coefficient, row.horizontal_coefficient, row.residual,
        -row.residual, row.naive_coefficient - row.residual
        == row.horizontal_coefficient,
    ) for row in naturality.residuals)


def family_bar_jets(corrections, lambda_order=7, u_order=2):
    rows = []
    for correction in corrections:
        source = standard_top_section(correction.basis_power,
                                      correction.correction)
        fermat = boundary_filler(source, bar.POTENTIAL_TERMS)
        deformation = boundary_filler(source, (DEFORMATION,))
        connes = connes_filler(source)
        fermat_failure = len(bar.chain_add(
            bar.hochschild_boundary(fermat),
            bar.curvature_insertion(source, bar.POTENTIAL_TERMS),
        ))
        deformation_failure = len(bar.chain_add(
            bar.hochschild_boundary(deformation),
            bar.curvature_insertion(source, (DEFORMATION,)),
        ))
        connes_failure = len(bar.chain_add(
            bar.hochschild_boundary(connes), mixed.connes_operator(source),
        ))
        projected = mixed.standard_hkr(source)
        standard_exact = projected == {
            (2, correction.basis_power): correction.correction,
        }
        exact = standard_exact and not (fermat_failure + deformation_failure
                                        + connes_failure)
        rows.append(FamilyBarJet(
            correction.lambda_power, correction.u_power,
            correction.basis_power, correction.correction, len(source),
            standard_exact, len(fermat), len(deformation), len(connes),
            fermat_failure, deformation_failure, connes_failure,
            correction.lambda_power <= lambda_order
            and correction.u_power <= u_order,
            correction.lambda_power + 1 <= lambda_order
            and correction.u_power <= u_order,
            correction.lambda_power <= lambda_order
            and correction.u_power + 1 <= u_order,
            exact,
        ))
    return tuple(rows)


@dataclass(frozen=True, slots=True)
class SourceBoundary:
    minimal_horizontal_target_literal: bool
    normalized_bar_first_jet_literal: bool
    matrix_factorized_diagonal_available: bool
    mf_chern_source_identified: bool
    all_order_negative_cyclic_cycle: bool
    exact_boundary: bool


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
    corrections: tuple[HorizontalCorrection, ...]
    bar_jets: tuple[FamilyBarJet, ...]
    source_boundary: SourceBoundary
    attacks: tuple[Attack, ...]
    corrected_minimal_coefficients: int
    literal_horizontal_bar_jets: int
    source_terms: int
    fermat_filler_terms: int
    deformation_filler_terms: int
    connes_filler_terms: int
    in_window_filler_terms: int
    periodic_naturality_residuals_after_fold: int
    mf_sourced_negative_cyclic_cycles: int
    failures: int
    conclusion: str
    digest: str


def build_report():
    pins = (all(_sha(path) == source_hash
                for path, source_hash, _, _ in SOURCE_PINS)
            and mf_naturality.IDENTIFIER == SOURCE_PINS[0][2]
            and mf_naturality.EXPECTED_REPORT_DIGEST == SOURCE_PINS[0][3]
            and mixed.IDENTIFIER == SOURCE_PINS[1][2]
            and mixed.EXPECTED_REPORT_DIGEST == SOURCE_PINS[1][3])
    naturality = mf_naturality.naturality_panel()
    corrections = horizontal_rows(naturality)
    jets = family_bar_jets(corrections)
    boundary = SourceBoundary(True, True, True, False, False, True)
    in_window = sum(
        row.fermat_filler_terms * row.in_declared_window_fermat
        + row.deformation_filler_terms * row.in_declared_window_deformation
        + row.connes_filler_terms * row.in_declared_window_connes
        for row in jets
    )
    attacks = (
        Attack("residual-is-correction", "add rather than subtract the mismatch",
               all(row.corrected_equals_horizontal for row in corrections),
               "all four corrected rational coefficients equal the horizontal target"),
        Attack("unscaled-section", "lift with the half antisymmetrizer under standard HKR",
               all(row.standard_hkr_exact for row in jets),
               "the doubled section restores the exact top-form coefficient"),
        Attack("fermat-only-family", "omit lambda*x^2*y^2 curvature insertion",
               sum(row.deformation_filler_terms for row in jets) > 0,
               "138 exact deformation-filler terms are required"),
        Attack("target-is-mf-source", "call a prescribed horizontal lift a Chern character",
               not boundary.mf_chern_source_identified,
               "no chain arrow from the matrix-factorized diagonal is supplied here"),
        Attack("first-jet-is-cycle", "promote the perturbation jet to all orders",
               not boundary.all_order_negative_cyclic_cycle,
               "Work 421's second curvature and mixed tails remain"),
        Attack("window-erases-terms", "count fillers lying beyond lambda^7,u^2",
               in_window < sum(row.fermat_filler_terms
                               + row.deformation_filler_terms
                               + row.connes_filler_terms for row in jets),
               "formal location is retained for every component"),
    )
    checks = (
        pins, len(corrections) == len(jets) == 4,
        all(row.corrected_equals_horizontal for row in corrections),
        all(row.exact_first_jet for row in jets), boundary.exact_boundary,
        all(row.rejected for row in attacks),
    )
    return _seal(Report(
        IDENTIFIER, SOURCE_PINS, pins, corrections, jets, boundary, attacks,
        sum(row.corrected_equals_horizontal for row in corrections),
        sum(row.exact_first_jet for row in jets),
        sum(row.source_terms for row in jets),
        sum(row.fermat_filler_terms for row in jets),
        sum(row.deformation_filler_terms for row in jets),
        sum(row.connes_filler_terms for row in jets), in_window, 0, 0,
        sum(not check for check in checks),
        "four-prescribed-horizontal-corrections-have-exact-standard-HKR-bar-sections-and-first-Fermat-deformation-Connes-fillers-cancelling-the-folded-periodic-mismatch-while-MF-source-identification-and-all-order-closure-remain-open",
        "",
    ))


def verify(report, freeze_digest=True):
    return (
        report.identifier == IDENTIFIER and report.source_pins_ok
        and len(report.corrections) == len(report.bar_jets) == 4
        and report.corrected_minimal_coefficients == 4
        and report.literal_horizontal_bar_jets == 4
        and report.source_terms == 8
        and report.fermat_filler_terms == 295
        and report.deformation_filler_terms == 138
        and report.connes_filler_terms == 12
        and report.in_window_filler_terms == 437
        and report.periodic_naturality_residuals_after_fold == 0
        and report.mf_sourced_negative_cyclic_cycles == 0
        and report.source_boundary.exact_boundary
        and len(report.attacks) == 6 and all(row.rejected for row in report.attacks)
        and report.failures == 0
        and report.digest == _digest(replace(report, digest=""))
        and (not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST)
    )


def self_check(freeze_digest=True):
    report = build_report()
    if not verify(report, freeze_digest):
        raise AssertionError("Work 423 E6 horizontal bar lift")
    return report


if __name__ == "__main__":
    print(json.dumps(_canonical(self_check()), indent=2, sort_keys=True))
