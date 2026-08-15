"""Bounded adjacent-polygon comparison maps for Work 70.

This is a Sage-only module.  It exhausts exactly the pentagon, hexagon, and
heptagon and keeps three evaluations separate:

``direct-face-labels``
    vertex ``i`` has an independent label ``x_i`` and a triangle contributes
    ``x_i*x_j*x_k``;

``universal-triangle-variables``
    every triangle ``(i,j,k)`` has its own independent variable
    ``t_i_j_k``;

``rooted-two-parameter``
    a *marked oriented boundary edge* is labelled ``(a,b)`` and every other
    boundary vertex is labelled ``1``.  The default marked edge ``(1,2)`` is
    the Work-53 word ``[1,a,b,1,...,1]``.

The first two evaluations are canonical once the cyclically labelled polygon
is fixed.  The third is only a rooted, labelled construction.  In particular,
the six signed generators displayed in Work 53 are not invariant under moving
the marked edge while retaining the same lexicographic edge orientation.  The
sign-normalised defect classes below remove that presentation artefact.

For each chosen boundary insertion site, the module also constructs the
literal associahedral facet embedding obtained by adjoining the corresponding
ear.  It gives signed cellular maps through two-faces and transports all three
potential variants up to one triangulation-independent ear term.  The site is
part of the input; a bare label word alone does not select this map.

For every panel entry the module constructs literal matrices

    faces -> graph cycles -> flip occurrences -> distinct defects
                                           -> constant relations,

and also the zero relation vector on a minimal constant generating set.  The
Smith profiles apply only to constant integral matrices.  Ranks called
``target_generic_rank`` are ranks over the fraction field of a polynomial
ring; no freeness or torsion claim about those polynomial syzygy modules is
made.

SageMath and Singular are required.  As with :mod:`apoly.defect_resolution`,
this file is deliberately not imported by :mod:`apoly.__init__`.
"""

from __future__ import annotations

from dataclasses import dataclass
from functools import lru_cache
from itertools import combinations
from math import comb
from typing import Callable, Sequence

from sage.all import QQ, ZZ, PolynomialRing, matrix

from .secondary import triangulation_diagonals, triangulations_convex_ngon


DIRECT_FACE_LABELS = "direct-face-labels"
UNIVERSAL_TRIANGLE_VARIABLES = "universal-triangle-variables"
ROOTED_TWO_PARAMETER = "rooted-two-parameter"
VARIANTS = (
    DIRECT_FACE_LABELS,
    UNIVERSAL_TRIANGLE_VARIABLES,
    ROOTED_TWO_PARAMETER,
)
BOUNDED_N = (5, 6, 7)


Diagonal = tuple[int, int]
Triangle = tuple[int, int, int]
TriangulationKey = tuple[Diagonal, ...]


@dataclass(frozen=True)
class IntegralMapProfile:
    """Smith-normal-form profile of a constant integral matrix."""

    source_rank: int
    target_rank: int
    rank: int
    kernel_rank: int
    cokernel_free_rank: int
    torsion_invariants: tuple[int, ...]
    nonzero_invariants: tuple[int, ...]


@dataclass(frozen=True)
class ModuleGapProfile:
    """Fraction-field rank gap for a graph-cycle comparison map."""

    layer: str
    source_rank: int
    target_generic_rank: int
    image_rank: int
    kernel_rank: int
    cokernel_generic_rank: int


@dataclass(frozen=True)
class IngredientAudit:
    """Which ingredients are polygonal and which are presentation choices."""

    canonical_polygonal: tuple[str, ...]
    evaluation_dependent: tuple[str, ...]
    presentation_dependent: tuple[str, ...]


@dataclass(frozen=True)
class EarInsertionCertificate:
    """A chosen ear gives a cellular facet embedding into the next polygon."""

    source_n: int
    target_n: int
    variant: str
    source_word: tuple[object, ...]
    target_word: tuple[object, ...]
    source_root_edge: tuple[int, int] | None
    target_root_edge: tuple[int, int] | None
    inserted_after: int
    inserted_vertex: int
    vertex_relabelling: tuple[int, ...]
    fixed_diagonal: Diagonal
    ear_triangle: Triangle
    variable_images: tuple[object, ...]
    potential_delta: object
    vertex_map: tuple[int, ...]
    edge_map: tuple[tuple[int, int], ...]
    face_map: tuple[tuple[int, int], ...]
    f0: object
    f1: object
    f2: object
    image_vertex_count: int
    image_is_fixed_diagonal_facet: bool
    triangle_map_exact: bool
    cellular_map_constructed: bool
    potential_natural_up_to_ear: bool
    defects_natural: bool
    scope: str

    def verifies(self) -> bool:
        try:
            return self == _build_ear_insertion_certificate(
                self.source_n,
                self.variant,
                self.source_root_edge,
                self.inserted_after,
            )
        except (ArithmeticError, TypeError, ValueError):
            return False


# Backward-compatible name for the original rooted/unit-only entry point.
UnitInsertionCertificate = EarInsertionCertificate


@dataclass(frozen=True)
class SignedCompressionObstruction:
    """Small exact witness that signed deduplication is not root invariant."""

    n: int
    first_root_edge: tuple[int, int]
    second_root_edge: tuple[int, int]
    first_signed_count: int
    second_signed_count: int
    first_signed_defects: tuple[str, ...]
    second_signed_defects: tuple[str, ...]
    normalized_count: int
    conclusion: str


