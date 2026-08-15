"""Incidence topology of the three bounded natural rewrite complexes.

Work 50 supplies finite cellular chain complexes with genuine occurrence
2-cells and natural 3-generators.  This module asks the stricter topological
questions that chain homology alone cannot answer.  It verifies every
2-boundary as an embedded circle and every attached 3-boundary support as a
connected closed combinatorial 2-sphere.  The resulting finite incidence
posets pass the declared CW-poset/regular-cell screen and hence support the
corresponding abstract regular CW realization; no preferred geometric
embedding or canonical homeomorphism is supplied.

The *whole* realizations are not pure and are not pseudomanifolds.  Local
homology is consequently reported cell by cell from the strict-coface
incidence-star chain complex, rather than inferred from a manifold slogan.
Deleting any one natural 3-cell gives ``H0=Z, H1=0, H2=Z, H3=0`` by the
private-coordinate argument, but neither the deletion nor the omitted class
is called a punctured ball or a fundamental boundary class.

An explicit augmented chain contraction is also checked.  This is an
algebraic contraction of cellular chains; no discrete-Morse matching, simple
collapse, simple-homotopy equivalence, or topological contraction is claimed.
"""

from __future__ import annotations

from collections import Counter
from dataclasses import dataclass, field
from itertools import combinations
from typing import Iterable, Sequence

from .polygraph import X
from .polygraph3 import NaturalThreeComplex, NaturalThreeTower
from .rewrite_tower import DEFAULT_BOUNDS


__all__ = [
    "IntegralHomologyGroup",
    "CellReference",
    "CellularChainCertificate",
    "TwoCellBoundaryCertificate",
    "ThreeCellBoundaryCertificate",
    "LocalIncidenceCertificate",
    "AlgebraicContractionCertificate",
    "WholeComplexClassification",
    "DeletionClassification",
    "StageTopologyCertificate",
    "CellularTopologyCampaign",
    "audit_natural_three_complex",
    "classify_three_cell_deletion",
    "build_cellular_topology_campaign",
]


def _exact_int(value: object, name: str, *, nonnegative: bool = True) -> int:
    if type(value) is not int:
        raise TypeError(f"{name} must be an exact integer")
    if nonnegative and value < 0:
        raise ValueError(f"{name} must be nonnegative")
    return value


@dataclass(frozen=True)
class IntegralHomologyGroup:
    free_rank: int
    torsion: tuple[int, ...] = tuple()

    def __post_init__(self) -> None:
        _exact_int(self.free_rank, "free rank")
        if type(self.torsion) is not tuple or any(
                type(value) is not int or value <= 1 for value in self.torsion):
            raise TypeError("torsion invariants must be an immutable tuple > 1")


ZERO_GROUP = IntegralHomologyGroup(0)
Z_GROUP = IntegralHomologyGroup(1)


@dataclass(frozen=True, order=True)
class CellReference:
    dimension: int
    index: int

    def __post_init__(self) -> None:
        if type(self.dimension) is not int or self.dimension not in range(4):
            raise ValueError("cell dimension must lie in 0..3")
        _exact_int(self.index, "cell index")


@dataclass
class CellularChainCertificate:
    cell_counts: tuple[int, int, int, int]
    differential_ranks: tuple[int, int, int]
    d1: object = field(repr=False)
    d2: object = field(repr=False)
    d3: object = field(repr=False)
    euler_characteristic: int = 0
    homology: tuple[IntegralHomologyGroup, ...] = tuple()
    chain_products_zero: bool = False

    def __post_init__(self) -> None:
        if (type(self.cell_counts) is not tuple or len(self.cell_counts) != 4
                or any(type(value) is not int or value < 0
                       for value in self.cell_counts)):
            raise TypeError("cell counts must be four nonnegative exact integers")
        if (type(self.differential_ranks) is not tuple
                or len(self.differential_ranks) != 3
                or any(type(value) is not int or value < 0
                       for value in self.differential_ranks)):
            raise TypeError("differential ranks must be three exact integers")
        if type(self.euler_characteristic) is not int:
            raise TypeError("Euler characteristic must be exact")
        if (type(self.homology) is not tuple or len(self.homology) != 4
                or any(not isinstance(value, IntegralHomologyGroup)
                       for value in self.homology)):
            raise TypeError("homology must contain H0 through H3")
        if type(self.chain_products_zero) is not bool:
            raise TypeError("chain-products flag must be Boolean")


@dataclass(frozen=True)
class TwoCellBoundaryCertificate:
    cell: CellReference
    signed_edges: tuple[int, ...]
    cyclic_vertices: tuple[int, ...]
    embedded_circle: bool
    unit_edge_coefficients: bool

    def __post_init__(self) -> None:
        if self.cell.dimension != 2:
            raise ValueError("a 2-boundary certificate needs a 2-cell")
        if type(self.signed_edges) is not tuple or len(self.signed_edges) < 2:
            raise ValueError("a cellular circle needs at least two edges")
        if type(self.cyclic_vertices) is not tuple:
            raise TypeError("cyclic vertices must be immutable")
        if any(type(flag) is not bool for flag in (
                self.embedded_circle, self.unit_edge_coefficients)):
            raise TypeError("2-boundary classifications must be Boolean")


