"""Replayable natural 3-cells for the bounded Work-49 rewrite tower.

This module adds one deliberately finite layer above
:mod:`apoly.rewrite_tower`.  A normal section chooses a directed path from
every object of a Work-49 ``x`` fiber to ``x``.  For an edge ``e : a -> b``
the module constructs a 2-dimensional filler of

``e ; eta_b  ==>  eta_a``

recursively from the *actual branching disk* between ``e`` and the first edge
of ``eta_a``.  No cellular kernel vector is accepted as a substitute.  If
``H : C1 -> C2`` is the resulting integral van Kampen shadow, comparison
around every genuine 2-cell gives

``P = I - H d2 : C2 -> C2``.

The construction verifies ``d2 P = 0`` and ``P^2 = P``.  In fact ``P`` is an
integral projection onto ``ker(d2)``.  All comparison spheres are retained as
occurrence-level candidates.  Degenerate zero comparisons are not attached
as free 3-generators; the nonzero candidates form a private-coordinate basis
of ``ker(d2)`` in the three declared finite stages.

Normal paths, edge fillers, and spheres are expressed with Work-49 stable
occurrence keys.  A parent section may be copied literally into a larger
stage, making the construction cellular over the bounded tower.  The code is
only about the named finite fibers and their chosen genuine branching disks.
It proves no global normalization, coherent completion, or finite derivation
type theorem.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Literal, Sequence

from .polygraph import (
    X,
    Term,
    compose_path,
    directed_topological_order,
    term_bidegree,
)
from .rewrite_tower import (
    RewriteTower,
    RewriteTowerStage,
    StableCellKey,
    StableEdgeKey,
    TowerComparison,
    stable_cell_key,
    stable_cell_witness,
    stable_edge_key,
    stable_path_key,
)


SectionChoice = Literal["lex-first", "lex-last"]
CellChain = tuple[tuple[StableCellKey, int], ...]
_SECTION_CHOICES = ("lex-first", "lex-last")


def _stable_order(value) -> str:
    return repr(value)


def _validate_choice(choice) -> SectionChoice:
    if type(choice) is not str or choice not in _SECTION_CHOICES:
        raise ValueError(f"unknown normal-section choice {choice!r}")
    return choice


def _validate_stage(stage: RewriteTowerStage) -> None:
    if not isinstance(stage, RewriteTowerStage):
        raise TypeError("stage must be a RewriteTowerStage")
    if tuple(cell.id for cell in stage.cells) != tuple(range(len(stage.cells))):
        raise ValueError("stage cells are not numbered in their cellular basis")
    if tuple(edge.id for edge in stage.fiber.edges) != tuple(
            range(len(stage.fiber.edges))):
        raise ValueError("stage edges are not numbered in their cellular basis")
    if stage.d1.ncols() != len(stage.fiber.edges):
        raise ValueError("stage d1 has the wrong edge dimension")
    if stage.d2.nrows() != len(stage.fiber.edges):
        raise ValueError("stage d2 has the wrong edge dimension")
    if stage.d2.ncols() != len(stage.cells):
        raise ValueError("stage d2 has the wrong cell dimension")
    if not stage.homology.get("chain_ok", False):
        raise ValueError("stage does not carry Work-49's checked chain certificate")
    if X not in stage.fiber.vertex_index:
        raise ValueError("the declared normal object x is absent")
    if len(stage.edge_index) != len(stage.fiber.edges):
        raise ValueError("stable edge keys are not unique")
    if len(stage.cell_index) != len(stage.cells):
        raise ValueError("stable cell keys are not unique")
    for cell in stage.cells:
        stable_cell_witness(stage.fiber, cell)
    # This also rejects a directed cycle before recursive pasting begins.
    directed_topological_order(stage.fiber)


def _canonical_chain(values: dict[StableCellKey, int]) -> CellChain:
    answer: list[tuple[StableCellKey, int]] = []
    for key, coefficient in values.items():
        if type(coefficient) is not int:
            raise TypeError("cell-chain coefficients must be integers")
        if coefficient:
            answer.append((key, coefficient))
    answer.sort(key=lambda item: _stable_order(item[0]))
    return tuple(answer)


def _chain_dict(chain: CellChain) -> dict[StableCellKey, int]:
    if type(chain) is not tuple:
        raise TypeError("a stable cell chain must be a tuple")
    result: dict[StableCellKey, int] = {}
    for item in chain:
        if type(item) is not tuple or len(item) != 2:
            raise TypeError("a stable cell chain has (cell-key, coefficient) entries")
        key, coefficient = item
        if not isinstance(key, StableCellKey) or type(coefficient) is not int:
            raise TypeError("a stable cell chain has malformed entries")
        if coefficient == 0 or key in result:
            raise ValueError("a stable cell chain must be reduced and duplicate-free")
        result[key] = coefficient
    if _canonical_chain(result) != chain:
        raise ValueError("a stable cell chain is not in canonical key order")
    return result


def _add_chain(
    target: dict[StableCellKey, int],
    source: CellChain,
    scale: int = 1,
) -> None:
    if type(scale) is not int:
        raise TypeError("cell-chain scale must be an integer")
    for key, coefficient in source:
        target[key] = target.get(key, 0) + scale * coefficient
        if target[key] == 0:
            del target[key]


def _chain_vector(stage: RewriteTowerStage, chain: CellChain):
    from sage.all import ZZ, vector

    values = [0] * len(stage.cells)
    for key, coefficient in _chain_dict(chain).items():
        if key not in stage.cell_index:
            raise ValueError("cell-chain key is absent from this stage")
        values[stage.cell_index[key]] = coefficient
    return vector(ZZ, values)


def _cell_chain_boundary(
    stage: RewriteTowerStage, chain: CellChain,
) -> dict[StableEdgeKey, int]:
    """Expand a cellular 2-boundary sparsely from occurrence witnesses."""

    result: dict[StableEdgeKey, int] = {}
    for cell_key, coefficient in _chain_dict(chain).items():
        if cell_key not in stage.cell_index:
            raise ValueError("cell-chain key is absent from this stage")
        cell = stage.cells[stage.cell_index[cell_key]]
        for signed in cell.boundary:
            edge_key = stable_edge_key(stage.fiber, abs(signed) - 1)
            contribution = coefficient * (1 if signed > 0 else -1)
            result[edge_key] = result.get(edge_key, 0) + contribution
            if result[edge_key] == 0:
                del result[edge_key]
    return result


def _matrix_from_chains(stage: RewriteTowerStage, chains: Sequence[CellChain]):
    from sage.all import ZZ, matrix

    columns = [_chain_vector(stage, chain) for chain in chains]
    if not columns:
        return matrix(ZZ, len(stage.cells), 0)
    return matrix(ZZ, columns).transpose()


@dataclass(frozen=True)
class NormalPathWitness:
    """One stable-key path from a source term to the normal object ``x``."""

    source: Term
    path: tuple[StableEdgeKey, ...]


@dataclass(frozen=True)
class NormalSection:
    """A deterministic, enumeration-independent family of normal paths."""

    bound: tuple[int, int]
    join_policy: str
    choice: SectionChoice
    normal: Term
    parent_bound: tuple[int, int] | None
    inherited: tuple[NormalPathWitness, ...]
    entries: tuple[NormalPathWitness, ...]

    @property
    def path_map(self) -> dict[Term, tuple[StableEdgeKey, ...]]:
        return {entry.source: entry.path for entry in self.entries}


def _edge_ids(
    stage: RewriteTowerStage, path: Sequence[StableEdgeKey]
) -> tuple[int, ...]:
    if isinstance(path, (str, bytes)):
        raise TypeError("a stable path must be a sequence of edge keys")
    ids: list[int] = []
    for key in path:
        if not isinstance(key, StableEdgeKey):
            raise TypeError("a stable path contains a non-edge key")
        if key not in stage.edge_index:
            raise ValueError("a stable path edge is absent from this stage")
        ids.append(stage.edge_index[key])
    return tuple(ids)


def validate_normal_section(
    stage: RewriteTowerStage,
    section: NormalSection,
    parent: NormalSection | None = None,
) -> bool:
    """Replay a section and, when supplied, its literal parent inheritance."""

    _validate_stage(stage)
    if not isinstance(section, NormalSection):
        raise TypeError("section must be a NormalSection")
    _validate_choice(section.choice)
    if section.bound != stage.bound or section.join_policy != stage.join_policy:
        raise ValueError("normal section belongs to a different tower stage")
    if section.normal != X:
        raise ValueError("Work 50 fixes x as the normal object")
    if type(section.entries) is not tuple or any(
            not isinstance(entry, NormalPathWitness) for entry in section.entries):
        raise TypeError("normal-section entries are malformed")
    if type(section.inherited) is not tuple or any(
            not isinstance(entry, NormalPathWitness) for entry in section.inherited):
        raise TypeError("normal-section inheritance entries are malformed")
    if tuple(sorted(section.entries, key=lambda item: _stable_order(item.source))) \
            != section.entries:
        raise ValueError("normal-section entries are not in stable source order")
    paths = section.path_map
    if len(paths) != len(section.entries):
        raise ValueError("normal-section sources are duplicated")
    if set(paths) != set(stage.fiber.vertices):
        raise ValueError("normal section does not cover the stage exactly")
    normal_id = stage.fiber.vertex_index[X]
    for term, path in paths.items():
        start = stage.fiber.vertex_index[term]
        edge_ids = _edge_ids(stage, path)
        if compose_path(stage.fiber, start, edge_ids) != normal_id:
            raise ValueError("a normal path does not replay to x")
        if term == X and path:
            raise ValueError("the normal object must have the empty normal path")
        if term != X and not path:
            raise ValueError("a nonnormal object has an empty normal path")
        for left, right in zip(path, path[1:]):
            if left.target != right.source:
                raise ValueError("stable normal-path keys are not composable")
        if path and (path[0].source != term or path[-1].target != X):
            raise ValueError("stable normal-path endpoints are incorrect")

    inherited_map = {entry.source: entry.path for entry in section.inherited}
    if len(inherited_map) != len(section.inherited):
        raise ValueError("inherited normal-section sources are duplicated")
    if any(paths.get(term) != path for term, path in inherited_map.items()):
        raise ValueError("an inherited path differs from the section entry")
    if parent is None:
        if section.parent_bound is None:
            if section.inherited:
                raise ValueError("a root section cannot claim inherited paths")
        elif not section.inherited:
            raise ValueError("a child section has no retained parent paths")
    else:
        if not isinstance(parent, NormalSection):
            raise TypeError("parent must be a NormalSection")
        if parent.choice != section.choice:
            raise ValueError("parent and child sections use different choices")
        if parent.join_policy != section.join_policy:
            raise ValueError("parent and child sections use different cell policies")
        if section.parent_bound != parent.bound:
            raise ValueError("normal-section parent bound is incorrect")
        if tuple(parent.entries) != tuple(section.inherited):
            raise ValueError("the parent normal paths were not retained literally")

    inherited_sources = set(inherited_map)
    reverse = section.choice == "lex-last"
    for term, path in paths.items():
        if term == X or term in inherited_sources:
            continue
        source = stage.fiber.vertex_index[term]
        choices = sorted(
            stage.fiber.outgoing[source],
            key=lambda edge_id: _stable_order(stable_edge_key(stage.fiber, edge_id)),
            reverse=reverse,
        )
        if not choices:
            raise ValueError("a nonnormal object has no outgoing normalizing edge")
        expected = stable_edge_key(stage.fiber, choices[0])
        if path[0] != expected:
            raise ValueError("a new normal path does not use its deterministic edge")
        if path[1:] != paths[expected.target]:
            raise ValueError("a normal path does not retain its recursive suffix")
    return True


def build_normal_section(
    stage: RewriteTowerStage,
    choice: SectionChoice = "lex-first",
    parent: NormalSection | None = None,
) -> NormalSection:
    """Choose normal paths, literally retaining a supplied smaller section."""

    _validate_stage(stage)
    choice = _validate_choice(choice)
    if parent is not None:
        if not isinstance(parent, NormalSection):
            raise TypeError("parent must be a NormalSection")
        if parent.choice != choice or parent.join_policy != stage.join_policy:
            raise ValueError("parent section is incompatible with this stage")
        if (parent.bound[0] > stage.bound[0]
                or parent.bound[1] > stage.bound[1]):
            raise ValueError("parent section bound is not contained in the stage")

    inherited = () if parent is None else parent.entries
    inherited_map = {entry.source: entry.path for entry in inherited}
    if not set(inherited_map) <= set(stage.fiber.vertices):
        raise ValueError("a parent normal-section source disappeared")
    paths: dict[Term, tuple[StableEdgeKey, ...]] = {}
    normal_id = stage.fiber.vertex_index[X]
    reverse = choice == "lex-last"
    for vertex in reversed(directed_topological_order(stage.fiber)):
        term = stage.fiber.vertices[vertex]
        if term == X:
            paths[term] = ()
        elif term in inherited_map:
            path = inherited_map[term]
            compose_path(stage.fiber, vertex, _edge_ids(stage, path))
            paths[term] = path
        else:
            choices = sorted(
                stage.fiber.outgoing[vertex],
                key=lambda edge_id: _stable_order(
                    stable_edge_key(stage.fiber, edge_id)
                ),
                reverse=reverse,
            )
            if not choices:
                raise ValueError(f"the nonnormal term {term!r} has no outgoing edge")
            edge_key = stable_edge_key(stage.fiber, choices[0])
            if edge_key.target not in paths:
                raise AssertionError("normal-section recursion left topological order")
            paths[term] = (edge_key,) + paths[edge_key.target]
        if compose_path(stage.fiber, vertex, _edge_ids(stage, paths[term])) != normal_id:
            raise AssertionError("constructed normal path does not end at x")

    entries = tuple(
        NormalPathWitness(term, paths[term])
        for term in sorted(paths, key=_stable_order)
    )
    section = NormalSection(
        bound=stage.bound,
        join_policy=stage.join_policy,
        choice=choice,
        normal=X,
        parent_bound=None if parent is None else parent.bound,
        inherited=inherited,
        entries=entries,
    )
    validate_normal_section(stage, section, parent)
    return section


@dataclass(frozen=True)
class EdgeNaturalityFiller:
    """Recursive van Kampen witness for ``e ; eta_t ==> eta_s``.

    A nontrivial witness starts with ``orientation`` copies of the actual
    ``branching_cell``, then uses inverse fillers along ``edge_tail`` and
    forward fillers along ``chosen_tail``.  The stable ``two_chain`` is only
    its cellular shadow; replay checks the full recursive prescription.
    """

    edge: StableEdgeKey
    chosen_edge: StableEdgeKey
    source_section: tuple[StableEdgeKey, ...]
    target_section: tuple[StableEdgeKey, ...]
    branching_cell: StableCellKey | None
    branching_witness: tuple | None
    orientation: int
    edge_tail: tuple[StableEdgeKey, ...]
    chosen_tail: tuple[StableEdgeKey, ...]
    two_chain: CellChain


def _branching_pair_map(stage: RewriteTowerStage) -> dict[frozenset, int]:
    result: dict[frozenset, int] = {}
    for index, cell in enumerate(stage.cells):
        pair = frozenset((
            stable_edge_key(stage.fiber, cell.branching.first),
            stable_edge_key(stage.fiber, cell.branching.second),
        ))
        if len(pair) != 2 or pair in result:
            raise ValueError("stage branching cells do not represent unique edge pairs")
        result[pair] = index
    expected = sum(
        len(stage.fiber.outgoing[source])
        * (len(stage.fiber.outgoing[source]) - 1) // 2
        for source in range(len(stage.fiber.vertices))
    )
    if len(result) != expected:
        raise ValueError("stage does not contain every outgoing occurrence branching")
    return result


def _expected_edge_filler(
    stage: RewriteTowerStage,
    section: NormalSection,
    edge_id: int,
    known: dict[StableEdgeKey, EdgeNaturalityFiller],
    pair_map: dict[frozenset, int],
) -> EdgeNaturalityFiller:
    fiber = stage.fiber
    edge = fiber.edges[edge_id]
    edge_key = stable_edge_key(fiber, edge)
    paths = section.path_map
    source_term = fiber.vertices[edge.source]
    target_term = fiber.vertices[edge.target]
    source_section = paths[source_term]
    target_section = paths[target_term]
    if not source_section:
        raise ValueError("an edge cannot leave the normal object")
    chosen = source_section[0]
    if source_section != (chosen,) + paths[chosen.target]:
        raise ValueError("normal section has a nonrecursive edge suffix")
    if edge_key == chosen:
        return EdgeNaturalityFiller(
            edge=edge_key,
            chosen_edge=chosen,
            source_section=source_section,
            target_section=target_section,
            branching_cell=None,
            branching_witness=None,
            orientation=0,
            edge_tail=(),
            chosen_tail=(),
            two_chain=(),
        )

    pair = frozenset((edge_key, chosen))
    if pair not in pair_map:
        raise ValueError("no actual occurrence-branching disk fills an edge loop")
    cell = stage.cells[pair_map[pair]]
    first = stable_edge_key(fiber, cell.branching.first)
    second = stable_edge_key(fiber, cell.branching.second)
    if first == edge_key and second == chosen:
        orientation = 1
        edge_tail = stable_path_key(fiber, cell.left[1:])
        chosen_tail = stable_path_key(fiber, cell.right[1:])
    elif second == edge_key and first == chosen:
        orientation = -1
        edge_tail = stable_path_key(fiber, cell.right[1:])
        chosen_tail = stable_path_key(fiber, cell.left[1:])
    else:
        raise AssertionError("branching pair lookup returned a different disk")

    chain: dict[StableCellKey, int] = {stable_cell_key(fiber, cell): orientation}
    for dependency in edge_tail:
        if dependency not in known:
            raise ValueError("edge filler depends on an unavailable downstream filler")
        _add_chain(chain, known[dependency].two_chain, -1)
    for dependency in chosen_tail:
        if dependency not in known:
            raise ValueError("edge filler depends on an unavailable downstream filler")
        _add_chain(chain, known[dependency].two_chain, 1)
    return EdgeNaturalityFiller(
        edge=edge_key,
        chosen_edge=chosen,
        source_section=source_section,
        target_section=target_section,
        branching_cell=stable_cell_key(fiber, cell),
        branching_witness=stable_cell_witness(fiber, cell),
        orientation=orientation,
        edge_tail=edge_tail,
        chosen_tail=chosen_tail,
        two_chain=_canonical_chain(chain),
    )


def _edge_loop_chain(
    stage: RewriteTowerStage,
    section: NormalSection,
    edge_id: int,
) -> dict[StableEdgeKey, int]:
    fiber = stage.fiber
    paths = section.path_map
    edge = fiber.edges[edge_id]
    result: dict[StableEdgeKey, int] = {}

    def add(key: StableEdgeKey, coefficient: int) -> None:
        result[key] = result.get(key, 0) + coefficient
        if result[key] == 0:
            del result[key]

    add(stable_edge_key(fiber, edge), 1)
    for key in paths[fiber.vertices[edge.target]]:
        add(key, 1)
    for key in paths[fiber.vertices[edge.source]]:
        add(key, -1)
    return result


def validate_edge_fillers(
    stage: RewriteTowerStage,
    section: NormalSection,
    fillers: Sequence[EdgeNaturalityFiller],
) -> bool:
    """Replay every recursive occurrence-level van Kampen filler."""

    _validate_stage(stage)
    validate_normal_section(stage, section)
    if isinstance(fillers, (str, bytes)):
        raise TypeError("fillers must be a sequence of EdgeNaturalityFiller values")
    frozen = tuple(fillers)
    if any(not isinstance(item, EdgeNaturalityFiller) for item in frozen):
        raise TypeError("a filler sequence contains an untyped value")
    by_key = {item.edge: item for item in frozen}
    if len(by_key) != len(frozen):
        raise ValueError("edge fillers contain duplicate occurrence keys")
    if set(by_key) != set(stage.edge_index):
        raise ValueError("edge fillers do not cover the stage exactly")
    pair_map = _branching_pair_map(stage)
    known: dict[StableEdgeKey, EdgeNaturalityFiller] = {}
    for vertex in reversed(directed_topological_order(stage.fiber)):
        edge_ids = sorted(
            stage.fiber.outgoing[vertex],
            key=lambda edge_id: _stable_order(stable_edge_key(stage.fiber, edge_id)),
        )
        for edge_id in edge_ids:
            expected = _expected_edge_filler(
                stage, section, edge_id, known, pair_map
            )
            if by_key[expected.edge] != expected:
                raise ValueError("an edge-naturality witness does not replay exactly")
            boundary = _cell_chain_boundary(stage, expected.two_chain)
            if boundary != _edge_loop_chain(stage, section, edge_id):
                raise ValueError("an edge filler has the wrong cellular boundary")
            known[expected.edge] = expected
    return True


def build_edge_fillers(
    stage: RewriteTowerStage,
    section: NormalSection,
) -> tuple[EdgeNaturalityFiller, ...]:
    """Build all edge fillers using actual Work-49 branching cells only."""

    _validate_stage(stage)
    validate_normal_section(stage, section)
    pair_map = _branching_pair_map(stage)
    known: dict[StableEdgeKey, EdgeNaturalityFiller] = {}
    for vertex in reversed(directed_topological_order(stage.fiber)):
        edge_ids = sorted(
            stage.fiber.outgoing[vertex],
            key=lambda edge_id: _stable_order(stable_edge_key(stage.fiber, edge_id)),
        )
        for edge_id in edge_ids:
            filler = _expected_edge_filler(stage, section, edge_id, known, pair_map)
            known[filler.edge] = filler
    fillers = tuple(
        known[stable_edge_key(stage.fiber, edge)] for edge in stage.fiber.edges
    )
    validate_edge_fillers(stage, section, fillers)
    return fillers


@dataclass(frozen=True)
class NaturalSphere:
    """Comparison of the two recursively induced fillers around one 2-cell."""

    cell: StableCellKey
    cell_witness: tuple
    left_path: tuple[StableEdgeKey, ...]
    right_path: tuple[StableEdgeKey, ...]
    two_chain: CellChain
    degenerate: bool


def _expected_sphere(
    stage: RewriteTowerStage,
    cell_id: int,
    filler_map: dict[StableEdgeKey, EdgeNaturalityFiller],
) -> NaturalSphere:
    cell = stage.cells[cell_id]
    cell_key = stable_cell_key(stage.fiber, cell)
    left = stable_path_key(stage.fiber, cell.left)
    right = stable_path_key(stage.fiber, cell.right)
    chain: dict[StableCellKey, int] = {cell_key: 1}
    for edge_key in left:
        if edge_key not in filler_map:
            raise ValueError("a sphere uses an unavailable left-path filler")
        _add_chain(chain, filler_map[edge_key].two_chain, -1)
    for edge_key in right:
        if edge_key not in filler_map:
            raise ValueError("a sphere uses an unavailable right-path filler")
        _add_chain(chain, filler_map[edge_key].two_chain, 1)
    frozen = _canonical_chain(chain)
    return NaturalSphere(
        cell=cell_key,
        cell_witness=stable_cell_witness(stage.fiber, cell),
        left_path=left,
        right_path=right,
        two_chain=frozen,
        degenerate=not frozen,
    )


def validate_natural_sphere(
    stage: RewriteTowerStage,
    section: NormalSection,
    fillers: Sequence[EdgeNaturalityFiller],
    sphere: NaturalSphere,
) -> bool:
    """Replay one natural sphere; raw or forged kernel vectors fail closed.

    The complete edge-filler family is replayed first.  Checking only the
    fillers used by this sphere would allow an unrelated stage edge to be
    replaced by a foreign key while preserving the local cellular shadow.
    """

    _validate_stage(stage)
    if not isinstance(section, NormalSection):
        raise TypeError("section must be a NormalSection")
    if not isinstance(sphere, NaturalSphere):
        raise TypeError("sphere must be a NaturalSphere with occurrence provenance")
    frozen_fillers = tuple(fillers)
    validate_edge_fillers(stage, section, frozen_fillers)
    filler_map = {item.edge: item for item in frozen_fillers}
    if set(filler_map) != set(stage.edge_index):
        raise ValueError("fillers do not cover every stage edge")
    if sphere.cell not in stage.cell_index:
        raise ValueError("sphere source cell is absent from this stage")
    expected = _expected_sphere(stage, stage.cell_index[sphere.cell], filler_map)
    if sphere != expected:
        raise ValueError("natural-sphere occurrence witness does not replay exactly")
    if _cell_chain_boundary(stage, sphere.two_chain):
        raise ValueError("natural sphere has a nonzero 1-boundary")
    return True


@dataclass
class NaturalThreeComplex:
    """One finite 3-complex generated only by nondegenerate natural spheres."""

    stage: RewriteTowerStage = field(repr=False)
    section: NormalSection
    fillers: tuple[EdgeNaturalityFiller, ...]
    candidates: tuple[NaturalSphere, ...]
    attached: tuple[NaturalSphere, ...]
    attached_candidate_indices: tuple[int, ...]
    degenerate_candidate_indices: tuple[int, ...]
    homotopy_matrix: object = field(repr=False)
    candidate_projector: object = field(repr=False)
    d3: object = field(repr=False)
    homology: dict


def attach_natural_spheres(
    complex_: NaturalThreeComplex,
    spheres: Sequence[NaturalSphere] | None = None,
):
    """Return an attachment matrix after strict occurrence-provenance replay.

    This API intentionally accepts :class:`NaturalSphere` witnesses, not
    vectors in ``ker(d2)``.  Degenerate comparisons are retained as candidates
    by :class:`NaturalThreeComplex` but are rejected as free 3-generators.
    """

    if not isinstance(complex_, NaturalThreeComplex):
        raise TypeError("complex_ must be a NaturalThreeComplex")
    _validate_stage(complex_.stage)
    validate_normal_section(complex_.stage, complex_.section)
    selected = complex_.attached if spheres is None else tuple(spheres)
    allowed = {sphere.cell: sphere for sphere in complex_.attached}
    validate_edge_fillers(complex_.stage, complex_.section, complex_.fillers)
    filler_map = {item.edge: item for item in complex_.fillers}
    if set(filler_map) != set(complex_.stage.edge_index):
        raise ValueError("complex edge fillers do not cover its stage")
    seen: set[StableCellKey] = set()
    chains: list[CellChain] = []
    for sphere in selected:
        if not isinstance(sphere, NaturalSphere):
            raise TypeError("arbitrary cellular kernel fillers are forbidden")
        if sphere.cell not in complex_.stage.cell_index:
            raise ValueError("sphere source cell is absent from this stage")
        expected = _expected_sphere(
            complex_.stage,
            complex_.stage.cell_index[sphere.cell],
            filler_map,
        )
        if sphere != expected or _cell_chain_boundary(
                complex_.stage, sphere.two_chain):
            raise ValueError("natural-sphere occurrence witness does not replay exactly")
        if sphere.degenerate:
            raise ValueError("a degenerate comparison is not an attached generator")
        if sphere.cell not in allowed or sphere != allowed[sphere.cell]:
            raise ValueError("sphere is not one of this complex's generated candidates")
        if sphere.cell in seen:
            raise ValueError("the same natural sphere cannot be attached twice")
        seen.add(sphere.cell)
        chains.append(sphere.two_chain)
    return _matrix_from_chains(complex_.stage, chains)


def build_natural_three_complex(
    stage: RewriteTowerStage,
    section: NormalSection | None = None,
    *,
    choice: SectionChoice = "lex-first",
    parent_section: NormalSection | None = None,
) -> NaturalThreeComplex:
    """Construct and classify the natural 3-cells at one finite stage."""

    _validate_stage(stage)
    if stage.d1 * stage.d2 != 0:
        raise ValueError("stage cellular boundary does not square to zero")
    choice = _validate_choice(choice)
    if section is None:
        section = build_normal_section(stage, choice, parent_section)
    else:
        if parent_section is not None:
            raise ValueError("supply either a section or parent_section, not both")
        if section.choice != choice:
            raise ValueError("supplied section does not use the declared choice")
        validate_normal_section(stage, section)

    fillers = build_edge_fillers(stage, section)
    filler_map = {item.edge: item for item in fillers}
    candidates = tuple(
        _expected_sphere(stage, cell_id, filler_map)
        for cell_id in range(len(stage.cells))
    )
    if any(_cell_chain_boundary(stage, sphere.two_chain) for sphere in candidates):
        raise AssertionError("a generated natural sphere has a nonzero boundary")

    from sage.all import ZZ, identity_matrix

    h = _matrix_from_chains(stage, tuple(item.two_chain for item in fillers))
    projector = _matrix_from_chains(
        stage, tuple(item.two_chain for item in candidates)
    )
    expected_projector = identity_matrix(ZZ, len(stage.cells)) - h * stage.d2
    if projector != expected_projector:
        raise AssertionError("natural candidates do not realize I - H d2")
    if stage.d2 * projector != 0:
        raise AssertionError("natural candidate boundary does not satisfy d2 d3=0")
    if projector * projector != projector:
        raise AssertionError("natural candidate operator is not idempotent")

    attached_indices = tuple(
        index for index, sphere in enumerate(candidates) if not sphere.degenerate
    )
    degenerate_indices = tuple(
        index for index, sphere in enumerate(candidates) if sphere.degenerate
    )
    attached = tuple(candidates[index] for index in attached_indices)
    d3 = _matrix_from_chains(stage, tuple(item.two_chain for item in attached))
    if stage.d2 * d3 != 0:
        raise AssertionError("attached natural spheres do not form a chain complex")

    # These private unit coordinates give a fast exact integral certificate:
    # the attached columns are independent, and every z in ker(d2) satisfies
    # z=Pz, hence is their integral combination with coefficients z[j].
    for row_position, row in enumerate(attached_indices):
        for column_position, column_source in enumerate(attached_indices):
            expected = 1 if row_position == column_position else 0
            if int(projector[row, column_source]) != expected:
                raise AssertionError(
                    "natural boundaries lack their private integral coordinates"
                )
    h2_rank_before = int(stage.homology["H2_free_rank"])
    d2_rank = int(stage.homology["d2_rank"])
    if len(attached) != h2_rank_before:
        raise AssertionError("natural boundary count differs from Work-49 H2 rank")
    if len(degenerate_indices) != d2_rank:
        raise AssertionError("degenerate comparison count differs from rank d2")
    if len(attached) + len(degenerate_indices) != len(stage.cells):
        raise AssertionError("natural candidates were not classified exhaustively")

    homology = {
        "H2_free_rank": 0,
        "H2_torsion": (),
        "H3_free_rank": 0,
        "H3_torsion": (),
        "candidate_count": len(candidates),
        "attached_3cells": len(attached),
        "degenerate_candidates": len(degenerate_indices),
        "pre_attachment_H2_rank": h2_rank_before,
        "d2_rank": d2_rank,
        "d2_d3_zero": True,
        "projector_idempotent": True,
        "integral_basis_certificate": True,
    }
    complex_ = NaturalThreeComplex(
        stage=stage,
        section=section,
        fillers=fillers,
        candidates=candidates,
        attached=attached,
        attached_candidate_indices=attached_indices,
        degenerate_candidate_indices=degenerate_indices,
        homotopy_matrix=h,
        candidate_projector=projector,
        d3=d3,
        homology=homology,
    )
    if attach_natural_spheres(complex_) != d3:
        raise AssertionError("strict attachment replay changed the d3 matrix")
    return complex_


@dataclass(frozen=True)
class NaturalFilling:
    """Exact expression of one integral 2-cycle in natural 3-generators."""

    cycle: tuple[int, ...]
    three_chain: tuple[tuple[StableCellKey, int], ...]


def natural_filling(complex_: NaturalThreeComplex, cycle) -> NaturalFilling:
    """Fill an integral 2-cycle using private coordinates of natural spheres."""

    if not isinstance(complex_, NaturalThreeComplex):
        raise TypeError("complex_ must be a NaturalThreeComplex")
    from sage.all import ZZ, vector

    try:
        raw = tuple(cycle)
    except TypeError as exc:
        raise TypeError("cycle must be an integral coordinate sequence") from exc
    if len(raw) != len(complex_.stage.cells):
        raise ValueError("cycle has the wrong cellular dimension")
    values: list[int] = []
    for value in raw:
        if isinstance(value, (bool, float, complex)):
            raise TypeError("cycle coefficients must be integral")
        try:
            integer = ZZ(value)
        except (TypeError, ValueError) as exc:
            raise TypeError("cycle coefficients must be integral") from exc
        if integer != value:
            raise TypeError("cycle coefficients must be integral")
        values.append(int(integer))
    z = vector(ZZ, values)
    if complex_.stage.d2 * z != 0:
        raise ValueError("the supplied 2-chain is not a cycle")
    coordinates = tuple(z[index] for index in complex_.attached_candidate_indices)
    if complex_.d3 * vector(ZZ, coordinates) != z:
        raise AssertionError("private-coordinate natural filling failed")
    chain = tuple(
        (sphere.cell, int(coefficient))
        for sphere, coefficient in zip(complex_.attached, coordinates)
        if coefficient
    )
    return NaturalFilling(tuple(values), chain)


@dataclass
class NaturalThreeComparison:
    """Stable cellular inclusion of two natural finite 3-complexes."""

    source_bound: tuple[int, int]
    target_bound: tuple[int, int]
    f2: object = field(repr=False)
    f3: object = field(repr=False)
    section_paths_retained: bool
    edge_fillers_retained: bool
    candidates_retained: bool
    projector_natural: bool
    chain_map_ok: bool


def _compare_three_stages(
    source: NaturalThreeComplex,
    target: NaturalThreeComplex,
    comparison: TowerComparison,
) -> NaturalThreeComparison:
    if source.section.choice != target.section.choice:
        raise ValueError("three-stage comparison requires one section choice")
    if target.section.parent_bound == source.section.bound:
        validate_normal_section(target.stage, target.section, source.section)
    else:
        # The direct first-to-third comparison factors through the middle
        # section, so the third stage records the middle bound as its parent.
        validate_normal_section(target.stage, target.section)
    source_paths = source.section.path_map
    target_paths = target.section.path_map
    paths_retained = all(target_paths[term] == path
                         for term, path in source_paths.items())
    target_fillers = {item.edge: item for item in target.fillers}
    fillers_retained = all(target_fillers[item.edge] == item
                           for item in source.fillers)
    target_candidates = {item.cell: item for item in target.candidates}
    candidates_retained = all(target_candidates[item.cell] == item
                              for item in source.candidates)
    if not (paths_retained and fillers_retained and candidates_retained):
        raise AssertionError("natural occurrence provenance changed in the tower")

    from sage.all import ZZ, matrix

    target_attached = {sphere.cell: index
                       for index, sphere in enumerate(target.attached)}
    image = tuple(target_attached[sphere.cell] for sphere in source.attached)
    if len(set(image)) != len(image):
        raise AssertionError("natural 3-cell inclusion is not injective")
    f3 = matrix(ZZ, len(target.attached), len(source.attached))
    for source_index, target_index in enumerate(image):
        f3[target_index, source_index] = 1
    chain_ok = target.d3 * f3 == comparison.f2 * source.d3
    projector_natural = (
        target.candidate_projector * comparison.f2
        == comparison.f2 * source.candidate_projector
    )
    if not chain_ok or not projector_natural:
        raise AssertionError("natural 3-cell inclusion is not a cellular chain map")
    return NaturalThreeComparison(
        source_bound=source.stage.bound,
        target_bound=target.stage.bound,
        f2=comparison.f2,
        f3=f3,
        section_paths_retained=True,
        edge_fillers_retained=True,
        candidates_retained=True,
        projector_natural=True,
        chain_map_ok=True,
    )


@dataclass
class NaturalThreeTower:
    """The Work-49 tower with stable natural 3-cell inclusions."""

    rewrite_tower: RewriteTower = field(repr=False)
    choice: SectionChoice
    complexes: tuple[NaturalThreeComplex, ...]
    comparisons: tuple[NaturalThreeComparison, ...]
    functorial_f3: bool


def build_natural_three_tower(
    tower: RewriteTower,
    choice: SectionChoice = "lex-first",
) -> NaturalThreeTower:
    """Build stable normal sections and natural 3-cells on all three stages."""

    if not isinstance(tower, RewriteTower):
        raise TypeError("tower must be a RewriteTower")
    choice = _validate_choice(choice)
    complexes: list[NaturalThreeComplex] = []
    parent_section = None
    for stage in tower.stages:
        section = build_normal_section(stage, choice, parent_section)
        complex_ = build_natural_three_complex(stage, section, choice=choice)
        complexes.append(complex_)
        parent_section = section
    comparisons = tuple(
        _compare_three_stages(complexes[index], complexes[index + 1], comparison)
        for index, comparison in enumerate(tower.comparisons)
    )
    direct_f3 = comparisons[1].f3 * comparisons[0].f3
    direct = _compare_three_stages(
        complexes[0], complexes[2], tower.composite
    )
    if direct_f3 != direct.f3:
        raise AssertionError("natural 3-cell inclusions are not functorial")
    return NaturalThreeTower(
        rewrite_tower=tower,
        choice=choice,
        complexes=tuple(complexes),
        comparisons=comparisons,
        functorial_f3=True,
    )


@dataclass
class SectionComparison:
    """Exact integral change of natural-boundary basis between two sections."""

    bound: tuple[int, int]
    first_choice: SectionChoice
    second_choice: SectionChoice
    first_to_second: object = field(repr=False)
    second_to_first: object = field(repr=False)
    unimodular: bool
    same_boundary_module: bool


def compare_normal_sections(
    first: NaturalThreeComplex,
    second: NaturalThreeComplex,
) -> SectionComparison:
    """Compare two natural bases without a rank or Smith-form heuristic."""

    if not isinstance(first, NaturalThreeComplex) or not isinstance(
            second, NaturalThreeComplex):
        raise TypeError("section comparison requires two NaturalThreeComplex values")
    if first.stage is not second.stage:
        raise ValueError("section comparison requires the same stage object")
    if len(first.attached) != len(second.attached):
        raise ValueError("natural boundary bases have different sizes")
    from sage.all import ZZ, identity_matrix, matrix

    rank = len(first.attached)
    first_to_second = matrix(ZZ, rank, rank)
    for row, coordinate in enumerate(first.attached_candidate_indices):
        for column in range(rank):
            first_to_second[row, column] = second.d3[coordinate, column]
    second_to_first = matrix(ZZ, rank, rank)
    for row, coordinate in enumerate(second.attached_candidate_indices):
        for column in range(rank):
            second_to_first[row, column] = first.d3[coordinate, column]
    identity = identity_matrix(ZZ, rank)
    same = (
        first.d3 * first_to_second == second.d3
        and second.d3 * second_to_first == first.d3
    )
    unimodular = (
        first_to_second * second_to_first == identity
        and second_to_first * first_to_second == identity
    )
    if not same or not unimodular:
        raise AssertionError("alternate normal sections changed the boundary lattice")
    return SectionComparison(
        bound=first.stage.bound,
        first_choice=first.section.choice,
        second_choice=second.section.choice,
        first_to_second=first_to_second,
        second_to_first=second_to_first,
        unimodular=True,
        same_boundary_module=True,
    )


def _signed_matrix(matrix_, row_signs: Sequence[int], column_signs: Sequence[int]):
    if len(row_signs) != matrix_.nrows() or len(column_signs) != matrix_.ncols():
        raise ValueError("gauge signs have the wrong matrix dimensions")
    if any(type(sign) is not int or sign not in (-1, 1)
           for sign in tuple(row_signs) + tuple(column_signs)):
        raise ValueError("gauge signs must be literal +/-1 integers")
    from sage.all import matrix

    result = matrix(matrix_.base_ring(), matrix_)
    for row, sign in enumerate(row_signs):
        if sign == -1:
            result.rescale_row(row, -1)
    for column, sign in enumerate(column_signs):
        if sign == -1:
            result.rescale_col(column, -1)
    return result


@dataclass
class GaugeTwistedThreeComplex:
    """A selected gauge-nonconstant, holonomy-trivial sign local system."""

    bound: tuple[int, int]
    gauge_name: str
    vertex_gauge: tuple[int, ...]
    edge_transport: tuple[int, ...]
    d1: object = field(repr=False)
    d2: object = field(repr=False)
    d3: object = field(repr=False)
    homotopy_matrix: object = field(repr=False)
    candidate_projector: object = field(repr=False)
    negative_transport_edges: int
    cell_holonomy_trivial: bool
    homology: dict


def gauge_twisted_complex(
    complex_: NaturalThreeComplex,
    gauge_name: str = "bidegree-parity",
) -> GaugeTwistedThreeComplex:
    """Conjugate the exact chain complex by a selected rank-one sign gauge.

    The transport is a coboundary, hence has trivial monodromy.  This is the
    honest selected local-system test available on these explicitly contracted
    finite 2-complexes; it is not advertised as a nontrivial character.
    """

    if not isinstance(complex_, NaturalThreeComplex):
        raise TypeError("complex_ must be a NaturalThreeComplex")
    if gauge_name != "bidegree-parity":
        raise ValueError("Work 50 declares only the bidegree-parity sign gauge")
    stage = complex_.stage
    vertex_gauge = tuple(
        -1 if sum(term_bidegree(term)) % 2 else 1
        for term in stage.fiber.vertices
    )
    edge_gauge = tuple(vertex_gauge[edge.source] for edge in stage.fiber.edges)
    cell_gauge = tuple(
        vertex_gauge[cell.branching.source] for cell in stage.cells
    )
    three_gauge = tuple(
        cell_gauge[index] for index in complex_.attached_candidate_indices
    )
    edge_transport = tuple(
        vertex_gauge[edge.target] * vertex_gauge[edge.source]
        for edge in stage.fiber.edges
    )
    d1 = _signed_matrix(stage.d1, vertex_gauge, edge_gauge)
    d2 = _signed_matrix(stage.d2, edge_gauge, cell_gauge)
    d3 = _signed_matrix(complex_.d3, cell_gauge, three_gauge)
    h = _signed_matrix(complex_.homotopy_matrix, cell_gauge, edge_gauge)
    projector = _signed_matrix(
        complex_.candidate_projector, cell_gauge, cell_gauge
    )
    from sage.all import ZZ, identity_matrix

    if d1 * d2 != 0 or d2 * d3 != 0:
        raise AssertionError("gauge-twisted boundary does not square to zero")
    if projector != identity_matrix(ZZ, len(stage.cells)) - h * d2:
        raise AssertionError("gauge-twisted contraction identity failed")
    if projector * projector != projector or d2 * projector != 0:
        raise AssertionError("gauge-twisted candidate projector failed")

    cell_holonomy = True
    for cell in stage.cells:
        left = 1
        right = 1
        for edge_id in cell.left:
            left *= edge_transport[edge_id]
        for edge_id in cell.right:
            right *= edge_transport[edge_id]
        if left != right:
            cell_holonomy = False
            break
    negative = edge_transport.count(-1)
    if negative == 0 or not cell_holonomy:
        raise AssertionError("selected sign transport is vacuous or inconsistent")
    return GaugeTwistedThreeComplex(
        bound=stage.bound,
        gauge_name=gauge_name,
        vertex_gauge=vertex_gauge,
        edge_transport=edge_transport,
        d1=d1,
        d2=d2,
        d3=d3,
        homotopy_matrix=h,
        candidate_projector=projector,
        negative_transport_edges=negative,
        cell_holonomy_trivial=True,
        homology={
            "H2_free_rank": 0,
            "H2_torsion": (),
            "H3_free_rank": 0,
            "H3_torsion": (),
            "gauge_equivalent_to_ordinary": True,
            "d1_d2_zero": True,
            "d2_d3_zero": True,
        },
    )


@dataclass
class RemoveOneControl:
    """Exact quotient and dual-cocycle obstruction after one omitted 3-cell."""

    removed: NaturalSphere
    d3: object = field(repr=False)
    quotient_generator: tuple[int, ...]
    dual_cocycle: tuple[int, ...]
    dual_value: int
    homology: dict


def remove_one_three_cell(
    complex_: NaturalThreeComplex,
    cell: StableCellKey | None = None,
) -> RemoveOneControl:
    """Omit one natural generator and certify the resulting ``H2 = ZZ``."""

    if not isinstance(complex_, NaturalThreeComplex):
        raise TypeError("complex_ must be a NaturalThreeComplex")
    if not complex_.attached:
        raise ValueError("the natural complex has no nondegenerate 3-cell")
    attached_map = {sphere.cell: index
                    for index, sphere in enumerate(complex_.attached)}
    if cell is None:
        cell = min(attached_map, key=_stable_order)
    if not isinstance(cell, StableCellKey):
        raise TypeError("removed cell must be a StableCellKey")
    if cell not in attached_map:
        raise ValueError("removed cell is not an attached natural 3-cell")
    removed_index = attached_map[cell]
    kept = tuple(index for index in range(len(complex_.attached))
                 if index != removed_index)
    d3 = complex_.d3.matrix_from_columns(kept)
    removed = complex_.attached[removed_index]
    generator = _chain_vector(complex_.stage, removed.two_chain)
    source_coordinate = complex_.stage.cell_index[removed.cell]
    dual = [0] * len(complex_.stage.cells)
    dual[source_coordinate] = 1
    from sage.all import ZZ, matrix, vector

    dual_row = matrix(ZZ, 1, len(dual), dual)
    if complex_.stage.d2 * generator != 0:
        raise AssertionError("removed natural boundary is not a 2-cycle")
    if complex_.stage.d2 * d3 != 0:
        raise AssertionError("remove-one control broke the chain complex")
    if dual_row * d3 != 0:
        raise AssertionError("remove-one dual does not annihilate retained boundaries")
    value = int((dual_row * generator)[0])
    if value != 1:
        raise AssertionError("remove-one dual does not primitively detect the class")
    # The retained columns keep their private unit coordinates, so they remain
    # independent.  The omitted primitive basis vector gives exactly one free
    # quotient generator and introduces no H3.
    return RemoveOneControl(
        removed=removed,
        d3=d3,
        quotient_generator=tuple(int(value) for value in generator),
        dual_cocycle=tuple(dual),
        dual_value=value,
        homology={
            "H2_free_rank": 1,
            "H2_torsion": (),
            "H3_free_rank": 0,
            "H3_torsion": (),
            "exact_dual_obstruction": True,
        },
    )


def coherence_summary(tower: NaturalThreeTower) -> dict:
    """Return the exact bounded classification without broadening its scope."""

    if not isinstance(tower, NaturalThreeTower):
        raise TypeError("tower must be a NaturalThreeTower")
    return {
        "bounds": tuple(item.stage.bound for item in tower.complexes),
        "section_choice": tower.choice,
        "candidate_counts": tuple(len(item.candidates) for item in tower.complexes),
        "attached_3cell_counts": tuple(len(item.attached) for item in tower.complexes),
        "degenerate_candidate_counts": tuple(
            len(item.degenerate_candidate_indices) for item in tower.complexes
        ),
        "H2_free_ranks": tuple(
            item.homology["H2_free_rank"] for item in tower.complexes
        ),
        "H3_free_ranks": tuple(
            item.homology["H3_free_rank"] for item in tower.complexes
        ),
        "all_integral_torsion": tuple(
            (item.homology["H2_torsion"], item.homology["H3_torsion"])
            for item in tower.complexes
        ),
        "chain_maps": tuple(item.chain_map_ok for item in tower.comparisons),
        "functorial_f3": tower.functorial_f3,
        "global_coherence_claimed": False,
        "finite_derivation_type_claimed": False,
    }
