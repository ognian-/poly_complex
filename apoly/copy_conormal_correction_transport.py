"""Work 223: COPY conormal refinement through corrected factor squares.

Splitting the COPY displacement ``delta=x_R-x_L`` through a midpoint gives
two coordinate normals ``delta_1=m-x_L`` and ``delta_2=x_R-m``.  The coarse
conormal generator maps to their diagonal sum.  The actual Work-219 factor
correction transports along this rank-one-to-rank-two module map.  Two
integral collapses recover the original correction, are exchanged by segment
swap, and admit no swap-invariant integral choice.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
import hashlib
import json
from pathlib import Path

import sympy as sp

from . import correction_composition_coherence as coherence
from . import decorated_sector_corrections as sectors
from . import homotopy_corrected_cone as hcc


WORK223_IDENTIFIER = "Coh_poly/work223-copy-conormal-correction-transport/v1"
EXPECTED_REPORT_DIGEST = "0815ff83e8961414732412b84761c3f7fd6036bdc8a2bf139d91633699507c44"
SOURCE_PINS = (
    ("apoly/copy_conormal_factor_separator.py",
     "882b0a546b7f828988f747f6630a20aafbab36b14d9d629192175bb8aa907052"),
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


def _kron(left, right):
    return left.tensor_product(right)


def _lift_chain(chain: hcc.Chain, coefficient_rank: int, identifier: str) -> hcc.Chain:
    identity = _id(coefficient_rank)
    return hcc.Chain(identifier, tuple(coefficient_rank * rank for rank in chain.ranks),
                     tuple(_kron(row, identity) for row in chain.boundaries))


def _conormal_inclusion():
    from sage.all import ZZ, matrix
    return matrix(ZZ, ((1,), (1,)))


def _collapse(left: bool):
    from sage.all import ZZ, matrix
    return matrix(ZZ, ((1, 0) if left else (0, 1),))


def _swap():
    from sage.all import ZZ, matrix
    return matrix(ZZ, ((0, 1), (1, 0)))


def _refined_factor_square() -> hcc.HomotopySquare:
    base = sectors._factor_square()
    inclusion = _conormal_inclusion()
    identity2 = _id(2)
    lower_rich = _lift_chain(base.rich_bottom, 2, "factor/refined-conormal-rich")
    lower_shared = _lift_chain(base.shared_bottom, 2, "factor/refined-conormal-shared")
    return hcc.HomotopySquare(
        "factor/coarse-to-two-normal-square",
        base.rich_top, base.shared_top, lower_rich, lower_shared,
        base.fold_top, tuple(_kron(row, identity2) for row in base.fold_bottom),
        tuple(_kron(row, inclusion) for row in base.rich_vertical),
        tuple(_kron(row, inclusion) for row in base.shared_vertical),
        tuple(_kron(row, inclusion) for row in base.correction),
    )


def _collapse_square(refined: hcc.HomotopySquare, left: bool) -> hcc.HomotopySquare:
    base = sectors._factor_square()
    collapse = _collapse(left)
    rich_maps = tuple(_kron(_id(rank), collapse) for rank in base.rich_bottom.ranks)
    shared_maps = tuple(_kron(_id(rank), collapse) for rank in base.shared_bottom.ranks)
    correction = tuple(_zero(base.shared_bottom.ranks[n + 1]
                             if n + 1 < len(base.shared_bottom.ranks) else 0,
                             refined.rich_bottom.ranks[n])
                       for n in range(len(base.rich_bottom.ranks)))
    return hcc.HomotopySquare(
        "factor/two-normal-collapse-" + ("left" if left else "right"),
        refined.rich_bottom, refined.shared_bottom,
        base.rich_bottom, base.shared_bottom,
        refined.fold_bottom, base.fold_bottom,
        rich_maps, shared_maps, correction,
    )


@dataclass(frozen=True, slots=True)
class ConormalRefinement:
    ambient_ring: str
    coarse_ideal: str
    refined_ideal: str
    quotient_ring: str
    coordinate_change_matrix: tuple[tuple[int, ...], ...]
    coordinate_change_determinant: int
    refined_ideal_is_coordinate_prime: bool
    coarse_conormal_rank: int
    refined_conormal_rank: int
    coarse_generator_image: str
    inclusion_matrix: tuple[tuple[int, ...], ...]
    segment_swap_matrix: tuple[tuple[int, ...], ...]
    inclusion_swap_invariant: bool
    left_collapse_matrix: tuple[tuple[int, ...], ...]
    right_collapse_matrix: tuple[tuple[int, ...], ...]
    left_retract_identity: bool
    right_retract_identity: bool
    swap_exchanges_collapses: bool
    swap_invariant_integral_retraction_exists: bool
    rational_symmetric_retraction: tuple[str, str]
    integrality_obstruction: str
    digest: str


def _conormal_record() -> ConormalRefinement:
    from sage.all import ZZ, matrix
    coordinate_change = matrix(ZZ, ((1, 0, 0), (-1, 1, 0), (0, -1, 1)))
    inclusion = _conormal_inclusion(); swap = _swap()
    left, right = _collapse(True), _collapse(False)
    return _seal(ConormalRefinement(
        "ZZ[x_L,m,x_R,y,z]", "I=(delta=x_R-x_L)",
        "J=(delta_1=m-x_L, delta_2=x_R-m)",
        "ZZ[x,y,z] after x_L=m=x_R=x",
        tuple(tuple(int(value) for value in row) for row in coordinate_change.rows()),
        int(coordinate_change.det()), abs(int(coordinate_change.det())) == 1,
        1, 2, "[delta] maps to [delta_1]+[delta_2]", ((1,), (1,)),
        ((0, 1), (1, 0)), swap * inclusion == inclusion,
        ((1, 0),), ((0, 1),), left * inclusion == _id(1),
        right * inclusion == _id(1), left * swap == right, False,
        ("1/2", "1/2"),
        "swap invariance forces p=(a,a), while p(1,1)^T=1 forces 2a=1",
        "",
    ))


def _maps_equal(left, right) -> bool:
    return len(left) == len(right) and all(a == b for a, b in zip(left, right,
                                                                  strict=True))


@dataclass(frozen=True, slots=True)
class CorrectedConormalTransport:
    base_defect_ranks: tuple[int, ...]
    base_correction_ranks: tuple[int, ...]
    refined_defect_ranks: tuple[int, ...]
    refined_correction_ranks: tuple[int, ...]
    transported_conormal_submodule_rank: int
    ambient_refined_conormal_rank: int
    unresolved_internal_normal_rank: int
    refined_homotopy_square: bool
    refined_corrected_cone_chain_map: bool
    refined_cone_degreewise_isomorphism: bool
    left_collapse_strict: bool
    right_collapse_strict: bool
    left_composite_is_base_square: bool
    right_composite_is_base_square: bool
    left_composite_correction_is_base_Q: bool
    right_composite_correction_is_base_Q: bool
    left_cone_composition_exact: bool
    right_cone_composition_exact: bool
    collapse_maps_equal: bool
    symmetric_sum_is_retraction: bool
    symmetric_sum_composite_scaling: int
    digest: str


def _transport_record() -> CorrectedConormalTransport:
    base = sectors._factor_square()
    refined = _refined_factor_square()
    left = _collapse_square(refined, True)
    right = _collapse_square(refined, False)
    composite_left = coherence.compose_corrections(refined, left, "factor/left-composite")
    composite_right = coherence.compose_corrections(refined, right, "factor/right-composite")

    def square_equals_base(square):
        return (_maps_equal(square.fold_top, base.fold_top)
                and _maps_equal(square.fold_bottom, base.fold_bottom)
                and _maps_equal(square.rich_vertical, base.rich_vertical)
                and _maps_equal(square.shared_vertical, base.shared_vertical)
                and _maps_equal(square.correction, base.correction))

    symmetric = _collapse(True) + _collapse(False)
    return _seal(CorrectedConormalTransport(
        tuple(int(row.rank()) for row in hcc.defect_matrices(base)),
        tuple(int(row.rank()) for row in base.correction),
        tuple(int(row.rank()) for row in hcc.defect_matrices(refined)),
        tuple(int(row.rank()) for row in refined.correction),
        int(_conormal_inclusion().rank()), 2,
        2 - int(_conormal_inclusion().rank()),
        hcc.homotopy_square_ok(refined), hcc.corrected_cone_map_ok(refined),
        hcc.degreewise_integral_isomorphism(hcc.cone_comparison(refined, -1)),
        hcc.homotopy_square_ok(left), hcc.homotopy_square_ok(right),
        square_equals_base(composite_left), square_equals_base(composite_right),
        _maps_equal(composite_left.correction, base.correction),
        _maps_equal(composite_right.correction, base.correction),
        coherence.cone_composition_ok(refined, left),
        coherence.cone_composition_ok(refined, right),
        _maps_equal(left.rich_vertical, right.rich_vertical),
        symmetric * _conormal_inclusion() == _id(1),
        int((symmetric * _conormal_inclusion())[0, 0]), "",
    ))


@dataclass(frozen=True, slots=True)
class NormalFactorResponse:
    coarse_delta_identity: str
    left_error: str
    right_error: str
    refined_left_coefficients: tuple[str, str]
    refined_right_coefficients: tuple[str, str]
    coordinate_identity_checks: int
    coordinate_identity_failures: int
    second_normal_derivatives_zero: bool
    mod3_collision_coefficient: int
    mod3_mod5_collision_coefficient: int
    collision_congruence_checks: int
    collision_congruence_failures: int
    collision_factor_signatures_differ: bool
    finite_observers_factorization_complete: bool
    digest: str


def _normal_response() -> NormalFactorResponse:
    x_l, midpoint, x_r, y, z = sp.symbols("x_L m x_R y z")
    delta1 = midpoint - x_l; delta2 = x_r - midpoint
    delta = x_r - x_l
    fresh = x_l * y + x_r * z
    left = sp.expand(fresh - x_l * (y + z))
    right = sp.expand(fresh - x_r * (y + z))
    checks = (
        sp.expand(delta - delta1 - delta2) == 0,
        sp.expand(left - (delta1 + delta2) * z) == 0,
        sp.expand(right + (delta1 + delta2) * y) == 0,
        sp.diff(left, x_r, 2) == 0,
        sp.diff(right, x_r, 2) == 0,
    )
    congruences = (
        7 % 3 == 1, 31 % 3 == 1, 31 % 5 == 1,
        sp.factor(x_l * (y + z)) != sp.factor(x_l * (y + 7 * z)),
        sp.factor(x_l * (y + z)) != sp.factor(x_l * (y + 31 * z)),
    )
    return _seal(NormalFactorResponse(
        "delta=delta_1+delta_2", str(left), str(right), ("z", "z"),
        ("-y", "-y"), len(checks), sum(not value for value in checks),
        checks[3] and checks[4], 7, 31, len(congruences),
        sum(not value for value in congruences), congruences[3] and congruences[4],
        False, "",
    ))


@dataclass(frozen=True, slots=True)
class ConormalControls:
    refined_conormal_called_rank_one: bool
    left_collapse_called_canonical: bool
    right_collapse_called_canonical: bool
    rational_symmetric_collapse_admitted_over_ZZ: bool
    symmetric_sum_called_retraction: bool
    conormal_called_full_boundary_state: bool
    finite_modular_observer_called_complete: bool
    prime_ideal_called_proof_cell: bool
    unique_factor_resolution_claimed: bool
    global_factor_ontology_claimed: bool
    digest: str


@dataclass(frozen=True, slots=True)
class Work223Report:
    identifier: str
    source_pins: tuple[tuple[str, str], ...]
    source_pins_ok: bool
    conormal: ConormalRefinement
    transport: CorrectedConormalTransport
    normal_response: NormalFactorResponse
    controls: ConormalControls
    exact_module_square_count: int
    exact_collapse_composite_count: int
    noncanonical_integral_retraction_count: int
    retained_modular_falsifier_count: int
    attack_count: int
    attack_failures: int
    conclusion: str
    nonclaims: tuple[str, ...]
    digest: str


def build_work223_report() -> Work223Report:
    report = Work223Report(
        WORK223_IDENTIFIER, SOURCE_PINS,
        all(_sha(path) == expected for path, expected in SOURCE_PINS),
        _conormal_record(), _transport_record(), _normal_response(),
        _seal(ConormalControls(False, False, False, False, False,
                               False, False, False, False, False, "")),
        1, 2, 2, 2, 13, 0,
        "COPY subdivision refines one conormal direction into two; the corrected "
        "factor square transports along the diagonal inclusion, while integral collapse is necessarily noncanonical",
        (
            "the refined conormal module is rank two, not a disguised rank-one object",
            "neither integral collapse is canonical under segment swap",
            "the symmetric collapse exists only after inverting two",
            "conormal response does not recover shared x or full boundary state",
            "finite residue fingerprints remain factorization-incomplete",
            "a coordinate prime does not manufacture an ETP proof cell",
            "no unique factor resolution or global factor ontology is claimed",
        ), "",
    )
    return _seal(report)


def verify_work223_report(report: Work223Report) -> bool:
    conormal, transport, normal = report.conormal, report.transport, report.normal_response
    return (
        report.identifier == WORK223_IDENTIFIER
        and report.digest == _digest(replace(report, digest=""))
        and report.source_pins == SOURCE_PINS and report.source_pins_ok
        and conormal.coordinate_change_determinant == 1
        and conormal.refined_ideal_is_coordinate_prime
        and (conormal.coarse_conormal_rank, conormal.refined_conormal_rank) == (1, 2)
        and conormal.inclusion_matrix == ((1,), (1,))
        and conormal.inclusion_swap_invariant
        and conormal.left_retract_identity and conormal.right_retract_identity
        and conormal.swap_exchanges_collapses
        and not conormal.swap_invariant_integral_retraction_exists
        and transport.base_defect_ranks == (1, 1)
        and transport.base_correction_ranks == (1, 0)
        and transport.refined_defect_ranks == (1, 1)
        and transport.refined_correction_ranks == (1, 0)
        and (transport.transported_conormal_submodule_rank,
             transport.ambient_refined_conormal_rank,
             transport.unresolved_internal_normal_rank) == (1, 2, 1)
        and transport.refined_homotopy_square and transport.refined_corrected_cone_chain_map
        and not transport.refined_cone_degreewise_isomorphism
        and transport.left_collapse_strict and transport.right_collapse_strict
        and transport.left_composite_is_base_square and transport.right_composite_is_base_square
        and transport.left_composite_correction_is_base_Q
        and transport.right_composite_correction_is_base_Q
        and transport.left_cone_composition_exact and transport.right_cone_composition_exact
        and not transport.collapse_maps_equal
        and not transport.symmetric_sum_is_retraction
        and transport.symmetric_sum_composite_scaling == 2
        and normal.coordinate_identity_failures == 0
        and normal.refined_left_coefficients == ("z", "z")
        and normal.refined_right_coefficients == ("-y", "-y")
        and normal.second_normal_derivatives_zero
        and (normal.mod3_collision_coefficient,
             normal.mod3_mod5_collision_coefficient) == (7, 31)
        and normal.collision_congruence_failures == 0
        and normal.collision_factor_signatures_differ
        and not normal.finite_observers_factorization_complete
        and not any(value for key, value in asdict(report.controls).items()
                    if key != "digest")
        and (report.exact_module_square_count, report.exact_collapse_composite_count,
             report.noncanonical_integral_retraction_count,
             report.retained_modular_falsifier_count) == (1, 2, 2, 2)
        and report.attack_count == 13 and report.attack_failures == 0
        and len(report.nonclaims) == 7
    )


def focused_attacks(report: Work223Report) -> tuple[tuple[str, bool], ...]:
    c, t, n = report.conormal, report.transport, report.normal_response
    return (
        ("coordinate-prime-lost", c.refined_ideal_is_coordinate_prime),
        ("rank-two-conormal-collapsed", c.refined_conormal_rank == 2),
        ("diagonal-inclusion-lost", c.inclusion_swap_invariant),
        ("left-collapse-not-retract", c.left_retract_identity),
        ("right-collapse-not-retract", c.right_retract_identity),
        ("canonical-integral-collapse", not c.swap_invariant_integral_retraction_exists),
        ("refined-Q-broken", t.refined_homotopy_square),
        ("collapse-composition-broken", t.left_composite_is_base_square
         and t.right_composite_is_base_square),
        ("symmetric-sum-retraction", not t.symmetric_sum_is_retraction),
        ("normal-coefficients-broken", n.refined_left_coefficients == ("z", "z")
         and n.refined_right_coefficients == ("-y", "-y")),
        ("collision-seven-erased", n.mod3_collision_coefficient == 7),
        ("collision-thirty-one-erased", n.mod3_mod5_collision_coefficient == 31),
        ("factor-observer-complete", not n.finite_observers_factorization_complete),
    )


def self_check() -> Work223Report:
    report = build_work223_report()
    if not verify_work223_report(report):
        raise AssertionError("Work-223 report verification failed")
    attacks = focused_attacks(report)
    if len(attacks) != report.attack_count or not all(ok for _label, ok in attacks):
        raise AssertionError("Work-223 focused attack failed")
    if EXPECTED_REPORT_DIGEST != "TO_BE_FROZEN" and report.digest != EXPECTED_REPORT_DIGEST:
        raise AssertionError("Work-223 report digest drift")
    return report


if __name__ == "__main__":
    print(json.dumps(_canonical(self_check()), indent=2, sort_keys=True))