@dataclass(frozen=True)
class ThreeCellBoundaryCertificate:
    cell: CellReference
    private_face: int
    face_indices: tuple[int, ...]
    face_coefficients: tuple[int, ...]
    edge_indices: tuple[int, ...]
    vertex_indices: tuple[int, ...]
    connected: bool
    edge_degree_distribution: tuple[tuple[int, int], ...]
    cyclic_vertex_links: bool
    euler_characteristic: int
    boundary_homology: tuple[IntegralHomologyGroup, ...]
    closed_oriented_manifold: bool
    combinatorial_two_sphere: bool

    def __post_init__(self) -> None:
        if self.cell.dimension != 3:
            raise ValueError("a 3-boundary certificate needs a 3-cell")
        _exact_int(self.private_face, "private face")
        for value in (self.face_indices, self.face_coefficients,
                      self.edge_indices, self.vertex_indices):
            if type(value) is not tuple:
                raise TypeError("3-boundary supports must be immutable tuples")
        if len(self.face_indices) != len(self.face_coefficients):
            raise ValueError("face support and coefficient tuples disagree")
        if any(type(flag) is not bool for flag in (
                self.connected, self.cyclic_vertex_links,
                self.closed_oriented_manifold, self.combinatorial_two_sphere)):
            raise TypeError("3-boundary classifications must be Boolean")
        if type(self.euler_characteristic) is not int:
            raise TypeError("boundary Euler characteristic must be exact")


@dataclass(frozen=True)
class LocalIncidenceCertificate:
    cell: CellReference
    strict_cofaces: tuple[CellReference, ...]
    coface_chain_counts: tuple[int, int, int, int]
    differential_ranks: tuple[int, int, int]
    local_homology: tuple[IntegralHomologyGroup, ...]
    chain_products_zero: bool
    source: str

    def __post_init__(self) -> None:
        if type(self.strict_cofaces) is not tuple or tuple(
                sorted(self.strict_cofaces)) != self.strict_cofaces:
            raise ValueError("strict cofaces must be a sorted immutable tuple")
        if (type(self.coface_chain_counts) is not tuple
                or len(self.coface_chain_counts) != 4):
            raise ValueError("local coface chains need dimensions zero through three")
        if (type(self.differential_ranks) is not tuple
                or len(self.differential_ranks) != 3):
            raise ValueError("local differential ranks need d1,d2,d3")
        if (type(self.local_homology) is not tuple
                or len(self.local_homology) != 4):
            raise ValueError("local homology needs H0 through H3")
        if type(self.chain_products_zero) is not bool:
            raise TypeError("local chain flag must be Boolean")
        if type(self.source) is not str or not self.source:
            raise TypeError("local-homology source must be named")


@dataclass(frozen=True)
class AlgebraicContractionCertificate:
    normal_vertex: int
    s0_shape: tuple[int, int]
    s1_shape: tuple[int, int]
    s2_shape: tuple[int, int]
    degree_zero_identity: bool
    degree_one_identity: bool
    degree_two_identity: bool
    degree_three_identity: bool
    augmented_chain_contraction: bool
    discrete_morse_matching_certified: bool
    simple_homotopy_certified: bool
    topological_contraction_certified: bool


@dataclass(frozen=True)
class WholeComplexClassification:
    regular_cell_screen: bool
    cw_poset_intervals_spherical: bool
    purity: bool
    orphan_counts_by_dimension: tuple[int, int, int]
    codimension_one_incidence_distribution: tuple[tuple[int, int], ...]
    boundary_face_count: int
    overfull_face_count: int
    top_adjacency_components: int
    strongly_connected_top_stratum: bool
    closed_pseudomanifold: bool
    pseudomanifold_with_boundary: bool
    manifold_claimed: bool


@dataclass(frozen=True)
class DeletionClassification:
    removed_cell: CellReference
    private_face: int
    omitted_cycle: tuple[tuple[int, int], ...]
    retained_column_count: int
    cell_counts: tuple[int, int, int, int]
    euler_characteristic: int
    homology: tuple[IntegralHomologyGroup, ...]
    retained_columns_independent: bool
    retained_columns_annihilated_by_private_coordinate: bool
    omitted_cycle_primitive: bool
    separator_value: int
    regular_cell_screen: bool
    purity: bool
    orphan_counts_by_dimension: tuple[int, int, int]
    codimension_one_incidence_distribution: tuple[tuple[int, int], ...]
    top_adjacency_components: int
    local_cell_count: int
    changed_local_cells_recomputed: int
    local_profile_counts: tuple[tuple[tuple, int], ...]
    all_local_chain_products_zero: bool
    all_local_homology_torsion_free: bool
    all_local_euler_identities: bool
    closed_pseudomanifold: bool
    pseudomanifold_with_boundary: bool
    same_homology_as_punctured_three_ball: bool
    punctured_three_ball_claimed: bool
    fundamental_boundary_class_claimed: bool


@dataclass
class StageTopologyCertificate:
    bound: tuple[int, int]
    chain: CellularChainCertificate
    two_boundaries: tuple[TwoCellBoundaryCertificate, ...]
    three_boundaries: tuple[ThreeCellBoundaryCertificate, ...]
    whole: WholeComplexClassification
    local_incidence: tuple[LocalIncidenceCertificate, ...]
    local_profile_counts: tuple[tuple[tuple, int], ...]
    contraction: AlgebraicContractionCertificate
    deletions: tuple[DeletionClassification, ...]
    exact_nonclaims: tuple[str, ...]

    def verifies(self, complex_: NaturalThreeComplex) -> bool:
        if not isinstance(complex_, NaturalThreeComplex):
            raise TypeError("stage verification needs a NaturalThreeComplex")
        if self.bound != complex_.stage.bound or self.chain != _chain_certificate(complex_):
            return False
        inventory = _inventory(complex_)
        expected_two = tuple(_two_boundary(complex_, index)
                             for index in range(len(complex_.stage.cells)))
        expected_three = tuple(_three_boundary(complex_, inventory, index)
                               for index in range(len(complex_.attached)))
        if (self.two_boundaries != expected_two
                or self.three_boundaries != expected_three
                or self.whole != _whole_classification(
                    complex_, inventory, expected_two, expected_three
                )):
            return False
        counts = self.chain.cell_counts
        vertex_cache = _build_vertex_kernel_cache(complex_, inventory)
        references = tuple(
            CellReference(dimension, index)
            for dimension, count in enumerate(counts)
            for index in range(count)
        )
        if (len(self.local_incidence) != len(references)
                or any(actual != _local_certificate(
                    complex_, inventory, reference,
                    vertex_kernel_data=(vertex_cache[reference.index]
                                        if reference.dimension == 0 else None),
                ) for actual, reference in zip(self.local_incidence, references))):
            return False
        profiles = Counter(tuple(
            (group.free_rank, group.torsion) for group in item.local_homology
        ) for item in self.local_incidence)
        if (self.local_profile_counts
                != tuple(sorted(profiles.items(), key=repr))
                or self.contraction != _contraction(complex_)
                or len(self.deletions) != len(complex_.attached)):
            return False
        if any(actual != _classify_deletion_with_inventory(
                complex_, self, inventory, vertex_cache, index
        ) for index, actual in enumerate(self.deletions)):
            return False
        return self.exact_nonclaims == (
            "homology equal to a punctured 3-ball does not identify a punctured 3-ball",
            "the omitted primitive class is not called a fundamental boundary class",
            "an algebraic chain contraction is not a discrete-Morse matching",
            "no simple-homotopy or topological contraction is certified",
        )


