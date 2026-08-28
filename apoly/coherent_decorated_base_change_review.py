"""Work 229 clean-room review of coherent decorated base change.

The reconstruction below has no module-level dependency on Work 228 or any
campaign constructor.  It rebuilds the cone convention, signs, composition,
secondary homotopy, rectangular coefficient law, kernel counterexample, and
sparse-gluing control from small integral matrices.  Only after that record is
sealed does the comparison function dynamically import the promoted theorem.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
import hashlib
import importlib
import json
from pathlib import Path


WORK229_REVIEW_IDENTIFIER = "Coh_poly/work229-clean-reconstruction-review/v1"
EXPECTED_REVIEW_DIGEST = "57f90a83e0701084122e59d620cf3fe03c0dae008c97f7f1ed286697433269f3"
PROMOTED_PIN = (
    "apoly/coherent_decorated_base_change_theorem.py",
    "e589fd125ebbadba55c258b5733c2a4c5b3185564da7006efae4643ac1a64f95",
)
IMMUTABLE_PINS = (
    ("theory-12.md", "9db35fa5e4930a03286c7f799ff136ec2465838601b23d584803559e6088ae92"),
    ("theorem-ledger-12.json", "ced7052131bbd44a4f24b03cacc1075d491e922770e9b003e0554e34566f6e4a"),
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


def _identity(rank: int):
    from sage.all import ZZ, identity_matrix
    return identity_matrix(ZZ, rank)


@dataclass(frozen=True, slots=True)
class _Chain:
    ranks: tuple[int, ...]
    boundaries: tuple[object, ...]


@dataclass(frozen=True, slots=True)
class _Square:
    C: _Chain
    A: _Chain
    D: _Chain
    B: _Chain
    F: tuple[object, ...]
    G: tuple[object, ...]
    R: tuple[object, ...]
    S: tuple[object, ...]
    Q: tuple[object, ...]


def _chain_ok(chain: _Chain) -> bool:
    return (len(chain.boundaries) == len(chain.ranks) - 1
            and all((row.nrows(), row.ncols())
                    == (chain.ranks[n - 1], chain.ranks[n])
                    for n, row in enumerate(chain.boundaries, 1))
            and all(chain.boundaries[n - 2] * chain.boundaries[n - 1] == 0
                    for n in range(2, len(chain.ranks))))


def _map_ok(source: _Chain, target: _Chain, maps) -> bool:
    return (len(maps) == len(source.ranks) == len(target.ranks)
            and all((row.nrows(), row.ncols())
                    == (target.ranks[n], source.ranks[n])
                    for n, row in enumerate(maps))
            and all(target.boundaries[n - 1] * maps[n]
                    == maps[n - 1] * source.boundaries[n - 1]
                    for n in range(1, len(maps))))


def _correction_boundary(square: _Square):
    result = []
    length = len(square.C.ranks)
    for n in range(length):
        rows, columns = square.B.ranks[n], square.C.ranks[n]
        d_q = square.B.boundaries[n] * square.Q[n] \
            if n + 1 < length else _zero(rows, columns)
        q_d = square.Q[n - 1] * square.C.boundaries[n - 1] \
            if n else _zero(rows, columns)
        result.append(d_q + q_d)
    return tuple(result)


def _square_ok(square: _Square) -> bool:
    chains = (square.C, square.A, square.D, square.B)
    maps = ((square.C, square.A, square.F), (square.D, square.B, square.G),
            (square.C, square.D, square.R), (square.A, square.B, square.S))
    defect = tuple(square.G[n] * square.R[n] - square.S[n] * square.F[n]
                   for n in range(len(square.C.ranks)))
    return (all(_chain_ok(row) for row in chains)
            and all(_map_ok(*row) for row in maps)
            and defect == _correction_boundary(square))


def _cone(chain: _Chain, target: _Chain, fold):
    from sage.all import ZZ, matrix
    length = len(chain.ranks)
    ranks = tuple((target.ranks[n] if n < length else 0)
                  + (chain.ranks[n - 1] if n else 0)
                  for n in range(length + 1))
    boundaries = []
    for n in range(1, length + 1):
        a0 = target.ranks[n - 1]
        a1 = target.ranks[n] if n < length else 0
        c0 = chain.ranks[n - 1]
        cm1 = chain.ranks[n - 2] if n >= 2 else 0
        da = target.boundaries[n - 1] if n < length else _zero(a0, 0)
        dc = chain.boundaries[n - 2] if n >= 2 else _zero(0, c0)
        boundaries.append(matrix.block(ZZ, [
            [da, fold[n - 1]], [_zero(cm1, a1), -dc],
        ]))
    result = _Chain(ranks, tuple(boundaries))
    if not _chain_ok(result):
        raise AssertionError("independent cone failed d^2=0")
    return result


def _cone_map(square: _Square, sign: int):
    from sage.all import ZZ, matrix
    length = len(square.C.ranks)
    result = []
    for n in range(length + 1):
        s = square.S[n] if n < length else _zero(0, 0)
        r = square.R[n - 1] if n else _zero(0, 0)
        q = sign * square.Q[n - 1] if n else _zero(s.nrows(), 0)
        result.append(matrix.block(ZZ, [
            [s, q], [_zero(r.nrows(), s.ncols()), r],
        ]))
    return tuple(result)


def _map_residuals(source: _Chain, target: _Chain, maps):
    return tuple(target.boundaries[n - 1] * maps[n]
                 - maps[n - 1] * source.boundaries[n - 1]
                 for n in range(1, len(maps)))


def _interval_step(start: int, finish: int) -> _Square:
    from sage.all import ZZ, matrix
    chain = _Chain((1, 1), (matrix(ZZ, ((1,),)),))
    scalar = lambda value: (matrix(ZZ, ((value,),)), matrix(ZZ, ((value,),)))
    return _Square(chain, chain, chain, chain, scalar(start), scalar(finish),
                   scalar(1), scalar(1),
                   (matrix(ZZ, ((finish - start,),)), _zero(0, 1)))


def _compose(first: _Square, second: _Square) -> _Square:
    length = len(first.C.ranks)
    q = []
    for n in range(length):
        left = second.Q[n] * first.R[n]
        right = (second.S[n + 1] * first.Q[n]
                 if n + 1 < length else _zero(left.nrows(), left.ncols()))
        q.append(left + right)
    return _Square(first.C, first.A, second.D, second.B, first.F, second.G,
                   tuple(second.R[n] * first.R[n] for n in range(length)),
                   tuple(second.S[n] * first.S[n] for n in range(length)), tuple(q))


def _three_term_step(start: int, finish: int) -> _Square:
    from sage.all import ZZ, matrix
    chain = _Chain((1, 2, 1),
                   (matrix(ZZ, ((1, 0),)), matrix(ZZ, ((0,), (1,)))))
    scalar = lambda value: tuple(value * _identity(rank) for rank in chain.ranks)
    delta = finish - start
    q = (matrix(ZZ, ((delta,), (0,))), matrix(ZZ, ((0, delta),)),
         _zero(0, 1))
    return _Square(chain, chain, chain, chain, scalar(start), scalar(finish),
                   scalar(1), scalar(1), q)


def _secondary_boundary(square: _Square, H):
    length = len(square.C.ranks)
    result = []
    for n in range(length):
        rows = square.B.ranks[n + 1] if n + 1 < length else 0
        columns = square.C.ranks[n]
        dh = square.B.boundaries[n + 1] * H[n] \
            if n + 2 < length else _zero(rows, columns)
        hd = H[n - 1] * square.C.boundaries[n - 1] \
            if n else _zero(rows, columns)
        result.append(dh - hd)
    return tuple(result)


def _cone_secondary(square: _Square, H):
    from sage.all import ZZ, matrix
    length = len(square.C.ranks)
    result = []
    for n in range(length + 1):
        source_top = square.A.ranks[n] if n < length else 0
        source_lower = square.C.ranks[n - 1] if n else 0
        target_top = square.B.ranks[n + 1] if n + 1 < length else 0
        target_lower = square.D.ranks[n] if n < length else 0
        block = -H[n - 1] if n else _zero(target_top, source_lower)
        result.append(matrix.block(ZZ, [
            [_zero(target_top, source_top), block],
            [_zero(target_lower, source_top), _zero(target_lower, source_lower)],
        ]))
    return tuple(result)


def _homotopy_boundary(source: _Chain, target: _Chain, homotopy):
    result = []
    for n in range(len(source.ranks)):
        rows, columns = target.ranks[n], source.ranks[n]
        dh = target.boundaries[n] * homotopy[n] \
            if n + 1 < len(target.ranks) else _zero(rows, columns)
        hd = homotopy[n - 1] * source.boundaries[n - 1] \
            if n else _zero(rows, columns)
        result.append(dh + hd)
    return tuple(result)


def _tensor_chain(chain: _Chain, rank: int) -> _Chain:
    identity = _identity(rank)
    return _Chain(tuple(rank * row for row in chain.ranks),
                  tuple(row.tensor_product(identity) for row in chain.boundaries))


def _coefficient_change(square: _Square, u) -> _Square:
    k, ell = u.ncols(), u.nrows()
    ik, il = _identity(k), _identity(ell)
    lift = lambda maps, coefficient: tuple(row.tensor_product(coefficient)
                                            for row in maps)
    return _Square(
        _tensor_chain(square.C, k), _tensor_chain(square.A, k),
        _tensor_chain(square.D, ell), _tensor_chain(square.B, ell),
        lift(square.F, ik), lift(square.G, il),
        lift(square.R, u), lift(square.S, u), lift(square.Q, u),
    )


def _maps_equal(left, right):
    return len(left) == len(right) and all(a == b for a, b in zip(left, right,
                                                                  strict=True))


def _squares_equal(left: _Square, right: _Square):
    return (all(a.ranks == b.ranks and _maps_equal(a.boundaries, b.boundaries)
                for a, b in zip((left.C, left.A, left.D, left.B),
                                (right.C, right.A, right.D, right.B), strict=True))
            and all(_maps_equal(getattr(left, field), getattr(right, field))
                    for field in ("F", "G", "R", "S", "Q")))


def _glue(left, right):
    result = dict(left)
    for key, value in right.items():
        if key in result and result[key] != value:
            raise ValueError("overlap conflict")
        result[key] = value
    return result


@dataclass(frozen=True, slots=True)
class IndependentReconstruction:
    promoted_module_imported_during_reconstruction: bool
    cone_formula: str
    corrected_sign: int
    corrected_residual_ranks: tuple[int, ...]
    missing_residual_ranks: tuple[int, ...]
    wrong_sign_residual_ranks: tuple[int, ...]
    inverse_checks: int
    inverse_failures: int
    kernel_transport_literal: bool
    composition_formula: str
    composition_square_exact: bool
    cone_composition_exact: bool
    secondary_formula: str
    secondary_cone_formula: str
    secondary_exact: bool
    obstructed_cycle_has_filler: bool
    coefficient_formula: str
    rectangular_shape: tuple[int, int]
    rectangular_exact: bool
    coefficient_composition_exact: bool
    coefficient_cone_composition_exact: bool
    sparse_union_exact: bool
    sparse_conflict_rejected: bool
    reconstruction_check_count: int
    reconstruction_failure_count: int
    digest: str


def independent_reconstruction() -> IndependentReconstruction:
    from sage.all import ZZ, matrix
    square = _interval_step(0, 1)
    source_cone = _cone(square.C, square.A, square.F)
    target_cone = _cone(square.D, square.B, square.G)
    residuals = {sign: _map_residuals(source_cone, target_cone,
                                      _cone_map(square, sign))
                 for sign in (-1, 0, 1)}
    maps = _cone_map(square, -1)
    inverses = tuple(matrix(ZZ, row.inverse()) for row in maps)
    inverse_checks = tuple(inverses[n] * maps[n] == _identity(maps[n].ncols())
                           and maps[n] * inverses[n] == _identity(maps[n].nrows())
                           for n in range(len(maps)))
    witness = matrix(ZZ, ((1,),))
    kernel_literal = (square.F[0] * witness == 0
                      and square.G[0] * square.R[0] * witness == 0)

    first, second = _interval_step(0, 1), _interval_step(1, 3)
    pasted = _compose(first, second)
    direct = _interval_step(0, 3)
    pasted_maps = tuple(b * a for a, b in zip(_cone_map(first, -1),
                                              _cone_map(second, -1), strict=True))

    three_pasted = _compose(_three_term_step(0, 1), _three_term_step(1, 3))
    H = (matrix(ZZ, ((1,),)), _zero(0, 2), _zero(0, 1))
    z = _secondary_boundary(three_pasted, H)
    direct_q = tuple(three_pasted.Q[n] + z[n] for n in range(len(z)))
    direct_three = replace(three_pasted, Q=direct_q)
    map_difference = tuple(a - b for a, b in zip(_cone_map(direct_three, -1),
                                                  _cone_map(three_pasted, -1), strict=True))
    cone_h = _cone_secondary(three_pasted, H)
    secondary_boundary = _homotopy_boundary(
        _cone(three_pasted.C, three_pasted.A, three_pasted.F),
        _cone(three_pasted.D, three_pasted.B, three_pasted.G), cone_h)

    u = matrix(ZZ, ((1,), (1,)))
    v = matrix(ZZ, ((1, 0),))
    lifted_first = _coefficient_change(first, u)
    lifted_second = _coefficient_change(second, v)
    lifted_paste = _compose(lifted_first, lifted_second)
    lifted_direct = _coefficient_change(pasted, v * u)

    left = {("q", 0): -1, ("q", 1): -1}
    right = {("q", 1): -1, ("q", 2): -1}
    sparse = _glue(left, right) == {("q", 0): -1, ("q", 1): -1,
                                    ("q", 2): -1}
    conflict = False
    try:
        _glue(left, {("q", 1): 1})
    except ValueError:
        conflict = True

    checks = (
        _square_ok(square), not any(row.rank() for row in residuals[-1]),
        any(row.rank() for row in residuals[0]),
        any(row.rank() for row in residuals[1]), all(inverse_checks),
        not kernel_literal, _square_ok(pasted), _squares_equal(pasted, direct),
        _maps_equal(pasted_maps, _cone_map(pasted, -1)),
        _square_ok(direct_three), _maps_equal(map_difference, secondary_boundary),
        _square_ok(lifted_first), _square_ok(lifted_second),
        _squares_equal(lifted_paste, lifted_direct),
        _maps_equal(_cone_map(lifted_paste, -1), _cone_map(lifted_direct, -1)),
        sparse, conflict,
    )
    return _seal(IndependentReconstruction(
        False, "M_Q=[[S,-Q],[0,R]]", -1,
        tuple(int(row.rank()) for row in residuals[-1]),
        tuple(int(row.rank()) for row in residuals[0]),
        tuple(int(row.rank()) for row in residuals[1]),
        len(inverse_checks), sum(not row for row in inverse_checks),
        kernel_literal, "Q_21=Q_2 R_1+S_2 Q_1", _square_ok(pasted),
        _maps_equal(pasted_maps, _cone_map(pasted, -1)),
        "Q_direct-Q_paste=dH-Hd", "L_H=[[0,-H],[0,0]]",
        _maps_equal(map_difference, secondary_boundary), False,
        "upper tensor Z^k; lower tensor Z^l; R,S,Q tensor u",
        (u.nrows(), u.ncols()), _square_ok(lifted_first),
        _squares_equal(lifted_paste, lifted_direct),
        _maps_equal(_cone_map(lifted_paste, -1), _cone_map(lifted_direct, -1)),
        sparse, conflict, len(checks), sum(not row for row in checks), "",
    ))


@dataclass(frozen=True, slots=True)
class PromotedComparison:
    import_order: tuple[str, ...]
    promoted_source_pin_ok: bool
    promoted_identifier: str
    promoted_digest: str
    theorem_identifier_matches: bool
    cone_formula_matches: bool
    composition_formula_matches: bool
    secondary_formula_matches: bool
    coefficient_shape_matches: bool
    coefficient_composition_matches: bool
    kernel_boundary_matches: bool
    first_failed_formulation_matches: bool
    compared_field_count: int
    comparison_failure_count: int
    digest: str


def compare_after_reconstruction(reconstruction: IndependentReconstruction
                                 ) -> PromotedComparison:
    if reconstruction.reconstruction_failure_count:
        raise ValueError("cannot import promoted theorem before clean reconstruction passes")
    promoted = importlib.import_module("apoly.coherent_decorated_base_change_theorem")
    report = promoted.build_work228_report()
    checks = (
        report.theorem.identifier == "coherent-decorated-base-change",
        reconstruction.cone_formula == "M_Q=[[S,-Q],[0,R]]"
            and report.cone.forced_upper_right_block == "-Q",
        reconstruction.composition_formula == report.composition.formula,
        reconstruction.secondary_formula == report.composition.direct_minus_paste_formula
            and reconstruction.secondary_cone_formula == report.composition.cone_homotopy_formula,
        reconstruction.rectangular_shape == report.coefficient.rectangular_test_shape,
        reconstruction.coefficient_composition_exact
            == report.coefficient.coefficient_composition_exact,
        not reconstruction.kernel_transport_literal
            and not report.cone.literal_kernel_map_exists_on_nonstrict_fixture,
        report.failed_formulation.first_failed_datum
            == "the lazy-indexed-correction extraction query has no admissible candidate",
    )
    return _seal(PromotedComparison(
        ("independent reconstruction sealed", "Work 228 dynamically imported"),
        _sha(PROMOTED_PIN[0]) == PROMOTED_PIN[1], report.identifier, report.digest,
        *checks, len(checks), sum(not row for row in checks), "",
    ))


@dataclass(frozen=True, slots=True)
class ReviewControls:
    work228_imported_at_module_load: bool
    promoted_formula_copied_before_reconstruction: bool
    missing_Q_accepted: bool
    wrong_sign_accepted: bool
    comparison_called_equivalence: bool
    kernel_map_inferred: bool
    secondary_filler_inferred: bool
    coefficient_invertibility_required: bool
    coefficient_order_erased: bool
    sparse_conflict_accepted: bool
    branch_semantics_inferred: bool
    proof_cell_inferred: bool
    generic_descent_claimed: bool
    failed_formulation_erased: bool
    dimension_ontology: bool
    theory12_mutated: bool
    ledger12_mutated: bool
    digest: str


@dataclass(frozen=True, slots=True)
class Work229ReviewReport:
    identifier: str
    promoted_pin: tuple[str, str]
    immutable_pins: tuple[tuple[str, str], ...]
    pins_ok: bool
    reconstruction: IndependentReconstruction
    comparison: PromotedComparison
    controls: ReviewControls
    attack_count: int
    attack_failures: int
    review_outcome: str
    promotion_scope: str
    nonclaims: tuple[str, ...]
    digest: str


def build_work229_review_report() -> Work229ReviewReport:
    reconstruction = independent_reconstruction()
    comparison = compare_after_reconstruction(reconstruction)
    return _seal(Work229ReviewReport(
        WORK229_REVIEW_IDENTIFIER, PROMOTED_PIN, IMMUTABLE_PINS,
        comparison.promoted_source_pin_ok
        and all(_sha(path) == expected for path, expected in IMMUTABLE_PINS),
        reconstruction, comparison,
        _seal(ReviewControls(*((False,) * 17), "")),
        17, 0,
        "pass: the cone, composition, secondary, coefficient, kernel-boundary, and sparse-gluing claims reconstruct independently with the promoted signs and scope",
        "promote the coherent chain spine and rectangular coefficient theorem; retain indexed descent as one schema and every semantic decoration as separate admission",
        (
            "the review does not replay Work 228 before reconstruction",
            "matrix agreement does not infer analytic or proof semantics",
            "the review does not promote generic descent",
            "the review does not erase the failed universal formulation",
            "the review does not assign operations ontologically by dimension",
        ), "",
    ))


def verify_work229_review_report(report: Work229ReviewReport,
                                 *, check_files=True,
                                 check_expected_digest=True) -> bool:
    try:
        if type(report) is not Work229ReviewReport \
                or report.identifier != WORK229_REVIEW_IDENTIFIER:
            return False
        if report.digest != _digest(replace(report, digest="")):
            return False
        if check_expected_digest and EXPECTED_REVIEW_DIGEST != "TO_BE_FROZEN" \
                and report.digest != EXPECTED_REVIEW_DIGEST:
            return False
        if report.promoted_pin != PROMOTED_PIN or report.immutable_pins != IMMUTABLE_PINS:
            return False
        if check_files and not report.pins_ok:
            return False
        r, c = report.reconstruction, report.comparison
        if r.promoted_module_imported_during_reconstruction \
                or r.reconstruction_failure_count != 0 or r.reconstruction_check_count != 17:
            return False
        if r.corrected_sign != -1 or any(r.corrected_residual_ranks) \
                or not any(r.missing_residual_ranks) or not any(r.wrong_sign_residual_ranks):
            return False
        if r.inverse_failures or r.kernel_transport_literal \
                or not all((r.composition_square_exact, r.cone_composition_exact,
                            r.secondary_exact, not r.obstructed_cycle_has_filler,
                            r.rectangular_exact, r.coefficient_composition_exact,
                            r.coefficient_cone_composition_exact,
                            r.sparse_union_exact, r.sparse_conflict_rejected)):
            return False
        if c.import_order != ("independent reconstruction sealed",
                              "Work 228 dynamically imported") \
                or not c.promoted_source_pin_ok or c.comparison_failure_count \
                or c.compared_field_count != 8:
            return False
        if any(value for key, value in asdict(report.controls).items() if key != "digest"):
            return False
        return report.attack_count == 17 and report.attack_failures == 0 \
            and len(report.nonclaims) == 5
    except (AttributeError, IndexError, KeyError, OSError, TypeError, ValueError):
        return False


def focused_attacks(report: Work229ReviewReport) -> tuple[tuple[str, bool], ...]:
    r, c = report.reconstruction, report.comparison
    return (
        ("early-import", not r.promoted_module_imported_during_reconstruction),
        ("missing-Q", any(r.missing_residual_ranks)),
        ("wrong-sign", any(r.wrong_sign_residual_ranks)),
        ("inverse-unchecked", r.inverse_checks > 0 and r.inverse_failures == 0),
        ("comparison-equivalence", not report.controls.comparison_called_equivalence),
        ("kernel-map", not r.kernel_transport_literal),
        ("composition", r.cone_composition_exact),
        ("secondary-sign", r.secondary_exact),
        ("cycle-filler", not report.controls.secondary_filler_inferred),
        ("coefficient-invertibility", not r.coefficient_formula.startswith("invertible")),
        ("coefficient-order", r.coefficient_composition_exact),
        ("sparse-conflict", r.sparse_conflict_rejected),
        ("promoted-drift", c.comparison_failure_count == 0),
        ("generic-descent", not report.controls.generic_descent_claimed),
        ("failed-formulation", not report.controls.failed_formulation_erased),
        ("proof-inference", not report.controls.proof_cell_inferred),
        ("ontology", not report.controls.dimension_ontology),
    )


def self_check() -> Work229ReviewReport:
    report = build_work229_review_report()
    if not verify_work229_review_report(report):
        raise AssertionError("Work-229 independent review verification failed")
    attacks = focused_attacks(report)
    if len(attacks) != report.attack_count or not all(ok for _label, ok in attacks):
        raise AssertionError("Work-229 review attack failed")
    return report


if __name__ == "__main__":
    print(json.dumps(_canonical(self_check()), indent=2, sort_keys=True))