@dataclass(frozen=True)
class PolygonGapData:
    """One exact entry of the bounded ``n=5,6,7`` Work-70 panel."""

    n: int
    variant: str
    root_edge: tuple[int, int] | None
    cycle_root: int
    ring: object
    variables: tuple[object, ...]
    variable_keys: tuple[object, ...]

    triangulation_keys: tuple[TriangulationKey, ...]
    triangulations: tuple[tuple[Triangle, ...], ...]
    edges: tuple[tuple[int, int], ...]
    face_cycles: tuple[tuple[int, ...], ...]
    face_names: tuple[str, ...]

    potentials: tuple[object, ...]
    occurrence_defects: tuple[object, ...]
    signed_distinct_defects: tuple[object, ...]
    distinct_defects: tuple[object, ...]
    coefficient_atoms: tuple[object, ...]
    coefficient_matrix: object
    minimal_generator_indices: tuple[int, ...]

    occurrence_d1: object
    distinct_d1: object
    occurrence_to_distinct: object
    first_occurrence_section: object
    last_occurrence_section: object
    minimal_d1: object
    minimalize: object

    incidence: object
    cycle_basis: object
    face_boundaries: object
    face_to_cycles: object
    constant_syzygies: object
    cycles_to_constant: object
    faces_to_constant: object
    cycles_to_minimal_relations: object

    smith_profiles: tuple[tuple[str, IntegralMapProfile], ...]
    gap_profiles: tuple[ModuleGapProfile, ...]
    zero_occurrence_count: int
    graded_betti: tuple[tuple[int, int, int], ...]
    quotient_dimension: int
    resolution_description: str

    def smith_profile(self, name: str) -> IntegralMapProfile:
        """Return a named constant-map profile, failing on unknown names."""

        for profile_name, profile in self.smith_profiles:
            if profile_name == name:
                return profile
        raise KeyError(name)

    def gap_profile(self, layer: str) -> ModuleGapProfile:
        """Return a named module-rank gap, failing on unknown layers."""

        for profile in self.gap_profiles:
            if profile.layer == layer:
                return profile
        raise KeyError(layer)


def ingredient_audit() -> IngredientAudit:
    """Freeze the canonical/specialised split used by this bounded study."""

    return IngredientAudit(
        canonical_polygonal=(
            "cyclically labelled convex n-gon",
            "all triangulations encoded by noncrossing diagonal sets",
            "lex-oriented flip graph and its integral cycle lattice",
            "square and pentagon two-face boundaries",
            "telescoping potential-difference map on oriented flips",
        ),
        evaluation_dependent=(
            "triangle contribution to the potential",
            "coefficient atoms and polynomial grading",
            "defect ideal and its minimal graded resolution",
            "zero-defect occurrences after label specialization",
        ),
        presentation_dependent=(
            "orientation-sensitive signed deduplication",
            "first or last occurrence representative",
            "spanning-tree root used for fundamental-cycle coordinates",
            "marked boundary edge in the two-parameter specialization",
        ),
    )


def _validate_n(n: int) -> None:
    if type(n) is not int or n not in BOUNDED_N:
        raise ValueError("Work 70 is capped exactly at n in {5,6,7}")


def _validate_root_edge(n: int, root_edge: tuple[int, int] | None) \
        -> tuple[int, int]:
    if root_edge is None:
        root_edge = (1, 2)
    if (type(root_edge) is not tuple or len(root_edge) != 2
            or any(type(value) is not int for value in root_edge)):
        raise ValueError("root_edge must be an oriented boundary-edge tuple")
    source, target = root_edge
    if not (0 <= source < n and 0 <= target < n
            and target == (source + 1) % n):
        raise ValueError("root_edge must follow the positive boundary order")
    return root_edge


def rooted_label_word(n: int, root_edge: tuple[int, int] | None = None) \
        -> tuple[object, ...]:
    """The formal cyclic word with ``a,b`` on a marked oriented edge."""

    _validate_n(n)
    source, target = _validate_root_edge(n, root_edge)
    word: list[object] = [1] * n
    word[source] = "a"
    word[target] = "b"
    return tuple(word)


def _face_data(vertex_count: int, edges: Sequence[tuple[int, int]]) \
        -> tuple[tuple[tuple[int, ...], ...], object]:
    cycles = (_induced_cycles(vertex_count, edges, 4)
              + _induced_cycles(vertex_count, edges, 5))
    edge_index = {edge: index for index, edge in enumerate(edges)}
    boundaries = _column_matrix(
        ZZ,
        len(edges),
        tuple(_path_vector(cycle + (cycle[0],), edge_index)
              for cycle in cycles),
    )
    return cycles, boundaries


