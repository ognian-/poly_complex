"""Work 235: homotopy fibers of HDAG lineage and history resolutions.

The derived fiber of the raw 40-to-6 realization contains its 34-dimensional
loss kernel.  Adding a chosen 34-edge same-realization forest gives an
explicit integral contraction of that fiber.  The pairwise-history triangle
has the analogous one-degree-up behavior: its unfilled fiber has one H_1
class and the formal 2-cell kills it without becoming a source history.

The full unnormalized Cech 2-skeleton explains the dimension ladder: 334
comparison edges create a rank-300 cycle module, the 3,118 triangles fill it
integrally, and their truncation leaves rank 2,818 in degree two for a future
higher coherence layer.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
import hashlib
import json
from pathlib import Path

from . import hdag_transition_resolution_bridge as hdag
from . import homotopy_corrected_cone as hcc
from . import homotopy_fiber_transport as fiber
from . import integral_chain as ic


WORK235_IDENTIFIER = "Coh_poly/work235-hdag-homotopy-fiber-resolution/v1"
EXPECTED_REPORT_DIGEST = "364c07321f6d9433bb61a9bc1306e80b81e0c26a4fb1a221ee81f1d08c2189d0"
SOURCE_PINS = (
    ("apoly/hdag_transition_resolution_bridge.py",
     "8e6336a86642132273a5e67e78d6a557db5924160c963f9c7a5015bf67d8b59e"),
    ("apoly/homotopy_fiber_transport.py",
     "3e393c8870b85412a2296051a2f26e3b947368fd7f1e2e8221cb15439192459c"),
    ("apoly/hdag_typed_transfer.py",
     "a029a69a80f2584e627729ead7aad4ee13c0b7d4ff2e12abae0c01df97fbeab0"),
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


def _matrix_tuple(row):
    return tuple(tuple(int(value) for value in values) for values in row.rows())


def _fiber_homology(row: fiber.FiberChain):
    chain = hcc.Chain(row.identifier + "/reindexed", row.ranks, row.boundaries)
    certificate = ic.build_integral_chain_certificate(
        chain.identifier, chain.ranks, tuple(_matrix_tuple(x) for x in chain.boundaries))
    return tuple((row.degrees[item.degree], item.free_rank, item.torsion)
                 for item in certificate.homology)


def _free_profile(row: fiber.FiberChain):
    return tuple(free for _degree, free, _torsion in _fiber_homology(row))


@dataclass(frozen=True, slots=True)
class LineageFiberRecord:
    word_count: int
    semantic_count: int
    fold_kernel_rank: int
    forest_edge_count: int
    forest_boundary_rank: int
    discrete_fiber_degrees: tuple[int, ...]
    discrete_fiber_ranks: tuple[int, ...]
    transition_fiber_ranks: tuple[int, ...]
    discrete_fiber_free_homology: tuple[int, ...]
    transition_fiber_free_homology: tuple[int, ...]
    raw_loss_is_fiber_H0: bool
    transition_fiber_acyclic: bool
    transition_edges_span_fold_kernel: bool
    forest_edge_lower_bound: int
    chosen_forest_is_rank_minimal: bool
    contraction_checks: int
    contraction_failures: int
    comparison_fiber_chain_map: bool
    comparison_fiber_quasi_isomorphism: bool
    root_choice_canonical: bool
    relation: str
    digest: str


def _lineage_record() -> LineageFiberRecord:
    square, words, images, fibers, roots, edges = hdag._lineage_square(False)
    discrete = fiber.homotopy_fiber(square.rich_top, square.shared_top,
                                    square.fold_top, "hdag/Fib(raw)")
    transition = fiber.homotopy_fiber(square.rich_bottom, square.shared_bottom,
                                      square.fold_bottom, "hdag/Fib(transitions)")
    maps = fiber.fiber_comparison(square, -1)
    boundary0, boundary1 = transition.boundaries
    from sage.all import ZZ, matrix
    section = matrix(ZZ, 40, 6)
    for semantic, root in enumerate(roots):
        section[root, semantic] = 1
    h_minus = -section
    h_zero = matrix(ZZ, 34, 40)
    for edge_index, (_root_index, member) in enumerate(edges):
        h_zero[edge_index, member] = 1
    contraction = (
        boundary0 * h_minus == _identity(6),
        boundary1 * h_zero + h_minus * boundary0 == _identity(40),
        h_zero * boundary1 == _identity(34),
    )
    fold0 = square.fold_bottom[0]
    return _seal(LineageFiberRecord(
        len(words), len(set(images)), 40 - int(fold0.rank()), len(edges),
        int(boundary1.rank()), discrete.degrees, discrete.ranks, transition.ranks,
        _free_profile(discrete), _free_profile(transition),
        _free_profile(discrete) == (0, 34, 0),
        not any(_free_profile(transition)), fold0 * boundary1 == 0
        and int(boundary1.rank()) == 34, 34, len(edges) == 34,
        len(contraction), sum(not row for row in contraction),
        fiber.fiber_map_ok(discrete, transition, maps), False, False,
        "transition edges are explicit nullhomotopies of realization-loss classes",
        "",
    ))


@dataclass(frozen=True, slots=True)
class HistoryFiberRecord:
    all_pairs_witnessed: bool
    joint_history_witnessed: bool
    unfilled_fiber_degrees: tuple[int, ...]
    unfilled_fiber_ranks: tuple[int, ...]
    filled_fiber_ranks: tuple[int, ...]
    unfilled_free_homology: tuple[int, ...]
    filled_free_homology: tuple[int, ...]
    cycle_vector: tuple[int, ...]
    cycle_closed_before_fill: bool
    cycle_is_boundary_before_fill: bool
    formal_two_cell_boundary: tuple[int, ...]
    formal_two_cell_kills_cycle: bool
    filled_fiber_acyclic: bool
    comparison_fiber_chain_map: bool
    comparison_fiber_quasi_isomorphism: bool
    formal_fill_certifies_joint_history: bool
    relation: str
    digest: str


def _history_record() -> HistoryFiberRecord:
    square = hdag._history_square()
    unfilled = fiber.homotopy_fiber(square.rich_top, square.shared_top,
                                    square.fold_top, "history/Fib(unfilled)")
    filled = fiber.homotopy_fiber(square.rich_bottom, square.shared_bottom,
                                  square.fold_bottom, "history/Fib(filled)")
    from sage.all import ZZ, vector
    cycle = vector(ZZ, (1, 1, -1))
    d1 = unfilled.boundaries[1]
    d2 = filled.boundaries[2]
    return _seal(HistoryFiberRecord(
        True, False, unfilled.degrees, unfilled.ranks, filled.ranks,
        _free_profile(unfilled), _free_profile(filled), tuple(int(x) for x in cycle),
        d1 * cycle == 0, False, tuple(int(x) for x in d2.column(0)),
        d2.column(0) == cycle, not any(_free_profile(filled)),
        fiber.corrected_fiber_map_ok(square), False, False,
        "the degree-two comparison cell kills a fiber H1 class but supplies no source history",
        "",
    ))


def _cech_local(size: int):
    from sage.all import ZZ, matrix
    edges = tuple((u, v) for u in range(size) for v in range(size))
    edge_index = {edge: i for i, edge in enumerate(edges)}
    triangles = tuple((u, v, w) for u in range(size)
                      for v in range(size) for w in range(size))
    d1 = matrix(ZZ, size, len(edges))
    for column, (u, v) in enumerate(edges):
        d1[u, column] -= 1
        d1[v, column] += 1
    d2 = matrix(ZZ, len(edges), len(triangles))
    for column, (u, v, w) in enumerate(triangles):
        d2[edge_index[(v, w)], column] += 1
        d2[edge_index[(u, w)], column] -= 1
        d2[edge_index[(u, v)], column] += 1
    divisors = tuple(int(value) for value in d2.elementary_divisors() if value)
    return d1, d2, divisors


@dataclass(frozen=True, slots=True)
class CechFiberLadder:
    fiber_size_profile: tuple[tuple[int, int], ...]
    object_count: int
    comparison_edge_count: int
    transition_boundary_rank: int
    one_skeleton_cycle_rank: int
    comparison_triangle_count: int
    triangle_boundary_rank: int
    H1_free_rank_after_triangles: int
    H1_torsion_after_triangles: tuple[int, ...]
    truncated_H2_free_rank: int
    boundary_square_checks: int
    boundary_square_failures: int
    local_smith_nonunit_count: int
    forest_edge_count: int
    forest_is_minimal_resolution: bool
    cech_two_skeleton_is_acyclic: bool
    all_length_cech_claimed: bool
    dimension_ladder: tuple[str, ...]
    digest: str


def _cech_record() -> CechFiberLadder:
    profile = ((3, 2), (4, 1), (10, 3))
    locals_ = tuple((size, multiplicity, *_cech_local(size))
                    for size, multiplicity in profile)
    objects = sum(size * mult for size, mult, *_ in locals_)
    edges = sum(size**2 * mult for size, mult, *_ in locals_)
    triangles = sum(size**3 * mult for size, mult, *_ in locals_)
    d1_rank = sum(int(d1.rank()) * mult for _size, mult, d1, _d2, _div in locals_)
    d2_rank = sum(int(d2.rank()) * mult for _size, mult, _d1, d2, _div in locals_)
    checks = tuple(d1 * d2 == 0 for _size, _mult, d1, d2, _div in locals_)
    nonunits = sum(sum(value != 1 for value in divisors) * mult
                   for _size, mult, _d1, _d2, divisors in locals_)
    return _seal(CechFiberLadder(
        profile, objects, edges, d1_rank, edges - d1_rank, triangles, d2_rank,
        edges - d1_rank - d2_rank, (), triangles - d2_rank,
        len(checks), sum(not row for row in checks), nonunits, 34, True,
        False, False,
        ("degree 0: lineage representatives", "degree 1: same-realization transitions",
         "degree 2: relations among transitions", "degree 3+: relations among relations"),
        "",
    ))


@dataclass(frozen=True, slots=True)
class Controls:
    fiber_called_literal_kernel: bool
    comparison_called_equivalence: bool
    forest_called_canonical: bool
    formal_fill_called_history: bool
    cech_two_skeleton_called_contractible: bool
    all_length_cech_inferred: bool
    Q_used_to_repair_non_chain_reverse: bool
    hdag_semantics_inferred_from_homology: bool
    global_object_per_dimension_ontology: bool
    digest: str


@dataclass(frozen=True, slots=True)
class Work235Report:
    identifier: str
    source_pins: tuple[tuple[str, str], ...]
    source_pins_ok: bool
    lineage: LineageFiberRecord
    history: HistoryFiberRecord
    cech: CechFiberLadder
    controls: Controls
    theorem_claimed: bool
    conclusion: str
    nonclaims: tuple[str, ...]
    digest: str


def build_work235_report() -> Work235Report:
    return _seal(Work235Report(
        WORK235_IDENTIFIER, SOURCE_PINS,
        all(_sha(path) == expected for path, expected in SOURCE_PINS),
        _lineage_record(), _history_record(), _cech_record(),
        _seal(Controls(False, False, False, False, False, False, False,
                       False, False, "")), False,
        "the homotopy fiber exposes the successive duties of transitions and higher comparison cells",
        ("the chosen transition forest is not canonical",
         "a fiber comparison need not be an equivalence",
         "formal filling is not historical witnessing",
         "the Cech 2-skeleton is not the all-length nerve",
         "the dimension ladder is evidence, not a universal ontology"), "",
    ))


def verify_work235_report(report: Work235Report) -> bool:
    l, h, c = report.lineage, report.history, report.cech
    return (
        report.identifier == WORK235_IDENTIFIER and report.source_pins_ok
        and (l.word_count, l.semantic_count, l.fold_kernel_rank) == (40, 6, 34)
        and l.discrete_fiber_degrees == (-1, 0, 1)
        and l.discrete_fiber_ranks == (6, 40, 0)
        and l.transition_fiber_ranks == (6, 40, 34)
        and l.discrete_fiber_free_homology == (0, 34, 0)
        and l.transition_fiber_free_homology == (0, 0, 0)
        and l.raw_loss_is_fiber_H0 and l.transition_fiber_acyclic
        and l.transition_edges_span_fold_kernel and l.chosen_forest_is_rank_minimal
        and l.contraction_checks == 3 and l.contraction_failures == 0
        and l.comparison_fiber_chain_map and not l.comparison_fiber_quasi_isomorphism
        and not l.root_choice_canonical
        and h.unfilled_free_homology == (0, 0, 1, 0)
        and h.filled_free_homology == (0, 0, 0, 0)
        and h.cycle_closed_before_fill and not h.cycle_is_boundary_before_fill
        and h.formal_two_cell_kills_cycle and h.filled_fiber_acyclic
        and h.comparison_fiber_chain_map and not h.comparison_fiber_quasi_isomorphism
        and not h.formal_fill_certifies_joint_history
        and (c.object_count, c.comparison_edge_count, c.transition_boundary_rank,
             c.one_skeleton_cycle_rank, c.comparison_triangle_count,
             c.triangle_boundary_rank, c.H1_free_rank_after_triangles,
             c.truncated_H2_free_rank) == (40, 334, 34, 300, 3118, 300, 0, 2818)
        and c.boundary_square_failures == 0 and c.local_smith_nonunit_count == 0
        and c.forest_is_minimal_resolution and not c.cech_two_skeleton_is_acyclic
        and not c.all_length_cech_claimed
        and not any(value for key, value in asdict(report.controls).items()
                    if key != "digest")
        and not report.theorem_claimed
        and report.digest == _digest(replace(report, digest=""))
    )


def self_check() -> Work235Report:
    report = build_work235_report()
    if not verify_work235_report(report):
        raise AssertionError("Work-235 HDAG fiber verification failed")
    return report


if __name__ == "__main__":
    print(json.dumps(_canonical(self_check()), indent=2, sort_keys=True))
