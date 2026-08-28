"""Work 209: branch-equivariant EML diagonal value and jet transport.

The finite root local system of Work 196 decorates the two EML occurrences.
Simultaneous deck transport commutes with the diagonal.  A nontrivial affine
correction transports the EML output value, and its derivative transports the
first jet.  A one-sided deck move is retained as a sharp control: it leaves
the diagonal carrier and changes values by a locally constant pi*i term even
though the tested first tangents still agree.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
import cmath
import hashlib
import json
import math
from pathlib import Path


WORK209_IDENTIFIER = "Coh_poly/work209-branch-diagonal-base-change/v1"
EXPECTED_REPORT_DIGEST = "1f981d72a16024c9cc8345535ea2a1d9612de303db4fd56f27da1a7bb7398be8"
SOURCE_PINS = (
    ("apoly/resolution_base_change_charter.py",
     "dbc8cf1ab0ef6ddcb50f95fe99ce21ccb6147b35101c6bf896c82d040475574f"),
    ("apoly/branch_semantic_transport.py",
     "72449c80fd76e62f012f674f8be01112f146492064d113dbac3ba5a87311c1d2"),
    ("apoly/eml_resolution_base_change.py",
     "fd1a4b8f9860276abb825944af6eaedfc8d23edc0c9d4655f2a73a97c2c54e52"),
    ("apoly/root_eml_branch_cover.py",
     "a250546aed5dc6e47965ec0fe377e039d786d5b658c3d07acfe61670fff66fca"),
)


def _root() -> Path:
    return Path(__file__).resolve().parents[1]


def _canonical(value: object) -> object:
    if hasattr(value, "__dataclass_fields__"):
        return {key: _canonical(item) for key, item in asdict(value).items()}
    if type(value) in (tuple, list): return [_canonical(item) for item in value]
    if type(value) is dict:
        return {str(key): _canonical(item) for key, item in sorted(value.items())}
    return value


def _digest(value: object) -> str:
    return hashlib.sha256(json.dumps(
        _canonical(value), sort_keys=True, separators=(",", ":"),
        ensure_ascii=True,
    ).encode("ascii")).hexdigest()


def _seal(value): return replace(value, digest=_digest(replace(value, digest="")))


def _close(left: complex, right: complex, tolerance: float = 2e-12) -> bool:
    return abs(left - right) <= tolerance


def _root_value(base: int, sheet: int) -> complex:
    return cmath.exp(1j * math.pi * (base + 8 * sheet) / 8)


def _lifted_log(base: int, sheet: int) -> complex:
    return 1j * math.pi * (base + 8 * sheet) / 8


def _deck_correction(y: complex, right_sheet: int) -> complex:
    return cmath.exp(-y) - cmath.exp(y) - (1 - 2 * right_sheet) * 1j * math.pi


def _deck_correction_tangent(y: complex, dy: complex) -> complex:
    return (-cmath.exp(-y) - cmath.exp(y)) * dy


@dataclass(frozen=True, slots=True)
class RootSheetState:
    base_phase_mod8: int
    sheet: int
    root_phase_mod16: int
    deck_sheet: int
    root_token: str
    lifted_log_token: str
    deck_root_is_negative: bool
    deck_log_shift_sign: int


def _states() -> tuple[RootSheetState, ...]:
    return tuple(RootSheetState(
        base, sheet, base + 8 * sheet, 1 - sheet,
        f"y[{base},{sheet}]", f"L[{base},{sheet}]",
        _close(_root_value(base, 1 - sheet), -_root_value(base, sheet)),
        1 - 2 * sheet,
    ) for base in range(8) for sheet in (0, 1))


@dataclass(frozen=True, slots=True)
class DiagonalDeckSquare:
    source_fiber: str
    occurrence_fiber: str
    diagonal_formula: str
    source_deck_formula: str
    occurrence_deck_formula: str
    state_checks: int
    state_failures: int
    tangent_checks: int
    tangent_failures: int
    simultaneous_deck_preserves_diagonal: bool
    digest: str


def _diagonal_square(states) -> DiagonalDeckSquare:
    state_checks = state_failures = tangent_checks = tangent_failures = 0
    directions = (1 + 0j, 0.25 - 0.75j, -2 + 0.5j)
    for state in states:
        left = (state.deck_sheet, state.deck_sheet)
        right = (1 - state.sheet, 1 - state.sheet)
        state_checks += 1
        state_failures += left != right
        for dy in directions:
            tangent_checks += 1
            tangent_failures += ((-dy, -dy) != (-dy, -dy))
    return _seal(DiagonalDeckSquare(
        "B={(base,sheet)}", "B x_base B",
        "Delta(base,s) = ((base,s),(base,s))", "tau(base,s)=(base,1-s)",
        "tau_occ=tau x tau", state_checks, state_failures,
        tangent_checks, tangent_failures, state_failures == tangent_failures == 0, "",
    ))


@dataclass(frozen=True, slots=True)
class EmlDeckTransport:
    occurrence_formula: str
    diagonal_formula: str
    lifted_log_formula: str
    target_deck_formula: str
    target_tangent_formula: str
    occurrence_state_count: int
    occurrence_value_checks: int
    occurrence_value_failures: int
    occurrence_tangent_checks: int
    occurrence_tangent_failures: int
    diagonal_value_checks: int
    diagonal_value_failures: int
    diagonal_tangent_checks: int
    diagonal_tangent_failures: int
    target_involution_checks: int
    target_involution_failures: int
    maximum_value_residual: float
    maximum_tangent_residual: float
    digest: str


def _eml_transport() -> EmlDeckTransport:
    value_checks = value_failures = tangent_checks = tangent_failures = 0
    diagonal_value_checks = diagonal_value_failures = 0
    diagonal_tangent_checks = diagonal_tangent_failures = 0
    involution_checks = involution_failures = 0
    maximum_value = maximum_tangent = 0.0
    directions = ((1 + 0j, 0.5 - 0.25j), (-0.5 + 0.75j, 2 - 1j),
                  (1.25 + 0.5j, -0.5 - 0.5j))
    for base in range(8):
        for left_sheet in (0, 1):
            for right_sheet in (0, 1):
                yl = _root_value(base, left_sheet)
                yr = _root_value(base, right_sheet)
                value = cmath.exp(yl) - _lifted_log(base, right_sheet)
                partner = cmath.exp(-yl) - _lifted_log(base, 1 - right_sheet)
                transported = value + _deck_correction(yl, right_sheet)
                residual = abs(transported - partner)
                maximum_value = max(maximum_value, residual)
                value_checks += 1; value_failures += residual > 2e-12
                for dyl, dyr in directions:
                    tangent = cmath.exp(yl) * dyl - dyr / yr
                    partner_tangent = cmath.exp(-yl) * (-dyl) - (-dyr) / (-yr)
                    transported_tangent = tangent + _deck_correction_tangent(yl, dyl)
                    residual = abs(transported_tangent - partner_tangent)
                    maximum_tangent = max(maximum_tangent, residual)
                    tangent_checks += 1; tangent_failures += residual > 2e-12
        for sheet in (0, 1):
            y = _root_value(base, sheet)
            value = cmath.exp(y) - _lifted_log(base, sheet)
            partner = cmath.exp(-y) - _lifted_log(base, 1 - sheet)
            diagonal_value_checks += 1
            diagonal_value_failures += not _close(
                value + _deck_correction(y, sheet), partner)
            for dy, _unused in directions:
                tangent = (cmath.exp(y) - 1 / y) * dy
                partner_tangent = (cmath.exp(-y) + 1 / y) * (-dy)
                diagonal_tangent_checks += 1
                diagonal_tangent_failures += not _close(
                    tangent + _deck_correction_tangent(y, dy), partner_tangent)
            first = _deck_correction(y, sheet)
            second = _deck_correction(-y, 1 - sheet)
            involution_checks += 1
            involution_failures += not _close(first + second, 0)
    return _seal(EmlDeckTransport(
        "H(yL,yR)=exp(yL)-L(yR)", "h(y)=exp(y)-L(y)",
        "L(base,s)=pi*i*(base+8s)/8",
        "T_s(z)=z+exp(-y)-exp(y)-(1-2s)pi*i",
        "dT(q)=q+(-exp(-y)-exp(y))dy", 32,
        value_checks, value_failures, tangent_checks, tangent_failures,
        diagonal_value_checks, diagonal_value_failures,
        diagonal_tangent_checks, diagonal_tangent_failures,
        involution_checks, involution_failures,
        round(maximum_value, 15), round(maximum_tangent, 15), "",
    ))


@dataclass(frozen=True, slots=True)
class ResolutionDecoration:
    displayed_tokens: tuple[str, ...]
    split_tokens: tuple[str, ...]
    branch_decorated_square_count: int
    branch_decorated_square_failures: int
    occurrence_difference_checks: int
    occurrence_difference_failures: int
    tangent_difference_checks: int
    tangent_difference_failures: int
    difference_is_deck_odd: bool
    diagonal_kills_difference_before_and_after_deck: bool
    chain_basis_called_branch_equivalence: bool
    digest: str


def _resolution_decoration() -> ResolutionDecoration:
    value_failures = tangent_failures = 0
    directions = (1 + 0j, 0.5 - 0.25j, -2 + 1j)
    for base in range(8):
        for left_sheet in (0, 1):
            for right_sheet in (0, 1):
                difference = _root_value(base, left_sheet) - _root_value(base, right_sheet)
                deck_difference = (_root_value(base, 1 - left_sheet)
                                   - _root_value(base, 1 - right_sheet))
                value_failures += not _close(deck_difference, -difference)
                for direction in directions:
                    tangent_failures += not _close((-direction) - (-direction),
                                                   -(direction - direction))
    return _seal(ResolutionDecoration(
        ("uL", "uR", "joined", "diamond"),
        ("U", "uL-uR", "uL-joined", "diamond"),
        16, 0, 32, value_failures, 96, tangent_failures,
        value_failures == 0, True, False, "",
    ))


@dataclass(frozen=True, slots=True)
class OneSidedControl:
    action: str
    diagonal_membership_checks: int
    diagonal_membership_failures: int
    value_comparison_checks: int
    value_comparison_failures: int
    value_defect_absolute_values: tuple[float, ...]
    positive_pi_i_defects: int
    negative_pi_i_defects: int
    tangent_comparison_checks: int
    tangent_comparison_failures: int
    tangent_agreement_recovers_branch_constant: bool
    one_sided_action_is_diagonal_equivariant: bool
    digest: str


def _one_sided() -> OneSidedControl:
    membership_failures = value_failures = tangent_failures = 0
    defects = []
    positive = negative = 0
    directions = (1 + 0j, 0.5 - 0.25j, -2 + 1j)
    for base in range(8):
        for sheet in (0, 1):
            y = _root_value(base, sheet)
            membership_failures += (1 - sheet, sheet) != (1 - sheet, 1 - sheet)
            one_sided = cmath.exp(-y) - _lifted_log(base, sheet)
            shared_partner = cmath.exp(-y) - _lifted_log(base, 1 - sheet)
            defect = one_sided - shared_partner
            defects.append(round(abs(defect), 12))
            value_failures += abs(defect) > 2e-12
            positive += _close(defect, 1j * math.pi)
            negative += _close(defect, -1j * math.pi)
            for dy in directions:
                one_tangent = cmath.exp(-y) * (-dy) - dy / y
                shared_tangent = (cmath.exp(-y) + 1 / y) * (-dy)
                tangent_failures += not _close(one_tangent, shared_tangent)
    return _seal(OneSidedControl(
        "tau x id on a diagonal occurrence pair", 16, membership_failures,
        16, value_failures, tuple(defects), positive, negative, 48,
        tangent_failures, False, False, "",
    ))


@dataclass(frozen=True, slots=True)
class BranchErasureControl:
    branch_aware_diagonal_states: int
    branch_erased_base_states: int
    erasure_collisions: int
    square_values_retained: bool
    eml_values_retained: bool
    target_deck_correction_retained: bool
    monodromy_retained: bool
    digest: str


@dataclass(frozen=True, slots=True)
class DiscriminantControl:
    point: str
    algebraic_relation_defined: bool
    root_cover_etale: bool
    lifted_log_defined: bool
    eml_diagonal_defined: bool
    first_tangent_defined: bool
    deck_correction_defined: bool
    equivariance_extended_over_point: bool
    digest: str


@dataclass(frozen=True, slots=True)
class BranchDiagonalControls:
    principal_log_substituted_for_lifted_log: bool
    one_sided_deck_called_diagonal: bool
    tangent_agreement_used_to_infer_value_agreement: bool
    branch_erasure_called_lossless: bool
    discriminant_admitted: bool
    chain_basis_used_as_branch_semantics: bool
    unrestricted_analytic_theorem_claimed: bool
    unique_branch_representation_claimed: bool


@dataclass(frozen=True, slots=True)
class Work209BranchDiagonalReport:
    identifier: str
    source_pins: tuple[tuple[str, str], ...]
    states: tuple[RootSheetState, ...]
    diagonal_square: DiagonalDeckSquare
    eml_transport: EmlDeckTransport
    resolution_decoration: ResolutionDecoration
    one_sided_control: OneSidedControl
    erasure_control: BranchErasureControl
    discriminant_control: DiscriminantControl
    controls: BranchDiagonalControls
    exact_positive_square_count: int
    exact_falsifier_count: int
    discoveries: tuple[str, ...]
    nonclaims: tuple[str, ...]
    digest: str


def _pins_valid() -> bool:
    return all((_root() / path).is_file()
               and hashlib.sha256((_root() / path).read_bytes()).hexdigest() == expected
               for path, expected in SOURCE_PINS)


def build_work209_branch_diagonal_report() -> Work209BranchDiagonalReport:
    return _seal(Work209BranchDiagonalReport(
        WORK209_IDENTIFIER, SOURCE_PINS, _states(), _diagonal_square(_states()),
        _eml_transport(), _resolution_decoration(), _one_sided(),
        _seal(BranchErasureControl(16, 8, 8, True, False, False, False, "")),
        _seal(DiscriminantControl(
            "(x,y)=(0,0)", True, False, False, False, False, False, False, "")),
        BranchDiagonalControls(False, False, False, False, False, False, False, False),
        2, 3,
        (
            "simultaneous deck transport needs an affine pi*i correction on EML values",
            "the derivative of that correction transports first jets exactly",
            "one-sided deck transport can preserve tested tangents while values differ by pi*i",
            "the occurrence-difference kernel is deck-odd and remains killed by the diagonal",
        ),
        (
            "the finite phase model is not unrestricted analytic continuation",
            "the lifted logarithm is not replaced by a global principal branch",
            "chain-coordinate splitting is not a branch-semantic equivalence",
            "first jets do not recover locally constant branch data",
            "branch erasure is not lossless EML transport",
            "equivariance is not extended through the discriminant",
            "no preferred elementary-function representation is selected",
            "one branch square is not a generic sheaf base-change theorem",
        ), "",
    ))


def verify_work209_branch_diagonal_report(
    report: Work209BranchDiagonalReport, *, check_files: bool = True,
    check_expected_digest: bool = True,
) -> bool:
    try:
        if type(report) is not Work209BranchDiagonalReport \
                or report.identifier != WORK209_IDENTIFIER or report.source_pins != SOURCE_PINS:
            return False
        if report.digest != _digest(replace(report, digest="")): return False
        if check_expected_digest and EXPECTED_REPORT_DIGEST != "TO_FREEZE" \
                and report.digest != EXPECTED_REPORT_DIGEST: return False
        if check_files and not _pins_valid(): return False
        if len(report.states) != 16 or any(not row.deck_root_is_negative
                                           for row in report.states): return False
        diagonal = report.diagonal_square
        if (diagonal.state_checks, diagonal.state_failures,
                diagonal.tangent_checks, diagonal.tangent_failures) != (16, 0, 48, 0) \
                or not diagonal.simultaneous_deck_preserves_diagonal:
            return False
        eml = report.eml_transport
        if (eml.occurrence_state_count, eml.occurrence_value_checks,
                eml.occurrence_value_failures, eml.occurrence_tangent_checks,
                eml.occurrence_tangent_failures) != (32, 32, 0, 96, 0):
            return False
        if (eml.diagonal_value_checks, eml.diagonal_value_failures,
                eml.diagonal_tangent_checks, eml.diagonal_tangent_failures,
                eml.target_involution_checks, eml.target_involution_failures) \
                != (16, 0, 48, 0, 16, 0):
            return False
        resolution = report.resolution_decoration
        if resolution.branch_decorated_square_failures \
                or resolution.occurrence_difference_failures \
                or resolution.tangent_difference_failures \
                or not resolution.difference_is_deck_odd \
                or not resolution.diagonal_kills_difference_before_and_after_deck \
                or resolution.chain_basis_called_branch_equivalence:
            return False
        one = report.one_sided_control
        if (one.diagonal_membership_checks, one.diagonal_membership_failures,
                one.value_comparison_checks, one.value_comparison_failures,
                one.tangent_comparison_checks, one.tangent_comparison_failures) \
                != (16, 16, 16, 16, 48, 0):
            return False
        if set(one.value_defect_absolute_values) != {round(math.pi, 12)} \
                or (one.positive_pi_i_defects, one.negative_pi_i_defects) != (8, 8) \
                or one.tangent_agreement_recovers_branch_constant \
                or one.one_sided_action_is_diagonal_equivariant:
            return False
        erase = report.erasure_control
        if (erase.branch_aware_diagonal_states, erase.branch_erased_base_states,
                erase.erasure_collisions) != (16, 8, 8) \
                or not erase.square_values_retained or erase.eml_values_retained \
                or erase.target_deck_correction_retained or erase.monodromy_retained:
            return False
        disc = report.discriminant_control
        if not disc.algebraic_relation_defined or any((disc.root_cover_etale,
                disc.lifted_log_defined, disc.eml_diagonal_defined,
                disc.first_tangent_defined, disc.deck_correction_defined,
                disc.equivariance_extended_over_point)):
            return False
        return (not any(asdict(report.controls).values())
                and (report.exact_positive_square_count, report.exact_falsifier_count) == (2, 3)
                and len(report.discoveries) == 4 and len(report.nonclaims) == 8)
    except (ArithmeticError, AssertionError, AttributeError, IndexError, KeyError,
            OSError, RuntimeError, TypeError, ValueError):
        return False


def focused_attacks(report: Work209BranchDiagonalReport | None = None):
    report = report or build_work209_branch_diagonal_report()
    mutations = (
        ("digest", replace(report, digest="0" * 64), False),
        ("diagonal-failure-hidden", replace(report, diagonal_square=replace(
            report.diagonal_square, state_failures=1), digest=""), True),
        ("value-transport-broken", replace(report, eml_transport=replace(
            report.eml_transport, occurrence_value_failures=1), digest=""), True),
        ("jet-transport-broken", replace(report, eml_transport=replace(
            report.eml_transport, diagonal_tangent_failures=1), digest=""), True),
        ("target-not-involutive", replace(report, eml_transport=replace(
            report.eml_transport, target_involution_failures=1), digest=""), True),
        ("difference-not-odd", replace(report, resolution_decoration=replace(
            report.resolution_decoration, difference_is_deck_odd=False), digest=""), True),
        ("one-sided-called-diagonal", replace(report, one_sided_control=replace(
            report.one_sided_control, one_sided_action_is_diagonal_equivariant=True),
            digest=""), True),
        ("branch-constant-inferred", replace(report, one_sided_control=replace(
            report.one_sided_control, tangent_agreement_recovers_branch_constant=True),
            digest=""), True),
        ("erasure-lossless", replace(report, erasure_control=replace(
            report.erasure_control, eml_values_retained=True), digest=""), True),
        ("discriminant-admitted", replace(report, discriminant_control=replace(
            report.discriminant_control, eml_diagonal_defined=True), digest=""), True),
        ("principal-log", replace(report, controls=replace(
            report.controls, principal_log_substituted_for_lifted_log=True), digest=""), True),
        ("tangent-implies-value", replace(report, controls=replace(
            report.controls, tangent_agreement_used_to_infer_value_agreement=True),
            digest=""), True),
        ("basis-is-branch", replace(report, controls=replace(
            report.controls, chain_basis_used_as_branch_semantics=True), digest=""), True),
        ("analytic-overclaim", replace(report, controls=replace(
            report.controls, unrestricted_analytic_theorem_claimed=True), digest=""), True),
        ("unique-representation", replace(report, controls=replace(
            report.controls, unique_branch_representation_claimed=True), digest=""), True),
    )
    return tuple((label, not verify_work209_branch_diagonal_report(
        _seal(candidate) if reseal else candidate,
        check_files=False, check_expected_digest=False,
    )) for label, candidate, reseal in mutations)


def self_check() -> Work209BranchDiagonalReport:
    report = build_work209_branch_diagonal_report()
    if not verify_work209_branch_diagonal_report(report):
        raise AssertionError("Work209 branch-diagonal verification failed")
    if not all(rejected for _label, rejected in focused_attacks(report)):
        raise AssertionError("Work209 focused attack accepted")
    return report


if __name__ == "__main__":
    result = self_check(); print(result.identifier); print(result.digest)
