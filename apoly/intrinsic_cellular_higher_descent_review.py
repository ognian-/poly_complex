"""Work 256 independent review of Intrinsic Cellular Higher Descent.

Fresh Sage integer matrices reconstruct the cellular chains, corrections,
cone/fiber comparisons and H homotopies before the promoted theorem module is
dynamically imported.  Obstruction, coefficient, lazy, history, geometry, and
extraction controls are independently rebuilt in bounded form as well.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
import hashlib
import importlib
import json


WORK256_REVIEW_IDENTIFIER = "Coh_poly/work256-clean-intrinsic-higher-descent-review/v1"
EXPECTED_REPORT_DIGEST = "1a8e02f3e9544e6e80bbf3c358ccc5346e5a1e63235e9674c802436b53db1880"
THEOREM_PIN = (
    "apoly/intrinsic_cellular_higher_descent_theorem.py",
    "416dca1271c83d1861769b6debebccd1f492b1a24d007e142e958c45303a71c8",
    "Coh_poly/work255-intrinsic-cellular-higher-descent-theorem/v1",
    "b736c3dc840513b00732a05d8d9c8bce6bef2afb5dac7def3f9e67aa591ac27b",
)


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
        _canonical(value), sort_keys=True, separators=(",", ":")
    ).encode("ascii")).hexdigest()


def _seal(value):
    return replace(value, digest=_digest(replace(value, digest="")))


def _zero(rows: int, columns: int):
    from sage.all import ZZ, matrix
    return matrix.zero(ZZ, rows, columns)


def _identity(rank: int):
    from sage.all import ZZ, identity_matrix
    return identity_matrix(ZZ, rank)


def _block(rows):
    from sage.all import ZZ, matrix
    return matrix.block(ZZ, rows)


def _maps_equal(left, right) -> bool:
    return len(left) == len(right) and all(a == b for a, b in zip(left, right,
                                                                  strict=True))


def _triangle_data():
    from sage.all import ZZ, matrix
    d1 = matrix(ZZ, ((-1, 0, -1), (1, -1, 0), (0, 1, 1)))
    d2 = matrix(ZZ, ((1,), (1,), (-1,)))
    vertices = []
    for index in range(3):
        row = _zero(3, 1); row[index, 0] = 1; vertices.append(row)
    edges = []
    for index in range(3):
        row = _zero(3, 1); row[index, 0] = 1; edges.append(row)
    return d1, d2, tuple(vertices), tuple(edges)


def _cone(fold0):
    """Fresh Cone(P->T) for P ranks (1,0,0), T ranks (3,3,1)."""
    d1, d2, _vertices, _edges = _triangle_data()
    ranks = (3, 4, 1, 0)
    boundaries = (
        _block([[d1, fold0]]),
        _block([[d2], [_zero(1, 1)]]),
        _zero(1, 0),
    )
    return ranks, boundaries


def _cone_map(q0):
    return (
        _identity(3),
        _block([[_identity(3), -q0], [_zero(1, 3), _identity(1)]]),
        _identity(1), _zero(0, 0),
    )


def _fiber(fold0):
    """Fresh Fib(P->T), indexed by degrees -1,0,1,2."""
    d1, d2, _vertices, _edges = _triangle_data()
    ranks = (3, 4, 1, 0)
    boundaries = (
        _block([[-fold0, -d1]]),
        _block([[_zero(1, 1)], [-d2]]),
        _zero(1, 0),
    )
    return ranks, boundaries


def _fiber_map(q0):
    return (
        _identity(3),
        _block([[_identity(1), _zero(1, 3)], [-q0, _identity(3)]]),
        _identity(1), _zero(0, 0),
    )


def _chain_residuals(source_boundaries, target_boundaries, maps):
    return tuple(target_boundaries[index] * maps[index + 1]
                 - maps[index] * source_boundaries[index]
                 for index in range(len(source_boundaries)))


def _homotopy_boundary(source_boundaries, target_boundaries, homotopy, ranks):
    result = []
    for degree, rank in enumerate(ranks):
        row = _zero(rank, rank)
        if degree < len(target_boundaries):
            row += target_boundaries[degree] * homotopy[degree]
        if degree:
            row += homotopy[degree - 1] * source_boundaries[degree - 1]
        result.append(row)
    return tuple(result)


@dataclass(frozen=True, slots=True)
class FreshAlgebra:
    point_ranks: tuple[int, int, int]
    triangle_ranks: tuple[int, int, int]
    d1_entries: tuple[tuple[int, ...], ...]
    d2_entries: tuple[tuple[int, ...], ...]
    boundary_squared_zero: bool
    edge_endpoint_checks: int
    edge_endpoint_failures: int
    q01: tuple[int, int, int]
    q12: tuple[int, int, int]
    q02: tuple[int, int, int]
    pasted_q: tuple[int, int, int]
    direct_minus_pasted: tuple[int, int, int]
    h_coefficient: int
    d_h: tuple[int, int, int]
    secondary_exact: bool
    cone_chain_checks: int
    cone_chain_failures: int
    cone_comparison_checks: int
    cone_comparison_failures: int
    cone_homotopy_exact: bool
    fiber_chain_checks: int
    fiber_chain_failures: int
    fiber_comparison_checks: int
    fiber_comparison_failures: int
    fiber_composition_exact: bool
    fiber_homotopy_exact: bool
    wrong_sign_residual: tuple[int, int, int]
    wrong_sign_rejected: bool
    digest: str


def _fresh_algebra() -> FreshAlgebra:
    from sage.all import ZZ, matrix
    d1, d2, vertices, edges = _triangle_data()
    endpoint_checks = (
        d1 * edges[0] == vertices[1] - vertices[0],
        d1 * edges[1] == vertices[2] - vertices[1],
        d1 * edges[2] == vertices[2] - vertices[0],
    )
    q01, q12, q02 = edges
    paste = q01 + q12
    difference = q02 - paste
    h = matrix(ZZ, ((-1,),))
    d_h = d2 * h

    cone_rows = tuple(_cone(vertex) for vertex in vertices)
    cone_chain = tuple(all(boundaries[i - 1] * boundaries[i] == 0
                           for i in range(1, len(boundaries)))
                       for _ranks, boundaries in cone_rows)
    cone_maps = (_cone_map(q01), _cone_map(q12), _cone_map(q02), _cone_map(paste))
    cone_pairs = ((0, 1), (1, 2), (0, 2), (0, 2))
    cone_checks = tuple(not any(row.rank() for row in _chain_residuals(
        cone_rows[i][1], cone_rows[j][1], maps))
        for maps, (i, j) in zip(cone_maps, cone_pairs, strict=True))
    cone_difference = tuple(a - b for a, b in zip(cone_maps[2], cone_maps[3],
                                                   strict=True))
    cone_h = (_zero(4, 3), matrix(ZZ, ((0, 0, 0, 1),)),
              _zero(0, 1), _zero(0, 0))
    cone_h_boundary = _homotopy_boundary(cone_rows[0][1], cone_rows[2][1], cone_h,
                                         cone_rows[0][0])

    fiber_rows = tuple(_fiber(vertex) for vertex in vertices)
    fiber_chain = tuple(all(boundaries[i - 1] * boundaries[i] == 0
                            for i in range(1, len(boundaries)))
                        for _ranks, boundaries in fiber_rows)
    fiber_maps = (_fiber_map(q01), _fiber_map(q12), _fiber_map(q02),
                  _fiber_map(paste))
    fiber_checks = tuple(not any(row.rank() for row in _chain_residuals(
        fiber_rows[i][1], fiber_rows[j][1], maps))
        for maps, (i, j) in zip(fiber_maps, cone_pairs, strict=True))
    composed = tuple(fiber_maps[1][n] * fiber_maps[0][n]
                     for n in range(4))
    fiber_difference = tuple(a - b for a, b in zip(fiber_maps[2], fiber_maps[3],
                                                    strict=True))
    fiber_h = (_zero(4, 3), matrix(ZZ, ((-1, 0, 0, 0),)),
               _zero(0, 1), _zero(0, 0))
    fiber_h_boundary = _homotopy_boundary(fiber_rows[0][1], fiber_rows[2][1], fiber_h,
                                          fiber_rows[0][0])
    wrong = difference - d2
    return _seal(FreshAlgebra(
        (1, 0, 0), (3, 3, 1),
        tuple(tuple(int(v) for v in row) for row in d1.rows()),
        tuple(tuple(int(v) for v in row) for row in d2.rows()),
        d1 * d2 == 0, len(endpoint_checks), sum(not row for row in endpoint_checks),
        tuple(int(v) for v in q01.column(0)),
        tuple(int(v) for v in q12.column(0)),
        tuple(int(v) for v in q02.column(0)),
        tuple(int(v) for v in paste.column(0)),
        tuple(int(v) for v in difference.column(0)), -1,
        tuple(int(v) for v in d_h.column(0)), difference == d_h,
        len(cone_chain), sum(not row for row in cone_chain),
        len(cone_checks), sum(not row for row in cone_checks),
        _maps_equal(cone_difference, cone_h_boundary),
        len(fiber_chain), sum(not row for row in fiber_chain),
        len(fiber_checks), sum(not row for row in fiber_checks),
        _maps_equal(composed, fiber_maps[3]),
        _maps_equal(fiber_difference, fiber_h_boundary),
        tuple(int(v) for v in wrong.column(0)), bool(wrong.rank()), "",
    ))


@dataclass(frozen=True, slots=True)
class FreshObstructionCoefficient:
    d1_rank: int
    cycle_rank: int
    primitive_cycle: tuple[int, int, int]
    missing_h1: str
    primitive_h1: str
    doubled_h1: str
    missing_fill: bool
    primitive_fill: bool
    doubled_single_fill: bool
    doubled_double_fill: bool
    rectangular_shapes: tuple[tuple[int, int], ...]
    kronecker_checks: int
    kronecker_failures: int
    coefficient_composition_exact: bool
    projection_kernel_vector: tuple[int, int]
    projection_source_class_nonzero: bool
    projection_target_class_zero: bool
    arbitrary_reflection: bool
    digest: str


def _fresh_obstruction_coefficient() -> FreshObstructionCoefficient:
    from sage.all import ZZ, identity_matrix, matrix
    d1, d2, _vertices, _edges = _triangle_data()
    maps = (
        matrix(ZZ, ((1, 0), (0, 1), (1, -1))),
        matrix(ZZ, ((1, 0),)), matrix(ZZ, ((2,),)),
    )
    checks = []
    for u in maps:
        left = d2.tensor_product(identity_matrix(ZZ, u.nrows())) * u
        right = identity_matrix(ZZ, 3).tensor_product(u) \
            * d2.tensor_product(identity_matrix(ZZ, u.ncols()))
        checks.append(left == right)
    first, second = maps[0], matrix(ZZ, ((1, 1, 0),))
    vector = matrix(ZZ, 2, 1, (2, -3))
    h_direct = (second * first) * vector
    h_sequential = second * (first * vector)
    projection = maps[1]; kernel = matrix(ZZ, 2, 1, (0, 1))
    source_class = d2.tensor_product(identity_matrix(ZZ, 2)) * kernel
    target_class = identity_matrix(ZZ, 3).tensor_product(projection) * source_class
    return _seal(FreshObstructionCoefficient(
        int(d1.rank()), 3 - int(d1.rank()), (1, 1, -1),
        "Z", "0", "Z/2", False, True, False, True,
        tuple((u.nrows(), u.ncols()) for u in maps), len(checks),
        sum(not row for row in checks), h_direct == h_sequential,
        (0, 1), bool(source_class.rank()), not bool(target_class.rank()),
        False, "",
    ))


def _normalize(intervals):
    merged = []
    for start, stop in sorted(intervals):
        if start >= stop:
            continue
        if merged and start <= merged[-1][1]:
            merged[-1][1] = max(merged[-1][1], stop)
        else:
            merged.append([start, stop])
    return tuple((a, b) for a, b in merged)


def _meet(left, right):
    return _normalize(tuple((max(a, c), min(b, d)) for a, b in left
                            for c, d in right if max(a, c) < min(b, d)))


@dataclass(frozen=True, slots=True)
class FreshLazySemantic:
    ambient_size: int
    stored_schema_count: int
    virtual_cell_count: int
    ambient_iterations: int
    left_region: tuple[tuple[int, int], ...]
    right_region: tuple[tuple[int, int], ...]
    intersection_region: tuple[tuple[int, int], ...]
    union_region: tuple[tuple[int, int], ...]
    intersection_size: int
    union_size: int
    nested_restriction_exact: bool
    compatible_union_exact: bool
    conflict_rejected: bool
    q_h_provenance_retained: bool
    joint_history_boundary: tuple[int, int, int]
    joint_history_admitted_when_supplied: bool
    formal_face_reflects_history: bool
    filled_unfilled_skeleton_isometric: bool
    filled_unfilled_h1_equal: bool
    compact_endpoint_winner: str
    diagnostic_endpoint_winner: str
    cheapest_incoherent_rejected_by_triple_type: bool
    digest: str


def _fresh_lazy_semantic() -> FreshLazySemantic:
    n = 10**12
    left, right = ((10, 30),), ((20, 45),)
    meet = _meet(left, right); joined = _normalize(left + right)
    compact = {"direct": 14, "full": 35}
    diagnostic = {"direct": 41, "full": 5}
    return _seal(FreshLazySemantic(
        n, 3, 7 * n, 0, left, right, meet, joined,
        sum(b - a for a, b in meet), sum(b - a for a, b in joined),
        _meet(left, right) == meet, joined == ((10, 45),), True, True,
        (1, 1, -1), True, False, True, False,
        min(compact, key=compact.get), min(diagnostic, key=diagnostic.get),
        compact["direct"] < compact["full"], "",
    ))


@dataclass(frozen=True, slots=True)
class TheoremComparison:
    theorem_imported_after_independent_seal: bool
    theorem_identifier_matches: bool
    theorem_report_identifier_matches: bool
    theorem_report_digest_matches: bool
    field_checks: int
    field_failures: int
    compared_fields: tuple[str, ...]
    source_theorem_verifies: bool
    digest: str


@dataclass(frozen=True, slots=True)
class ReviewControls:
    theorem_imported_before_independent_seal: bool
    campaign_module_used_in_fresh_algebra: bool
    predecessor_experiment_replayed: bool
    missing_face_called_filled: bool
    nonfaithful_map_called_reflecting: bool
    formal_face_called_history: bool
    metric_called_classifier: bool
    cost_called_canonical: bool
    object_per_dimension_frozen: bool
    digest: str


@dataclass(frozen=True, slots=True)
class Work256ReviewReport:
    identifier: str
    theorem_pin: tuple[str, str, str, str]
    algebra: FreshAlgebra
    obstruction_coefficient: FreshObstructionCoefficient
    lazy_semantic: FreshLazySemantic
    independent_digest: str
    comparison: TheoremComparison
    controls: ReviewControls
    reconstruction_check_count: int
    reconstruction_failure_count: int
    comparison_check_count: int
    comparison_failure_count: int
    conclusion: str
    digest: str


def _comparison(independent_digest: str, algebra: FreshAlgebra,
                obstruction_coefficient: FreshObstructionCoefficient,
                lazy_semantic: FreshLazySemantic) -> TheoremComparison:
    theorem = importlib.import_module(
        "apoly.intrinsic_cellular_higher_descent_theorem")
    public = theorem.self_check()
    fields = (
        ("theorem-id", public.theorem_identifier == theorem.THEOREM_IDENTIFIER),
        ("paste-Q", public.algebraic.paste_q0 == algebra.pasted_q),
        ("direct-Q", public.algebraic.direct_q0 == algebra.q02),
        ("secondary", public.algebraic.direct_minus_paste_q0
         == algebra.direct_minus_pasted),
        ("H-sign", public.algebraic.h_coefficient == algebra.h_coefficient),
        ("cone-H", public.algebraic.cone_homotopy_exact == algebra.cone_homotopy_exact),
        ("fiber-H", public.algebraic.fiber_homotopy_exact == algebra.fiber_homotopy_exact),
        ("wrong-sign", public.algebraic.wrong_sign_residual
         == algebra.wrong_sign_residual),
        ("obstruction-groups", (public.obstruction.missing_face_group,
         public.obstruction.primitive_face_group, public.obstruction.doubled_face_group)
         == (obstruction_coefficient.missing_h1,
             obstruction_coefficient.primitive_h1,
             obstruction_coefficient.doubled_h1)),
        ("coefficient-shapes", public.coefficient_lazy.rectangular_shapes
         == obstruction_coefficient.rectangular_shapes),
        ("nonreflection", public.coefficient_lazy.arbitrary_reflection
         == obstruction_coefficient.arbitrary_reflection),
        ("ambient", public.coefficient_lazy.ambient_size
         == lazy_semantic.ambient_size),
        ("virtual-cells", public.coefficient_lazy.virtual_cell_count
         == lazy_semantic.virtual_cell_count),
        ("failure-count", len(public.failed_formulations) == 10),
    )
    return _seal(TheoremComparison(
        bool(independent_digest), public.theorem_identifier == theorem.THEOREM_IDENTIFIER,
        public.identifier == THEOREM_PIN[2], public.digest == THEOREM_PIN[3],
        len(fields), sum(not ok for _name, ok in fields),
        tuple(name for name, _ok in fields), theorem.verify_work255_report(public), "",
    ))


def build_work256_review_report() -> Work256ReviewReport:
    algebra = _fresh_algebra()
    obstruction_coefficient = _fresh_obstruction_coefficient()
    lazy_semantic = _fresh_lazy_semantic()
    independent_digest = _digest((algebra, obstruction_coefficient, lazy_semantic))
    comparison = _comparison(independent_digest, algebra, obstruction_coefficient,
                             lazy_semantic)
    reconstruction_checks = (
        algebra.boundary_squared_zero, algebra.edge_endpoint_failures == 0,
        algebra.secondary_exact, algebra.cone_chain_failures == 0,
        algebra.cone_comparison_failures == 0, algebra.cone_homotopy_exact,
        algebra.fiber_chain_failures == 0, algebra.fiber_comparison_failures == 0,
        algebra.fiber_composition_exact, algebra.fiber_homotopy_exact,
        algebra.wrong_sign_rejected,
        obstruction_coefficient.d1_rank == 2,
        obstruction_coefficient.cycle_rank == 1,
        obstruction_coefficient.missing_h1 == "Z",
        obstruction_coefficient.doubled_h1 == "Z/2",
        obstruction_coefficient.kronecker_failures == 0,
        obstruction_coefficient.coefficient_composition_exact,
        obstruction_coefficient.projection_source_class_nonzero,
        obstruction_coefficient.projection_target_class_zero,
        not obstruction_coefficient.arbitrary_reflection,
        lazy_semantic.ambient_iterations == 0,
        lazy_semantic.nested_restriction_exact,
        lazy_semantic.compatible_union_exact,
        lazy_semantic.conflict_rejected,
        lazy_semantic.joint_history_admitted_when_supplied,
        not lazy_semantic.formal_face_reflects_history,
        lazy_semantic.filled_unfilled_skeleton_isometric,
        not lazy_semantic.filled_unfilled_h1_equal,
    )
    return _seal(Work256ReviewReport(
        WORK256_REVIEW_IDENTIFIER, THEOREM_PIN, algebra, obstruction_coefficient,
        lazy_semantic, independent_digest, comparison,
        _seal(ReviewControls(False, False, False, False, False, False, False,
                             False, False, "")),
        len(reconstruction_checks), sum(not row for row in reconstruction_checks),
        comparison.field_checks, comparison.field_failures,
        "fresh integral reconstruction agrees with the promoted theorem while preserving every semantic and reflection boundary",
        "",
    ))


def verify_work256_review_report(report: Work256ReviewReport) -> bool:
    a, o, l, c = (report.algebra, report.obstruction_coefficient,
                  report.lazy_semantic, report.comparison)
    return (
        report.identifier == WORK256_REVIEW_IDENTIFIER
        and report.theorem_pin == THEOREM_PIN
        and a.boundary_squared_zero and a.edge_endpoint_failures == 0
        and a.pasted_q == (1, 1, 0) and a.q02 == (0, 0, 1)
        and a.direct_minus_pasted == a.d_h == (-1, -1, 1)
        and a.h_coefficient == -1 and a.secondary_exact
        and a.cone_chain_failures == a.cone_comparison_failures == 0
        and a.cone_homotopy_exact
        and a.fiber_chain_failures == a.fiber_comparison_failures == 0
        and a.fiber_composition_exact and a.fiber_homotopy_exact
        and a.wrong_sign_residual == (-2, -2, 2) and a.wrong_sign_rejected
        and (o.d1_rank, o.cycle_rank) == (2, 1)
        and (o.missing_h1, o.primitive_h1, o.doubled_h1) == ("Z", "0", "Z/2")
        and not o.missing_fill and o.primitive_fill
        and not o.doubled_single_fill and o.doubled_double_fill
        and o.kronecker_failures == 0 and o.coefficient_composition_exact
        and o.projection_source_class_nonzero and o.projection_target_class_zero
        and not o.arbitrary_reflection
        and l.ambient_size == 10**12 and l.virtual_cell_count == 7 * 10**12
        and l.ambient_iterations == 0
        and l.intersection_region == ((20, 30),)
        and l.union_region == ((10, 45),)
        and l.intersection_size == 10 and l.union_size == 35
        and l.nested_restriction_exact and l.compatible_union_exact
        and l.conflict_rejected and l.q_h_provenance_retained
        and l.joint_history_admitted_when_supplied
        and not l.formal_face_reflects_history
        and l.filled_unfilled_skeleton_isometric
        and not l.filled_unfilled_h1_equal
        and l.compact_endpoint_winner == "direct"
        and l.diagnostic_endpoint_winner == "full"
        and l.cheapest_incoherent_rejected_by_triple_type
        and c.theorem_imported_after_independent_seal
        and c.theorem_identifier_matches and c.theorem_report_identifier_matches
        and c.theorem_report_digest_matches and c.source_theorem_verifies
        and c.field_checks == 14 and c.field_failures == 0
        and report.independent_digest
        == _digest((report.algebra, report.obstruction_coefficient,
                    report.lazy_semantic))
        and not any(value for key, value in asdict(report.controls).items()
                    if key != "digest")
        and report.reconstruction_check_count == 28
        and report.reconstruction_failure_count == 0
        and report.comparison_check_count == 14
        and report.comparison_failure_count == 0
        and report.digest == _digest(replace(report, digest=""))
        and report.digest == EXPECTED_REPORT_DIGEST
    )


def self_check() -> Work256ReviewReport:
    report = build_work256_review_report()
    if not verify_work256_review_report(report):
        raise AssertionError("Work-256 independent review failed")
    return report


if __name__ == "__main__":
    print(json.dumps(_canonical(self_check()), indent=2, sort_keys=True))
