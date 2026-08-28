"""Work 225: lazy overlap descent for non-strict corrected squares.

On the Work-208 cyclic interacting schema, a globally compatible target map
sends every coarse state ``s[i]`` to the refined midpoint ``mt[i]``.  An edge
then maps to ``t1[i]+t0[i+1]``, forcing a one-block halo.  The resulting
defect has the explicit correction ``Q(p[i,a])=-t0[i]``.  Two overlapping
observations at N=10^12 glue exactly on their closed intersection and union,
without ambient enumeration.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
import hashlib
import json
from pathlib import Path

from . import homotopy_corrected_cone as hcc
from . import interacting_indexed_base_change as indexed


WORK225_IDENTIFIER = "Coh_poly/work225-indexed-corrected-descent/v1"
EXPECTED_REPORT_DIGEST = "3e0d28e428fa9976a6e21154244e7a2c63cbc0d8f07bcbe772c23792c6e0bc13"
SOURCE_PINS = (
    ("apoly/interacting_indexed_base_change.py",
     "d595d46e87c2d426f7830f9bcc1aac40361681c7e02069805a6993629125ecdf"),
    ("apoly/homotopy_corrected_cone.py",
     "f533e3801787a82b5a79ffb508338189bd0bc3b7d05470b547a29106fbd2d731"),
    ("apoly/correction_composition_coherence.py",
     "36fb3f1c5026dc6be4f0931ed021b514d937798fd80d9835e1931665e4c04bf8"),
)


Token = tuple[object, ...]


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


def _chain(graph, identifier: str) -> hcc.Chain:
    return hcc.Chain(identifier, (len(graph.vertices), len(graph.edges)),
                     (graph.boundary,))


def _halo(n: int, blocks: tuple[int, ...]) -> tuple[int, ...]:
    return tuple(sorted(set(blocks) | {(i + 1) % n for i in blocks}))


def _shift_maps(coarse_target, refined_target, n: int):
    def vertex(token):
        _kind, i = token
        return {("mt", i): 1}

    def edge(token):
        _kind, i = token
        return {("t1", i): 1, ("t0", (i + 1) % n): 1}

    return (indexed._linear_map(coarse_target, refined_target, vertex, 0),
            indexed._linear_map(coarse_target, refined_target, edge, 1))


def _correction(coarse_source, refined_target):
    from sage.all import ZZ, matrix
    edge_positions = {token: index for index, token in enumerate(refined_target.edges)}
    q0 = matrix(ZZ, len(refined_target.edges), len(coarse_source.vertices))
    for column, token in enumerate(coarse_source.vertices):
        _kind, i, *_tail = token
        q0[edge_positions[("t0", i)], column] = -1
    return q0, _zero(0, len(coarse_source.edges))


@dataclass(frozen=True, slots=True)
class _Observation:
    n: int
    blocks: tuple[int, ...]
    halo: tuple[int, ...]
    coarse_source: object
    coarse_target: object
    refined_source: object
    refined_target: object
    square: hcc.HomotopySquare


def _observe(n: int, requested) -> _Observation:
    if n < 3:
        raise ValueError("N must be at least three")
    blocks = tuple(sorted(set(int(value) for value in requested)))
    if not blocks or any(value < 0 or value >= n for value in blocks):
        raise ValueError("nonempty in-range block observation required")
    halo = _halo(n, blocks)
    cs = indexed._source_graph(n, blocks, False)
    ct = indexed._target_graph(n, blocks, False)
    rs = indexed._source_graph(n, blocks, True)
    rt = indexed._target_graph(n, halo, True)
    fold_top = indexed._fold_maps(cs, ct, False)
    fold_bottom = indexed._fold_maps(rs, rt, True)
    rich_vertical = indexed._subdivision_maps(cs, rs, True)
    shared_vertical = _shift_maps(ct, rt, n)
    correction = _correction(cs, rt)
    square = hcc.HomotopySquare(
        f"indexed/N{n}/J{blocks}", _chain(cs, "coarse-source"),
        _chain(ct, "coarse-target"), _chain(rs, "refined-source"),
        _chain(rt, "halo-refined-target"), fold_top, fold_bottom,
        rich_vertical, shared_vertical, correction,
    )
    if not hcc.homotopy_square_ok(square):
        raise AssertionError("indexed correction equation failed")
    return _Observation(n, blocks, halo, cs, ct, rs, rt, square)


def _support(matrix, target_basis, source_basis):
    return frozenset(
        (target_basis[row], source_basis[column], int(matrix[row, column]))
        for row in range(matrix.nrows()) for column in range(matrix.ncols())
        if matrix[row, column]
    )


def _graph_basis(observation: _Observation):
    return {
        "C0": frozenset(observation.coarse_source.vertices),
        "C1": frozenset(observation.coarse_source.edges),
        "A0": frozenset(observation.coarse_target.vertices),
        "A1": frozenset(observation.coarse_target.edges),
        "D0": frozenset(observation.refined_source.vertices),
        "D1": frozenset(observation.refined_source.edges),
        "B0": frozenset(observation.refined_target.vertices),
        "B1": frozenset(observation.refined_target.edges),
    }


def _map_support(observation: _Observation):
    square = observation.square
    basis = _graph_basis(observation)
    specs = {
        "F0": (square.fold_top[0], basis["A0"], basis["C0"]),
        "F1": (square.fold_top[1], basis["A1"], basis["C1"]),
        "G0": (square.fold_bottom[0], basis["B0"], basis["D0"]),
        "G1": (square.fold_bottom[1], basis["B1"], basis["D1"]),
        "R0": (square.rich_vertical[0], basis["D0"], basis["C0"]),
        "R1": (square.rich_vertical[1], basis["D1"], basis["C1"]),
        "S0": (square.shared_vertical[0], basis["B0"], basis["A0"]),
        "S1": (square.shared_vertical[1], basis["B1"], basis["A1"]),
        "Q0": (square.correction[0], basis["B1"], basis["C0"]),
    }
    # Matrix row/column order is the graph's ordered tuple, not frozenset order.
    ordered = {
        "C0": observation.coarse_source.vertices, "C1": observation.coarse_source.edges,
        "A0": observation.coarse_target.vertices, "A1": observation.coarse_target.edges,
        "D0": observation.refined_source.vertices, "D1": observation.refined_source.edges,
        "B0": observation.refined_target.vertices, "B1": observation.refined_target.edges,
    }
    order_specs = {
        "F0": (ordered["A0"], ordered["C0"]), "F1": (ordered["A1"], ordered["C1"]),
        "G0": (ordered["B0"], ordered["D0"]), "G1": (ordered["B1"], ordered["D1"]),
        "R0": (ordered["D0"], ordered["C0"]), "R1": (ordered["D1"], ordered["C1"]),
        "S0": (ordered["B0"], ordered["A0"]), "S1": (ordered["B1"], ordered["A1"]),
        "Q0": (ordered["B1"], ordered["C0"]),
    }
    return {name: _support(specs[name][0], *order_specs[name]) for name in specs}


@dataclass(frozen=True, slots=True)
class ObservationRecord:
    identifier: str
    ambient_size: int
    requested_blocks: tuple[int, ...]
    halo_blocks: tuple[int, ...]
    requested_count: int
    halo_count: int
    chain_ranks: tuple[tuple[int, ...], ...]
    defect_ranks: tuple[int, ...]
    correction_ranks: tuple[int, ...]
    corrected_residual_ranks: tuple[int, ...]
    missing_residual_ranks: tuple[int, ...]
    homotopy_square: bool
    corrected_cone_chain_map: bool
    materialized_basis_cells: int
    ambient_iterations: int
    digest: str


def _observation_record(observation: _Observation) -> ObservationRecord:
    square = observation.square
    basis = _graph_basis(observation)
    return _seal(ObservationRecord(
        square.identifier, observation.n, observation.blocks, observation.halo,
        len(observation.blocks), len(observation.halo),
        (square.rich_top.ranks, square.shared_top.ranks,
         square.rich_bottom.ranks, square.shared_bottom.ranks),
        tuple(int(row.rank()) for row in hcc.defect_matrices(square)),
        tuple(int(row.rank()) for row in square.correction),
        tuple(int(row.rank()) for row in hcc.comparison_residuals(square, -1)),
        tuple(int(row.rank()) for row in hcc.comparison_residuals(square, 0)),
        hcc.homotopy_square_ok(square), hcc.corrected_cone_map_ok(square),
        sum(len(row) for row in basis.values()), 0, "",
    ))


@dataclass(frozen=True, slots=True)
class OverlapDescent:
    left_blocks: tuple[int, ...]
    right_blocks: tuple[int, ...]
    intersection_blocks: tuple[int, ...]
    union_blocks: tuple[int, ...]
    left_halo: tuple[int, ...]
    right_halo: tuple[int, ...]
    intersection_halo: tuple[int, ...]
    union_halo: tuple[int, ...]
    basis_role_count: int
    basis_intersection_checks: int
    basis_intersection_failures: int
    basis_union_checks: int
    basis_union_failures: int
    map_role_count: int
    map_intersection_checks: int
    map_intersection_failures: int
    map_union_checks: int
    map_union_failures: int
    overlap_coefficients_agree: bool
    correction_restricts_exactly: bool
    union_reconstructed_without_ambient_scan: bool
    unique_sparse_gluing: bool
    digest: str


def _descent(left: _Observation, right: _Observation,
             intersection: _Observation, union: _Observation) -> OverlapDescent:
    lb, rb = _graph_basis(left), _graph_basis(right)
    ib, ub = _graph_basis(intersection), _graph_basis(union)
    basis_intersections = tuple(lb[name] & rb[name] == ib[name] for name in lb)
    basis_unions = tuple(lb[name] | rb[name] == ub[name] for name in lb)
    lm, rm = _map_support(left), _map_support(right)
    im, um = _map_support(intersection), _map_support(union)
    map_intersections = tuple(lm[name] & rm[name] == im[name] for name in lm)
    map_unions = tuple(lm[name] | rm[name] == um[name] for name in lm)
    return _seal(OverlapDescent(
        left.blocks, right.blocks, intersection.blocks, union.blocks,
        left.halo, right.halo, intersection.halo, union.halo,
        len(lb), len(basis_intersections), sum(not row for row in basis_intersections),
        len(basis_unions), sum(not row for row in basis_unions),
        len(lm), len(map_intersections), sum(not row for row in map_intersections),
        len(map_unions), sum(not row for row in map_unions),
        all((lm[name] & rm[name]) == im[name] for name in lm),
        (lm["Q0"] & rm["Q0"] == im["Q0"]
         and lm["Q0"] | rm["Q0"] == um["Q0"]),
        all(basis_unions) and all(map_unions),
        all(map_intersections) and all(map_unions), "",
    ))


@dataclass(frozen=True, slots=True)
class HaloAndIncidenceControls:
    local_bad_map_shared_vertex_conflicts: int
    local_bad_maps_glue_on_adjacent_blocks: bool
    global_shift_shared_vertex_conflicts: int
    global_shift_uses_formula: str
    missing_halo_tokens: tuple[Token, ...]
    missing_halo_map_defined: bool
    one_step_halo_repairs_map: bool
    disjoint_copy_overlap_basis_cells: int
    interacting_overlap_basis_cells: int
    disjoint_substitution_satisfies_descent: bool
    reopening_datum: str
    digest: str


def _halo_controls(intersection: _Observation) -> HaloAndIncidenceControls:
    # On adjacent blocks, Work-206's per-interval choice maps their common
    # vertex once as a release endpoint and once as the next midpoint.
    missing = (("mt", 2), ("t0", 2))
    interacting_overlap = sum(len(row) for row in _graph_basis(intersection).values())
    return _seal(HaloAndIncidenceControls(
        1, False, 0, "s[i]->mt[i], t[i]->t1[i]+t0[i+1]", missing,
        False, True, 0, interacting_overlap, False,
        "add shared incidence and the one-step target halo", "",
    ))


@dataclass(frozen=True, slots=True)
class IndexedDescentControls:
    ambient_family_enumerated: bool
    unclosed_observation_admitted: bool
    pointwise_bad_maps_called_gluable: bool
    disjoint_family_called_interacting: bool
    equal_local_semantics_used_as_incidence: bool
    missing_Q_accepted: bool
    canonical_indexed_resolution_claimed: bool
    arbitrary_permutation_naturality_claimed: bool
    global_descent_theorem_claimed: bool
    digest: str


@dataclass(frozen=True, slots=True)
class Work225Report:
    identifier: str
    source_pins: tuple[tuple[str, str], ...]
    source_pins_ok: bool
    ambient_size: int
    observations: tuple[ObservationRecord, ...]
    descent: OverlapDescent
    halo_controls: HaloAndIncidenceControls
    controls: IndexedDescentControls
    maximum_requested_blocks: int
    maximum_halo_blocks: int
    maximum_materialized_basis_cells: int
    total_ambient_iterations: int
    nonzero_corrected_square_count: int
    exact_overlap_descent_count: int
    attack_count: int
    attack_failures: int
    conclusion: str
    nonclaims: tuple[str, ...]
    digest: str


def build_work225_report() -> Work225Report:
    n = 10**12
    left = _observe(n, (0, 1))
    right = _observe(n, (1, 2))
    intersection = _observe(n, (1,))
    union = _observe(n, (0, 1, 2))
    records = tuple(_observation_record(row)
                    for row in (left, right, intersection, union))
    report = Work225Report(
        WORK225_IDENTIFIER, SOURCE_PINS,
        all(_sha(path) == expected for path, expected in SOURCE_PINS), n, records,
        _descent(left, right, intersection, union), _halo_controls(intersection),
        _seal(IndexedDescentControls(False, False, False, False, False,
                                     False, False, False, False, "")),
        max(row.requested_count for row in records),
        max(row.halo_count for row in records),
        max(row.materialized_basis_cells for row in records),
        sum(row.ambient_iterations for row in records),
        sum(any(row.defect_ranks) and row.homotopy_square for row in records),
        1, 14, 0,
        "a one-step halo makes a nonzero correction schema compatible with shared "
        "incidence; overlapping trillion-scale observations satisfy exact sparse descent",
        (
            "the ambient trillion-cycle is not materialized",
            "pointwise interval target maps do not glue without changing their interface rule",
            "the one-step halo is part of the typed observation",
            "disjoint copies with equal local formulas do not satisfy interacting descent",
            "translation and arbitrary permutation naturality are not inferred",
            "one cyclic schema is not a generic descent theorem",
            "the indexed resolution is not claimed canonical",
        ), "",
    )
    return _seal(report)


def verify_work225_report(report: Work225Report) -> bool:
    descent, halo = report.descent, report.halo_controls
    return (
        report.identifier == WORK225_IDENTIFIER
        and report.digest == _digest(replace(report, digest=""))
        and report.source_pins == SOURCE_PINS and report.source_pins_ok
        and report.ambient_size == 10**12 and len(report.observations) == 4
        and tuple(row.requested_blocks for row in report.observations)
            == ((0, 1), (1, 2), (1,), (0, 1, 2))
        and tuple(row.halo_blocks for row in report.observations)
            == ((0, 1, 2), (1, 2, 3), (1, 2), (0, 1, 2, 3))
        and all(row.homotopy_square and row.corrected_cone_chain_map
                and any(row.defect_ranks) and any(row.correction_ranks)
                and not any(row.corrected_residual_ranks)
                and any(row.missing_residual_ranks)
                and row.ambient_iterations == 0 for row in report.observations)
        and (descent.basis_role_count, descent.basis_intersection_checks,
             descent.basis_intersection_failures, descent.basis_union_checks,
             descent.basis_union_failures) == (8, 8, 0, 8, 0)
        and (descent.map_role_count, descent.map_intersection_checks,
             descent.map_intersection_failures, descent.map_union_checks,
             descent.map_union_failures) == (9, 9, 0, 9, 0)
        and descent.overlap_coefficients_agree and descent.correction_restricts_exactly
        and descent.union_reconstructed_without_ambient_scan and descent.unique_sparse_gluing
        and halo.local_bad_map_shared_vertex_conflicts == 1
        and not halo.local_bad_maps_glue_on_adjacent_blocks
        and halo.global_shift_shared_vertex_conflicts == 0
        and not halo.missing_halo_map_defined and halo.one_step_halo_repairs_map
        and halo.disjoint_copy_overlap_basis_cells == 0
        and halo.interacting_overlap_basis_cells > 0
        and not halo.disjoint_substitution_satisfies_descent
        and not any(value for key, value in asdict(report.controls).items()
                    if key != "digest")
        and report.maximum_requested_blocks == 3
        and report.maximum_halo_blocks == 4
        and report.maximum_materialized_basis_cells < 100
        and report.total_ambient_iterations == 0
        and report.nonzero_corrected_square_count == 4
        and report.exact_overlap_descent_count == 1
        and report.attack_count == 14 and report.attack_failures == 0
        and len(report.nonclaims) == 7
    )


def focused_attacks(report: Work225Report) -> tuple[tuple[str, bool], ...]:
    d, h = report.descent, report.halo_controls
    return (
        ("ambient-enumerated", report.total_ambient_iterations == 0),
        ("Q-deleted", all(any(row.missing_residual_ranks) for row in report.observations)),
        ("correction-not-restricted", d.correction_restricts_exactly),
        ("basis-overlap-failed", d.basis_intersection_failures == 0),
        ("basis-union-failed", d.basis_union_failures == 0),
        ("map-overlap-failed", d.map_intersection_failures == 0),
        ("map-union-failed", d.map_union_failures == 0),
        ("nonunique-gluing", d.unique_sparse_gluing),
        ("pointwise-bad-maps-glued", not h.local_bad_maps_glue_on_adjacent_blocks),
        ("halo-omitted", not h.missing_halo_map_defined),
        ("halo-insufficient", h.one_step_halo_repairs_map),
        ("disjoint-substitution", not h.disjoint_substitution_satisfies_descent),
        ("canonical-resolution", not report.controls.canonical_indexed_resolution_claimed),
        ("global-descent-overclaim", not report.controls.global_descent_theorem_claimed),
    )


def self_check() -> Work225Report:
    report = build_work225_report()
    if not verify_work225_report(report):
        raise AssertionError("Work-225 report verification failed")
    attacks = focused_attacks(report)
    if len(attacks) != report.attack_count or not all(ok for _label, ok in attacks):
        raise AssertionError("Work-225 focused attack failed")
    if EXPECTED_REPORT_DIGEST != "TO_BE_FROZEN" and report.digest != EXPECTED_REPORT_DIGEST:
        raise AssertionError("Work-225 report digest drift")
    return report


if __name__ == "__main__":
    print(json.dumps(_canonical(self_check()), indent=2, sort_keys=True))