@dataclass
class CellularTopologyCampaign:
    bounds: tuple[tuple[int, int], ...]
    stages: tuple[StageTopologyCertificate, ...]
    all_two_boundaries_embedded: bool
    all_three_boundaries_spherical: bool
    all_deletions_classified: bool
    stability_claimed: bool

    def verifies(self, tower: NaturalThreeTower) -> bool:
        if not isinstance(tower, NaturalThreeTower):
            raise TypeError("campaign verification needs a NaturalThreeTower")
        return (
            self.bounds == tuple(item.stage.bound for item in tower.complexes)
            and len(self.stages) == len(tower.complexes)
            and all(stage.verifies(complex_)
                    for stage, complex_ in zip(self.stages, tower.complexes))
            and self.all_two_boundaries_embedded
            and self.all_three_boundaries_spherical
            and self.all_deletions_classified
            and not self.stability_claimed
        )


@dataclass
class _IncidenceInventory:
    face_edges: tuple[frozenset[int], ...]
    face_vertices: tuple[frozenset[int], ...]
    top_faces: tuple[frozenset[int], ...]
    top_edges: tuple[frozenset[int], ...]
    top_vertices: tuple[frozenset[int], ...]
    vertex_edges: tuple[frozenset[int], ...]
    vertex_faces: tuple[frozenset[int], ...]
    vertex_tops: tuple[frozenset[int], ...]
    edge_faces: tuple[frozenset[int], ...]
    edge_tops: tuple[frozenset[int], ...]
    face_tops: tuple[frozenset[int], ...]


def _inventory(complex_: NaturalThreeComplex) -> _IncidenceInventory:
    if not isinstance(complex_, NaturalThreeComplex):
        raise TypeError("topology audit needs a NaturalThreeComplex")
    stage = complex_.stage
    vertex_count = len(stage.fiber.vertices)
    edge_count = len(stage.fiber.edges)
    face_count = len(stage.cells)
    top_count = len(complex_.attached)
    face_edges = tuple(frozenset(abs(value) - 1 for value in cell.boundary)
                       for cell in stage.cells)
    face_vertices = tuple(frozenset(
        vertex for edge_index in edges
        for vertex in (stage.fiber.edges[edge_index].source,
                       stage.fiber.edges[edge_index].target)
    ) for edges in face_edges)
    top_faces = tuple(frozenset(
        row for row in range(face_count) if complex_.d3[row, column] != 0
    ) for column in range(top_count))
    top_edges = tuple(frozenset(
        edge_index for face_index in faces for edge_index in face_edges[face_index]
    ) for faces in top_faces)
    top_vertices = tuple(frozenset(
        vertex for face_index in faces for vertex in face_vertices[face_index]
    ) for faces in top_faces)

    vertex_edges = [set() for _ in range(vertex_count)]
    vertex_faces = [set() for _ in range(vertex_count)]
    vertex_tops = [set() for _ in range(vertex_count)]
    edge_faces = [set() for _ in range(edge_count)]
    edge_tops = [set() for _ in range(edge_count)]
    face_tops = [set() for _ in range(face_count)]
    for edge_index, edge in enumerate(stage.fiber.edges):
        vertex_edges[edge.source].add(edge_index)
        vertex_edges[edge.target].add(edge_index)
    for face_index, edges in enumerate(face_edges):
        for edge_index in edges:
            edge_faces[edge_index].add(face_index)
        for vertex in face_vertices[face_index]:
            vertex_faces[vertex].add(face_index)
    for top_index in range(top_count):
        for face_index in top_faces[top_index]:
            face_tops[face_index].add(top_index)
        for edge_index in top_edges[top_index]:
            edge_tops[edge_index].add(top_index)
        for vertex in top_vertices[top_index]:
            vertex_tops[vertex].add(top_index)
    return _IncidenceInventory(
        face_edges, face_vertices, top_faces, top_edges, top_vertices,
        tuple(map(frozenset, vertex_edges)),
        tuple(map(frozenset, vertex_faces)),
        tuple(map(frozenset, vertex_tops)),
        tuple(map(frozenset, edge_faces)),
        tuple(map(frozenset, edge_tops)),
        tuple(map(frozenset, face_tops)),
    )


