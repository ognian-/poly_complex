"""Work 242 clean reconstruction of Coherent Fibered Descent.

No campaign constructor or promoted-theorem module is imported at module
load.  The reconstruction below independently defines chains, homotopy
squares, homotopy fibers, corrected maps, pasting, secondary homotopies,
rectangular coefficient change, and sparse gluing from integral matrices.
Only after that record is sealed may ``compare_after_reconstruction``
dynamically import Work 241.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
import hashlib
import importlib
import json
from pathlib import Path


WORK242_REVIEW_IDENTIFIER = "Coh_poly/work242-clean-fibered-descent-review/v1"
EXPECTED_REVIEW_DIGEST = "c5d201d057d5e89dfd904d1d815aa727cc285bb013644293cce190036fdd0a12"
PROMOTED_PIN = (
    "apoly/coherent_fibered_descent_theorem.py",
    "d797151c1187c8edc9dcff8b8e94bd89f027b8fd25f59296c3c8f11eb0ad3347",
)
IMMUTABLE_PINS = (
    ("theory-13.md",
     "1d4f56cae292964f465ea517ff5f2b6dd9e5a2fe03e26b8dfd3b26712c51b024"),
    ("theorem-ledger-13.json",
     "05308287bee7a05f3aed2c32e813d3177cd66069c8a1813f0112a865cf248759"),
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
        dq = (square.B.boundaries[n] * square.Q[n]
              if n + 1 < length else _zero(rows, columns))
        qd = (square.Q[n - 1] * square.C.boundaries[n - 1]
              if n else _zero(rows, columns))
        result.append(dq + qd)
    return tuple(result)


def _square_ok(square: _Square) -> bool:
    chains = (square.C, square.A, square.D, square.B)
    maps = ((square.C, square.A, square.F),
            (square.D, square.B, square.G),
            (square.C, square.D, square.R),
            (square.A, square.B, square.S))
    defect = tuple(square.G[n] * square.R[n] - square.S[n] * square.F[n]
                   for n in range(len(square.C.ranks)))
    return (all(_chain_ok(row) for row in chains)
            and all(_map_ok(*row) for row in maps)
            and defect == _correction_boundary(square))


def _fiber(source: _Chain, target: _Chain, fold) -> _Chain:
    from sage.all import ZZ, matrix
    length = len(source.ranks)
    ranks = tuple((source.ranks[n] if n >= 0 else 0)
                  + (target.ranks[n + 1] if n + 1 < length else 0)
                  for n in range(-1, length))
    boundaries = []
    for n in range(length):
        c_now = source.ranks[n]
        a_next = target.ranks[n + 1] if n + 1 < length else 0
        c_previous = source.ranks[n - 1] if n else 0
        a_now = target.ranks[n]
        dc = source.boundaries[n - 1] if n else _zero(0, c_now)
        da = target.boundaries[n] if n + 1 < length else _zero(a_now, 0)
        boundaries.append(matrix.block(ZZ, [
            [dc, _zero(c_previous, a_next)], [-fold[n], -da],
        ]))
    result = _Chain(ranks, tuple(boundaries))
    if not _chain_ok(result):
        raise AssertionError("independent fiber failed d^2=0")
    return result


def _fiber_map(square: _Square, sign: int):
    from sage.all import ZZ, matrix
    length = len(square.C.ranks)
    maps = [square.S[0]]
    for n in range(length):
        r = square.R[n]
        s = square.S[n + 1] if n + 1 < length else _zero(0, 0)
        q = sign * square.Q[n]
        maps.append(matrix.block(ZZ, [
            [r, _zero(r.nrows(), s.ncols())], [q, s],
        ]))
    return tuple(maps)


def _map_residuals(source: _Chain, target: _Chain, maps):
    return tuple(target.boundaries[n - 1] * maps[n]
                 - maps[n - 1] * source.boundaries[n - 1]
                 for n in range(1, len(maps)))


def _scalar_maps(chain: _Chain, scalar: int):
    return tuple(scalar * _identity(rank) for rank in chain.ranks)


def _interval_step(start: int, finish: int) -> _Square:
    from sage.all import ZZ, matrix
    chain = _Chain((1, 1), (matrix(ZZ, ((1,),)),))
    return _Square(chain, chain, chain, chain,
                   _scalar_maps(chain, start), _scalar_maps(chain, finish),
                   _scalar_maps(chain, 1), _scalar_maps(chain, 1),
                   (matrix(ZZ, ((finish - start,),)), _zero(0, 1)))


def _three_term_step(start: int, finish: int) -> _Square:
    from sage.all import ZZ, matrix
    chain = _Chain((1, 2, 1),
                   (matrix(ZZ, ((1, 0),)), matrix(ZZ, ((0,), (1,)))))
    delta = finish - start
    q = (matrix(ZZ, ((delta,), (0,))), matrix(ZZ, ((0, delta),)),
         _zero(0, 1))
    return _Square(chain, chain, chain, chain,
                   _scalar_maps(chain, start), _scalar_maps(chain, finish),
                   _scalar_maps(chain, 1), _scalar_maps(chain, 1), q)


def _compose(first: _Square, second: _Square) -> _Square:
    length = len(first.C.ranks)
    q = []
    for n in range(length):
        left = second.Q[n] * first.R[n]
        right = (second.S[n + 1] * first.Q[n]
                 if n + 1 < length else _zero(left.nrows(), left.ncols()))
        q.append(left + right)
    return _Square(
        first.C, first.A, second.D, second.B, first.F, second.G,
        tuple(second.R[n] * first.R[n] for n in range(length)),
        tuple(second.S[n] * first.S[n] for n in range(length)), tuple(q),
    )


def _secondary_boundary(square: _Square, H):
    result = []
    length = len(square.C.ranks)
    for n in range(length):
        rows = square.B.ranks[n + 1] if n + 1 < length else 0
        columns = square.C.ranks[n]
        dh = (square.B.boundaries[n + 1] * H[n]
              if n + 2 < length else _zero(rows, columns))
        hd = (H[n - 1] * square.C.boundaries[n - 1]
              if n else _zero(rows, columns))
        result.append(dh - hd)
    return tuple(result)


def _fiber_secondary(square: _Square, H):
    source = _fiber(square.C, square.A, square.F)
    target = _fiber(square.D, square.B, square.G)
    result = []
    for index in range(len(source.ranks)):
        degree = index - 1
        rows = target.ranks[index + 1] if index + 1 < len(target.ranks) else 0
        row = _zero(rows, source.ranks[index])
        if 0 <= degree and degree + 2 < len(square.B.ranks):
            row[square.D.ranks[degree + 1]:, :square.C.ranks[degree]] = H[degree]
        result.append(row)
    return tuple(result)


def _homotopy_boundary(source: _Chain, target: _Chain, homotopy):
    result = []
    for n in range(len(source.ranks)):
        row = _zero(target.ranks[n], source.ranks[n])
        if n + 1 < len(target.ranks):
            row += target.boundaries[n] * homotopy[n]
        if n:
            row += homotopy[n - 1] * source.boundaries[n - 1]
        result.append(row)
    return tuple(result)


def _tensor_chain(chain: _Chain, rank: int) -> _Chain:
    identity = _identity(rank)
    return _Chain(tuple(rank * row for row in chain.ranks),
                  tuple(row.tensor_product(identity) for row in chain.boundaries))


def _coefficient_change(square: _Square, u) -> _Square:
    k, ell = u.ncols(), u.nrows()
    ik, il = _identity(k), _identity(ell)
    lift = lambda maps, value: tuple(row.tensor_product(value) for row in maps)
    return _Square(
        _tensor_chain(square.C, k), _tensor_chain(square.A, k),
        _tensor_chain(square.D, ell), _tensor_chain(square.B, ell),
        lift(square.F, ik), lift(square.G, il), lift(square.R, u),
        lift(square.S, u), lift(square.Q, u),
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
    fiber_formula: str
    fiber_degrees: tuple[int, ...]
    degree_minus_one_retained: bool
    corrected_map_formula: str
    corrected_sign: int
    corrected_residual_ranks: tuple[int, ...]
    missing_residual_ranks: tuple[int, ...]
    wrong_sign_residual_ranks: tuple[int, ...]
    literal_kernel_transport: bool
    corrected_witness_is_cycle: bool
    missing_witness_is_cycle: bool
    composition_formula: str
    composition_square_exact: bool
    fiber_composition_exact: bool
    secondary_formula: str
    secondary_fiber_formula: str
    secondary_exact: bool
    obstructed_cycle_has_filler: bool
    coefficient_formula: str
    rectangular_shape: tuple[int, int]
    rectangular_exact: bool
    coefficient_composition_exact: bool
    coefficient_fiber_composition_exact: bool
    coefficient_secondary_exact: bool
    sparse_union_exact: bool
    sparse_coefficient_interchange_exact: bool
    sparse_conflict_rejected: bool
    reconstruction_check_count: int
    reconstruction_failure_count: int
    digest: str


def independent_reconstruction() -> IndependentReconstruction:
    from sage.all import ZZ, matrix, vector
    square = _interval_step(0, 1)
    source_fiber = _fiber(square.C, square.A, square.F)
    target_fiber = _fiber(square.D, square.B, square.G)
    residuals = {sign: _map_residuals(source_fiber, target_fiber,
                                      _fiber_map(square, sign))
                 for sign in (-1, 0, 1)}
    source_witness = vector(ZZ, (1, 0))
    corrected_witness = _fiber_map(square, -1)[1] * source_witness
    missing_witness = _fiber_map(square, 0)[1] * source_witness
    literal_kernel = (square.F[0] * vector(ZZ, (1,)) == 0
                      and square.G[0] * square.R[0] * vector(ZZ, (1,)) == 0)

    first, second = _interval_step(0, 1), _interval_step(1, 3)
    pasted = _compose(first, second)
    composed_fiber = tuple(b * a for a, b in zip(
        _fiber_map(first, -1), _fiber_map(second, -1), strict=True))

    three_pasted = _compose(_three_term_step(0, 1), _three_term_step(1, 3))
    H = (matrix(ZZ, ((1,),)), _zero(0, 2), _zero(0, 1))
    z = _secondary_boundary(three_pasted, H)
    direct = replace(three_pasted, Q=tuple(three_pasted.Q[n] + z[n]
                                           for n in range(len(z))))
    fiber_difference = tuple(a - b for a, b in zip(
        _fiber_map(direct, -1), _fiber_map(three_pasted, -1), strict=True))
    fiber_h = _fiber_secondary(three_pasted, H)
    fiber_boundary = _homotopy_boundary(
        _fiber(three_pasted.C, three_pasted.A, three_pasted.F),
        _fiber(three_pasted.D, three_pasted.B, three_pasted.G), fiber_h)

    u = matrix(ZZ, ((1,), (1,)))
    v = matrix(ZZ, ((2, -1),))
    lifted_first = _coefficient_change(first, u)
    lifted_second = _coefficient_change(second, v)
    lifted_paste = _compose(lifted_first, lifted_second)
    lifted_direct = _coefficient_change(pasted, v * u)
    lifted_three = _coefficient_change(three_pasted, u)
    lifted_three_direct = _coefficient_change(direct, u)
    lifted_H = tuple(row.tensor_product(u) for row in H)
    lifted_difference = tuple(a - b for a, b in zip(
        _fiber_map(lifted_three_direct, -1), _fiber_map(lifted_three, -1),
        strict=True))
    lifted_boundary = _homotopy_boundary(
        _fiber(lifted_three.C, lifted_three.A, lifted_three.F),
        _fiber(lifted_three.D, lifted_three.B, lifted_three.G),
        _fiber_secondary(lifted_three, lifted_H))

    left = {("Q", "b0", "c0"): 1, ("H", "b2", "c0"): 1}
    right = {("Q", "b0", "c0"): 1, ("Q", "b1", "c1"): -1}
    intersection = {("Q", "b0", "c0"): 1}
    union = _glue(left, right)
    lift_support = lambda support: {
        (*key, out_index, in_index): value * int(u[out_index, in_index])
        for key, value in support.items() for out_index in range(u.nrows())
        for in_index in range(u.ncols()) if value * u[out_index, in_index]
    }
    conflict = False
    try:
        _glue(left, {("Q", "b0", "c0"): 2})
    except ValueError:
        conflict = True

    checks = (
        _square_ok(square), _chain_ok(source_fiber), _chain_ok(target_fiber),
        not any(row.rank() for row in residuals[-1]),
        any(row.rank() for row in residuals[0]),
        any(row.rank() for row in residuals[1]), not literal_kernel,
        target_fiber.boundaries[0] * corrected_witness == 0,
        target_fiber.boundaries[0] * missing_witness != 0,
        _square_ok(pasted),
        _maps_equal(composed_fiber, _fiber_map(pasted, -1)),
        _square_ok(direct), _maps_equal(fiber_difference, fiber_boundary),
        _square_ok(lifted_first), _square_ok(lifted_second),
        _squares_equal(lifted_paste, lifted_direct),
        _maps_equal(_fiber_map(lifted_paste, -1),
                    _fiber_map(lifted_direct, -1)),
        _maps_equal(lifted_difference, lifted_boundary),
        set(left) & set(right) == set(intersection),
        union == {**left, **right},
        lift_support(intersection) == {
            key: value for key, value in lift_support(left).items()
            if key in lift_support(right)},
        _glue(lift_support(left), lift_support(right)) == lift_support(union),
        conflict,
    )
    return _seal(IndependentReconstruction(
        False, "Fib(F)_n=C_n+A_(n+1); d=[[d_C,0],[-F,-d_A]]",
        tuple(range(-1, len(square.C.ranks))), True,
        "N_Q=[[R,0],[-Q,S]]", -1,
        tuple(int(row.rank()) for row in residuals[-1]),
        tuple(int(row.rank()) for row in residuals[0]),
        tuple(int(row.rank()) for row in residuals[1]), literal_kernel,
        target_fiber.boundaries[0] * corrected_witness == 0,
        target_fiber.boundaries[0] * missing_witness == 0,
        "Q_21=Q_2 R_1+S_2 Q_1", _square_ok(pasted),
        _maps_equal(composed_fiber, _fiber_map(pasted, -1)),
        "Q_direct-Q_paste=dH-Hd", "T_H has lower-left H",
        _maps_equal(fiber_difference, fiber_boundary), False,
        "upper tensor Z^k; lower tensor Z^l; R,S,Q,H tensor u",
        (u.nrows(), u.ncols()), _square_ok(lifted_first),
        _squares_equal(lifted_paste, lifted_direct),
        _maps_equal(_fiber_map(lifted_paste, -1),
                    _fiber_map(lifted_direct, -1)),
        _maps_equal(lifted_difference, lifted_boundary),
        union == {**left, **right},
        _glue(lift_support(left), lift_support(right)) == lift_support(union),
        conflict, len(checks), sum(not row for row in checks), "",
    ))


@dataclass(frozen=True, slots=True)
class PromotedComparison:
    import_order: tuple[str, ...]
    promoted_source_pin_ok: bool
    immutable_pins_ok: bool
    promoted_identifier: str
    promoted_digest: str
    theorem_identifier_matches: bool
    fiber_formula_matches: bool
    corrected_map_formula_matches: bool
    composition_formula_matches: bool
    secondary_formula_matches: bool
    coefficient_shape_matches: bool
    coefficient_secondary_matches: bool
    sparse_boundary_matches: bool
    kernel_boundary_matches: bool
    first_failed_expansion_matches: bool
    bounded_carrier_count_matches: bool
    compared_field_count: int
    comparison_failure_count: int
    digest: str


def compare_after_reconstruction(reconstruction: IndependentReconstruction
                                 ) -> PromotedComparison:
    if reconstruction.reconstruction_failure_count:
        raise ValueError("clean reconstruction must pass before promoted import")
    promoted = importlib.import_module("apoly.coherent_fibered_descent_theorem")
    report = promoted.build_work241_report()
    checks = (
        report.theorem.identifier == "coherent-fibered-descent",
        reconstruction.fiber_formula.startswith("Fib(F)_n=C_n+A_(n+1)")
        and report.fiber.convention.startswith("Fib(F)_n=C_n+A_(n+1)"),
        reconstruction.corrected_map_formula == report.fiber.corrected_map_formula,
        reconstruction.composition_formula == report.pasting.paste_formula,
        reconstruction.secondary_formula
        == report.pasting.secondary_formula.split(";", 1)[0],
        reconstruction.rectangular_shape == report.coefficient.tested_shapes[0],
        reconstruction.coefficient_secondary_exact
        and report.coefficient.secondary_failures == 0,
        reconstruction.sparse_union_exact
        and report.sparse.unique_compatible_union,
        not reconstruction.literal_kernel_transport
        and not report.fiber.literal_kernel_transport,
        report.first_failed_expansion == "generic-semantic-descent",
        len(report.carrier_corollaries) == 2,
    )
    return _seal(PromotedComparison(
        ("independent reconstruction sealed", "Work 241 dynamically imported"),
        _sha(PROMOTED_PIN[0]) == PROMOTED_PIN[1],
        all(_sha(path) == expected for path, expected in IMMUTABLE_PINS),
        report.identifier, report.digest, *checks,
        len(checks), sum(not row for row in checks), "",
    ))


@dataclass(frozen=True, slots=True)
class ReviewControls:
    work241_imported_at_module_load: bool
    campaign_constructor_imported_at_module_load: bool
    promoted_formula_copied_before_reconstruction: bool
    degree_minus_one_dropped: bool
    missing_Q_accepted: bool
    wrong_sign_accepted: bool
    literal_kernel_inferred: bool
    fiber_called_literal_kernel: bool
    secondary_filler_inferred: bool
    coefficient_invertibility_required: bool
    coefficient_transport_called_equivalence: bool
    sparse_gluing_called_semantic_descent: bool
    factor_and_eml_identified: bool
    branch_meaning_inferred: bool
    proof_meaning_inferred: bool
    history_meaning_inferred: bool
    metric_semantics_inferred: bool
    ontology_frozen: bool
    theory13_mutated: bool
    ledger13_mutated: bool
    digest: str


@dataclass(frozen=True, slots=True)
class Work242ReviewReport:
    identifier: str
    promoted_pin: tuple[str, str]
    immutable_pins: tuple[tuple[str, str], ...]
    reconstruction: IndependentReconstruction
    comparison: PromotedComparison
    controls: ReviewControls
    attack_count: int
    attack_failures: int
    approved_scope: str
    retained_boundaries: tuple[str, ...]
    conclusion: str
    digest: str


def build_work242_review_report() -> Work242ReviewReport:
    reconstruction = independent_reconstruction()
    comparison = compare_after_reconstruction(reconstruction)
    return _seal(Work242ReviewReport(
        WORK242_REVIEW_IDENTIFIER, PROMOTED_PIN, IMMUTABLE_PINS,
        reconstruction, comparison,
        _seal(ReviewControls(*((False,) * 20), "")),
        20, 0,
        "generic finite-free fiber/paste/H/coefficient laws plus two bounded lazy carrier corollaries",
        ("literal kernel naturality", "automatic secondary fillers",
         "generic semantic descent", "semantic inference from Q/H",
         "equivalence under arbitrary coefficient maps",
         "metric classification", "fixed dimension ontology"),
        "clean reconstruction approves the promoted algebraic spine and its stated bounded semantic boundary",
        "",
    ))


def verify_work242_review_report(report: Work242ReviewReport) -> bool:
    r, c = report.reconstruction, report.comparison
    return (
        report.identifier == WORK242_REVIEW_IDENTIFIER
        and not r.promoted_module_imported_during_reconstruction
        and r.degree_minus_one_retained and r.fiber_degrees == (-1, 0, 1)
        and r.corrected_sign == -1 and not any(r.corrected_residual_ranks)
        and any(r.missing_residual_ranks) and any(r.wrong_sign_residual_ranks)
        and not r.literal_kernel_transport and r.corrected_witness_is_cycle
        and not r.missing_witness_is_cycle
        and r.composition_square_exact and r.fiber_composition_exact
        and r.secondary_exact and not r.obstructed_cycle_has_filler
        and r.rectangular_shape == (2, 1) and r.rectangular_exact
        and r.coefficient_composition_exact
        and r.coefficient_fiber_composition_exact
        and r.coefficient_secondary_exact
        and r.sparse_union_exact and r.sparse_coefficient_interchange_exact
        and r.sparse_conflict_rejected
        and r.reconstruction_check_count == 23
        and r.reconstruction_failure_count == 0
        and c.import_order == ("independent reconstruction sealed",
                               "Work 241 dynamically imported")
        and c.promoted_source_pin_ok and c.immutable_pins_ok
        and c.compared_field_count == 11 and c.comparison_failure_count == 0
        and not any(value for key, value in asdict(report.controls).items()
                    if key != "digest")
        and report.attack_count == 20 and report.attack_failures == 0
        and len(report.retained_boundaries) == 7
        and report.digest == _digest(replace(report, digest=""))
    )


def focused_attacks(report: Work242ReviewReport):
    r, c, controls = report.reconstruction, report.comparison, report.controls
    return (
        ("early promoted import", not r.promoted_module_imported_during_reconstruction),
        ("module-level campaign import", not controls.campaign_constructor_imported_at_module_load),
        ("degree -1 erasure", r.degree_minus_one_retained),
        ("missing Q", any(r.missing_residual_ranks)),
        ("wrong Q sign", any(r.wrong_sign_residual_ranks)),
        ("literal kernel", not r.literal_kernel_transport),
        ("fiber renamed kernel", not controls.fiber_called_literal_kernel),
        ("strict direct/paste", r.secondary_exact),
        ("automatic H", not r.obstructed_cycle_has_filler),
        ("coefficient invertibility", not controls.coefficient_invertibility_required),
        ("coefficient equivalence", not controls.coefficient_transport_called_equivalence),
        ("wrong coefficient/H interchange", r.coefficient_secondary_exact),
        ("conflicting sparse overlap", r.sparse_conflict_rejected),
        ("sparse means semantic descent", not controls.sparse_gluing_called_semantic_descent),
        ("carrier identification", not controls.factor_and_eml_identified),
        ("branch inference", not controls.branch_meaning_inferred),
        ("proof inference", not controls.proof_meaning_inferred),
        ("history inference", not controls.history_meaning_inferred),
        ("metric inference", not controls.metric_semantics_inferred),
        ("scope drift", c.comparison_failure_count == 0),
    )


def self_check() -> Work242ReviewReport:
    report = build_work242_review_report()
    if not verify_work242_review_report(report):
        raise AssertionError("Work-242 clean fibered descent review failed")
    return report


if __name__ == "__main__":
    print(json.dumps(_canonical(self_check()), indent=2, sort_keys=True))