@lru_cache(maxsize=None)
def _build_ear_insertion_certificate(
    n: int,
    variant: str,
    root_edge: tuple[int, int] | None,
    inserted_after: int,
) -> EarInsertionCertificate:
    _validate_n(n)
    if n == 7:
        raise ValueError("the bounded panel does not insert beyond n=7")
    if variant not in VARIANTS:
        raise ValueError(f"variant must be one of {VARIANTS!r}")
    if type(inserted_after) is not int or not 0 <= inserted_after < n:
        raise ValueError("inserted_after must be a boundary vertex")

    source_root: tuple[int, int] | None = None
    target_root: tuple[int, int] | None = None
    source_word: tuple[object, ...] = tuple()
    target_word: tuple[object, ...] = tuple()
    if variant == ROOTED_TWO_PARAMETER:
        source_root = _validate_root_edge(n, root_edge)
        if inserted_after == source_root[0]:
            raise ValueError("insertion between a and b destroys the marked edge")
        source_word = rooted_label_word(n, source_root)
        target_word = tuple(
            source_word[:inserted_after + 1]
            + (1,)
            + source_word[inserted_after + 1:]
        )
        target_root = tuple(
            value + (1 if value > inserted_after else 0)
            for value in source_root
        )
        if target_word != rooted_label_word(n + 1, target_root):
            raise ArithmeticError("unit insertion failed to preserve the label word")
    elif root_edge is not None:
        raise ValueError("root_edge is data only for rooted-two-parameter")

    relabel = tuple(
        vertex if vertex <= inserted_after else vertex + 1
        for vertex in range(n)
    )
    inserted_vertex = inserted_after + 1
    right = relabel[(inserted_after + 1) % n]
    fixed_diagonal = tuple(sorted((inserted_after, right)))
    ear = tuple(sorted((inserted_after, inserted_vertex, right)))

    source_keys, source_triangles, source_edges = _stable_polygon(n)
    target_keys, target_triangles, target_edges = _stable_polygon(n + 1)
    target_key_index = {key: index for index, key in enumerate(target_keys)}

    def map_diagonal(diagonal: Diagonal) -> Diagonal:
        return tuple(sorted((relabel[diagonal[0]], relabel[diagonal[1]])))

    mapped_keys = tuple(
        tuple(sorted(tuple(map_diagonal(item) for item in key)
                     + (fixed_diagonal,)))
        for key in source_keys
    )
    try:
        vertex_map = tuple(target_key_index[key] for key in mapped_keys)
    except KeyError as error:
        raise ArithmeticError("ear insertion missed a target triangulation") from error
    f0 = matrix(ZZ, len(target_keys), len(source_keys), 0)
    for source, target in enumerate(vertex_map):
        f0[target, source] = 1

    target_edge_index = {edge: index for index, edge in enumerate(target_edges)}
    edge_map_rows = []
    f1 = matrix(ZZ, len(target_edges), len(source_edges), 0)
    for source_index, (source, target) in enumerate(source_edges):
        mapped = (vertex_map[source], vertex_map[target])
        canonical = tuple(sorted(mapped))
        try:
            target_index = target_edge_index[canonical]
        except KeyError as error:
            raise ArithmeticError("ear insertion missed a target flip") from error
        sign = 1 if mapped == canonical else -1
        edge_map_rows.append((target_index, sign))
        f1[target_index, source_index] = sign

    def incidence(vertex_count: int, edges: Sequence[tuple[int, int]]):
        answer = matrix(ZZ, vertex_count, len(edges), 0)
        for column, (source, target) in enumerate(edges):
            answer[source, column] = -1
            answer[target, column] = 1
        return answer

    source_incidence = incidence(len(source_keys), source_edges)
    target_incidence = incidence(len(target_keys), target_edges)
    source_faces, source_boundaries = _face_data(
        len(source_keys), source_edges
    )
    target_faces, target_boundaries = _face_data(
        len(target_keys), target_edges
    )
    face_map_rows = []
    f2 = matrix(ZZ, len(target_faces), len(source_faces), 0)
    for source_index in range(len(source_faces)):
        mapped_boundary = f1 * source_boundaries.column(source_index)
        matches = [
            (target_index, sign)
            for target_index in range(len(target_faces))
            for sign in (1, -1)
            if mapped_boundary == sign * target_boundaries.column(target_index)
        ]
        if len(matches) != 1:
            raise ArithmeticError("ear insertion did not identify one target face")
        target_index, sign = matches[0]
        face_map_rows.append((target_index, sign))
        f2[target_index, source_index] = sign

    (source_ring, source_variables, source_variable_keys, source_potentials,
     _source_atom, evaluated_source_root) = _evaluation(
        n, variant, source_triangles, source_root
    )
    (target_ring, target_variables, target_variable_keys, target_potentials,
     _target_atom, evaluated_target_root) = _evaluation(
        n + 1, variant, target_triangles, target_root
    )
    target_variable = dict(zip(target_variable_keys, target_variables))
    if variant == DIRECT_FACE_LABELS:
        variable_images = tuple(target_variable[relabel[index]]
                                for index in range(n))
        ear_delta = target_ring.one()
        for vertex in ear:
            ear_delta *= target_variable[vertex]
    elif variant == UNIVERSAL_TRIANGLE_VARIABLES:
        variable_images = tuple(
            target_variable[tuple(sorted(relabel[index] for index in triangle))]
            for triangle in source_variable_keys
        )
        ear_delta = target_variable[ear]
    else:
        variable_images = tuple(target_variables)
        labels = [target_ring.one()] * (n + 1)
        assert evaluated_target_root is not None
        labels[evaluated_target_root[0]] = target_variables[0]
        labels[evaluated_target_root[1]] = target_variables[1]
        ear_delta = target_ring.one()
        for vertex in ear:
            ear_delta *= labels[vertex]
    embedding = source_ring.hom(variable_images, target_ring)
    deltas = tuple(
        target_potentials[target] - embedding(source_potentials[source])
        for source, target in enumerate(vertex_map)
    )
    potential_natural = bool(deltas and all(
        delta == ear_delta for delta in deltas
    ))

    source_defects = tuple(
        source_potentials[source] - source_potentials[target]
        for source, target in source_edges
    )
    target_defects = tuple(
        target_potentials[source] - target_potentials[target]
        for source, target in target_edges
    )
    defects_natural = all(
        embedding(source_defects[source_index])
        == sign * target_defects[target_index]
        for source_index, (target_index, sign) in enumerate(edge_map_rows)
    )

    image_vertices = {
        index for index, key in enumerate(target_keys)
        if fixed_diagonal in key
    }
    triangle_exact = all(
        set(target_triangles[target])
        == ({tuple(sorted(relabel[vertex] for vertex in triangle))
             for triangle in source_triangles[source]} | {ear})
        for source, target in enumerate(vertex_map)
    )
    cellular = bool(
        target_incidence * f1 == f0 * source_incidence
        and target_boundaries * f2 == f1 * source_boundaries
    )
    _freeze(f0, f1, f2)
    result = EarInsertionCertificate(
        source_n=n,
        target_n=n + 1,
        variant=variant,
        source_word=source_word,
        target_word=target_word,
        source_root_edge=evaluated_source_root,
        target_root_edge=evaluated_target_root,
        inserted_after=inserted_after,
        inserted_vertex=inserted_vertex,
        vertex_relabelling=relabel,
        fixed_diagonal=fixed_diagonal,
        ear_triangle=ear,
        variable_images=variable_images,
        potential_delta=ear_delta,
        vertex_map=vertex_map,
        edge_map=tuple(edge_map_rows),
        face_map=tuple(face_map_rows),
        f0=f0,
        f1=f1,
        f2=f2,
        image_vertex_count=len(image_vertices),
        image_is_fixed_diagonal_facet=(
            set(vertex_map) == image_vertices
        ),
        triangle_map_exact=triangle_exact,
        cellular_map_constructed=cellular,
        potential_natural_up_to_ear=potential_natural,
        defects_natural=defects_natural,
        scope=(
            "the chosen insertion site gives a facet embedding through "
            "two-faces; a bare label word does not choose the site"
        ),
    )
    if not (result.image_is_fixed_diagonal_facet
            and result.triangle_map_exact
            and result.cellular_map_constructed
            and result.potential_natural_up_to_ear
            and result.defects_natural):
        raise ArithmeticError("the ear-facet embedding failed exact replay")
    return result