def _two_boundary(complex_: NaturalThreeComplex,
                  cell_index: int) -> TwoCellBoundaryCertificate:
    stage = complex_.stage
    cell = stage.cells[cell_index]
    oriented = []
    for signed in cell.boundary:
        edge = stage.fiber.edges[abs(signed) - 1]
        oriented.append((edge.source, edge.target) if signed > 0
                        else (edge.target, edge.source))
    composable = all(
        oriented[index][1] == oriented[(index + 1) % len(oriented)][0]
        for index in range(len(oriented))
    )
    cyclic_vertices = tuple(item[0] for item in oriented)
    unique_edges = len({abs(value) for value in cell.boundary}) == len(cell.boundary)
    unique_vertices = len(set(cyclic_vertices)) == len(cyclic_vertices)
    column = complex_.stage.d2.column(cell_index)
    nonzero = tuple(int(value) for value in column if value)
    unit = (len(nonzero) == len(cell.boundary)
            and all(abs(value) == 1 for value in nonzero))
    return TwoCellBoundaryCertificate(
        CellReference(2, cell_index), tuple(cell.boundary), cyclic_vertices,
        bool(composable and unique_edges and unique_vertices), bool(unit),
    )


def _components(vertices: Sequence[int], adjacency: dict[int, set[int]]) -> int:
    unseen = set(vertices)
    count = 0
    while unseen:
        count += 1
        frontier = [unseen.pop()]
        while frontier:
            current = frontier.pop()
            neighbors = adjacency.get(current, set()) & unseen
            unseen.difference_update(neighbors)
            frontier.extend(neighbors)
    return count


def _three_boundary(complex_: NaturalThreeComplex, inventory: _IncidenceInventory,
                    top_index: int) -> ThreeCellBoundaryCertificate:
    stage = complex_.stage
    faces = tuple(sorted(inventory.top_faces[top_index]))
    edges = tuple(sorted(inventory.top_edges[top_index]))
    vertices = tuple(sorted(inventory.top_vertices[top_index]))
    coefficients = tuple(int(complex_.d3[index, top_index]) for index in faces)
    edge_faces = {edge: [] for edge in edges}
    face_adjacency = {face: set() for face in faces}
    for face in faces:
        for edge in inventory.face_edges[face]:
            edge_faces[edge].append(face)
    for incident in edge_faces.values():
        for left, right in combinations(incident, 2):
            face_adjacency[left].add(right)
            face_adjacency[right].add(left)
    connected = _components(faces, face_adjacency) == 1
    edge_degrees = Counter(len(value) for value in edge_faces.values())

    cyclic_links = True
    for vertex in vertices:
        incident_edges = tuple(
            edge for edge in edges
            if vertex in (stage.fiber.edges[edge].source,
                          stage.fiber.edges[edge].target)
        )
        link_degree = Counter({edge: 0 for edge in incident_edges})
        link_adjacency = {edge: set() for edge in incident_edges}
        link_edge_count = 0
        for face in faces:
            corner = tuple(
                edge for edge in inventory.face_edges[face]
                if vertex in (stage.fiber.edges[edge].source,
                              stage.fiber.edges[edge].target)
            )
            if corner:
                if len(corner) != 2:
                    cyclic_links = False
                    break
                left, right = corner
                link_degree[left] += 1
                link_degree[right] += 1
                link_adjacency[left].add(right)
                link_adjacency[right].add(left)
                link_edge_count += 1
        if (not incident_edges
                or any(link_degree[edge] != 2 for edge in incident_edges)
                or link_edge_count != len(incident_edges)
                or _components(incident_edges, link_adjacency) != 1):
            cyclic_links = False
        if not cyclic_links:
            break

    euler = len(vertices) - len(edges) + len(faces)
    unit = all(abs(value) == 1 for value in coefficients)
    cellular_boundary = Counter()
    for face, coefficient in zip(faces, coefficients):
        for signed in stage.cells[face].boundary:
            edge = abs(signed) - 1
            cellular_boundary[edge] += coefficient * (1 if signed > 0 else -1)
            if cellular_boundary[edge] == 0:
                del cellular_boundary[edge]
    closed_oriented = (
        connected and edge_degrees == Counter({2: len(edges)})
        and cyclic_links and unit and not cellular_boundary
    )
    sphere = closed_oriented and euler == 2
    private_face = complex_.attached_candidate_indices[top_index]
    if int(complex_.d3[private_face, top_index]) != 1:
        raise AssertionError("natural 3-cell lost its private positive face")
    return ThreeCellBoundaryCertificate(
        CellReference(3, top_index), private_face, faces, coefficients,
        edges, vertices, connected, tuple(sorted(edge_degrees.items())),
        cyclic_links, euler,
        (Z_GROUP, ZERO_GROUP, Z_GROUP) if sphere else tuple(),
        bool(closed_oriented), bool(sphere),
    )


def _integral_quotient_homology(boundary, next_boundary,
                                group_rank: int) -> IntegralHomologyGroup:
    from sage.all import ZZ, identity_matrix, matrix

    if boundary.nrows() == 0:
        kernel = identity_matrix(ZZ, group_rank)
    else:
        kernel = boundary.right_kernel_matrix()
    kernel_rank = kernel.nrows()
    if kernel_rank == 0 or next_boundary.ncols() == 0:
        coordinates = matrix(ZZ, kernel_rank, next_boundary.ncols())
    else:
        rational = kernel.transpose().solve_right(next_boundary)
        try:
            coordinates = matrix(ZZ, rational)
        except (TypeError, ValueError) as error:
            raise AssertionError("local image is not integral in the kernel lattice") from error
        if kernel.transpose() * coordinates != next_boundary:
            raise AssertionError("local image coordinates do not replay")
    quotient_rank = int(coordinates.rank())
    torsion: tuple[int, ...] = tuple()
    if coordinates.nrows() and coordinates.ncols():
        torsion = tuple(
            abs(int(value)) for value in coordinates.elementary_divisors()
            if value and abs(int(value)) > 1
        )
    return IntegralHomologyGroup(kernel_rank - quotient_rank, torsion)


@dataclass
class _VertexKernelData:
    top_indices: tuple[int, ...]
    h2_kernel_rank: int
    image_coordinates: object


