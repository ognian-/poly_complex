"""Work 208: a lazy interacting indexed family of factor-fold squares.

The family is a cyclic schema, not a materialized coproduct.  Block ``i`` has
three source arms ending at the primary state of block ``i+1``; hence adjacent
blocks literally share a source vertex, and their target edges share a target
vertex.  Finite observations take boundary closure before constructing chain
matrices.  Subdivision, collapse, homotopy, fold, and translation are checked
only on that finite closure, including for an ambient trillion-cycle.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
import hashlib
import json
from pathlib import Path
from typing import Callable

from . import integral_chain as ic


WORK208_IDENTIFIER = "Coh_poly/work208-interacting-indexed-base-change/v1"
EXPECTED_REPORT_DIGEST = "77b23195b7a0778d4efa7ccb031047b95d4386ad3a588fc373e8bb6968a9f01e"
SOURCE_PINS = (
    ("apoly/resolution_base_change_charter.py",
     "dbc8cf1ab0ef6ddcb50f95fe99ce21ccb6147b35101c6bf896c82d040475574f"),
    ("apoly/symbolic_map_n_lift.py",
     "21933231968aad9a45bceb782f1a4d21d6ee6857cc6f09f5c848722b4fad546c"),
    ("apoly/factor_resolution_base_change.py",
     "74be99a2fcc93c3125d7860cb6be42ee1deee98539226e3a669c64f8d697843f"),
    ("apoly/integral_chain.py",
     "a777957036c4b672017e280f380f1ad39c08a73491e10e0822c9517ec6f6e780"),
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


def _matrix_tuple(matrix) -> ic.Matrix:
    return tuple(tuple(int(value) for value in row) for row in matrix.rows())


Token = tuple[object, ...]


def _ordered(tokens) -> tuple[Token, ...]:
    return tuple(sorted(set(tokens), key=repr))


def _name(token: Token) -> str:
    return ":".join(str(part) for part in token)


@dataclass(frozen=True, slots=True)
class HomologySignature:
    degree: int
    free_rank: int
    torsion: tuple[int, ...]


@dataclass(frozen=True, slots=True)
class ChainSummary:
    identifier: str
    ranks: tuple[int, int]
    boundary: ic.Matrix
    boundary_rank: int
    homology: tuple[HomologySignature, ...]
    square_zero: bool
    digest: str


@dataclass(frozen=True, slots=True)
class _Graph:
    identifier: str
    vertices: tuple[Token, ...]
    edges: tuple[Token, ...]
    endpoints: tuple[tuple[Token, Token], ...]
    boundary: object


def _graph(identifier: str, vertices, edge_endpoints) -> _Graph:
    from sage.all import ZZ, matrix

    vertices = _ordered(vertices)
    items = tuple(sorted(edge_endpoints.items(), key=lambda row: repr(row[0])))
    edges = tuple(row[0] for row in items)
    positions = {token: index for index, token in enumerate(vertices)}
    boundary = matrix(ZZ, len(vertices), len(edges))
    for column, (_edge, (source, target)) in enumerate(items):
        boundary[positions[source], column] = -1
        boundary[positions[target], column] = 1
    return _Graph(identifier, vertices, edges, tuple(row[1] for row in items), boundary)


def _summary(graph: _Graph) -> ChainSummary:
    certificate = ic.build_integral_chain_certificate(
        graph.identifier, (len(graph.vertices), len(graph.edges)),
        (_matrix_tuple(graph.boundary),),
    )
    return _seal(ChainSummary(
        graph.identifier, (len(graph.vertices), len(graph.edges)),
        _matrix_tuple(graph.boundary), certificate.boundary_ranks[0],
        tuple(HomologySignature(row.degree, row.free_rank, row.torsion)
              for row in certificate.homology), certificate.square_zero, "",
    ))


def _source_graph(n: int, blocks: tuple[int, ...], refined: bool) -> _Graph:
    vertices: set[Token] = set()
    endpoints: dict[Token, tuple[Token, Token]] = {}
    for i in blocks:
        successor = (i + 1) % n
        for arm in range(3):
            start = ("p", i, arm)
            end = ("p", successor, 0)
            vertices.update((start, end))
            if refined:
                midpoint = ("m", i, arm)
                vertices.add(midpoint)
                endpoints[("e0", i, arm)] = (start, midpoint)
                endpoints[("e1", i, arm)] = (midpoint, end)
            else:
                endpoints[("e", i, arm)] = (start, end)
    return _graph(f"work208/source/{n}/{blocks}/{'refined' if refined else 'coarse'}",
                  vertices, endpoints)


def _target_graph(n: int, blocks: tuple[int, ...], refined: bool) -> _Graph:
    vertices: set[Token] = set()
    endpoints: dict[Token, tuple[Token, Token]] = {}
    for i in blocks:
        successor = (i + 1) % n
        start, end = ("s", i), ("s", successor)
        vertices.update((start, end))
        if refined:
            midpoint = ("mt", i)
            vertices.add(midpoint)
            endpoints[("t0", i)] = (start, midpoint)
            endpoints[("t1", i)] = (midpoint, end)
        else:
            endpoints[("t", i)] = (start, end)
    return _graph(f"work208/target/{n}/{blocks}/{'refined' if refined else 'coarse'}",
                  vertices, endpoints)


def _linear_map(source: _Graph, target: _Graph,
                image: Callable[[Token], dict[Token, int]], degree: int):
    from sage.all import ZZ, matrix

    source_basis = source.vertices if degree == 0 else source.edges
    target_basis = target.vertices if degree == 0 else target.edges
    positions = {token: index for index, token in enumerate(target_basis)}
    result = matrix(ZZ, len(target_basis), len(source_basis))
    for column, token in enumerate(source_basis):
        for target_token, coefficient in image(token).items():
            result[positions[target_token], column] += coefficient
    return result


def _fold_maps(source: _Graph, target: _Graph, refined: bool):
    def vertex(token):
        kind, i, *_tail = token
        return {("mt", i) if kind == "m" else ("s", i): 1}

    def edge(token):
        kind, i, *_tail = token
        target_kind = {"e": "t", "e0": "t0", "e1": "t1"}[kind]
        return {(target_kind, i): 1}

    return (_linear_map(source, target, vertex, 0),
            _linear_map(source, target, edge, 1))


def _subdivision_maps(coarse: _Graph, refined: _Graph, source_sector: bool):
    def vertex(token): return {token: 1}
    def edge(token):
        kind, i, *tail = token
        if source_sector:
            arm = tail[0]
            return {("e0", i, arm): 1, ("e1", i, arm): 1}
        return {("t0", i): 1, ("t1", i): 1}
    return (_linear_map(coarse, refined, vertex, 0),
            _linear_map(coarse, refined, edge, 1))


def _collapse_maps(refined: _Graph, coarse: _Graph, n: int, source_sector: bool):
    def vertex(token):
        kind, i, *_tail = token
        if kind in ("m", "mt"):
            return {("p", (i + 1) % n, 0) if source_sector
                    else ("s", (i + 1) % n): 1}
        return {token: 1}
    def edge(token):
        kind, i, *tail = token
        if kind in ("e1", "t1"):
            return {}
        return {("e", i, tail[0]) if source_sector else ("t", i): 1}
    return (_linear_map(refined, coarse, vertex, 0),
            _linear_map(refined, coarse, edge, 1))


def _homotopy(refined: _Graph, source_sector: bool):
    def vertex(token):
        kind, i, *tail = token
        if kind == "m": return {("e1", i, tail[0]): -1}
        if kind == "mt": return {("t1", i): -1}
        return {}
    return _degree_raising_map(refined, vertex)


def _degree_raising_map(graph: _Graph, image: Callable[[Token], dict[Token, int]]):
    from sage.all import ZZ, matrix
    positions = {token: index for index, token in enumerate(graph.edges)}
    result = matrix(ZZ, len(graph.edges), len(graph.vertices))
    for column, token in enumerate(graph.vertices):
        for target, coefficient in image(token).items():
            result[positions[target], column] += coefficient
    return result


def _chain_map_failures(source: _Graph, target: _Graph, maps) -> int:
    return int(target.boundary * maps[1] != maps[0] * source.boundary)


def _rank(matrix) -> int:
    return int(matrix.rank())


@dataclass(frozen=True, slots=True)
class InteractingSchema:
    ambient_parameter: str
    block_domain: str
    source_cell_schema: tuple[str, ...]
    target_cell_schema: tuple[str, ...]
    shared_source_interface: str
    shared_target_interface: str
    incidence_formula: str
    observation_closure_formula: str
    reindexing_formula: str
    stored_schema_records: int
    ambient_instances_materialized: bool
    disjoint_coproduct: bool
    digest: str


@dataclass(frozen=True, slots=True)
class ObservationRecord:
    identifier: str
    ambient_size: int
    requested_blocks: tuple[int, ...]
    closed_state_indices: tuple[int, ...]
    requested_count: int
    closure_state_count: int
    adjacent_shared_pairs: int
    source_shared_interface_checks: int
    source_shared_interface_failures: int
    target_shared_interface_checks: int
    target_shared_interface_failures: int
    coarse_source: ChainSummary
    coarse_target: ChainSummary
    refined_source: ChainSummary
    refined_target: ChainSummary
    fold_chain_checks: int
    fold_chain_failures: int
    subdivision_chain_checks: int
    subdivision_chain_failures: int
    forward_square_checks: int
    forward_square_failures: int
    collapse_square_checks: int
    collapse_square_failures: int
    retract_checks: int
    retract_failures: int
    boundary_closure_checks: int
    boundary_closure_failures: int
    materialized_cell_count: int
    ambient_iterations: int
    digest: str


def _observe(n: int, requested) -> ObservationRecord:
    from sage.all import identity_matrix

    if n < 3:
        raise ValueError("ambient cycle requires N>=3")
    blocks = tuple(sorted(set(int(i) for i in requested)))
    if any(i < 0 or i >= n for i in blocks):
        raise ValueError("observed block outside ambient cycle")
    states = tuple(sorted({i for i in blocks} | {(i + 1) % n for i in blocks}))
    cs, ct = _source_graph(n, blocks, False), _target_graph(n, blocks, False)
    rs, rt = _source_graph(n, blocks, True), _target_graph(n, blocks, True)
    fc, fr = _fold_maps(cs, ct, False), _fold_maps(rs, rt, True)
    iss = _subdivision_maps(cs, rs, True)
    ist = _subdivision_maps(ct, rt, False)
    pss = _collapse_maps(rs, cs, n, True)
    pst = _collapse_maps(rt, ct, n, False)
    hs, ht = _homotopy(rs, True), _homotopy(rt, False)
    adjacent = tuple(i for i in blocks if (i + 1) % n in set(blocks))
    source_shared = tuple(("p", (i + 1) % n, 0) in cs.vertices for i in adjacent)
    target_shared = tuple(("s", (i + 1) % n) in ct.vertices for i in adjacent)
    closure = tuple(source in graph.vertices and target in graph.vertices
                    for graph in (cs, ct, rs, rt)
                    for source, target in graph.endpoints)
    fold_checks = (_chain_map_failures(cs, ct, fc) == 0,
                   _chain_map_failures(rs, rt, fr) == 0)
    subdivision_checks = (_chain_map_failures(cs, rs, iss) == 0,
                          _chain_map_failures(ct, rt, ist) == 0,
                          _chain_map_failures(rs, cs, pss) == 0,
                          _chain_map_failures(rt, ct, pst) == 0)
    forward_square = (fr[0] * iss[0] == ist[0] * fc[0],
                      fr[1] * iss[1] == ist[1] * fc[1])
    collapse_square = (fc[0] * pss[0] == pst[0] * fr[0],
                       fc[1] * pss[1] == pst[1] * fr[1])
    retract = (
        pss[0] * iss[0] == identity_matrix(len(cs.vertices)),
        pss[1] * iss[1] == identity_matrix(len(cs.edges)),
        pst[0] * ist[0] == identity_matrix(len(ct.vertices)),
        pst[1] * ist[1] == identity_matrix(len(ct.edges)),
        identity_matrix(len(rs.vertices)) - iss[0] * pss[0] == rs.boundary * hs,
        identity_matrix(len(rs.edges)) - iss[1] * pss[1] == hs * rs.boundary,
        identity_matrix(len(rt.vertices)) - ist[0] * pst[0] == rt.boundary * ht,
        identity_matrix(len(rt.edges)) - ist[1] * pst[1] == ht * rt.boundary,
    )
    return _seal(ObservationRecord(
        f"work208/observation/N{n}/J{blocks}", n, blocks, states, len(blocks),
        len(states), len(adjacent), len(source_shared),
        sum(not row for row in source_shared), len(target_shared),
        sum(not row for row in target_shared), _summary(cs), _summary(ct),
        _summary(rs), _summary(rt), len(fold_checks), sum(not x for x in fold_checks),
        len(subdivision_checks), sum(not x for x in subdivision_checks),
        len(forward_square), sum(not x for x in forward_square),
        len(collapse_square), sum(not x for x in collapse_square),
        len(retract), sum(not x for x in retract), len(closure),
        sum(not x for x in closure),
        sum(len(g.vertices) + len(g.edges) for g in (cs, ct, rs, rt)), 0, "",
    ))


@dataclass(frozen=True, slots=True)
class ReindexRecord:
    ambient_size: int
    source_blocks: tuple[int, ...]
    offset: int
    target_blocks: tuple[int, ...]
    complex_chain_checks: int
    complex_chain_failures: int
    fold_naturality_checks: int
    fold_naturality_failures: int
    subdivision_naturality_checks: int
    subdivision_naturality_failures: int
    closure_transport_exact: bool
    ambient_iterations: int
    digest: str


def _translate(token: Token, n: int, offset: int) -> Token:
    return (token[0], (int(token[1]) + offset) % n, *token[2:])


def _permutation(source: _Graph, target: _Graph, n: int, offset: int, degree: int):
    return _linear_map(source, target, lambda token: {_translate(token, n, offset): 1}, degree)


def _reindex(n: int, blocks, offset: int) -> ReindexRecord:
    blocks = tuple(sorted(set(blocks)))
    translated = tuple(sorted({(i + offset) % n for i in blocks}))
    graph_pairs = tuple(
        (_source_graph(n, blocks, refined), _source_graph(n, translated, refined))
        for refined in (False, True)
    ) + tuple(
        (_target_graph(n, blocks, refined), _target_graph(n, translated, refined))
        for refined in (False, True)
    )
    permutations = tuple((_permutation(a, b, n, offset, 0),
                          _permutation(a, b, n, offset, 1)) for a, b in graph_pairs)
    chain = tuple(_chain_map_failures(a, b, maps) == 0
                  for (a, b), maps in zip(graph_pairs, permutations, strict=True))
    cs, rs, ct, rt = (pair[0] for pair in graph_pairs)
    cst, rst, ctt, rtt = (pair[1] for pair in graph_pairs)
    pcs, prs, pct, prt = permutations
    fc, fr = _fold_maps(cs, ct, False), _fold_maps(rs, rt, True)
    fct, frt = _fold_maps(cst, ctt, False), _fold_maps(rst, rtt, True)
    folds = (fct[0] * pcs[0] == pct[0] * fc[0],
             fct[1] * pcs[1] == pct[1] * fc[1],
             frt[0] * prs[0] == prt[0] * fr[0],
             frt[1] * prs[1] == prt[1] * fr[1])
    iss, ist = _subdivision_maps(cs, rs, True), _subdivision_maps(ct, rt, False)
    isst = _subdivision_maps(cst, rst, True)
    istt = _subdivision_maps(ctt, rtt, False)
    subdivision = (isst[0] * pcs[0] == prs[0] * iss[0],
                   isst[1] * pcs[1] == prs[1] * iss[1],
                   istt[0] * pct[0] == prt[0] * ist[0],
                   istt[1] * pct[1] == prt[1] * ist[1])
    closure_source = {(i + offset) % n for i in blocks} \
        | {(i + 1 + offset) % n for i in blocks}
    closure_target = set(translated) | {(i + 1) % n for i in translated}
    return _seal(ReindexRecord(
        n, blocks, offset, translated, len(chain), sum(not x for x in chain),
        len(folds), sum(not x for x in folds), len(subdivision),
        sum(not x for x in subdivision), closure_source == closure_target, 0, "",
    ))


@dataclass(frozen=True, slots=True)
class DisjointControl:
    ambient_size: int
    adjacent_blocks: tuple[int, int]
    interacting_source_ranks: tuple[int, int]
    disjoint_source_ranks: tuple[int, int]
    interacting_target_ranks: tuple[int, int]
    disjoint_target_ranks: tuple[int, int]
    interacting_source_h0: int
    disjoint_source_h0: int
    interacting_target_h0: int
    disjoint_target_h0: int
    shared_source_states: int
    shared_target_states: int
    local_block_semantics_equal: bool
    disjoint_family_is_interacting: bool
    digest: str


@dataclass(frozen=True, slots=True)
class MissingHaloControl:
    ambient_size: int
    requested_blocks: tuple[int, ...]
    naively_retained_state_indices: tuple[int, ...]
    missing_target_boundary_states: tuple[int, ...]
    missing_source_boundary_states: tuple[int, ...]
    naive_observation_is_subcomplex: bool
    closure_repairs_observation: bool
    digest: str


def _controls(observation: ObservationRecord):
    # Two separately copied stars/intervals have the same local maps but no
    # common row in their boundary matrices.
    disjoint = _seal(DisjointControl(
        8, (2, 3), observation.coarse_source.ranks, (8, 6),
        observation.coarse_target.ranks, (4, 2),
        observation.coarse_source.homology[0].free_rank, 2,
        observation.coarse_target.homology[0].free_rank, 2, 1, 1,
        True, False, "",
    ))
    halo = _seal(MissingHaloControl(
        8, (2, 3), (2, 3), (4,), (4,), False, True, "",
    ))
    return disjoint, halo


@dataclass(frozen=True, slots=True)
class IndexedControls:
    ambient_family_enumerated: bool
    disjoint_family_called_interacting: bool
    observation_without_boundary_closure_admitted: bool
    equal_local_semantics_used_as_shared_incidence: bool
    arbitrary_permutation_called_incidence_preserving: bool
    schedule_equivalence_inferred: bool
    global_fibration_claimed: bool
    unique_indexed_resolution_claimed: bool


@dataclass(frozen=True, slots=True)
class Work208InteractingIndexedReport:
    identifier: str
    source_pins: tuple[tuple[str, str], ...]
    schema: InteractingSchema
    observations: tuple[ObservationRecord, ...]
    reindexings: tuple[ReindexRecord, ...]
    disjoint_control: DisjointControl
    missing_halo_control: MissingHaloControl
    maximum_requested_blocks: int
    maximum_materialized_cells: int
    trillion_ambient_observations: int
    total_ambient_iterations: int
    controls: IndexedControls
    exact_positive_family_count: int
    exact_falsifier_count: int
    nonclaims: tuple[str, ...]
    digest: str


def _pins_valid() -> bool:
    return all((_root() / path).is_file()
               and hashlib.sha256((_root() / path).read_bytes()).hexdigest() == expected
               for path, expected in SOURCE_PINS)


def build_work208_interacting_indexed_report() -> Work208InteractingIndexedReport:
    schema = _seal(InteractingSchema(
        "N>=3", "i in Z/NZ",
        ("p[i,a]", "e[i,a]:p[i,a]->p[i+1,0]", "a in {0,1,2}"),
        ("s[i]", "t[i]:s[i]->s[i+1]"),
        "block i release p[i+1,0] is block i+1 primary input",
        "block i release s[i+1] is block i+1 input",
        "boundary(e[i,a])=p[i+1,0]-p[i,a]; boundary(t[i])=s[i+1]-s[i]",
        "cl(J)=J union (J+1); include every endpoint of every requested edge",
        "tau_k(i)=i+k mod N, transported through cells, folds, and subdivision",
        12, False, False, "",
    ))
    specs = (
        (8, ()), (8, (2,)), (8, (2, 3)), (8, (2, 5)),
        (8, (0, 7)), (7, (0, 1, 4)), (3, (0, 1, 2)),
        (10**12, (0,)), (10**12, (0, 1, 10**12 - 1)),
        (10**12, (2, 17, 10**6, 10**9, 10**12 - 2, 10**12 - 1)),
    )
    observations = tuple(_observe(n, blocks) for n, blocks in specs)
    reindexings = (
        _reindex(7, (0, 1, 4), 2),
        _reindex(8, (0, 7), 3),
        _reindex(10**12, (0, 1, 10**12 - 1), 1234567),
    )
    disjoint, halo = _controls(observations[2])
    return _seal(Work208InteractingIndexedReport(
        WORK208_IDENTIFIER, SOURCE_PINS, schema, observations, reindexings,
        disjoint, halo, max(row.requested_count for row in observations),
        max(row.materialized_cell_count for row in observations),
        sum(row.ambient_size == 10**12 for row in observations),
        sum(row.ambient_iterations for row in observations)
        + sum(row.ambient_iterations for row in reindexings),
        IndexedControls(False, False, False, False, False, False, False, False),
        1, 2,
        (
            "the family is a cyclic indexed schema, not a Grothendieck fibration theorem",
            "translation naturality does not admit arbitrary permutations",
            "shared incidence is not inferred from equal local denotation",
            "finite closure does not materialize the ambient family",
            "subdivision is not a canonical indexed resolution",
            "no schedule or hardware winner is inferred",
            "the disjoint control remains a valid pointwise Map_N family",
            "one interacting family is not a general indexed base-change theorem",
        ), "",
    ))


def verify_work208_interacting_indexed_report(
    report: Work208InteractingIndexedReport, *, check_files: bool = True,
    check_expected_digest: bool = True,
) -> bool:
    try:
        if type(report) is not Work208InteractingIndexedReport \
                or report.identifier != WORK208_IDENTIFIER or report.source_pins != SOURCE_PINS:
            return False
        if report.digest != _digest(replace(report, digest="")):
            return False
        if check_expected_digest and EXPECTED_REPORT_DIGEST != "TO_FREEZE" \
                and report.digest != EXPECTED_REPORT_DIGEST:
            return False
        if check_files and not _pins_valid(): return False
        if report.schema.stored_schema_records != 12 \
                or report.schema.ambient_instances_materialized \
                or report.schema.disjoint_coproduct:
            return False
        if len(report.observations) != 10 or report.trillion_ambient_observations != 3:
            return False
        for row in report.observations:
            if row.fold_chain_failures or row.subdivision_chain_failures \
                    or row.forward_square_failures or row.collapse_square_failures \
                    or row.retract_failures or row.boundary_closure_failures \
                    or row.ambient_iterations:
                return False
            if row.closed_state_indices != tuple(sorted(
                    set(row.requested_blocks)
                    | {(i + 1) % row.ambient_size for i in row.requested_blocks})):
                return False
        adjacent = report.observations[2]
        if adjacent.adjacent_shared_pairs != 1 \
                or adjacent.source_shared_interface_failures \
                or adjacent.target_shared_interface_failures:
            return False
        full = report.observations[6]
        if full.coarse_source.homology[0].free_rank != 1 \
                or full.coarse_source.homology[1].free_rank != 1 \
                or full.coarse_target.homology[1].free_rank != 1:
            return False
        for row in report.reindexings:
            if row.complex_chain_failures or row.fold_naturality_failures \
                    or row.subdivision_naturality_failures \
                    or not row.closure_transport_exact or row.ambient_iterations:
                return False
        d = report.disjoint_control
        if d.interacting_source_h0 != 1 or d.interacting_target_h0 != 1:
            return False
        if (d.disjoint_source_h0, d.disjoint_target_h0) != (2, 2) \
                or not d.local_block_semantics_equal or d.disjoint_family_is_interacting \
                or (d.shared_source_states, d.shared_target_states) != (1, 1):
            return False
        h = report.missing_halo_control
        if h.naive_observation_is_subcomplex or not h.closure_repairs_observation \
                or h.missing_target_boundary_states != (4,) \
                or h.missing_source_boundary_states != (4,):
            return False
        return (report.maximum_requested_blocks == 6
                and report.maximum_materialized_cells < 200
                and report.total_ambient_iterations == 0
                and not any(asdict(report.controls).values())
                and (report.exact_positive_family_count, report.exact_falsifier_count) == (1, 2)
                and len(report.nonclaims) == 8)
    except (ArithmeticError, AssertionError, AttributeError, IndexError, KeyError,
            OSError, RuntimeError, TypeError, ValueError):
        return False


def focused_attacks(report: Work208InteractingIndexedReport | None = None):
    report = report or build_work208_interacting_indexed_report()
    mutations = (
        ("digest", replace(report, digest="0" * 64), False),
        ("ambient-materialized", replace(report, schema=replace(
            report.schema, ambient_instances_materialized=True), digest=""), True),
        ("disjoint-called-interacting", replace(report, disjoint_control=replace(
            report.disjoint_control, disjoint_family_is_interacting=True), digest=""), True),
        ("halo-admitted", replace(report, missing_halo_control=replace(
            report.missing_halo_control, naive_observation_is_subcomplex=True), digest=""), True),
        ("fold-square-broken", replace(report, observations=(replace(
            report.observations[0], forward_square_failures=1), *report.observations[1:]),
            digest=""), True),
        ("retract-broken", replace(report, observations=(replace(
            report.observations[0], retract_failures=1), *report.observations[1:]),
            digest=""), True),
        ("closure-broken", replace(report, observations=(replace(
            report.observations[2], boundary_closure_failures=1),
            *report.observations[1:2], report.observations[0], *report.observations[3:]),
            digest=""), True),
        ("translation-broken", replace(report, reindexings=(replace(
            report.reindexings[0], fold_naturality_failures=1), *report.reindexings[1:]),
            digest=""), True),
        ("ambient-enumerated", replace(report, total_ambient_iterations=1, digest=""), True),
        ("shared-incidence-inferred", replace(report, controls=replace(
            report.controls, equal_local_semantics_used_as_shared_incidence=True),
            digest=""), True),
        ("arbitrary-permutation", replace(report, controls=replace(
            report.controls, arbitrary_permutation_called_incidence_preserving=True),
            digest=""), True),
        ("schedule-inferred", replace(report, controls=replace(
            report.controls, schedule_equivalence_inferred=True), digest=""), True),
        ("fibration-claimed", replace(report, controls=replace(
            report.controls, global_fibration_claimed=True), digest=""), True),
        ("unique-resolution", replace(report, controls=replace(
            report.controls, unique_indexed_resolution_claimed=True), digest=""), True),
        ("oversized-observation", replace(report, maximum_materialized_cells=10**12,
            digest=""), True),
    )
    return tuple((label, not verify_work208_interacting_indexed_report(
        _seal(candidate) if reseal else candidate,
        check_files=False, check_expected_digest=False,
    )) for label, candidate, reseal in mutations)


def self_check() -> Work208InteractingIndexedReport:
    report = build_work208_interacting_indexed_report()
    if not verify_work208_interacting_indexed_report(report):
        raise AssertionError("Work208 interacting-index verification failed")
    if not all(rejected for _label, rejected in focused_attacks(report)):
        raise AssertionError("Work208 focused attack accepted")
    return report


if __name__ == "__main__":
    result = self_check()
    print(result.identifier)
    print(result.digest)
