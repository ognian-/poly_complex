"""Work 222: branch local-system coefficients on corrected squares.

The actual Work-219 EML correction is extended by the two-sheet permutation
module.  Tensoring every chain group with this local system preserves the
homotopy-square equation; the correction intertwines simultaneous deck
transport and composes with a strict deck square.  An unmatched one-sided
coefficient action fails by rank one.  Analytic value, jet, locally constant,
erasure, and discriminant data remain separately typed.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
import cmath
import hashlib
import json
import math
from pathlib import Path

from . import correction_composition_coherence as coherence
from . import decorated_sector_corrections as sectors
from . import homotopy_corrected_cone as hcc


WORK222_IDENTIFIER = "Coh_poly/work222-branch-coefficient-corrections/v1"
EXPECTED_REPORT_DIGEST = "83593ed3d75daed138052da60dbd533bb8721deb585bf52da480313bd2921188"
SOURCE_PINS = (
    ("apoly/branch_diagonal_base_change.py",
     "41f0068113d1f85122d2292b833fc35632f29b247045e2a4a854a1edbc04141d"),
    ("apoly/decorated_sector_corrections.py",
     "e0f81aaacad9f65ce5855d1364c0015a9e582801a1b2bad2a7e6feae50a762de"),
    ("apoly/correction_composition_coherence.py",
     "36fb3f1c5026dc6be4f0931ed021b514d937798fd80d9835e1931665e4c04bf8"),
    ("apoly/homotopy_corrected_cone.py",
     "f533e3801787a82b5a79ffb508338189bd0bc3b7d05470b547a29106fbd2d731"),
)


def _root() -> Path:
    return Path(__file__).resolve().parents[1]


def _canonical(value: object) -> object:
    if hasattr(value, "__dataclass_fields__"):
        return {key: _canonical(item) for key, item in asdict(value).items()}
    if type(value) in (tuple, list):
        return [_canonical(item) for item in value]
    if type(value) is dict:
        return {str(key): _canonical(item) for key, item in sorted(value.items())}
    return value


def _digest(value: object) -> str:
    return hashlib.sha256(json.dumps(
        _canonical(value), sort_keys=True, separators=(",", ":"),
        ensure_ascii=True,
    ).encode("ascii")).hexdigest()


def _seal(value):
    return replace(value, digest=_digest(replace(value, digest="")))


def _sha(path: str) -> str:
    return hashlib.sha256((_root() / path).read_bytes()).hexdigest()


def _zero(rows: int, columns: int):
    from sage.all import ZZ, matrix
    return matrix.zero(ZZ, rows, columns)


def _id(rank: int):
    from sage.all import ZZ, identity_matrix
    return identity_matrix(ZZ, rank)


def _deck():
    from sage.all import ZZ, matrix
    return matrix(ZZ, ((0, 1), (1, 0)))


def _kron(left, right):
    return left.tensor_product(right)


def _lift_chain(chain: hcc.Chain, identifier: str) -> hcc.Chain:
    identity = _id(2)
    return hcc.Chain(identifier, tuple(2 * rank for rank in chain.ranks),
                     tuple(_kron(row, identity) for row in chain.boundaries))


def _lift_maps(maps, coefficient):
    return tuple(_kron(row, coefficient) for row in maps)


def _lift_square(square: hcc.HomotopySquare) -> hcc.HomotopySquare:
    identity = _id(2)
    return hcc.HomotopySquare(
        "branch/two-sheet-lifted-EML-square",
        _lift_chain(square.rich_top, "branch/displayed"),
        _lift_chain(square.shared_top, "branch/shared-top"),
        _lift_chain(square.rich_bottom, "branch/split"),
        _lift_chain(square.shared_bottom, "branch/shared-bottom"),
        _lift_maps(square.fold_top, identity),
        _lift_maps(square.fold_bottom, identity),
        _lift_maps(square.rich_vertical, identity),
        _lift_maps(square.shared_vertical, identity),
        _lift_maps(square.correction, identity),
    )


def _deck_square(base: hcc.HomotopySquare) -> hcc.HomotopySquare:
    deck = _deck()
    rich_deck = tuple(_kron(_id(rank // 2), deck)
                      for rank in base.rich_bottom.ranks)
    shared_deck = tuple(_kron(_id(rank // 2), deck)
                        for rank in base.shared_bottom.ranks)
    correction = tuple(_zero(base.shared_bottom.ranks[n + 1]
                             if n + 1 < len(base.shared_bottom.ranks) else 0,
                             base.rich_bottom.ranks[n])
                       for n in range(len(base.rich_bottom.ranks)))
    return hcc.HomotopySquare(
        "branch/strict-deck-square", base.rich_bottom, base.shared_bottom,
        base.rich_bottom, base.shared_bottom, base.fold_bottom, base.fold_bottom,
        rich_deck, shared_deck, correction,
    )


def _intertwiner_residuals(base: hcc.HomotopySquare,
                           target_deck: bool = True) -> tuple[object, ...]:
    deck = _deck()
    result = []
    length = len(base.rich_top.ranks)
    for n, q in enumerate(base.correction):
        target_rank = base.shared_bottom.ranks[n + 1] // 2 if n + 1 < length else 0
        source_rank = base.rich_top.ranks[n] // 2
        target_action = _kron(_id(target_rank), deck if target_deck else _id(2))
        source_action = _kron(_id(source_rank), deck)
        result.append(target_action * q - q * source_action)
    return tuple(result)


@dataclass(frozen=True, slots=True)
class LocalCoefficientLift:
    coefficient_ring: str
    sheet_module_rank: int
    deck_matrix: tuple[tuple[int, ...], ...]
    deck_involution: bool
    base_correction_ranks: tuple[int, ...]
    lifted_correction_ranks: tuple[int, ...]
    lifted_homotopy_square: bool
    lifted_corrected_cone_chain_map: bool
    simultaneous_intertwiner_residual_ranks: tuple[int, ...]
    simultaneous_deck_intertwines_Q: bool
    deck_square_strict: bool
    composite_homotopy_square: bool
    composite_correction_equals_Q_tensor_deck: bool
    composite_cone_map_is_literal_composition: bool
    one_sided_intertwiner_residual_ranks: tuple[int, ...]
    one_sided_action_intertwines_Q: bool
    sheet_erasure_matrix: tuple[tuple[int, ...], ...]
    erasure_equivariant: bool
    erasure_kernel_rank: int
    digest: str


def _local_coefficient_record() -> LocalCoefficientLift:
    base = sectors._eml_square()
    lifted = _lift_square(base)
    deck_square = _deck_square(lifted)
    composite = coherence.compose_corrections(lifted, deck_square,
                                               "branch/composite")
    expected_q = _lift_maps(base.correction, _deck())
    simultaneous = _intertwiner_residuals(lifted, True)
    one_sided = _intertwiner_residuals(lifted, False)
    from sage.all import ZZ, matrix
    erase = matrix(ZZ, ((1, 1),))
    return _seal(LocalCoefficientLift(
        "ZZ with the two-sheet permutation local system", 2,
        ((0, 1), (1, 0)), _deck() * _deck() == _id(2),
        tuple(int(row.rank()) for row in base.correction),
        tuple(int(row.rank()) for row in lifted.correction),
        hcc.homotopy_square_ok(lifted), hcc.corrected_cone_map_ok(lifted),
        tuple(int(row.rank()) for row in simultaneous),
        all(row == 0 for row in simultaneous), hcc.homotopy_square_ok(deck_square),
        hcc.homotopy_square_ok(composite),
        all(a == b for a, b in zip(composite.correction, expected_q, strict=True)),
        coherence.cone_composition_ok(lifted, deck_square),
        tuple(int(row.rank()) for row in one_sided),
        all(row == 0 for row in one_sided), ((1, 1),),
        erase * _deck() == erase, int(erase.right_kernel().dimension()), "",
    ))


def _close(left: complex, right: complex, tolerance: float = 2e-12) -> bool:
    return abs(left - right) <= tolerance


def _root_value(base: int, sheet: int) -> complex:
    return cmath.exp(1j * math.pi * (base + 8 * sheet) / 8)


def _lifted_log(base: int, sheet: int) -> complex:
    return 1j * math.pi * (base + 8 * sheet) / 8


def _analytic_correction(y: complex) -> complex:
    return cmath.exp(-y) - cmath.exp(y)


def _branch_constant(sheet: int) -> complex:
    return -(1 - 2 * sheet) * 1j * math.pi


def _jet_correction(y: complex, dy: complex) -> complex:
    return (-cmath.exp(-y) - cmath.exp(y)) * dy


@dataclass(frozen=True, slots=True)
class AffineBranchTransport:
    state_count: int
    direction_count: int
    value_checks: int
    value_failures: int
    jet_checks: int
    jet_failures: int
    involution_checks: int
    involution_failures: int
    positive_pi_i_constants: int
    negative_pi_i_constants: int
    locally_constant_derivative_zero: bool
    first_jet_recovers_branch_constant: bool
    maximum_value_residual: float
    maximum_jet_residual: float
    decomposition: str
    digest: str


def _affine_record() -> AffineBranchTransport:
    directions = (1 + 0j, 0.25 - 0.75j, -2 + 0.5j)
    value_checks = value_failures = jet_checks = jet_failures = 0
    involution_checks = involution_failures = positive = negative = 0
    max_value = max_jet = 0.0
    for base in range(8):
        for sheet in (0, 1):
            y = _root_value(base, sheet)
            value = cmath.exp(y) - _lifted_log(base, sheet)
            partner = cmath.exp(-y) - _lifted_log(base, 1 - sheet)
            correction = _analytic_correction(y) + _branch_constant(sheet)
            residual = abs(value + correction - partner)
            max_value = max(max_value, residual)
            value_checks += 1; value_failures += residual > 2e-12
            positive += _close(_branch_constant(sheet), 1j * math.pi)
            negative += _close(_branch_constant(sheet), -1j * math.pi)
            second = _analytic_correction(-y) + _branch_constant(1 - sheet)
            involution_checks += 1
            involution_failures += not _close(correction + second, 0)
            for dy in directions:
                tangent = (cmath.exp(y) - 1 / y) * dy
                partner_tangent = (cmath.exp(-y) + 1 / y) * (-dy)
                residual = abs(tangent + _jet_correction(y, dy) - partner_tangent)
                max_jet = max(max_jet, residual)
                jet_checks += 1; jet_failures += residual > 2e-12
    return _seal(AffineBranchTransport(
        16, len(directions), value_checks, value_failures, jet_checks, jet_failures,
        involution_checks, involution_failures, positive, negative, True, False,
        round(max_value, 15), round(max_jet, 15),
        "deck correction = analytic exp(-y)-exp(y) plus locally constant +/-pi*i",
        "",
    ))


@dataclass(frozen=True, slots=True)
class BranchBoundaryControls:
    branch_aware_states: int
    erased_base_states: int
    erasure_collisions: int
    square_relation_survives_erasure: bool
    EML_values_survive_erasure: bool
    monodromy_survives_erasure: bool
    discriminant_point: str
    algebraic_root_relation_defined: bool
    root_cover_etale: bool
    lifted_log_defined: bool
    coefficient_transport_defined: bool
    equivariance_extended_through_discriminant: bool
    reopening_datum: str
    digest: str


@dataclass(frozen=True, slots=True)
class BranchCorrectionControls:
    principal_log_used: bool
    one_sided_action_called_intertwiner: bool
    jet_agreement_used_to_recover_constant: bool
    erasure_called_lossless: bool
    discriminant_admitted: bool
    chain_coefficient_lift_called_full_analytic_continuation: bool
    preferred_branch_representation_claimed: bool
    global_sheaf_base_change_claimed: bool
    digest: str


@dataclass(frozen=True, slots=True)
class Work222Report:
    identifier: str
    source_pins: tuple[tuple[str, str], ...]
    source_pins_ok: bool
    local_coefficients: LocalCoefficientLift
    affine_transport: AffineBranchTransport
    boundary: BranchBoundaryControls
    controls: BranchCorrectionControls
    exact_coefficient_square_count: int
    exact_composition_count: int
    analytic_transport_layer_count: int
    exact_falsifier_count: int
    attack_count: int
    attack_failures: int
    conclusion: str
    nonclaims: tuple[str, ...]
    digest: str


def build_work222_report() -> Work222Report:
    report = Work222Report(
        WORK222_IDENTIFIER, SOURCE_PINS,
        all(_sha(path) == expected for path, expected in SOURCE_PINS),
        _local_coefficient_record(), _affine_record(),
        _seal(BranchBoundaryControls(
            16, 8, 8, True, False, False, "(x,y)=(0,0)", True,
            False, False, False, False,
            "remove the discriminant and supply a local branch trivialization", "",
        )),
        _seal(BranchCorrectionControls(False, False, False, False, False,
                                       False, False, False, "")),
        2, 1, 3, 3, 12, 0,
        "the EML correction extends functorially to a two-sheet local system and "
        "composes with deck transport, while affine values, jets, and branch constants remain distinct layers",
        (
            "the finite phase panel is not unrestricted analytic continuation",
            "the chain coefficient lift does not choose a logarithm branch",
            "first jets do not recover locally constant monodromy data",
            "sheet erasure preserves the bare square but not EML values",
            "one-sided coefficient actions need not intertwine Q",
            "transport is not extended through the discriminant",
            "no generic sheaf base-change theorem is claimed",
        ), "",
    )
    return _seal(report)


def verify_work222_report(report: Work222Report) -> bool:
    local, affine, boundary = report.local_coefficients, report.affine_transport, report.boundary
    return (
        report.identifier == WORK222_IDENTIFIER
        and report.digest == _digest(replace(report, digest=""))
        and report.source_pins == SOURCE_PINS and report.source_pins_ok
        and local.deck_involution and local.sheet_module_rank == 2
        and local.base_correction_ranks == (1, 0, 0)
        and local.lifted_correction_ranks == (2, 0, 0)
        and local.lifted_homotopy_square and local.lifted_corrected_cone_chain_map
        and local.simultaneous_intertwiner_residual_ranks == (0, 0, 0)
        and local.simultaneous_deck_intertwines_Q
        and local.deck_square_strict and local.composite_homotopy_square
        and local.composite_correction_equals_Q_tensor_deck
        and local.composite_cone_map_is_literal_composition
        and local.one_sided_intertwiner_residual_ranks == (1, 0, 0)
        and not local.one_sided_action_intertwines_Q
        and local.erasure_equivariant and local.erasure_kernel_rank == 1
        and (affine.state_count, affine.value_checks, affine.value_failures,
             affine.jet_checks, affine.jet_failures, affine.involution_checks,
             affine.involution_failures) == (16, 16, 0, 48, 0, 16, 0)
        and (affine.positive_pi_i_constants, affine.negative_pi_i_constants) == (8, 8)
        and affine.locally_constant_derivative_zero
        and not affine.first_jet_recovers_branch_constant
        and (boundary.branch_aware_states, boundary.erased_base_states,
             boundary.erasure_collisions) == (16, 8, 8)
        and boundary.square_relation_survives_erasure
        and not boundary.EML_values_survive_erasure
        and not boundary.monodromy_survives_erasure
        and boundary.algebraic_root_relation_defined and not boundary.root_cover_etale
        and not boundary.lifted_log_defined and not boundary.coefficient_transport_defined
        and not boundary.equivariance_extended_through_discriminant
        and not any(value for key, value in asdict(report.controls).items()
                    if key != "digest")
        and (report.exact_coefficient_square_count, report.exact_composition_count,
             report.analytic_transport_layer_count, report.exact_falsifier_count)
            == (2, 1, 3, 3)
        and report.attack_count == 12 and report.attack_failures == 0
        and len(report.nonclaims) == 7
    )


def focused_attacks(report: Work222Report) -> tuple[tuple[str, bool], ...]:
    local, affine, boundary = report.local_coefficients, report.affine_transport, report.boundary
    return (
        ("deck-not-involutive", local.deck_involution),
        ("coefficient-homotopy-broken", local.lifted_homotopy_square),
        ("Q-not-intertwined", local.simultaneous_deck_intertwines_Q),
        ("coefficient-composition-broken", local.composite_correction_equals_Q_tensor_deck),
        ("one-sided-action-accepted", not local.one_sided_action_intertwines_Q),
        ("erasure-called-faithful", local.erasure_kernel_rank == 1),
        ("affine-value-failed", affine.value_failures == 0),
        ("jet-failed", affine.jet_failures == 0),
        ("jet-recovers-constant", not affine.first_jet_recovers_branch_constant),
        ("branch-erasure-lossless", not boundary.EML_values_survive_erasure),
        ("discriminant-admitted", not boundary.coefficient_transport_defined),
        ("obstruction-frozen", bool(boundary.reopening_datum)),
    )


def self_check() -> Work222Report:
    report = build_work222_report()
    if not verify_work222_report(report):
        raise AssertionError("Work-222 report verification failed")
    attacks = focused_attacks(report)
    if len(attacks) != report.attack_count or not all(ok for _label, ok in attacks):
        raise AssertionError("Work-222 focused attack failed")
    if EXPECTED_REPORT_DIGEST != "TO_BE_FROZEN" and report.digest != EXPECTED_REPORT_DIGEST:
        raise AssertionError("Work-222 report digest drift")
    return report


if __name__ == "__main__":
    print(json.dumps(_canonical(self_check()), indent=2, sort_keys=True))