def _build_vertex_kernel_cache(
    complex_: NaturalThreeComplex,
    inventory: _IncidenceInventory,
) -> dict[int, _VertexKernelData]:
    """Compute each deletion-invariant integral ``ker(d2)`` exactly once."""

    from sage.all import ZZ, matrix

    stage = complex_.stage
    cache: dict[int, _VertexKernelData] = {}
    for vertex in range(len(stage.fiber.vertices)):
        edges = tuple(sorted(inventory.vertex_edges[vertex]))
        faces = tuple(sorted(inventory.vertex_faces[vertex]))
        tops = tuple(sorted(inventory.vertex_tops[vertex]))
        d2 = stage.d2.matrix_from_rows_and_columns(edges, faces)
        d3 = complex_.d3.matrix_from_rows_and_columns(faces, tops)
        kernel = d2.right_kernel_matrix()
        if kernel.nrows() == 0 or d3.ncols() == 0:
            coordinates = matrix(ZZ, kernel.nrows(), d3.ncols())
        else:
            rational = kernel.transpose().solve_right(d3)
            try:
                coordinates = matrix(ZZ, rational)
            except (TypeError, ValueError) as error:
                raise AssertionError(
                    "vertex-local d3 image is not integral in ker(d2)"
                ) from error
            if kernel.transpose() * coordinates != d3:
                raise AssertionError("cached vertex-local image does not replay")
        cache[vertex] = _VertexKernelData(
            tops, int(kernel.nrows()), coordinates
        )
    return cache


def _coordinate_homology(
    data: _VertexKernelData,
    retained_tops: tuple[int, ...],
) -> tuple[IntegralHomologyGroup, IntegralHomologyGroup]:
    """Return exact vertex-local ``H2,H3`` after a top-column restriction."""

    positions = {top: index for index, top in enumerate(data.top_indices)}
    columns = tuple(positions[top] for top in retained_tops)
    coordinates = data.image_coordinates.matrix_from_columns(columns)
    image_rank = int(coordinates.rank())
    torsion = tuple(
        abs(int(value)) for value in coordinates.elementary_divisors()
        if value and abs(int(value)) > 1
    ) if coordinates.nrows() and coordinates.ncols() else tuple()
    return (
        IntegralHomologyGroup(data.h2_kernel_rank - image_rank, torsion),
        IntegralHomologyGroup(len(retained_tops) - image_rank),
    )


def _local_certificate(complex_: NaturalThreeComplex,
                       inventory: _IncidenceInventory,
                       reference: CellReference,
                       removed_top: int | None = None,
                       vertex_kernel_data: _VertexKernelData | None = None,
                       undeleted_certificate: LocalIncidenceCertificate | None = None,
                       ) -> LocalIncidenceCertificate:
    from sage.all import ZZ, matrix

    stage = complex_.stage
    if removed_top is not None:
        if type(removed_top) is not int or removed_top not in range(
                len(complex_.attached)):
            raise ValueError("removed local top cell is outside this complex")
        if reference.dimension == 3 and reference.index == removed_top:
            raise ValueError("the removed top cell has no post-deletion star")

    def retained_tops(values: Iterable[int]) -> tuple[int, ...]:
        return tuple(sorted(
            value for value in values if value != removed_top
        ))

    if reference.dimension == 0:
        cofaces = (
            (reference.index,),
            tuple(sorted(inventory.vertex_edges[reference.index])),
            tuple(sorted(inventory.vertex_faces[reference.index])),
            retained_tops(inventory.vertex_tops[reference.index]),
        )
    elif reference.dimension == 1:
        cofaces = (
            tuple(), (reference.index,),
            tuple(sorted(inventory.edge_faces[reference.index])),
            retained_tops(inventory.edge_tops[reference.index]),
        )
    elif reference.dimension == 2:
        cofaces = (
            tuple(), tuple(), (reference.index,),
            retained_tops(inventory.face_tops[reference.index]),
        )
    else:
        cofaces = (tuple(), tuple(), tuple(), (reference.index,))

    d1 = stage.d1.matrix_from_rows_and_columns(cofaces[0], cofaces[1])
    d2 = stage.d2.matrix_from_rows_and_columns(cofaces[1], cofaces[2])
    d3 = complex_.d3.matrix_from_rows_and_columns(cofaces[2], cofaces[3])
    chain_ok = d1 * d2 == 0 and d2 * d3 == 0
    if not chain_ok:
        raise AssertionError("strict-coface local incidence does not form a chain complex")
    differentials = (
        None, d1, d2, d3,
    )
    ranks = (int(d1.rank()), int(d2.rank()), int(d3.rank()))
    boundary_ranks = (0,) + ranks
    next_ranks = ranks + (0,)
    free_ranks = tuple(
        len(cofaces[dimension]) - boundary_ranks[dimension]
        - next_ranks[dimension]
        for dimension in range(4)
    )
    if reference.dimension == 0:
        # A vertex can have a two-dimensional upper link, where integral
        # H1/H2 torsion is possible in principle.  The deletion-independent
        # integral ker(d2) and d3 coordinates are cached once per vertex.
        if vertex_kernel_data is None:
            raise ValueError("vertex-local certification needs cached ker(d2) data")
        if vertex_kernel_data.top_indices != tuple(cofaces[3]) \
                and removed_top is None:
            raise AssertionError("vertex-local cache has the wrong top indices")
        if removed_top is not None:
            if (undeleted_certificate is None
                    or undeleted_certificate.cell != reference):
                raise ValueError(
                    "post-deletion vertex audit needs its undeleted certificate"
                )
            homology = list(undeleted_certificate.local_homology[:2])
        else:
            homology = []
            for dimension in range(2):
                group_rank = len(cofaces[dimension])
                boundary = (matrix(ZZ, 0, group_rank) if dimension == 0
                            else differentials[dimension])
                next_boundary = differentials[dimension + 1]
                homology.append(_integral_quotient_homology(
                    boundary, next_boundary, group_rank
                ))
        homology.extend(_coordinate_homology(
            vertex_kernel_data, tuple(cofaces[3])
        ))
        for dimension, group in enumerate(homology):
            if group.free_rank != free_ranks[dimension]:
                raise AssertionError("local integral and rational ranks disagree")
    else:
        # For an edge the upper link is a graph; for a 2-cell it is discrete;
        # for a 3-cell it is empty.  Their integral homology is torsion-free,
        # so exact matrix ranks determine the complete groups.
        homology = [IntegralHomologyGroup(rank) for rank in free_ranks]
    strict = tuple(sorted(
        CellReference(dimension, index)
        for dimension, indices in enumerate(cofaces)
        for index in indices
        if dimension != reference.dimension or index != reference.index
    ))
    return LocalIncidenceCertificate(
        reference, strict, tuple(map(len, cofaces)),
        ranks,
        tuple(homology), True,
        ("integral strict-coface incidence-star complex of the verified "
         "post-deletion CW-poset" if removed_top is not None else
         "integral strict-coface incidence-star complex of the verified CW-poset"),
    )