def ear_insertion_certificate(
    n: int,
    variant: str,
    inserted_after: int,
    *,
    root_edge: tuple[int, int] | None = None,
) -> EarInsertionCertificate:
    """Construct the chosen-site adjacent-polygon facet embedding."""

    return _build_ear_insertion_certificate(
        n, variant, root_edge, inserted_after
    )


def unit_insertion_certificate(
    n: int,
    root_edge: tuple[int, int] | None,
    inserted_after: int,
) -> UnitInsertionCertificate:
    """Backward-compatible rooted/unit wrapper for the ear embedding."""

    return ear_insertion_certificate(
        n,
        ROOTED_TWO_PARAMETER,
        inserted_after,
        root_edge=root_edge,
    )


@lru_cache(maxsize=None)
def _stable_polygon(n: int) -> tuple[
    tuple[TriangulationKey, ...],
    tuple[tuple[Triangle, ...], ...],
    tuple[tuple[int, int], ...],
]:
    """Triangulations and flips in diagonal-key rather than recursion order."""

    _validate_n(n)
    keyed = sorted(
        (
            tuple(sorted(triangulation_diagonals(triangulation, n))),
            tuple(sorted(tuple(sorted(triangle)) for triangle in triangulation)),
        )
        for triangulation in triangulations_convex_ngon(n)
    )
    keys = tuple(key for key, _ in keyed)
    triangulations = tuple(triangulation for _, triangulation in keyed)
    edges = []
    key_sets = tuple(set(key) for key in keys)
    for source, target in combinations(range(len(keys)), 2):
        if len(key_sets[source] ^ key_sets[target]) == 2:
            edges.append((source, target))
    return keys, triangulations, tuple(edges)


def _canonical_cycle(cycle: Sequence[int]) -> tuple[int, ...]:
    cycle = tuple(cycle)
    rotations = []
    for oriented in (cycle, tuple(reversed(cycle))):
        rotations.extend(
            oriented[index:] + oriented[:index]
            for index in range(len(oriented))
        )
    return min(rotations)


def _induced_cycles(vertex_count: int, edges: Sequence[tuple[int, int]],
                    length: int) -> tuple[tuple[int, ...], ...]:
    """All chordless cycles of a fixed small length, canonically oriented."""

    adjacency = {vertex: set() for vertex in range(vertex_count)}
    edge_set = set()
    for source, target in edges:
        adjacency[source].add(target)
        adjacency[target].add(source)
        edge_set.add(frozenset((source, target)))

    found: set[tuple[int, ...]] = set()

    def visit(start: int, path: tuple[int, ...]) -> None:
        if len(path) == length:
            if start not in adjacency[path[-1]]:
                return
            chosen = frozenset(path)
            induced = {edge for edge in edge_set if edge <= chosen}
            boundary = {
                frozenset((path[index], path[(index + 1) % length]))
                for index in range(length)
            }
            if induced == boundary:
                found.add(_canonical_cycle(path))
            return
        for neighbour in sorted(adjacency[path[-1]]):
            if neighbour not in path and neighbour >= start:
                visit(start, path + (neighbour,))

    for start in range(vertex_count):
        visit(start, (start,))
    return tuple(sorted(found))


def _column_matrix(base_ring, nrows: int,
                   columns: Sequence[Sequence[object]]) -> object:
    if not columns:
        return matrix(base_ring, nrows, 0)
    if any(len(column) != nrows for column in columns):
        raise ValueError("column lengths differ")
    return matrix(
        base_ring,
        nrows,
        len(columns),
        lambda row, column: base_ring(columns[column][row]),
    )


def _tree_path(adjacency: dict[int, list[int]], start: int,
               target: int) -> tuple[int, ...]:
    queue = [start]
    parent: dict[int, int | None] = {start: None}
    for vertex in queue:
        if vertex == target:
            break
        for neighbour in sorted(adjacency[vertex]):
            if neighbour not in parent:
                parent[neighbour] = vertex
                queue.append(neighbour)
    if target not in parent:
        raise ArithmeticError("tree path requested in a disconnected graph")
    reversed_path = []
    current: int | None = target
    while current is not None:
        reversed_path.append(current)
        current = parent[current]
    return tuple(reversed(reversed_path))


def _path_vector(path: Sequence[int],
                 edge_index: dict[tuple[int, int], int]) -> tuple[int, ...]:
    result = [0] * len(edge_index)
    for source, target in zip(path, path[1:]):
        if (source, target) in edge_index:
            result[edge_index[(source, target)]] += 1
        elif (target, source) in edge_index:
            result[edge_index[(target, source)]] -= 1
        else:
            raise ArithmeticError("cycle contains a non-edge")
    return tuple(result)


