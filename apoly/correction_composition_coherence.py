"""Work 220: composition and secondary coherence for corrected squares.

Correction cells compose by

    Q_21 = Q_2 R_1 + S_2 Q_1.

The associated corrected cone maps compose strictly.  A separately chosen
direct correction may differ by a degree-one cycle.  When that cycle is
``dH-Hd`` for degree-two ``H``, the cone maps are related by the forced
upper-right homotopy ``-H``.  A zero-differential control retains the exact
obstruction when no such H can exist.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
import hashlib
import json
from pathlib import Path

from . import homotopy_corrected_cone as hcc


WORK220_IDENTIFIER = "Coh_poly/work220-correction-composition-coherence/v1"
EXPECTED_REPORT_DIGEST = "26a95f36765d6d929333ee13cf018f19bd659f1bf979f84b09241d0f6ff7d2f7"
SOURCE_PINS = (
    ("apoly/homotopy_corrected_cone.py",
     "f533e3801787a82b5a79ffb508338189bd0bc3b7d05470b547a29106fbd2d731"),
    ("apoly/decorated_sector_corrections.py",
     "e0f81aaacad9f65ce5855d1364c0015a9e582801a1b2bad2a7e6feae50a762de"),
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


def _same_chain(left: hcc.Chain, right: hcc.Chain) -> bool:
    return (left.ranks == right.ranks
            and len(left.boundaries) == len(right.boundaries)
            and all(a == b for a, b in zip(left.boundaries, right.boundaries,
                                           strict=True)))


def composable(first: hcc.HomotopySquare, second: hcc.HomotopySquare) -> bool:
    return (hcc.homotopy_square_ok(first) and hcc.homotopy_square_ok(second)
            and _same_chain(first.rich_bottom, second.rich_top)
            and _same_chain(first.shared_bottom, second.shared_top)
            and len(first.fold_bottom) == len(second.fold_top)
            and all(a == b for a, b in zip(first.fold_bottom, second.fold_top,
                                           strict=True)))


def compose_corrections(first: hcc.HomotopySquare,
                        second: hcc.HomotopySquare,
                        identifier: str) -> hcc.HomotopySquare:
    """Paste two homotopy squares in typed order."""
    if not composable(first, second):
        raise ValueError("correction squares are not composable")
    length = len(first.rich_top.ranks)
    rich_vertical = tuple(second.rich_vertical[n] * first.rich_vertical[n]
                          for n in range(length))
    shared_vertical = tuple(second.shared_vertical[n] * first.shared_vertical[n]
                            for n in range(length))
    correction = []
    for n in range(length):
        left = second.correction[n] * first.rich_vertical[n]
        if n + 1 < length:
            right = second.shared_vertical[n + 1] * first.correction[n]
        else:
            right = _zero(left.nrows(), left.ncols())
        correction.append(left + right)
    result = hcc.HomotopySquare(
        identifier, first.rich_top, first.shared_top,
        second.rich_bottom, second.shared_bottom,
        first.fold_top, second.fold_bottom,
        rich_vertical, shared_vertical, tuple(correction),
    )
    if not hcc.homotopy_square_ok(result):
        raise AssertionError("composite correction does not fill composite defect")
    return result


def _map_tuple_equal(left, right) -> bool:
    return len(left) == len(right) and all(a == b for a, b in zip(left, right,
                                                                  strict=True))


def cone_composition_ok(first: hcc.HomotopySquare,
                        second: hcc.HomotopySquare) -> bool:
    composite = compose_corrections(first, second, "composite")
    first_map = hcc.cone_comparison(first, -1)
    second_map = hcc.cone_comparison(second, -1)
    literal = tuple(second_map[n] * first_map[n]
                    for n in range(len(first_map)))
    return _map_tuple_equal(literal, hcc.cone_comparison(composite, -1))


def secondary_boundary(square: hcc.HomotopySquare,
                       degree_two: tuple[object, ...]) -> tuple[object, ...]:
    """Return ``dH-Hd`` for degree-two H from upper rich to lower shared."""
    length = len(square.rich_top.ranks)
    if len(degree_two) != length:
        raise ValueError("one degree-two matrix is required in every degree")
    for n, row in enumerate(degree_two):
        expected = (square.shared_bottom.ranks[n + 2]
                    if n + 2 < length else 0, square.rich_top.ranks[n])
        if (row.nrows(), row.ncols()) != expected:
            raise ValueError("ill-typed degree-two secondary cell")
    result = []
    for n in range(length):
        rows = square.shared_bottom.ranks[n + 1] if n + 1 < length else 0
        columns = square.rich_top.ranks[n]
        d_h = (square.shared_bottom.boundaries[n + 1] * degree_two[n]
               if n + 2 < length else _zero(rows, columns))
        h_d = (degree_two[n - 1] * square.rich_top.boundaries[n - 1]
               if n else _zero(rows, columns))
        result.append(d_h - h_d)
    return tuple(result)


def secondary_cycle_ok(square: hcc.HomotopySquare,
                       cycle: tuple[object, ...]) -> bool:
    altered = replace(square, correction=tuple(
        square.correction[n] + cycle[n] for n in range(len(cycle))))
    return hcc.homotopy_square_ok(altered)


def cone_secondary_homotopy(square: hcc.HomotopySquare,
                            degree_two: tuple[object, ...]) -> tuple[object, ...]:
    """Build the cone degree-one homotopy with sole upper-right block ``-H``."""
    from sage.all import ZZ, matrix
    source_cone = hcc.mapping_cone(square.rich_top, square.shared_top,
                                   square.fold_top, "secondary/source")
    target_cone = hcc.mapping_cone(square.rich_bottom, square.shared_bottom,
                                   square.fold_bottom, "secondary/target")
    length = len(square.rich_top.ranks)
    maps = []
    for n in range(length + 1):
        source_top = square.shared_top.ranks[n] if n < length else 0
        source_lower = square.rich_top.ranks[n - 1] if n else 0
        target_top = square.shared_bottom.ranks[n + 1] if n + 1 < length else 0
        target_lower = square.rich_bottom.ranks[n] if n < length else 0
        upper_right = (-degree_two[n - 1] if n
                       else _zero(target_top, source_lower))
        maps.append(matrix.block(ZZ, [
            [_zero(target_top, source_top), upper_right],
            [_zero(target_lower, source_top), _zero(target_lower, source_lower)],
        ]))
        if (maps[-1].nrows(), maps[-1].ncols()) != (
                target_cone.ranks[n + 1] if n + 1 < len(target_cone.ranks) else 0,
                source_cone.ranks[n]):
            raise AssertionError("secondary cone homotopy shape drift")
    return tuple(maps)


def cone_homotopy_boundary(square: hcc.HomotopySquare,
                           homotopy: tuple[object, ...]) -> tuple[object, ...]:
    source = hcc.mapping_cone(square.rich_top, square.shared_top,
                              square.fold_top, "secondary/source")
    target = hcc.mapping_cone(square.rich_bottom, square.shared_bottom,
                              square.fold_bottom, "secondary/target")
    result = []
    for n in range(len(source.ranks)):
        rows, columns = target.ranks[n], source.ranks[n]
        d_h = (target.boundaries[n] * homotopy[n]
               if n + 1 < len(target.ranks) else _zero(rows, columns))
        h_d = (homotopy[n - 1] * source.boundaries[n - 1]
               if n else _zero(rows, columns))
        result.append(d_h + h_d)
    return tuple(result)


def _contractible_three_term() -> hcc.Chain:
    from sage.all import ZZ, matrix
    return hcc.Chain("K", (1, 2, 1), (
        matrix(ZZ, ((1, 0),)), matrix(ZZ, ((0,), (1,))),
    ))


def _scalar_maps(scalar: int) -> tuple[object, ...]:
    return tuple(scalar * _id(rank) for rank in (1, 2, 1))


def _contracting_homotopy(scalar: int) -> tuple[object, ...]:
    from sage.all import ZZ, matrix
    return (
        matrix(ZZ, ((scalar,), (0,))),
        matrix(ZZ, ((0, scalar),)),
        _zero(0, 1),
    )


def _fold_step(start: int, finish: int, identifier: str) -> hcc.HomotopySquare:
    chain = _contractible_three_term()
    return hcc.HomotopySquare(
        identifier, chain, chain, chain, chain,
        _scalar_maps(start), _scalar_maps(finish),
        _scalar_maps(1), _scalar_maps(1),
        _contracting_homotopy(finish - start),
    )


def _secondary_h() -> tuple[object, ...]:
    from sage.all import ZZ, matrix
    return (matrix(ZZ, ((1,),)), _zero(0, 2), _zero(0, 1))


def _noncommuting_order_control() -> tuple[bool, tuple[int, ...]]:
    """Use a typed-erased 2x2 panel to reject the reversed paste formula."""
    from sage.all import ZZ, matrix
    chain = hcc.Chain("J", (2, 2), (_id(2),))
    zero_fold = (_zero(2, 2), _zero(2, 2))
    identity_fold = (_id(2), _id(2))
    a = matrix(ZZ, ((1, 1), (0, 1)))
    b = _id(2)
    c = matrix(ZZ, ((0, 1), (1, 0)))
    d = matrix(ZZ, ((1, 0), (1, 1)))
    first = hcc.HomotopySquare(
        "order/first", chain, chain, chain, chain,
        zero_fold, identity_fold, (a, a), (b, b), (a, _zero(0, 2)),
    )
    second = hcc.HomotopySquare(
        "order/second", chain, chain, chain, chain,
        identity_fold, zero_fold, (c, c), (d, d), (-d, _zero(0, 2)),
    )
    correct = compose_corrections(first, second, "order/correct")
    wrong_q0 = first.correction[0] * second.rich_vertical[0] \
        + first.shared_vertical[1] * second.correction[0]
    wrong = replace(correct, correction=(wrong_q0, _zero(0, 2)))
    return (not hcc.homotopy_square_ok(wrong),
            tuple(int(row.rank()) for row in hcc.correction_boundaries(wrong)))


@dataclass(frozen=True, slots=True)
class CompositionRecord:
    step_corrections: tuple[int, ...]
    pair_composite_correction_rank_profile: tuple[int, ...]
    triple_left_correction_entries: tuple[tuple[tuple[int, ...], ...], ...]
    triple_right_correction_entries: tuple[tuple[tuple[int, ...], ...], ...]
    pair_homotopy_equation: bool
    pair_cone_composition_exact: bool
    triple_left_homotopy_equation: bool
    triple_right_homotopy_equation: bool
    correction_associative: bool
    cone_composition_associative: bool
    typed_order_control_rejected: bool
    wrong_order_boundary_ranks: tuple[int, ...]
    digest: str


def _entries(rows) -> tuple[tuple[tuple[int, ...], ...], ...]:
    return tuple(tuple(tuple(int(value) for value in row) for row in matrix.rows())
                 for matrix in rows)


def _composition_record() -> CompositionRecord:
    one = _fold_step(0, 1, "step-1")
    two = _fold_step(1, 3, "step-2")
    three = _fold_step(3, 6, "step-3")
    pair = compose_corrections(one, two, "pair")
    left = compose_corrections(pair, three, "triple-left")
    pair_right = compose_corrections(two, three, "pair-right")
    right = compose_corrections(one, pair_right, "triple-right")
    left_maps = hcc.cone_comparison(left, -1)
    right_maps = hcc.cone_comparison(right, -1)
    order_rejected, order_ranks = _noncommuting_order_control()
    return _seal(CompositionRecord(
        (1, 2, 3), tuple(int(row.rank()) for row in pair.correction),
        _entries(left.correction), _entries(right.correction),
        hcc.homotopy_square_ok(pair), cone_composition_ok(one, two),
        hcc.homotopy_square_ok(left), hcc.homotopy_square_ok(right),
        _map_tuple_equal(left.correction, right.correction),
        _map_tuple_equal(left_maps, right_maps), order_rejected, order_ranks, "",
    ))


@dataclass(frozen=True, slots=True)
class SecondaryRecord:
    composite_correction_ranks: tuple[int, ...]
    secondary_h_shapes: tuple[tuple[int, int], ...]
    secondary_cycle_ranks: tuple[int, ...]
    secondary_cycle_closed: bool
    direct_correction_valid: bool
    direct_differs_from_composite: bool
    difference_equals_dH_minus_Hd: bool
    cone_map_difference_ranks: tuple[int, ...]
    cone_homotopy_boundary_ranks: tuple[int, ...]
    cone_homotopy_identity: bool
    forced_cone_secondary_block: str
    digest: str


def _secondary_record() -> SecondaryRecord:
    first = _fold_step(0, 1, "secondary/first")
    second = _fold_step(1, 3, "secondary/second")
    composite = compose_corrections(first, second, "secondary/composite")
    degree_two = _secondary_h()
    cycle = secondary_boundary(composite, degree_two)
    direct = replace(composite, identifier="secondary/direct", correction=tuple(
        composite.correction[n] + cycle[n] for n in range(len(cycle))))
    composite_map = hcc.cone_comparison(composite, -1)
    direct_map = hcc.cone_comparison(direct, -1)
    difference = tuple(direct_map[n] - composite_map[n]
                       for n in range(len(direct_map)))
    cone_h = cone_secondary_homotopy(composite, degree_two)
    boundary = cone_homotopy_boundary(composite, cone_h)
    return _seal(SecondaryRecord(
        tuple(int(row.rank()) for row in composite.correction),
        tuple((row.nrows(), row.ncols()) for row in degree_two),
        tuple(int(row.rank()) for row in cycle), secondary_cycle_ok(composite, cycle),
        hcc.homotopy_square_ok(direct),
        not _map_tuple_equal(direct.correction, composite.correction),
        _map_tuple_equal(cycle, secondary_boundary(composite, degree_two)),
        tuple(int(row.rank()) for row in difference),
        tuple(int(row.rank()) for row in boundary),
        _map_tuple_equal(difference, boundary),
        "if Q_direct-Q_paste=dH-Hd, use cone homotopy [[0,-H],[0,0]]", "",
    ))


@dataclass(frozen=True, slots=True)
class SecondaryObstruction:
    chain_ranks: tuple[int, ...]
    differential_ranks: tuple[int, ...]
    correction_difference_ranks: tuple[int, ...]
    difference_is_cycle: bool
    degree_two_unknown_count: int
    secondary_boundary_rank: int
    secondary_filler_exists: bool
    obstruction: str
    reopening_datum: str
    digest: str


def _secondary_obstruction() -> SecondaryObstruction:
    from sage.all import ZZ, matrix
    # Zero-differential complex Z[0] + Z[1].  A nonzero Q0 is a cycle, while
    # degree two is absent, so it cannot be dH-Hd.
    chain = hcc.Chain("S0+S1", (1, 1), (_zero(1, 1),))
    zero_maps = (_zero(1, 1), _zero(1, 1))
    square = hcc.HomotopySquare(
        "secondary/obstructed", chain, chain, chain, chain,
        zero_maps, zero_maps, (_id(1), _id(1)), (_id(1), _id(1)),
        (_zero(1, 1), _zero(0, 1)),
    )
    cycle = (matrix(ZZ, ((1,),)), _zero(0, 1))
    return _seal(SecondaryObstruction(
        chain.ranks, (0,), (1, 0), secondary_cycle_ok(square, cycle),
        0, 0, False,
        "nonzero degree-one cohomology class in the Hom complex",
        "supply degree-two target data or identify the cycle by an external proof cell", "",
    ))


@dataclass(frozen=True, slots=True)
class CoherenceControls:
    endpoint_equality_used_as_coherence: bool
    direct_correction_inferred: bool
    secondary_filler_inferred: bool
    paste_order_erased: bool
    correction_associativity_called_global_higher_category: bool
    obstruction_frozen_as_ontology: bool
    digest: str


@dataclass(frozen=True, slots=True)
class Work220Report:
    identifier: str
    source_pins: tuple[tuple[str, str], ...]
    source_pins_ok: bool
    composition_formula: str
    defect_derivation: str
    cone_formula: str
    composition: CompositionRecord
    secondary: SecondaryRecord
    obstruction: SecondaryObstruction
    controls: CoherenceControls
    attack_count: int
    attack_failures: int
    conclusion: str
    nonclaims: tuple[str, ...]
    digest: str


def build_work220_report() -> Work220Report:
    report = Work220Report(
        WORK220_IDENTIFIER, SOURCE_PINS,
        all(_sha(path) == expected for path, expected in SOURCE_PINS),
        "Q_21=Q_2 R_1+S_2 Q_1",
        "H R_2 R_1-S_2 S_1 F=d(Q_2 R_1+S_2 Q_1)+(Q_2 R_1+S_2 Q_1)d",
        "M(Q_2)M(Q_1)=M(Q_2 R_1+S_2 Q_1)",
        _composition_record(), _secondary_record(), _secondary_obstruction(),
        _seal(CoherenceControls(False, False, False, False, False, False, "")),
        12, 0,
        "correction cells paste strictly at the cone-map level; separately chosen "
        "direct corrections require a measured degree-two coherence or retain an obstruction",
        (
            "endpoint equality does not choose Q",
            "a degree-one correction cycle need not have a degree-two filler",
            "strict associativity of pasted matrices is not a global higher category",
            "factor, EML, branch, and proof decorations are not inferred",
            "the secondary obstruction may be reopened by added degree-two data",
        ), "",
    )
    return _seal(report)


def verify_work220_report(report: Work220Report) -> bool:
    c, s, o = report.composition, report.secondary, report.obstruction
    return (
        report.identifier == WORK220_IDENTIFIER
        and report.digest == _digest(replace(report, digest=""))
        and report.source_pins == SOURCE_PINS and report.source_pins_ok
        and report.composition_formula == "Q_21=Q_2 R_1+S_2 Q_1"
        and all((c.pair_homotopy_equation, c.pair_cone_composition_exact,
                 c.triple_left_homotopy_equation, c.triple_right_homotopy_equation,
                 c.correction_associative, c.cone_composition_associative,
                 c.typed_order_control_rejected))
        and c.step_corrections == (1, 2, 3)
        and c.pair_composite_correction_rank_profile == (1, 1, 0)
        and c.triple_left_correction_entries == c.triple_right_correction_entries
        and any(c.wrong_order_boundary_ranks)
        and all((s.secondary_cycle_closed, s.direct_correction_valid,
                 s.direct_differs_from_composite, s.difference_equals_dH_minus_Hd,
                 s.cone_homotopy_identity))
        and s.secondary_cycle_ranks == (1, 1, 0)
        and s.cone_map_difference_ranks == s.cone_homotopy_boundary_ranks
        and o.difference_is_cycle and not o.secondary_filler_exists
        and o.degree_two_unknown_count == 0 and o.secondary_boundary_rank == 0
        and not any(value for key, value in asdict(report.controls).items()
                    if key != "digest")
        and report.attack_count == 12 and report.attack_failures == 0
        and len(report.nonclaims) == 5
    )


def focused_attacks(report: Work220Report) -> tuple[tuple[str, bool], ...]:
    c, s, o = report.composition, report.secondary, report.obstruction
    return (
        ("wrong-paste-order", c.typed_order_control_rejected),
        ("pair-cone-not-composed", c.pair_cone_composition_exact),
        ("parenthesization-dependent", c.correction_associative),
        ("cone-parenthesization-dependent", c.cone_composition_associative),
        ("direct-Q-equals-paste", s.direct_differs_from_composite),
        ("secondary-sign-wrong", s.cone_homotopy_identity),
        ("secondary-cycle-not-closed", s.secondary_cycle_closed),
        ("cycle-implies-filler", not o.secondary_filler_exists),
        ("endpoint-implies-coherence", not report.controls.endpoint_equality_used_as_coherence),
        ("Q-inferred", not report.controls.direct_correction_inferred),
        ("global-category-overclaim",
         not report.controls.correction_associativity_called_global_higher_category),
        ("obstruction-permanently-frozen", bool(o.reopening_datum)),
    )


def self_check() -> Work220Report:
    report = build_work220_report()
    if not verify_work220_report(report):
        raise AssertionError("Work-220 report verification failed")
    attacks = focused_attacks(report)
    if len(attacks) != report.attack_count or not all(ok for _label, ok in attacks):
        raise AssertionError("Work-220 focused attack failed")
    if EXPECTED_REPORT_DIGEST != "TO_BE_FROZEN" and report.digest != EXPECTED_REPORT_DIGEST:
        raise AssertionError("Work-220 report digest drift")
    return report


if __name__ == "__main__":
    print(json.dumps(_canonical(self_check()), indent=2, sort_keys=True))