def _local_profile(certificate: LocalIncidenceCertificate) -> tuple:
    return tuple(
        (group.free_rank, group.torsion)
        for group in certificate.local_homology
    )


def _post_deletion_local_audit(
    complex_: NaturalThreeComplex,
    topology: StageTopologyCertificate,
    inventory: _IncidenceInventory,
    vertex_cache: dict[int, _VertexKernelData],
    removed_index: int,
) -> tuple[int, int, tuple[tuple[tuple, int], ...], bool, bool, bool]:
    """Replay every local checklist after deleting one natural 3-cell.

    Only cells in the closure of the removed top cell change their strict
    coface complexes.  All other certificates are literally unchanged, so
    the exact profile counter is updated from the complete undeleted census
    after recomputing every affected vertex, edge, and face.  The removed top
    certificate itself is deleted.  This is an exhaustive update, not a
    sample, while avoiding hundreds of thousands of duplicate Smith forms.
    """

    base = {
        item.cell: item for item in topology.local_incidence
    }
    profiles = Counter(_local_profile(item) for item in topology.local_incidence)
    removed_reference = CellReference(3, removed_index)
    profiles[_local_profile(base[removed_reference])] -= 1
    if profiles[_local_profile(base[removed_reference])] == 0:
        del profiles[_local_profile(base[removed_reference])]
    affected = tuple(sorted(
        tuple(CellReference(0, index)
              for index in inventory.top_vertices[removed_index])
        + tuple(CellReference(1, index)
                for index in inventory.top_edges[removed_index])
        + tuple(CellReference(2, index)
                for index in inventory.top_faces[removed_index])
    ))
    changed: list[LocalIncidenceCertificate] = []
    for reference in affected:
        original = base[reference]
        old_profile = _local_profile(original)
        profiles[old_profile] -= 1
        if profiles[old_profile] == 0:
            del profiles[old_profile]
        replacement = _local_certificate(
            complex_, inventory, reference, removed_top=removed_index,
            vertex_kernel_data=(vertex_cache[reference.index]
                                if reference.dimension == 0 else None),
            undeleted_certificate=original,
        )
        changed.append(replacement)
        profiles[_local_profile(replacement)] += 1

    affected_set = set(affected)
    unchanged = tuple(
        item for item in topology.local_incidence
        if item.cell != removed_reference and item.cell not in affected_set
    )
    checked = unchanged + tuple(changed)
    expected_count = sum(topology.chain.cell_counts) - 1
    if len(checked) != expected_count or sum(profiles.values()) != expected_count:
        raise AssertionError("post-deletion local census lost or duplicated a cell")
    chain_ok = all(item.chain_products_zero for item in checked)
    torsion_free = all(
        not group.torsion for item in checked for group in item.local_homology
    )
    euler_ok = all(
        sum((-1) ** degree * count
            for degree, count in enumerate(item.coface_chain_counts))
        == sum((-1) ** degree * group.free_rank
               for degree, group in enumerate(item.local_homology))
        for item in checked
    )
    return (
        expected_count,
        len(changed),
        tuple(sorted(profiles.items(), key=repr)),
        chain_ok,
        torsion_free,
        euler_ok,
    )


def _top_components(face_tops: Sequence[frozenset[int]], top_count: int,
                    removed: int | None = None) -> int:
    allowed = set(range(top_count))
    if removed is not None:
        allowed.discard(removed)
    adjacency = {index: set() for index in allowed}
    for incident in face_tops:
        retained = set(incident) & allowed
        for left in retained:
            adjacency[left].update(retained - {left})
    return _components(tuple(sorted(allowed)), adjacency) if allowed else 0


def _whole_classification(complex_: NaturalThreeComplex,
                          inventory: _IncidenceInventory,
                          two: tuple[TwoCellBoundaryCertificate, ...],
                          three: tuple[ThreeCellBoundaryCertificate, ...]
                          ) -> WholeComplexClassification:
    vertex_orphans = sum(not value for value in inventory.vertex_tops)
    edge_orphans = sum(not value for value in inventory.edge_tops)
    face_orphans = sum(not value for value in inventory.face_tops)
    distribution = Counter(map(len, inventory.face_tops))
    top_components = _top_components(inventory.face_tops, len(three))
    regular = (
        all(edge.source != edge.target for edge in complex_.stage.fiber.edges)
        and all(item.embedded_circle and item.unit_edge_coefficients for item in two)
        and all(item.combinatorial_two_sphere for item in three)
    )
    purity = not (vertex_orphans or edge_orphans or face_orphans)
    boundary_screen = all(degree in (1, 2) for degree in distribution)
    strongly_connected = top_components == 1
    return WholeComplexClassification(
        regular_cell_screen=regular,
        cw_poset_intervals_spherical=regular,
        purity=purity,
        orphan_counts_by_dimension=(vertex_orphans, edge_orphans, face_orphans),
        codimension_one_incidence_distribution=tuple(sorted(distribution.items())),
        boundary_face_count=distribution[1],
        overfull_face_count=sum(count for degree, count in distribution.items()
                                if degree > 2),
        top_adjacency_components=top_components,
        strongly_connected_top_stratum=strongly_connected,
        closed_pseudomanifold=(purity and strongly_connected
                               and distribution == Counter({2: len(inventory.face_tops)})),
        pseudomanifold_with_boundary=(purity and strongly_connected
                                      and boundary_screen),
        manifold_claimed=False,
    )