def _fundamental_cycle_basis(vertex_count: int,
                             edges: Sequence[tuple[int, int]],
                             root: int) -> object:
    adjacency = {vertex: [] for vertex in range(vertex_count)}
    for source, target in edges:
        adjacency[source].append(target)
        adjacency[target].append(source)

    queue = [root]
    seen = {root}
    tree_edges: set[tuple[int, int]] = set()
    for vertex in queue:
        for neighbour in sorted(adjacency[vertex]):
            if neighbour not in seen:
                seen.add(neighbour)
                queue.append(neighbour)
                tree_edges.add(tuple(sorted((vertex, neighbour))))
    if len(seen) != vertex_count:
        raise ArithmeticError("flip graph is disconnected")

    tree_adjacency = {vertex: [] for vertex in range(vertex_count)}
    for source, target in tree_edges:
        tree_adjacency[source].append(target)
        tree_adjacency[target].append(source)
    edge_index = {edge: index for index, edge in enumerate(edges)}
    columns = []
    for source, target in edges:
        if (source, target) in tree_edges:
            continue
        path = (source, target) + _tree_path(
            tree_adjacency, target, source)[1:]
        columns.append(_path_vector(path, edge_index))
    return _column_matrix(ZZ, len(edges), columns)


def _integral_solution(left, right) -> object:
    solution = matrix(QQ, left).solve_right(matrix(QQ, right))
    if any(entry.denominator() != 1 for entry in solution.list()):
        raise ArithmeticError("comparison coordinates were not integral")
    return matrix(
        ZZ,
        solution.nrows(),
        solution.ncols(),
        [ZZ(entry) for entry in solution.list()],
    )


def _smith_profile(comparison) -> IntegralMapProfile:
    integral = matrix(ZZ, comparison)
    if integral.nrows() == 0 or integral.ncols() == 0:
        diagonal: tuple[int, ...] = tuple()
    else:
        smith, _, _ = integral.smith_form()
        diagonal = tuple(
            abs(int(smith[index, index]))
            for index in range(min(smith.nrows(), smith.ncols()))
            if smith[index, index] != 0
        )
    rank = len(diagonal)
    return IntegralMapProfile(
        source_rank=integral.ncols(),
        target_rank=integral.nrows(),
        rank=rank,
        kernel_rank=integral.ncols() - rank,
        cokernel_free_rank=integral.nrows() - rank,
        torsion_invariants=tuple(value for value in diagonal if value != 1),
        nonzero_invariants=diagonal,
    )


def _evaluation(
    n: int,
    variant: str,
    triangulations: Sequence[Sequence[Triangle]],
    root_edge: tuple[int, int] | None,
) -> tuple[
    object,
    tuple[object, ...],
    tuple[object, ...],
    tuple[object, ...],
    Callable[[tuple[int, ...]], object],
    tuple[int, int] | None,
]:
    """Ring, variables, keys, potentials, and coefficient-atom map."""

    if variant == DIRECT_FACE_LABELS:
        ring = PolynomialRing(
            QQ, names=tuple(f"x{index}" for index in range(n)),
            order="degrevlex",
        )
        variables = tuple(ring.gens())
        variable_keys: tuple[object, ...] = tuple(range(n))
        potentials = tuple(
            sum(
                (variables[i] * variables[j] * variables[k]
                 for i, j, k in triangulation),
                ring.zero(),
            )
            for triangulation in triangulations
        )

        def atom_of_exponent(exponent: tuple[int, ...]) -> object:
            support = tuple(
                index for index, power in enumerate(exponent) if power
            )
            if (len(support) != 3
                    or any(exponent[index] != 1 for index in support)):
                raise ArithmeticError("unexpected direct-label monomial")
            return support

        return (ring, variables, variable_keys, potentials,
                atom_of_exponent, None)

    if variant == UNIVERSAL_TRIANGLE_VARIABLES:
        triangle_keys = tuple(combinations(range(n), 3))
        names = tuple(
            "t_" + "_".join(map(str, triangle))
            for triangle in triangle_keys
        )
        ring = PolynomialRing(QQ, names=names, order="degrevlex")
        variables = tuple(ring.gens())
        triangle_variable = dict(zip(triangle_keys, variables))
        potentials = tuple(
            sum(
                (triangle_variable[tuple(triangle)]
                 for triangle in triangulation),
                ring.zero(),
            )
            for triangulation in triangulations
        )

        def atom_of_exponent(exponent: tuple[int, ...]) -> object:
            support = tuple(
                index for index, power in enumerate(exponent) if power
            )
            if len(support) != 1 or exponent[support[0]] != 1:
                raise ArithmeticError("unexpected triangle-variable monomial")
            return triangle_keys[support[0]]

        return (ring, variables, triangle_keys, potentials,
                atom_of_exponent, None)

    if variant == ROOTED_TWO_PARAMETER:
        validated_root = _validate_root_edge(n, root_edge)
        ring = PolynomialRing(QQ, names=("a", "b"), order="degrevlex")
        a, b = ring.gens()
        labels = [ring.one()] * n
        labels[validated_root[0]] = a
        labels[validated_root[1]] = b
        potentials = tuple(
            sum(
                (labels[i] * labels[j] * labels[k]
                 for i, j, k in triangulation),
                ring.zero(),
            )
            for triangulation in triangulations
        )

        def atom_of_exponent(exponent: tuple[int, ...]) -> object:
            return tuple(exponent)

        return (ring, (a, b), ("a", "b"), potentials,
                atom_of_exponent, validated_root)

    raise ValueError(f"unknown Work-70 variant: {variant!r}")


def _polynomial_terms(polynomial, atom_of_exponent) -> tuple:
    return tuple(sorted(
        (
            atom_of_exponent(tuple(int(value) for value in exponent)),
            QQ(coefficient),
        )
        for exponent, coefficient in polynomial.dict().items()
    ))


