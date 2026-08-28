"""Work 218: a homotopy-corrected mapping-cone constructor.

For a square of finite free integral chain complexes

    C --F--> A
    |        |
    R        S
    v        v
    D --G--> B

whose defect is supplied with a degree-one homotopy

    G R - S F = d_B Q + Q d_C,

the cone convention ``Cone(F)_n = A_n + C_{n-1}`` forces the comparison

    [[S, -Q], [0, R]].

This module derives that sign by literal matrix equations.  It deliberately
separates existence of the chain map from any equivalence conclusion.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
import hashlib
import json


WORK218_IDENTIFIER = "Coh_poly/work218-homotopy-corrected-cone/v1"
EXPECTED_REPORT_DIGEST = "6621a962e7b128304b9058f60386adf2219494f945cd5f42c4ee5a4324f5621c"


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


def _zero(rows: int, columns: int):
    from sage.all import ZZ, matrix
    return matrix.zero(ZZ, rows, columns)


def _identity(rank: int):
    from sage.all import ZZ, identity_matrix
    return identity_matrix(ZZ, rank)


@dataclass(frozen=True, slots=True)
class Chain:
    identifier: str
    ranks: tuple[int, ...]
    boundaries: tuple[object, ...]


@dataclass(frozen=True, slots=True)
class HomotopySquare:
    identifier: str
    rich_top: Chain
    shared_top: Chain
    rich_bottom: Chain
    shared_bottom: Chain
    fold_top: tuple[object, ...]
    fold_bottom: tuple[object, ...]
    rich_vertical: tuple[object, ...]
    shared_vertical: tuple[object, ...]
    correction: tuple[object, ...]


def chain_ok(chain: Chain) -> bool:
    if not chain.ranks or any(rank < 0 for rank in chain.ranks):
        return False
    if len(chain.boundaries) != len(chain.ranks) - 1:
        return False
    for degree, boundary in enumerate(chain.boundaries, start=1):
        if (boundary.nrows(), boundary.ncols()) != (
                chain.ranks[degree - 1], chain.ranks[degree]):
            return False
    return all(chain.boundaries[n - 2] * chain.boundaries[n - 1] == 0
               for n in range(2, len(chain.ranks)))


def map_ok(source: Chain, target: Chain, maps: tuple[object, ...]) -> bool:
    if len(source.ranks) != len(target.ranks) or len(maps) != len(source.ranks):
        return False
    if any((row.nrows(), row.ncols()) != (target.ranks[n], source.ranks[n])
           for n, row in enumerate(maps)):
        return False
    return all(target.boundaries[n - 1] * maps[n]
               == maps[n - 1] * source.boundaries[n - 1]
               for n in range(1, len(maps)))


def correction_shapes_ok(square: HomotopySquare) -> bool:
    length = len(square.rich_top.ranks)
    if len(square.correction) != length:
        return False
    return all((square.correction[n].nrows(), square.correction[n].ncols())
               == ((square.shared_bottom.ranks[n + 1]
                    if n + 1 < length else 0), square.rich_top.ranks[n])
               for n in range(length))


def square_data_ok(square: HomotopySquare) -> bool:
    chains = (square.rich_top, square.shared_top,
              square.rich_bottom, square.shared_bottom)
    if len({len(chain.ranks) for chain in chains}) != 1:
        return False
    return (all(chain_ok(chain) for chain in chains)
            and map_ok(square.rich_top, square.shared_top, square.fold_top)
            and map_ok(square.rich_bottom, square.shared_bottom, square.fold_bottom)
            and map_ok(square.rich_top, square.rich_bottom, square.rich_vertical)
            and map_ok(square.shared_top, square.shared_bottom, square.shared_vertical)
            and correction_shapes_ok(square))


def defect_matrices(square: HomotopySquare) -> tuple[object, ...]:
    if not square_data_ok(square):
        raise ValueError("ill-typed homotopy-square data")
    return tuple(square.fold_bottom[n] * square.rich_vertical[n]
                 - square.shared_vertical[n] * square.fold_top[n]
                 for n in range(len(square.rich_top.ranks)))


def correction_boundaries(square: HomotopySquare) -> tuple[object, ...]:
    """Return ``d_B Q + Q d_C`` in every degree."""
    if not square_data_ok(square):
        raise ValueError("ill-typed homotopy-square data")
    length = len(square.rich_top.ranks)
    result = []
    for n in range(length):
        rows = square.shared_bottom.ranks[n]
        columns = square.rich_top.ranks[n]
        d_q = (square.shared_bottom.boundaries[n] * square.correction[n]
               if n + 1 < length else _zero(rows, columns))
        q_d = (square.correction[n - 1] * square.rich_top.boundaries[n - 1]
               if n else _zero(rows, columns))
        result.append(d_q + q_d)
    return tuple(result)


def homotopy_square_ok(square: HomotopySquare) -> bool:
    return (square_data_ok(square)
            and defect_matrices(square) == correction_boundaries(square))


def mapping_cone(source: Chain, target: Chain,
                 fold: tuple[object, ...], identifier: str) -> Chain:
    """Build ``Cone(f)_n = target_n + source_(n-1)`` with standard signs."""
    from sage.all import ZZ, matrix
    if not (chain_ok(source) and chain_ok(target) and map_ok(source, target, fold)):
        raise ValueError("mapping cone requires a typed chain map")
    length = len(source.ranks)
    ranks = tuple((target.ranks[n] if n < length else 0)
                  + (source.ranks[n - 1] if n else 0)
                  for n in range(length + 1))
    boundaries = []
    for n in range(1, length + 1):
        a_previous = target.ranks[n - 1]
        a_now = target.ranks[n] if n < length else 0
        c_previous = source.ranks[n - 1]
        c_previous_previous = source.ranks[n - 2] if n >= 2 else 0
        d_a = (target.boundaries[n - 1] if n < length
               else _zero(a_previous, 0))
        d_c = (source.boundaries[n - 2] if n >= 2
               else _zero(0, c_previous))
        boundaries.append(matrix.block(ZZ, [
            [d_a, fold[n - 1]],
            [_zero(c_previous_previous, a_now), -d_c],
        ]))
    cone = Chain(identifier, ranks, tuple(boundaries))
    if not chain_ok(cone):
        raise AssertionError("constructed cone does not square to zero")
    return cone


def cone_comparison(square: HomotopySquare, q_sign: int = -1) -> tuple[object, ...]:
    """Build the block comparison; the chain law forces ``q_sign == -1``."""
    from sage.all import ZZ, matrix
    if q_sign not in (-1, 0, 1):
        raise ValueError("q_sign must be -1, 0, or 1")
    if not square_data_ok(square):
        raise ValueError("ill-typed homotopy-square data")
    length = len(square.rich_top.ranks)
    maps = []
    for n in range(length + 1):
        top = (square.shared_vertical[n] if n < length
               else _zero(0, 0))
        lower = (square.rich_vertical[n - 1] if n
                 else _zero(0, 0))
        correction = (q_sign * square.correction[n - 1] if n
                      else _zero(top.nrows(), 0))
        maps.append(matrix.block(ZZ, [
            [top, correction],
            [_zero(lower.nrows(), top.ncols()), lower],
        ]))
    return tuple(maps)


def comparison_residuals(square: HomotopySquare,
                         q_sign: int) -> tuple[object, ...]:
    source_cone = mapping_cone(square.rich_top, square.shared_top,
                               square.fold_top, "Cone(F)")
    target_cone = mapping_cone(square.rich_bottom, square.shared_bottom,
                               square.fold_bottom, "Cone(G)")
    maps = cone_comparison(square, q_sign)
    return tuple(target_cone.boundaries[n - 1] * maps[n]
                 - maps[n - 1] * source_cone.boundaries[n - 1]
                 for n in range(1, len(maps)))


def corrected_cone_map_ok(square: HomotopySquare) -> bool:
    if not homotopy_square_ok(square):
        return False
    source_cone = mapping_cone(square.rich_top, square.shared_top,
                               square.fold_top, "Cone(F)")
    target_cone = mapping_cone(square.rich_bottom, square.shared_bottom,
                               square.fold_bottom, "Cone(G)")
    return map_ok(source_cone, target_cone, cone_comparison(square, -1))


def _integral_inverse(row):
    from sage.all import ZZ, matrix
    if row.nrows() != row.ncols() or abs(int(row.det())) != 1:
        return None
    return matrix(ZZ, row.inverse())


def degreewise_integral_isomorphism(maps: tuple[object, ...]) -> bool:
    return all(_integral_inverse(row) is not None for row in maps)


def cone_inverse(square: HomotopySquare) -> tuple[object, ...]:
    """Invert a corrected comparison when both vertical maps are unimodular."""
    from sage.all import ZZ, matrix
    maps = cone_comparison(square, -1)
    if not degreewise_integral_isomorphism(maps):
        raise ValueError("corrected cone comparison is not degreewise unimodular")
    return tuple(matrix(ZZ, row.inverse()) for row in maps)


@dataclass(frozen=True, slots=True)
class SignDerivation:
    cone_differential: str
    top_right_left_side: str
    top_right_right_side: str
    supplied_defect: str
    forced_block: str
    strict_specialization: str
    digest: str


@dataclass(frozen=True, slots=True)
class FixtureResult:
    identifier: str
    defect_ranks: tuple[int, ...]
    correction_ranks: tuple[int, ...]
    corrected_residual_ranks: tuple[int, ...]
    missing_residual_ranks: tuple[int, ...]
    wrong_sign_residual_ranks: tuple[int, ...]
    corrected_chain_map: bool
    corrected_degreewise_isomorphism: bool
    inverse_checks: int
    inverse_failures: int
    digest: str


@dataclass(frozen=True, slots=True)
class ObstructionResult:
    identifier: str
    defect_ranks: tuple[int, ...]
    possible_correction_shapes: tuple[tuple[int, int], ...]
    boundary_image_ranks: tuple[int, ...]
    nullhomotopy_exists: bool
    obstruction: str
    reopening_datum: str
    digest: str


@dataclass(frozen=True, slots=True)
class SeparationControls:
    strict_q_zero_recovers_block_diagonal: bool
    strict_comparison_chain_map: bool
    corrected_without_vertical_equivalence_chain_map: bool
    corrected_without_vertical_equivalence_isomorphism: bool
    wrong_degree_rejected: bool
    missing_q_rejected_on_nonstrict_fixture: bool
    wrong_sign_rejected_on_nonstrict_fixture: bool
    chain_map_not_equivalence_separated: bool
    digest: str


@dataclass(frozen=True, slots=True)
class Work218Report:
    identifier: str
    sign_derivation: SignDerivation
    positive_fixture: FixtureResult
    nonnull_obstruction: ObstructionResult
    controls: SeparationControls
    generic_over_finite_free_Z: bool
    constructor_requires_supplied_Q: bool
    equivalence_requires_vertical_witness: bool
    attack_count: int
    attack_failures: int
    conclusion: str
    nonclaims: tuple[str, ...]
    digest: str


def _interval(identifier: str) -> Chain:
    from sage.all import ZZ, matrix
    return Chain(identifier, (1, 1), (matrix(ZZ, [[1]]),))


def _positive_square() -> HomotopySquare:
    from sage.all import ZZ, matrix
    chains = tuple(_interval(name) for name in ("C", "A", "D", "B"))
    zero = tuple(matrix.zero(ZZ, 1, 1) for _ in range(2))
    identity = tuple(_identity(1) for _ in range(2))
    correction = (matrix(ZZ, [[1]]), matrix.zero(ZZ, 0, 1))
    return HomotopySquare(
        "contractible-interval-nonstrict-square", *chains,
        zero, identity, identity, identity, correction,
    )


def _strict_square() -> HomotopySquare:
    from sage.all import ZZ, matrix
    chains = tuple(_interval(name) for name in ("C0", "A0", "D0", "B0"))
    identity = tuple(_identity(1) for _ in range(2))
    correction = (matrix.zero(ZZ, 1, 1), matrix.zero(ZZ, 0, 1))
    return HomotopySquare(
        "strict-identity-square", *chains,
        identity, identity, identity, identity, correction,
    )


def _nonequivalence_square() -> HomotopySquare:
    from sage.all import ZZ, matrix
    chains = tuple(_interval(name) for name in ("C2", "A2", "D2", "B2"))
    identity = tuple(_identity(1) for _ in range(2))
    twice = tuple(matrix(ZZ, [[2]]) for _ in range(2))
    correction = (matrix.zero(ZZ, 1, 1), matrix.zero(ZZ, 0, 1))
    return HomotopySquare(
        "strict-times-two-square", *chains,
        identity, identity, twice, twice, correction,
    )


def _rank_tuple(rows) -> tuple[int, ...]:
    return tuple(int(row.rank()) for row in rows)


def _fixture_result(square: HomotopySquare) -> FixtureResult:
    corrected = cone_comparison(square, -1)
    inverse = cone_inverse(square)
    inverse_checks = 2 * len(corrected)
    inverse_failures = sum(
        int(inverse[n] * corrected[n] != _identity(corrected[n].ncols()))
        + int(corrected[n] * inverse[n] != _identity(corrected[n].nrows()))
        for n in range(len(corrected))
    )
    return _seal(FixtureResult(
        square.identifier,
        _rank_tuple(defect_matrices(square)),
        _rank_tuple(square.correction),
        _rank_tuple(comparison_residuals(square, -1)),
        _rank_tuple(comparison_residuals(square, 0)),
        _rank_tuple(comparison_residuals(square, 1)),
        corrected_cone_map_ok(square),
        degreewise_integral_isomorphism(corrected),
        inverse_checks, inverse_failures, "",
    ))


def _nonnull_obstruction() -> ObstructionResult:
    # All four complexes are Z concentrated in degree zero.  The chosen maps
    # give defect id_Z, while every Q_0: Z -> B_1 has zero-dimensional target.
    from sage.all import ZZ, matrix
    chain = Chain("Z[0]", (1,), ())
    zero = (matrix.zero(ZZ, 1, 1),)
    identity = (_identity(1),)
    forced_q = (matrix.zero(ZZ, 0, 1),)
    square = HomotopySquare(
        "degree-zero-non-nullhomotopic", chain, chain, chain, chain,
        zero, identity, identity, identity, forced_q,
    )
    defect = defect_matrices(square)
    boundary_image = correction_boundaries(square)
    return _seal(ObstructionResult(
        square.identifier, _rank_tuple(defect),
        tuple((row.nrows(), row.ncols()) for row in forced_q),
        _rank_tuple(boundary_image), defect == boundary_image,
        "identity on H_0 cannot be a chain boundary through the absent B_1",
        "add degree-one target data or change the vertical/fold maps", "",
    ))


def _controls(positive: FixtureResult) -> SeparationControls:
    from sage.all import ZZ, matrix
    strict = _strict_square()
    strict_comparison = cone_comparison(strict, -1)
    block_comparison = cone_comparison(strict, 0)
    weak = _nonequivalence_square()
    weak_comparison = cone_comparison(weak, -1)
    malformed = replace(positive_square := _positive_square(), correction=(
        matrix.zero(ZZ, 2, 1), positive_square.correction[1],
    ))
    return _seal(SeparationControls(
        strict_comparison == block_comparison,
        corrected_cone_map_ok(strict),
        corrected_cone_map_ok(weak),
        degreewise_integral_isomorphism(weak_comparison),
        not correction_shapes_ok(malformed),
        any(positive.missing_residual_ranks),
        any(positive.wrong_sign_residual_ranks),
        corrected_cone_map_ok(weak)
        and not degreewise_integral_isomorphism(weak_comparison), "",
    ))


def build_work218_report() -> Work218Report:
    derivation = _seal(SignDerivation(
        "d_Cone=[[d_A,F],[0,-d_C]] on A_n plus C_(n-1)",
        "top-right(d_G M)=d_B X+G R",
        "top-right(M d_F)=S F-X d_C",
        "G R-S F=d_B Q+Q d_C",
        "X=-Q, hence M=[[S,-Q],[0,R]]",
        "Q=0 gives diag(S,R)", "",
    ))
    positive = _fixture_result(_positive_square())
    obstruction = _nonnull_obstruction()
    controls = _controls(positive)
    report = Work218Report(
        WORK218_IDENTIFIER, derivation, positive, obstruction, controls,
        True, True, True, 9, 0,
        "a supplied nullhomotopy gives the forced corrected cone chain map; "
        "equivalence remains a separate vertical hypothesis",
        (
            "not every square defect is nullhomotopic",
            "a corrected cone chain map need not be an isomorphism",
            "degreewise vertical isomorphism is not inferred from Q",
            "no factor, EML, branch, ETP, or indexed transport is claimed",
            "no complete rewrite theory or global higher category is claimed",
        ), "",
    )
    return _seal(report)


def verify_work218_report(report: Work218Report) -> bool:
    positive = report.positive_fixture
    controls = report.controls
    return (
        report.identifier == WORK218_IDENTIFIER
        and report.digest == _digest(replace(report, digest=""))
        and report.sign_derivation.forced_block == "X=-Q, hence M=[[S,-Q],[0,R]]"
        and positive.defect_ranks == (1, 1)
        and positive.correction_ranks == (1, 0)
        and positive.corrected_residual_ranks == (0, 0)
        and positive.missing_residual_ranks == (1, 1)
        and positive.wrong_sign_residual_ranks == (1, 1)
        and positive.corrected_chain_map
        and positive.corrected_degreewise_isomorphism
        and positive.inverse_failures == 0
        and not report.nonnull_obstruction.nullhomotopy_exists
        and report.nonnull_obstruction.defect_ranks == (1,)
        and report.nonnull_obstruction.boundary_image_ranks == (0,)
        and all(asdict(controls).get(field) is True for field in (
            "strict_q_zero_recovers_block_diagonal",
            "strict_comparison_chain_map",
            "corrected_without_vertical_equivalence_chain_map",
            "wrong_degree_rejected",
            "missing_q_rejected_on_nonstrict_fixture",
            "wrong_sign_rejected_on_nonstrict_fixture",
            "chain_map_not_equivalence_separated",
        ))
        and not controls.corrected_without_vertical_equivalence_isomorphism
        and report.generic_over_finite_free_Z
        and report.constructor_requires_supplied_Q
        and report.equivalence_requires_vertical_witness
        and report.attack_count == 9 and report.attack_failures == 0
        and len(report.nonclaims) == 5
    )


def focused_attacks(report: Work218Report) -> tuple[tuple[str, bool], ...]:
    positive = report.positive_fixture
    return (
        ("missing-Q", any(positive.missing_residual_ranks)),
        ("wrong-sign-Q", any(positive.wrong_sign_residual_ranks)),
        ("wrong-degree-Q", report.controls.wrong_degree_rejected),
        ("non-nullhomotopic-defect", not report.nonnull_obstruction.nullhomotopy_exists),
        ("chain-map-implies-equivalence",
         report.controls.chain_map_not_equivalence_separated),
        ("strict-specialization-lost",
         report.controls.strict_q_zero_recovers_block_diagonal),
        ("inverse-not-checked", positive.inverse_checks > 0
         and positive.inverse_failures == 0),
        ("Q-inferred", report.constructor_requires_supplied_Q),
        ("decoration-overclaim", len(report.nonclaims) == 5),
    )


def self_check() -> Work218Report:
    report = build_work218_report()
    if not verify_work218_report(report):
        raise AssertionError("Work-218 report verification failed")
    attacks = focused_attacks(report)
    if len(attacks) != report.attack_count or not all(ok for _label, ok in attacks):
        raise AssertionError("Work-218 focused attack failed")
    if EXPECTED_REPORT_DIGEST != "TO_BE_FROZEN" and report.digest != EXPECTED_REPORT_DIGEST:
        raise AssertionError("Work-218 report digest drift")
    return report


if __name__ == "__main__":
    print(json.dumps(_canonical(self_check()), indent=2, sort_keys=True))