def _contraction(complex_: NaturalThreeComplex) -> AlgebraicContractionCertificate:
    stage = complex_.stage
    vertex_count = len(stage.fiber.vertices)
    edge_count = len(stage.fiber.edges)
    face_count = len(stage.cells)
    top_count = len(complex_.attached)
    normal = stage.fiber.vertex_index[X]
    path_map = complex_.section.path_map
    identity0 = True
    for vertex, term in enumerate(stage.fiber.vertices):
        boundary = Counter()
        for edge_key in path_map[term]:
            edge = stage.fiber.edges[stage.edge_index[edge_key]]
            boundary[edge.source] -= 1
            boundary[edge.target] += 1
        expected = Counter()
        expected[vertex] -= 1
        expected[normal] += 1
        expected = Counter({key: value for key, value in expected.items() if value})
        if boundary != expected:
            identity0 = False
            break

    identity1 = True
    for filler in complex_.fillers:
        actual = Counter()
        for cell_key, coefficient in filler.two_chain:
            cell = stage.cells[stage.cell_index[cell_key]]
            for signed in cell.boundary:
                edge_index = abs(signed) - 1
                actual[edge_index] += coefficient * (1 if signed > 0 else -1)
                if actual[edge_index] == 0:
                    del actual[edge_index]
        edge_index = stage.edge_index[filler.edge]
        edge = stage.fiber.edges[edge_index]
        expected = Counter({edge_index: 1})
        for key in path_map[stage.fiber.vertices[edge.target]]:
            expected[stage.edge_index[key]] += 1
        for key in path_map[stage.fiber.vertices[edge.source]]:
            expected[stage.edge_index[key]] -= 1
        expected = Counter({key: value for key, value in expected.items() if value})
        if actual != expected:
            identity1 = False
            break

    attached_lookup = {
        private: top for top, private in enumerate(
            complex_.attached_candidate_indices
        )
    }
    identity2 = True
    for face in range(face_count):
        expected = complex_.candidate_projector.column(face)
        if face in attached_lookup:
            actual = complex_.d3.column(attached_lookup[face])
        else:
            actual = expected.parent().zero()
        if actual != expected:
            identity2 = False
            break
    identity3 = all(
        int(complex_.d3[private, column]) == 1
        and all(complex_.d3[private, other] == 0
                for other in range(top_count) if other != column)
        for column, private in enumerate(complex_.attached_candidate_indices)
    )
    return AlgebraicContractionCertificate(
        normal, (edge_count, vertex_count), (face_count, edge_count),
        (top_count, face_count), identity0, identity1, identity2, identity3,
        bool(identity0 and identity1 and identity2 and identity3),
        False, False, False,
    )


def classify_three_cell_deletion(
    complex_: NaturalThreeComplex,
    topology: StageTopologyCertificate,
    removed_index: int,
) -> DeletionClassification:
    if not isinstance(complex_, NaturalThreeComplex):
        raise TypeError("deletion classification needs a NaturalThreeComplex")
    if type(removed_index) is not int:
        raise TypeError("removed 3-cell index must be an exact integer")
    if removed_index not in range(len(complex_.attached)):
        raise ValueError("removed 3-cell index is outside this complex")
    if (not isinstance(topology, StageTopologyCertificate)
            or topology.bound != complex_.stage.bound
            or not topology.whole.regular_cell_screen):
        raise ValueError("topology certificate belongs to another stage")
    inventory = _inventory(complex_)
    return _classify_deletion_with_inventory(
        complex_, topology, inventory,
        _build_vertex_kernel_cache(complex_, inventory), removed_index,
    )


def _classify_deletion_with_inventory(
    complex_: NaturalThreeComplex,
    topology: StageTopologyCertificate,
    inventory: _IncidenceInventory,
    vertex_cache: dict[int, _VertexKernelData],
    removed_index: int,
) -> DeletionClassification:
    source_face = complex_.attached_candidate_indices[removed_index]
    if int(complex_.d3[source_face, removed_index]) != 1:
        raise AssertionError("removed column lacks its private coordinate")
    if any(complex_.d3[source_face, column] != 0
           for column in range(complex_.d3.ncols())
           if column != removed_index):
        raise AssertionError("private deletion separator hits a retained column")
    omitted_cycle = tuple(
        (row, int(complex_.d3[row, removed_index]))
        for row in range(complex_.d3.nrows())
        if complex_.d3[row, removed_index]
    )
    removed = {removed_index}
    vertex_orphans = sum(not (set(value) - removed)
                         for value in inventory.vertex_tops)
    edge_orphans = sum(not (set(value) - removed)
                       for value in inventory.edge_tops)
    face_orphans = sum(not (set(value) - removed)
                       for value in inventory.face_tops)
    distribution = Counter(len(set(value) - removed)
                           for value in inventory.face_tops)
    top_components = _top_components(
        inventory.face_tops, len(complex_.attached), removed_index
    )
    purity = not (vertex_orphans or edge_orphans or face_orphans)
    strongly_connected = top_components == 1
    boundary_screen = all(degree in (1, 2) for degree in distribution)
    counts = (
        len(complex_.stage.fiber.vertices), len(complex_.stage.fiber.edges),
        len(complex_.stage.cells), len(complex_.attached) - 1,
    )
    local_audit = _post_deletion_local_audit(
        complex_, topology, inventory, vertex_cache, removed_index
    )
    return DeletionClassification(
        CellReference(3, removed_index), source_face, omitted_cycle,
        len(complex_.attached) - 1, counts,
        counts[0] - counts[1] + counts[2] - counts[3],
        (Z_GROUP, ZERO_GROUP, Z_GROUP, ZERO_GROUP),
        True, True, True, 1,
        True, purity, (vertex_orphans, edge_orphans, face_orphans),
        tuple(sorted(distribution.items())), top_components,
        *local_audit,
        purity and strongly_connected and distribution == Counter({2: len(inventory.face_tops)}),
        purity and strongly_connected and boundary_screen,
        True, False, False,
    )