def _normalise_polynomial(polynomial, atom_of_exponent) -> tuple[object, int]:
    if polynomial == 0:
        raise ValueError("zero has no projective sign normalisation")
    terms = _polynomial_terms(polynomial, atom_of_exponent)
    if terms[0][1] > 0:
        return polynomial, 1
    return -polynomial, -1


def _coefficient_data(distinct_defects, atom_of_exponent) \
        -> tuple[tuple[object, ...], object]:
    exponent_by_atom = {}
    for polynomial in distinct_defects:
        for exponent in polynomial.dict():
            exponent_tuple = tuple(int(value) for value in exponent)
            atom = atom_of_exponent(exponent_tuple)
            previous = exponent_by_atom.setdefault(atom, exponent_tuple)
            if previous != exponent_tuple:
                raise ArithmeticError("coefficient atom identifies two monomials")
    atoms = tuple(sorted(exponent_by_atom))
    coefficients = matrix(ZZ, len(atoms), len(distinct_defects), 0)
    for row, atom in enumerate(atoms):
        exponent = exponent_by_atom[atom]
        for column, polynomial in enumerate(distinct_defects):
            coefficient = QQ(polynomial[exponent])
            if coefficient.denominator() != 1:
                raise ArithmeticError("expected integral defect coefficients")
            coefficients[row, column] = ZZ(coefficient)
    return atoms, coefficients


def _independent_columns(coefficients) -> tuple[int, ...]:
    selected: list[int] = []
    rank = 0
    for column in range(coefficients.ncols()):
        candidate = coefficients.matrix_from_columns(selected + [column])
        candidate_rank = candidate.rank()
        if candidate_rank > rank:
            selected.append(column)
            rank = candidate_rank
    return tuple(selected)


_RESOLUTION_CACHE: dict[
    tuple[int, str], tuple[tuple[tuple[int, int, int], ...], int, str]
] = {}


def _graded_resolution(n: int, variant: str, ring, distinct_defects,
                       coefficient_rank: int) \
        -> tuple[tuple[tuple[int, int, int], ...], int, str]:
    """Compute or replay the exact resolution appropriate to the variant."""

    cache_key = (n, variant)
    if cache_key in _RESOLUTION_CACHE:
        return _RESOLUTION_CACHE[cache_key]

    if variant == UNIVERSAL_TRIANGLE_VARIABLES:
        # Independent linear forms extend to a linear coordinate basis, so
        # their quotient resolution is the exact Koszul resolution.
        betti = tuple(
            (homological, homological, comb(coefficient_rank, homological))
            for homological in range(coefficient_rank + 1)
        )
        dimension = ring.ngens() - coefficient_rank
        description = (
            "Koszul resolution of the independently certified linear forms"
        )
    elif variant == ROOTED_TWO_PARAMETER:
        homogenized = PolynomialRing(
            QQ, names=("a", "b", "h"), order="degrevlex"
        )
        a, b, h = homogenized.gens()
        ideal = homogenized.ideal(a - h, b - h)
        resolution = ideal.graded_free_resolution()
        betti = tuple(
            (homological, degree, int(multiplicity))
            for homological in range(len(resolution) + 1)
            for degree, multiplicity in sorted(
                resolution.betti(homological).items()
            )
        )
        dimension = ring.ideal(distinct_defects).dimension()
        description = "standard homogenisation <a-h,b-h> over QQ[a,b,h]"
    else:
        ideal = ring.ideal(distinct_defects)
        resolution = ideal.graded_free_resolution()
        betti = tuple(
            (homological, degree, int(multiplicity))
            for homological in range(len(resolution) + 1)
            for degree, multiplicity in sorted(
                resolution.betti(homological).items()
            )
        )
        dimension = ideal.dimension()
        description = "Singular minimal graded resolution of the cubic ideal"

    result = (betti, int(dimension), description)
    _RESOLUTION_CACHE[cache_key] = result
    return result


def _freeze(*matrices) -> None:
    for displayed in matrices:
        displayed.set_immutable()


