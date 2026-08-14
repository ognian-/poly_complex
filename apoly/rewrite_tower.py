"""Exact persistent towers of the bounded Work-44 rewrite fibers.

Work 44 constructed one finite occurrence-typed 2-complex in ``U_(4,3)``.
This module compares the three nested bounds

``U_(4,3) -> U_(5,3) -> U_(5,4)``

without identifying cells by enumeration ids or cellular boundaries.  A
vertex is keyed by its AC-canonical term, an edge by its source/target terms
and full redex occurrence, and a 2-cell by the unordered pair of outgoing
occurrence keys that defines its branching.

Join paths are presentation data.  When a bound grows, every old branching
cell is therefore copied with its old paths, expressed in the larger edge
basis.  Only new branchings receive newly selected joins.  This makes the
old complex a literal stable-key subcomplex and yields coordinate inclusion
chain maps over ``ZZ``.  Two policies are available for newly born cells:

``nearest``
    the Work-44 shortest deterministic common descendant;
``normal``
    the two branches are reduced to the unique normal object ``x``.

Both policies attach genuine parallel rewrite paths.  Comparing them is a
choice-of-join control, not an assertion that their individual disks are
identical.  No 3-cells are added here: persistent ``H_2`` classes are retained
as identities among relations, not silently filled.  Everything in this file
is relative to the three finite AC grammars, the ``x`` evaluation fiber, and
the four oriented rules of :mod:`apoly.polygraph`; it proves no unrestricted
termination, confluence, contractibility, coherence, or finite derivation
type theorem.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Literal, Sequence

import sympy as sp

from .polygraph import (
    X,
    Branching,
    EvaluationFiber,
    OccurrenceRedex,
    RewriteEdge,
    RewriteTwoCell,
    Term,
    apply_redex,
    branching_kind,
    build_branching_cells,
    build_x_fiber,
    chain_matrices,
    compose_path,
    directed_normal_section,
    enumerate_branchings,
    exact_eval,
    find_redexes,
    integral_homology,
)

Bound = tuple[int, int]
JoinPolicy = Literal["nearest", "normal"]
DEFAULT_BOUNDS: tuple[Bound, ...] = ((4, 3), (5, 3), (5, 4))
_JOIN_POLICIES = ("nearest", "normal")


def _validate_bound(bound, *, field: str = "bound") -> Bound:
    """Return one well-formed finite grammar bound, rejecting bool coercions."""
    if isinstance(bound, (str, bytes)):
        raise ValueError(f"{field} must be a pair of integers")
    try:
        values = tuple(bound)
    except TypeError as exc:
        raise ValueError(f"{field} must be a pair of integers") from exc
    if len(values) != 2 or any(type(value) is not int for value in values):
        raise ValueError(f"{field} must be a pair of integers")
    leaves, constructors = values
    if leaves < 1 or constructors < 0:
        raise ValueError(
            f"{field} requires max_leaves >= 1 and max_constructors >= 0"
        )
    return leaves, constructors


def _validate_policy(policy) -> JoinPolicy:
    if type(policy) is not str or policy not in _JOIN_POLICIES:
        raise ValueError(f"unknown join policy {policy!r}")
    return policy


def _validate_bool(value, *, field: str) -> bool:
    if type(value) is not bool:
        raise TypeError(f"{field} must be bool")
    return value


@dataclass(frozen=True)
class StableEdgeKey:
    """Enumeration-independent identity of one occurrence-typed rewrite."""

    source: Term
    target: Term
    rule: str
    node_path: tuple[int, ...]
    slot: int

    @property
    def occurrence_label(self) -> str:
        root = "root" if not self.node_path else ".".join(map(str, self.node_path))
        return f"{self.rule}@{root}[{self.slot}]"


@dataclass(frozen=True)
class StableCellKey:
    """Identity of a branching disk before any join path is chosen."""

    source: Term
    first: StableEdgeKey
    second: StableEdgeKey
    kind: str


def _stable_sort_key(value) -> str:
    return repr(value)


def stable_edge_key(fiber: EvaluationFiber, edge: RewriteEdge | int) -> StableEdgeKey:
    """Return the full occurrence key of ``edge`` in ``fiber``."""
    if not isinstance(fiber, EvaluationFiber):
        raise TypeError("fiber must be an EvaluationFiber")
    if type(edge) is int:
        if edge < 0 or edge >= len(fiber.edges):
            raise ValueError("edge id is outside this fiber")
        edge = fiber.edges[edge]
    elif not isinstance(edge, RewriteEdge):
        raise TypeError("edge must be a RewriteEdge or a nonnegative edge id")
    elif (edge.id < 0 or edge.id >= len(fiber.edges)
          or fiber.edges[edge.id] != edge):
        raise ValueError("edge does not belong to this fiber")
    return StableEdgeKey(
        source=fiber.vertices[edge.source],
        target=fiber.vertices[edge.target],
        rule=edge.redex.rule,
        node_path=tuple(edge.redex.node_path),
        slot=edge.redex.slot,
    )


def stable_exit_key(
    fiber: EvaluationFiber,
    exit_witness: tuple[int, OccurrenceRedex, Term],
) -> StableEdgeKey:
    """Key an exiting occurrence exactly as the edge it may later become."""
    if not isinstance(fiber, EvaluationFiber):
        raise TypeError("fiber must be an EvaluationFiber")
    if (type(exit_witness) is not tuple or len(exit_witness) != 3
            or exit_witness not in fiber.exits):
        raise ValueError("exit witness does not belong to this fiber")
    source, redex, target = exit_witness
    return StableEdgeKey(
        source=fiber.vertices[source],
        target=target,
        rule=redex.rule,
        node_path=tuple(redex.node_path),
        slot=redex.slot,
    )


def stable_cell_key(fiber: EvaluationFiber, cell: RewriteTwoCell) -> StableCellKey:
    """Key a disk by its two source occurrences, not its chosen boundary."""
    if not isinstance(fiber, EvaluationFiber):
        raise TypeError("fiber must be an EvaluationFiber")
    if not isinstance(cell, RewriteTwoCell):
        raise TypeError("cell must be a RewriteTwoCell")
    if (cell.branching.source < 0
            or cell.branching.source >= len(fiber.vertices)
            or cell.common_target < 0
            or cell.common_target >= len(fiber.vertices)):
        raise ValueError("cell endpoint is outside this fiber")
    first_key = stable_edge_key(fiber, cell.branching.first)
    second_key = stable_edge_key(fiber, cell.branching.second)
    first_edge = fiber.edges[cell.branching.first]
    second_edge = fiber.edges[cell.branching.second]
    if (cell.branching.first == cell.branching.second
            or first_edge.source != cell.branching.source
            or second_edge.source != cell.branching.source):
        raise ValueError("cell branching edges do not share its source")
    if cell.branching.kind != branching_kind(first_edge.redex, second_edge.redex):
        raise ValueError("cell branching kind does not match its occurrences")
    pair = sorted(
        (first_key, second_key),
        key=_stable_sort_key,
    )
    return StableCellKey(
        source=fiber.vertices[cell.branching.source],
        first=pair[0],
        second=pair[1],
        kind=cell.kind,
    )


def stable_path_key(
    fiber: EvaluationFiber, path: Sequence[int]
) -> tuple[StableEdgeKey, ...]:
    """Translate an edge-id path to stable occurrence keys."""
    if isinstance(path, (str, bytes)):
        raise TypeError("path must be a sequence of edge ids")
    return tuple(stable_edge_key(fiber, edge_id) for edge_id in path)


def stable_cell_witness(
    fiber: EvaluationFiber, cell: RewriteTwoCell,
) -> tuple:
    """Full ordered occurrence witness for a chosen branching disk.

    Unlike :func:`stable_cell_key`, this includes both selected paths and their
    common target.  It is used to certify *literal* persistence of a chosen
    disk, not merely equality of its branching key or cellular boundary.
    """
    key = stable_cell_key(fiber, cell)
    if (not cell.left or cell.left[0] != cell.branching.first
            or not cell.right or cell.right[0] != cell.branching.second):
        raise ValueError("cell paths do not begin with their branching occurrences")
    left = stable_path_key(fiber, cell.left)
    right = stable_path_key(fiber, cell.right)
    if compose_path(fiber, cell.branching.source, cell.left) != cell.common_target:
        raise ValueError("cell left path does not reach its common target")
    if compose_path(fiber, cell.branching.source, cell.right) != cell.common_target:
        raise ValueError("cell right path does not reach its common target")
    return (
        key,
        stable_edge_key(fiber, cell.branching.first),
        stable_edge_key(fiber, cell.branching.second),
        left,
        right,
        fiber.vertices[cell.common_target],
    )


def stable_boundary_key(
    fiber: EvaluationFiber, cell: RewriteTwoCell
) -> tuple[tuple[int, StableEdgeKey], ...]:
    """Return the signed stable-edge boundary of a chosen disk."""
    stable_cell_key(fiber, cell)
    answer: list[tuple[int, StableEdgeKey]] = []
    for signed in cell.boundary:
        answer.append((1 if signed > 0 else -1,
                       stable_edge_key(fiber, abs(signed) - 1)))
    return tuple(answer)


def rebuild_fiber_in_vertex_order(
    fiber: EvaluationFiber,
    vertex_order: Sequence[Term],
) -> EvaluationFiber:
    """Re-enumerate an induced fiber in an explicitly supplied vertex order.

    This is an independent numbering control.  It re-scans every redex rather
    than transporting old numeric edge ids.  Stable vertex, edge, exit, and
    branching keys must be unchanged even though almost all ids change.
    """
    if not isinstance(fiber, EvaluationFiber):
        raise TypeError("fiber must be an EvaluationFiber")
    if isinstance(vertex_order, (str, bytes)):
        raise ValueError("vertex_order must be a sequence of fiber terms")
    vertices = tuple(vertex_order)
    try:
        distinct = set(vertices)
    except TypeError as exc:
        raise ValueError("vertex_order contains a malformed term") from exc
    if len(vertices) != len(distinct) or distinct != set(fiber.vertices):
        raise ValueError("vertex_order must contain every fiber term exactly once")
    index = {term: position for position, term in enumerate(vertices)}
    edges: list[RewriteEdge] = []
    exits: list[tuple[int, OccurrenceRedex, Term]] = []
    for source, term in enumerate(vertices):
        for redex in find_redexes(term):
            target = apply_redex(term, redex)
            if sp.expand(exact_eval(target) - fiber.target) != 0:
                raise AssertionError("re-enumeration found an unsound rewrite")
            if target in index:
                edges.append(RewriteEdge(len(edges), source, index[target], redex))
            else:
                exits.append((source, redex, target))
    return EvaluationFiber(
        max_leaves=fiber.max_leaves,
        max_constructors=fiber.max_constructors,
        target=fiber.target,
        universe=tuple(reversed(fiber.universe)),
        vertices=vertices,
        edges=tuple(edges),
        exits=tuple(exits),
    )


def _normal_join_cells(
    fiber: EvaluationFiber,
) -> tuple[tuple[RewriteTwoCell, ...], tuple[Branching, ...]]:
    """Join every branching at ``x`` by deterministic directed reductions."""
    normal = fiber.vertex_index[X]
    section = directed_normal_section(fiber, normal)
    cells: list[RewriteTwoCell] = []
    for branching in enumerate_branchings(fiber):
        first = fiber.edges[branching.first]
        second = fiber.edges[branching.second]
        left = (first.id,) + section[first.target]
        right = (second.id,) + section[second.target]
        if compose_path(fiber, branching.source, left) != normal:
            raise AssertionError("normal-join left path is not composable")
        if compose_path(fiber, branching.source, right) != normal:
            raise AssertionError("normal-join right path is not composable")
        cells.append(RewriteTwoCell(
            id=len(cells),
            branching=branching,
            left=left,
            right=right,
            common_target=normal,
        ))
    return tuple(cells), ()


def build_policy_cells(
    fiber: EvaluationFiber, policy: JoinPolicy
) -> tuple[tuple[RewriteTwoCell, ...], tuple[Branching, ...]]:
    """Build all genuine branching disks using one declared join policy."""
    if not isinstance(fiber, EvaluationFiber):
        raise TypeError("fiber must be an EvaluationFiber")
    policy = _validate_policy(policy)
    if policy == "nearest":
        return build_branching_cells(fiber)
    if policy == "normal":
        return _normal_join_cells(fiber)
    raise ValueError(f"unknown join policy {policy!r}")


@dataclass
class RewriteTowerStage:
    """One exact finite 2-complex in the persistent tower."""

    bound: Bound
    join_policy: JoinPolicy
    fiber: EvaluationFiber
    cells: tuple[RewriteTwoCell, ...]
    inherited_cells: int
    new_cells: int
    homology: dict
    d1: object
    d2: object
    h2_basis_matrix: object | None
    edge_index: dict[StableEdgeKey, int] = field(init=False, repr=False)
    cell_keys: tuple[StableCellKey, ...] = field(init=False)
    cell_index: dict[StableCellKey, int] = field(init=False, repr=False)

    def __post_init__(self) -> None:
        self.edge_index = {
            stable_edge_key(self.fiber, edge): edge.id for edge in self.fiber.edges
        }
        if len(self.edge_index) != len(self.fiber.edges):
            raise AssertionError("stable occurrence edge keys are not unique")
        self.cell_keys = tuple(stable_cell_key(self.fiber, cell)
                               for cell in self.cells)
        self.cell_index = {key: index for index, key in enumerate(self.cell_keys)}
        if len(self.cell_index) != len(self.cells):
            raise AssertionError("stable branching cell keys are not unique")


def _copy_cell_to_larger(
    parent: RewriteTowerStage,
    parent_cell: RewriteTwoCell,
    child_fiber: EvaluationFiber,
    child_edge_index: dict[StableEdgeKey, int],
    new_id: int,
) -> RewriteTwoCell:
    """Copy one old disk literally into the larger occurrence basis."""
    source_term = parent.fiber.vertices[parent_cell.branching.source]
    common_term = parent.fiber.vertices[parent_cell.common_target]
    first = child_edge_index[stable_edge_key(
        parent.fiber, parent_cell.branching.first
    )]
    second = child_edge_index[stable_edge_key(
        parent.fiber, parent_cell.branching.second
    )]
    left = tuple(child_edge_index[key]
                 for key in stable_path_key(parent.fiber, parent_cell.left))
    right = tuple(child_edge_index[key]
                  for key in stable_path_key(parent.fiber, parent_cell.right))
    branching = Branching(
        source=child_fiber.vertex_index[source_term],
        first=first,
        second=second,
        kind=parent_cell.kind,
    )
    common_target = child_fiber.vertex_index[common_term]
    if compose_path(child_fiber, branching.source, left) != common_target:
        raise AssertionError("inherited left path is not composable")
    if compose_path(child_fiber, branching.source, right) != common_target:
        raise AssertionError("inherited right path is not composable")
    return RewriteTwoCell(new_id, branching, left, right, common_target)


def _renumber_cell(cell: RewriteTwoCell, new_id: int) -> RewriteTwoCell:
    return RewriteTwoCell(
        id=new_id,
        branching=cell.branching,
        left=cell.left,
        right=cell.right,
        common_target=cell.common_target,
    )


def build_tower_stage(
    bound: Bound,
    policy: JoinPolicy,
    parent: RewriteTowerStage | None = None,
    *,
    retain_h2_basis: bool = True,
) -> RewriteTowerStage:
    """Build one stage, retaining all parent disks with their chosen paths."""
    bound = _validate_bound(bound)
    policy = _validate_policy(policy)
    retain_h2_basis = _validate_bool(retain_h2_basis, field="retain_h2_basis")
    if parent is not None:
        if not isinstance(parent, RewriteTowerStage):
            raise TypeError("parent must be a RewriteTowerStage or None")
        if parent.join_policy != policy:
            raise ValueError("parent and child stages must use the same join policy")
        if (parent.bound[0] > bound[0] or parent.bound[1] > bound[1]):
            raise ValueError("parent bound must be coordinatewise contained")
    fiber = build_x_fiber(*bound)
    candidates, unresolved = build_policy_cells(fiber, policy)
    if unresolved:
        raise ValueError(f"{len(unresolved)} branchings have no declared join")
    candidate_by_key = {
        stable_cell_key(fiber, cell): cell for cell in candidates
    }
    child_edge_index = {
        stable_edge_key(fiber, edge): edge.id for edge in fiber.edges
    }
    parent_by_key: dict[StableCellKey, RewriteTwoCell] = {}
    if parent is not None:
        parent_by_key = {
            stable_cell_key(parent.fiber, cell): cell for cell in parent.cells
        }
        if not set(parent_by_key) <= set(candidate_by_key):
            raise AssertionError("a parent occurrence branching disappeared")

    cells: list[RewriteTwoCell] = []
    inherited = 0
    for candidate in candidates:
        key = stable_cell_key(fiber, candidate)
        if key in parent_by_key:
            cell = _copy_cell_to_larger(
                parent, parent_by_key[key], fiber, child_edge_index, len(cells)
            )
            inherited += 1
        else:
            cell = _renumber_cell(candidate, len(cells))
        cells.append(cell)

    d1, d2 = chain_matrices(fiber, cells)
    if d1 * d2 != 0:
        raise AssertionError("tower-stage cellular boundary does not square to zero")
    homology = integral_homology(fiber, cells)
    h2_basis = d2.right_kernel_matrix() if retain_h2_basis else None
    if (h2_basis is not None
            and h2_basis.nrows() != homology["H2_free_rank"]):
        raise AssertionError("integral H2 basis rank mismatch")
    return RewriteTowerStage(
        bound=bound,
        join_policy=policy,
        fiber=fiber,
        cells=tuple(cells),
        inherited_cells=inherited,
        new_cells=len(cells) - inherited,
        homology=homology,
        d1=d1,
        d2=d2,
        h2_basis_matrix=h2_basis,
    )


@dataclass
class TowerComparison:
    """Integral cellular and induced-homology map between two stages."""

    source_bound: Bound
    target_bound: Bound
    vertex_map: tuple[int, ...]
    edge_map: tuple[int, ...]
    cell_map: tuple[int, ...]
    f0: object
    f1: object
    f2: object
    h0_map: object
    h1_map: object
    h2_map: object
    h2_rank: int
    h2_smith_diagonal: tuple[int, ...]
    h2_cokernel_free_rank: int
    h2_cokernel_torsion: tuple[int, ...]
    h2_injective: bool
    h2_primitive: bool
    became_internal: tuple[StableEdgeKey, ...]
    remained_exits: tuple[StableEdgeKey, ...]
    chain_map_ok: bool


def _coordinate_inclusion_matrix(target_size: int, image: Sequence[int]):
    from sage.all import ZZ, matrix

    result = matrix(ZZ, target_size, len(image))
    for source, target in enumerate(image):
        result[target, source] = 1
    return result


def compare_tower_stages(
    source: RewriteTowerStage,
    target: RewriteTowerStage,
) -> TowerComparison:
    """Construct and verify the exact stable-key inclusion chain map."""
    if not isinstance(source, RewriteTowerStage) or not isinstance(
            target, RewriteTowerStage):
        raise TypeError("tower comparison requires two RewriteTowerStage objects")
    if (source.bound[0] > target.bound[0]
            or source.bound[1] > target.bound[1]):
        raise ValueError("tower comparison requires nested bounds")
    if source.join_policy != target.join_policy:
        raise ValueError("literal tower comparison requires one join policy")
    if not set(source.fiber.vertices) <= set(target.fiber.vertices):
        raise ValueError("source vertices are not contained in the target stage")
    if not set(source.edge_index) <= set(target.edge_index):
        raise ValueError("source occurrence edges are not contained in the target stage")
    if not set(source.cell_keys) <= set(target.cell_keys):
        raise ValueError("source branching cells are not contained in the target stage")
    vertex_map = tuple(target.fiber.vertex_index[term]
                       for term in source.fiber.vertices)
    edge_map = tuple(target.edge_index[stable_edge_key(source.fiber, edge)]
                     for edge in source.fiber.edges)
    cell_map = tuple(target.cell_index[key] for key in source.cell_keys)
    for source_cell, target_cell in enumerate(cell_map):
        if stable_cell_witness(source.fiber, source.cells[source_cell]) != (
                stable_cell_witness(target.fiber, target.cells[target_cell])):
            raise AssertionError(
                "a retained branching disk changed its ordered occurrence paths"
            )
    f0 = _coordinate_inclusion_matrix(len(target.fiber.vertices), vertex_map)
    f1 = _coordinate_inclusion_matrix(len(target.fiber.edges), edge_map)
    f2 = _coordinate_inclusion_matrix(len(target.cells), cell_map)
    chain_map_ok = (
        target.d1 * f1 == f0 * source.d1
        and target.d2 * f2 == f1 * source.d2
    )
    if not chain_map_ok:
        raise AssertionError("stable-key inclusions are not a cellular chain map")

    from sage.all import ZZ, matrix

    source_h2_rank = source.homology["H2_free_rank"]
    target_h2_rank = target.homology["H2_free_rank"]
    h2_map = None
    if source.h2_basis_matrix is not None:
        # Columns are explicit image cycles in the target *cell basis*.  No
        # target-kernel basis is needed to make this an integral map: H2 is the
        # literal kernel of d2 because this Work-49 complex has no C3.
        h2_map = f2 * source.h2_basis_matrix.transpose()
        if target.d2 * h2_map != 0:
            raise AssertionError("a mapped H2 representative left the target kernel")

    # The restriction ker(d2_source) -> ker(d2_target) is injective because
    # f2 and f1 are coordinate inclusions and d2_target*f2=f1*d2_source.
    # It is primitive as well: if A is the old coordinate direct summand in
    # C2(target), then ker(d2_target) intersect A is exactly f2(ker d2_source).
    # Hence the quotient embeds in the free group C2(target)/A and has no
    # torsion.  This proves the Smith factors are all one without performing a
    # prohibitively redundant target-kernel basis conversion.
    if len(set(cell_map)) != len(cell_map):
        raise AssertionError("cell inclusion is not injective")
    if len(set(edge_map)) != len(edge_map):
        raise AssertionError("edge inclusion is not injective")
    if len(set(vertex_map)) != len(vertex_map):
        raise AssertionError("vertex inclusion is not injective")
    if target_h2_rank < source_h2_rank:
        raise AssertionError("target H2 rank is smaller than an injected source")
    h2_rank = source_h2_rank
    diagonal = (1,) * source_h2_rank
    torsion: tuple[int, ...] = ()
    injective = True
    primitive = True

    if (source.homology["H0_free_rank"] != 1
            or target.homology["H0_free_rank"] != 1):
        raise AssertionError("declared tower expected connected stages")
    if (source.homology["H1_free_rank"] != 0
            or target.homology["H1_free_rank"] != 0
            or source.homology["H1_torsion"]
            or target.homology["H1_torsion"]):
        raise AssertionError("declared tower expected zero integral H1")
    h0_map = matrix(ZZ, 1, 1, [1])
    h1_map = matrix(ZZ, 0, 0)

    target_edges = set(target.edge_index)
    target_exits = {stable_exit_key(target.fiber, witness)
                    for witness in target.fiber.exits}
    source_exits = tuple(stable_exit_key(source.fiber, witness)
                         for witness in source.fiber.exits)
    if len(set(source_exits)) != len(source_exits):
        raise AssertionError("source exit occurrence keys are not unique")
    if len(target_exits) != len(target.fiber.exits):
        raise AssertionError("target exit occurrence keys are not unique")
    became_internal = tuple(key for key in source_exits if key in target_edges)
    remained_exits = tuple(key for key in source_exits if key in target_exits)
    if set(source_exits) != set(became_internal) | set(remained_exits):
        raise AssertionError("an old exit was not classified at the larger bound")
    if set(became_internal) & set(remained_exits):
        raise AssertionError("an exit cannot be both internal and external")

    return TowerComparison(
        source_bound=source.bound,
        target_bound=target.bound,
        vertex_map=vertex_map,
        edge_map=edge_map,
        cell_map=cell_map,
        f0=f0,
        f1=f1,
        f2=f2,
        h0_map=h0_map,
        h1_map=h1_map,
        h2_map=h2_map,
        h2_rank=h2_rank,
        h2_smith_diagonal=diagonal,
        h2_cokernel_free_rank=target_h2_rank - h2_rank,
        h2_cokernel_torsion=torsion,
        h2_injective=injective,
        h2_primitive=primitive,
        became_internal=became_internal,
        remained_exits=remained_exits,
        chain_map_ok=True,
    )


@dataclass
class RewriteTower:
    """The three-stage exact persistence object for one join policy."""

    bounds: tuple[Bound, ...]
    join_policy: JoinPolicy
    stages: tuple[RewriteTowerStage, ...]
    comparisons: tuple[TowerComparison, ...]
    composite: TowerComparison
    functorial_chain_maps: bool
    functorial_h2_map: bool


def build_rewrite_tower(
    bounds: Sequence[Bound] = DEFAULT_BOUNDS,
    join_policy: JoinPolicy = "nearest",
    *,
    retain_h2_representatives: bool = True,
) -> RewriteTower:
    """Build the exact nested rewrite tower and all integral comparison maps."""
    if isinstance(bounds, (str, bytes)):
        raise ValueError("bounds must be a three-stage sequence")
    try:
        frozen_bounds = tuple(
            _validate_bound(bound, field=f"bounds[{index}]")
            for index, bound in enumerate(bounds)
        )
    except TypeError as exc:
        raise ValueError("bounds must be a three-stage sequence") from exc
    if len(frozen_bounds) != 3:
        raise ValueError("Work 49 declares exactly three tower bounds")
    join_policy = _validate_policy(join_policy)
    retain_h2_representatives = _validate_bool(
        retain_h2_representatives, field="retain_h2_representatives"
    )
    for left, right in zip(frozen_bounds, frozen_bounds[1:]):
        if left[0] > right[0] or left[1] > right[1]:
            raise ValueError("rewrite tower bounds must be coordinatewise nested")
    stages: list[RewriteTowerStage] = []
    parent = None
    for index, bound in enumerate(frozen_bounds):
        stage = build_tower_stage(
            bound,
            join_policy,
            parent,
            retain_h2_basis=retain_h2_representatives and index < 2,
        )
        stages.append(stage)
        parent = stage
    comparisons = tuple(
        compare_tower_stages(stages[index], stages[index + 1])
        for index in range(2)
    )
    composite = compare_tower_stages(stages[0], stages[2])
    functorial_chain = (
        comparisons[1].f0 * comparisons[0].f0 == composite.f0
        and comparisons[1].f1 * comparisons[0].f1 == composite.f1
        and comparisons[1].f2 * comparisons[0].f2 == composite.f2
    )
    if comparisons[0].h2_map is None or composite.h2_map is None:
        functorial_h2 = True
    else:
        functorial_h2 = (
            comparisons[1].f2 * comparisons[0].h2_map == composite.h2_map
        )
    if not functorial_chain or not functorial_h2:
        raise AssertionError("the three-stage comparison maps are not functorial")
    return RewriteTower(
        bounds=frozen_bounds,
        join_policy=join_policy,
        stages=tuple(stages),
        comparisons=comparisons,
        composite=composite,
        functorial_chain_maps=True,
        functorial_h2_map=True,
    )


def persistence_summary(tower: RewriteTower) -> dict:
    """Return the exact integral module and derived field-barcode summary."""
    if not isinstance(tower, RewriteTower):
        raise TypeError("tower must be a RewriteTower")
    h1 = tuple(stage.homology["H1_free_rank"] for stage in tower.stages)
    h2 = tuple(stage.homology["H2_free_rank"] for stage in tower.stages)
    first, second = tower.comparisons
    if not (first.h2_injective and second.h2_injective):
        raise ValueError("field barcode helper requires injective H2 maps")
    births = (h2[0], h2[1] - first.h2_rank, h2[2] - second.h2_rank)
    labels = tuple(f"U_({leaves},{constructors})" for leaves, constructors in tower.bounds)
    if tower.stages[0].h2_basis_matrix is None:
        raise ValueError("this tower was built without retained H2 representatives")
    return {
        "bounds": tower.bounds,
        "labels": labels,
        "H1_free_ranks": h1,
        "H2_free_ranks": h2,
        "H2_map_ranks": (first.h2_rank, second.h2_rank),
        "H2_smith_diagonals": (
            first.h2_smith_diagonal, second.h2_smith_diagonal
        ),
        "H2_cokernel_free_ranks": (
            first.h2_cokernel_free_rank, second.h2_cokernel_free_rank
        ),
        "H2_cokernel_torsion": (
            first.h2_cokernel_torsion, second.h2_cokernel_torsion
        ),
        "H2_births": births,
        "C3_cell_counts": (0,) * len(tower.stages),
        "H2_deaths_by_3cells": 0,
        # Every map is injective, so every class born at a stage remains
        # through the final declared stage.  These intervals are over any
        # field; the integral maps and Smith factors above are the primary data.
        "H2_field_intervals": tuple(
            (labels[index], labels[-1], multiplicity)
            for index, multiplicity in enumerate(births) if multiplicity
        ),
        "old_H2_representatives": tower.stages[0].h2_basis_matrix,
        "old_H2_first_images": first.h2_map,
        "old_H2_final_images": tower.composite.h2_map,
    }


def endpoint_dedup_counts(stage: RewriteTowerStage) -> dict:
    """Counts for endpoint-only and boundary-deduplicated negative controls."""
    if not isinstance(stage, RewriteTowerStage):
        raise TypeError("stage must be a RewriteTowerStage")
    endpoint_edges = {
        (stage.fiber.vertices[edge.source], stage.fiber.vertices[edge.target])
        for edge in stage.fiber.edges
    }
    endpoint_cells = set()
    for cell in stage.cells:
        first = stage.fiber.edges[cell.branching.first]
        second = stage.fiber.edges[cell.branching.second]
        targets = tuple(sorted(
            (stage.fiber.vertices[first.target], stage.fiber.vertices[second.target]),
            key=_stable_sort_key,
        ))
        endpoint_cells.add((
            stage.fiber.vertices[cell.branching.source],
            targets,
            stage.fiber.vertices[cell.common_target],
        ))
    columns = []
    for column in range(stage.d2.ncols()):
        values = tuple(int(value) for value in stage.d2.column(column))
        negative = tuple(-value for value in values)
        columns.append(min(values, negative))
    return {
        "faithful_edges": len(stage.fiber.edges),
        "endpoint_edges": len(endpoint_edges),
        "faithful_cells": len(stage.cells),
        "endpoint_cells": len(endpoint_cells),
        "boundary_classes": len(set(columns)),
    }


def policy_comparison(
    first: RewriteTower, second: RewriteTower
) -> tuple[dict, ...]:
    """Compare two valid join choices by stable branching identity."""
    if not isinstance(first, RewriteTower) or not isinstance(second, RewriteTower):
        raise TypeError("join-policy comparison requires two RewriteTower objects")
    if first.bounds != second.bounds:
        raise ValueError("join-policy comparison requires identical bounds")
    rows: list[dict] = []
    for left, right in zip(first.stages, second.stages):
        if set(left.cell_keys) != set(right.cell_keys):
            raise AssertionError("join policies changed branching identity")
        left_by_key = {key: left.cells[index]
                       for index, key in enumerate(left.cell_keys)}
        right_by_key = {key: right.cells[index]
                        for index, key in enumerate(right.cell_keys)}
        differing = sum(
            stable_boundary_key(left.fiber, left_by_key[key])
            != stable_boundary_key(right.fiber, right_by_key[key])
            for key in left_by_key
        )
        rows.append({
            "bound": left.bound,
            "cells": len(left.cells),
            "different_chosen_boundaries": differing,
            "first_H1": left.homology["H1_free_rank"],
            "second_H1": right.homology["H1_free_rank"],
            "first_H2": left.homology["H2_free_rank"],
            "second_H2": right.homology["H2_free_rank"],
        })
    return tuple(rows)


__all__ = [
    "Bound", "JoinPolicy", "DEFAULT_BOUNDS", "StableEdgeKey", "StableCellKey",
    "stable_edge_key", "stable_exit_key", "stable_cell_key", "stable_path_key",
    "stable_boundary_key", "stable_cell_witness", "rebuild_fiber_in_vertex_order",
    "build_policy_cells",
    "RewriteTowerStage", "TowerComparison", "RewriteTower", "build_tower_stage",
    "compare_tower_stages", "build_rewrite_tower", "persistence_summary",
    "endpoint_dedup_counts", "policy_comparison",
]