def _chain_certificate(complex_: NaturalThreeComplex) -> CellularChainCertificate:
    stage = complex_.stage
    counts = (len(stage.fiber.vertices), len(stage.fiber.edges),
              len(stage.cells), len(complex_.attached))
    ranks = (int(stage.d1.rank()), int(stage.d2.rank()), int(complex_.d3.rank()))
    homology = (
        IntegralHomologyGroup(int(stage.homology["H0_free_rank"])),
        IntegralHomologyGroup(int(stage.homology["H1_free_rank"]),
                              tuple(stage.homology["H1_torsion"])),
        IntegralHomologyGroup(int(complex_.homology["H2_free_rank"]),
                              tuple(complex_.homology["H2_torsion"])),
        IntegralHomologyGroup(int(complex_.homology["H3_free_rank"]),
                              tuple(complex_.homology["H3_torsion"])),
    )
    return CellularChainCertificate(
        counts, ranks, stage.d1, stage.d2, complex_.d3,
        counts[0] - counts[1] + counts[2] - counts[3], homology,
        bool(stage.homology.get("chain_ok", False)
             and complex_.homology.get("d2_d3_zero", False)),
    )


def audit_natural_three_complex(
    complex_: NaturalThreeComplex,
) -> StageTopologyCertificate:
    if not isinstance(complex_, NaturalThreeComplex):
        raise TypeError("topology audit needs a NaturalThreeComplex")
    inventory = _inventory(complex_)
    two = tuple(_two_boundary(complex_, index)
                for index in range(len(complex_.stage.cells)))
    if not all(item.embedded_circle and item.unit_edge_coefficients for item in two):
        raise AssertionError("a Work-49 2-cell boundary is not an embedded circle")
    three = tuple(_three_boundary(complex_, inventory, index)
                  for index in range(len(complex_.attached)))
    if not all(item.combinatorial_two_sphere for item in three):
        raise AssertionError("a natural 3-cell boundary support is not a 2-sphere")
    whole = _whole_classification(complex_, inventory, two, three)
    references = tuple(
        CellReference(dimension, index)
        for dimension, count in enumerate((
            len(complex_.stage.fiber.vertices), len(complex_.stage.fiber.edges),
            len(complex_.stage.cells), len(complex_.attached),
        ))
        for index in range(count)
    )
    vertex_cache = _build_vertex_kernel_cache(complex_, inventory)
    local = tuple(_local_certificate(
                      complex_, inventory, reference,
                      vertex_kernel_data=(vertex_cache[reference.index]
                                          if reference.dimension == 0 else None),
                  )
                  for reference in references)
    profiles = Counter(tuple(
        (group.free_rank, group.torsion) for group in item.local_homology
    ) for item in local)
    stage = StageTopologyCertificate(
        bound=complex_.stage.bound,
        chain=_chain_certificate(complex_),
        two_boundaries=two,
        three_boundaries=three,
        whole=whole,
        local_incidence=local,
        local_profile_counts=tuple(sorted(profiles.items(), key=repr)),
        contraction=_contraction(complex_),
        deletions=tuple(),
        exact_nonclaims=(
            "homology equal to a punctured 3-ball does not identify a punctured 3-ball",
            "the omitted primitive class is not called a fundamental boundary class",
            "an algebraic chain contraction is not a discrete-Morse matching",
            "no simple-homotopy or topological contraction is certified",
        ),
    )
    deletions = tuple(
        _classify_deletion_with_inventory(
            complex_, stage, inventory, vertex_cache, index
        )
        for index in range(len(complex_.attached))
    )
    stage.deletions = deletions
    if not stage.chain.chain_products_zero or not stage.contraction.augmented_chain_contraction:
        raise AssertionError("global exact chain certificates failed")
    if any(item.punctured_three_ball_claimed
           or item.fundamental_boundary_class_claimed for item in deletions):
        raise AssertionError("a deletion overclaimed its topology")
    return stage


def build_cellular_topology_campaign(
    tower: NaturalThreeTower,
) -> CellularTopologyCampaign:
    if not isinstance(tower, NaturalThreeTower):
        raise TypeError("campaign construction needs a NaturalThreeTower")
    bounds = tuple(item.stage.bound for item in tower.complexes)
    if bounds != DEFAULT_BOUNDS:
        raise ValueError("Work 73 freezes the three Work-50 bounds")
    stages = tuple(audit_natural_three_complex(item) for item in tower.complexes)
    return CellularTopologyCampaign(
        bounds=bounds,
        stages=stages,
        all_two_boundaries_embedded=all(
            item.embedded_circle for stage in stages for item in stage.two_boundaries
        ),
        all_three_boundaries_spherical=all(
            item.combinatorial_two_sphere
            for stage in stages for item in stage.three_boundaries
        ),
        all_deletions_classified=(
            tuple(len(stage.deletions) for stage in stages) == (21, 236, 339)
        ),
        stability_claimed=False,
    )