def build_polygon_gap(
    n: int,
    variant: str,
    *,
    root_edge: tuple[int, int] | None = None,
    cycle_root: int = 0,
) -> PolygonGapData:
    """Construct one exact bounded polygon-to-defect comparison package."""

    _validate_n(n)
    if variant not in VARIANTS:
        raise ValueError(f"variant must be one of {VARIANTS!r}")
    if variant != ROOTED_TWO_PARAMETER and root_edge is not None:
        raise ValueError("root_edge is data only for rooted-two-parameter")

    keys, triangulations, edges = _stable_polygon(n)
    vertex_count = len(keys)
    if type(cycle_root) is not int or not 0 <= cycle_root < vertex_count:
        raise ValueError("cycle_root must index a triangulation")
    (ring, variables, variable_keys, potentials, atom_of_exponent,
     validated_root) = _evaluation(
        n, variant, triangulations, root_edge
    )

    occurrence_defects = tuple(
        potentials[source] - potentials[target]
        for source, target in edges
    )
    signed_distinct = tuple(sorted(
        {defect for defect in occurrence_defects if defect != 0},
        key=lambda polynomial: _polynomial_terms(
            polynomial, atom_of_exponent
        ),
    ))
    normalised_occurrences = []
    for defect in occurrence_defects:
        if defect == 0:
            normalised_occurrences.append(None)
        else:
            normalised_occurrences.append(
                _normalise_polynomial(defect, atom_of_exponent)
            )
    distinct_defects = tuple(sorted(
        {pair[0] for pair in normalised_occurrences if pair is not None},
        key=lambda polynomial: _polynomial_terms(
            polynomial, atom_of_exponent
        ),
    ))
    distinct_index = {
        polynomial: index for index, polynomial in enumerate(distinct_defects)
    }

    edge_count = len(edges)
    distinct_count = len(distinct_defects)
    occurrence_to_distinct = matrix(ZZ, distinct_count, edge_count, 0)
    first_occurrence: list[int | None] = [None] * distinct_count
    last_occurrence: list[int | None] = [None] * distinct_count
    for occurrence, pair in enumerate(normalised_occurrences):
        if pair is None:
            continue
        normalised, sign = pair
        defect_class = distinct_index[normalised]
        occurrence_to_distinct[defect_class, occurrence] = sign
        if first_occurrence[defect_class] is None:
            first_occurrence[defect_class] = occurrence
        last_occurrence[defect_class] = occurrence
    if any(index is None for index in first_occurrence + last_occurrence):
        raise ArithmeticError("a defect class has no occurrence")

    first_section = matrix(ZZ, edge_count, distinct_count, 0)
    last_section = matrix(ZZ, edge_count, distinct_count, 0)
    for defect_class in range(distinct_count):
        first = int(first_occurrence[defect_class])
        last = int(last_occurrence[defect_class])
        first_section[first, defect_class] = occurrence_to_distinct[
            defect_class, first
        ]
        last_section[last, defect_class] = occurrence_to_distinct[
            defect_class, last
        ]

    occurrence_d1 = matrix(ring, 1, edge_count, occurrence_defects)
    distinct_d1 = matrix(ring, 1, distinct_count, distinct_defects)
    coefficient_atoms, coefficients = _coefficient_data(
        distinct_defects, atom_of_exponent
    )
    minimal_indices = _independent_columns(coefficients)
    coefficient_rank = len(minimal_indices)
    generator_coefficients = coefficients.matrix_from_columns(minimal_indices)
    minimalize = matrix(QQ, generator_coefficients).solve_right(
        matrix(QQ, coefficients)
    )
    minimal_generators = tuple(
        distinct_defects[index] for index in minimal_indices
    )
    minimal_d1 = matrix(ring, 1, coefficient_rank, minimal_generators)

    incidence = matrix(ZZ, vertex_count, edge_count, 0)
    for occurrence, (source, target) in enumerate(edges):
        incidence[source, occurrence] = -1
        incidence[target, occurrence] = 1
    cycle_basis = _fundamental_cycle_basis(
        vertex_count, edges, cycle_root
    )

    squares = _induced_cycles(vertex_count, edges, 4)
    pentagons = _induced_cycles(vertex_count, edges, 5)
    face_cycles = squares + pentagons
    face_names = (
        tuple(f"square-{index}" for index in range(len(squares)))
        + tuple(f"pentagon-{index}" for index in range(len(pentagons)))
    )
    edge_index = {edge: index for index, edge in enumerate(edges)}
    face_columns = [
        _path_vector(cycle + (cycle[0],), edge_index)
        for cycle in face_cycles
    ]
    face_boundaries = _column_matrix(ZZ, edge_count, face_columns)
    face_to_cycles = _integral_solution(cycle_basis, face_boundaries)

    constant_syzygies = matrix(
        ZZ, coefficients.right_kernel_matrix().transpose()
    )
    distinct_cycles = occurrence_to_distinct * cycle_basis
    cycles_to_constant = _integral_solution(
        constant_syzygies, distinct_cycles
    )
    faces_to_constant = cycles_to_constant * face_to_cycles
    cycles_to_minimal = (
        matrix(QQ, minimalize)
        * matrix(QQ, occurrence_to_distinct)
        * matrix(QQ, cycle_basis)
    )

    # Literal factorisations and cellular identities.  Fail closed here so a
    # displayed rank can never survive a broken typed map.
    if (distinct_d1 * matrix(ring, occurrence_to_distinct)
            != occurrence_d1):
        raise ArithmeticError("occurrence-to-defect factorisation failed")
    if occurrence_to_distinct * first_section \
            != matrix.identity(ZZ, distinct_count):
        raise ArithmeticError("first representatives do not form a section")
    if occurrence_to_distinct * last_section \
            != matrix.identity(ZZ, distinct_count):
        raise ArithmeticError("last representatives do not form a section")
    if (minimal_d1 * matrix(ring, minimalize) != distinct_d1):
        raise ArithmeticError("minimal constant generator map failed")
    if incidence * cycle_basis != matrix(
            ZZ, vertex_count, cycle_basis.ncols(), 0):
        raise ArithmeticError("fundamental columns are not graph cycles")
    if incidence * face_boundaries != matrix(
            ZZ, vertex_count, face_boundaries.ncols(), 0):
        raise ArithmeticError("two-face columns have nonzero boundary")
    if cycle_basis * face_to_cycles != face_boundaries:
        raise ArithmeticError("face-to-cycle coordinates failed")
    if occurrence_d1 * matrix(ring, cycle_basis) != matrix(
            ring, 1, cycle_basis.ncols(), 0):
        raise ArithmeticError("potential differences do not telescope")
    if coefficients * constant_syzygies != matrix(
            ZZ, coefficients.nrows(), constant_syzygies.ncols(), 0):
        raise ArithmeticError("constant relation lattice is not in the kernel")
    if constant_syzygies * cycles_to_constant != distinct_cycles:
        raise ArithmeticError("cycle-to-constant relation map failed")
    if (constant_syzygies * faces_to_constant
            != occurrence_to_distinct * face_boundaries):
        raise ArithmeticError("face-to-defect relation map failed")
    if cycles_to_minimal != matrix(
            QQ, coefficient_rank, cycle_basis.ncols(), 0):
        raise ArithmeticError("minimal generator cycle map should be zero")

    beta = cycle_basis.ncols()
    constant_rank = constant_syzygies.ncols()
    distinct_cycle_rank = distinct_cycles.rank()
    smith_profiles = (
        ("faces-to-cycles", _smith_profile(face_to_cycles)),
        ("cycles-to-occurrences", _smith_profile(cycle_basis)),
        ("occurrences-to-distinct", _smith_profile(
            occurrence_to_distinct)),
        ("constant-to-distinct", _smith_profile(constant_syzygies)),
        ("cycles-to-constant", _smith_profile(cycles_to_constant)),
        ("faces-to-constant", _smith_profile(faces_to_constant)),
    )
    gap_profiles = (
        ModuleGapProfile(
            layer="raw-occurrence-syzygies",
            source_rank=beta,
            target_generic_rank=edge_count - 1,
            image_rank=beta,
            kernel_rank=0,
            cokernel_generic_rank=edge_count - 1 - beta,
        ),
        ModuleGapProfile(
            layer="constant-distinct-relations",
            source_rank=beta,
            target_generic_rank=constant_rank,
            image_rank=cycles_to_constant.rank(),
            kernel_rank=beta - cycles_to_constant.rank(),
            cokernel_generic_rank=(
                constant_rank - cycles_to_constant.rank()
            ),
        ),
        ModuleGapProfile(
            layer="all-distinct-syzygies",
            source_rank=beta,
            target_generic_rank=distinct_count - 1,
            image_rank=distinct_cycle_rank,
            kernel_rank=beta - distinct_cycle_rank,
            cokernel_generic_rank=distinct_count - 1 - distinct_cycle_rank,
        ),
        ModuleGapProfile(
            layer="minimal-generator-syzygies",
            source_rank=beta,
            target_generic_rank=coefficient_rank - 1,
            image_rank=0,
            kernel_rank=beta,
            cokernel_generic_rank=coefficient_rank - 1,
        ),
    )

    graded_betti, quotient_dimension, resolution_description = \
        _graded_resolution(
            n, variant, ring, distinct_defects, coefficient_rank
        )

    _freeze(
        coefficients,
        occurrence_d1,
        distinct_d1,
        occurrence_to_distinct,
        first_section,
        last_section,
        minimal_d1,
        minimalize,
        incidence,
        cycle_basis,
        face_boundaries,
        face_to_cycles,
        constant_syzygies,
        cycles_to_constant,
        faces_to_constant,
        cycles_to_minimal,
    )
    return PolygonGapData(
        n=n,
        variant=variant,
        root_edge=validated_root,
        cycle_root=cycle_root,
        ring=ring,
        variables=variables,
        variable_keys=variable_keys,
        triangulation_keys=keys,
        triangulations=triangulations,
        edges=edges,
        face_cycles=face_cycles,
        face_names=face_names,
        potentials=potentials,
        occurrence_defects=occurrence_defects,
        signed_distinct_defects=signed_distinct,
        distinct_defects=distinct_defects,
        coefficient_atoms=coefficient_atoms,
        coefficient_matrix=coefficients,
        minimal_generator_indices=minimal_indices,
        occurrence_d1=occurrence_d1,
        distinct_d1=distinct_d1,
        occurrence_to_distinct=occurrence_to_distinct,
        first_occurrence_section=first_section,
        last_occurrence_section=last_section,
        minimal_d1=minimal_d1,
        minimalize=minimalize,
        incidence=incidence,
        cycle_basis=cycle_basis,
        face_boundaries=face_boundaries,
        face_to_cycles=face_to_cycles,
        constant_syzygies=constant_syzygies,
        cycles_to_constant=cycles_to_constant,
        faces_to_constant=faces_to_constant,
        cycles_to_minimal_relations=cycles_to_minimal,
        smith_profiles=smith_profiles,
        gap_profiles=gap_profiles,
        zero_occurrence_count=sum(
            defect == 0 for defect in occurrence_defects
        ),
        graded_betti=graded_betti,
        quotient_dimension=quotient_dimension,
        resolution_description=resolution_description,
    )


def build_bounded_panel() -> tuple[PolygonGapData, ...]:
    """All nine declared Work-70 cases and no polygon beyond the heptagon."""

    return tuple(
        build_polygon_gap(n, variant)
        for variant in VARIANTS
        for n in BOUNDED_N
    )


def signed_compression_obstruction() -> SignedCompressionObstruction:
    """The historical Work-53 hexagon witness for root-sensitive counts."""

    first = build_polygon_gap(
        6, ROOTED_TWO_PARAMETER, root_edge=(0, 1)
    )
    second = build_polygon_gap(
        6, ROOTED_TWO_PARAMETER, root_edge=(1, 2)
    )
    if not (
        len(first.signed_distinct_defects) == 3
        and len(second.signed_distinct_defects) == 6
        and len(first.distinct_defects) == len(second.distinct_defects) == 3
    ):
        raise ArithmeticError("historical signed-root obstruction changed")
    return SignedCompressionObstruction(
        n=6,
        first_root_edge=(0, 1),
        second_root_edge=(1, 2),
        first_signed_count=len(first.signed_distinct_defects),
        second_signed_count=len(second.signed_distinct_defects),
        first_signed_defects=tuple(map(str, first.signed_distinct_defects)),
        second_signed_defects=tuple(map(str, second.signed_distinct_defects)),
        normalized_count=len(first.distinct_defects),
        conclusion=(
            "the Work-53 six-signed-generator compression is an invariant "
            "of its named rooted, lex-oriented presentation, not of the "
            "unrooted hexagon or a choice-free adjacent-n construction"
        ),
    )


__all__ = [
    "DIRECT_FACE_LABELS",
    "UNIVERSAL_TRIANGLE_VARIABLES",
    "ROOTED_TWO_PARAMETER",
    "VARIANTS",
    "BOUNDED_N",
    "IntegralMapProfile",
    "ModuleGapProfile",
    "IngredientAudit",
    "EarInsertionCertificate",
    "UnitInsertionCertificate",
    "SignedCompressionObstruction",
    "PolygonGapData",
    "ingredient_audit",
    "rooted_label_word",
    "ear_insertion_certificate",
    "unit_insertion_certificate",
    "build_polygon_gap",
    "build_bounded_panel",
    "signed_compression_obstruction",
]
