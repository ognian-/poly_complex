"""Exact associahedral comparison-gap package for the labelled hexagon.

The primary builder in this module reconstructs the fourteen triangulations,
twenty-one flips, nine facets, and all cellular orientations directly from
polygon diagonals.  It does not import the stored Work-53/55 matrices.  A
separate deferred comparison function may be called to transport the result to
the historical bases after the independent package has been built.

The target is the selected defect presentation over ``R=QQ[a,b]`` with label
word ``[1,a,b,1,1,1]``.  Raw occurrence, six-generator, and minimal Koszul
resolutions are kept distinct, as are genuine full chain maps and the simpler
maps between modules concentrated in one degree.  Mapping-cone language is
used only after the relevant chain map has been checked.

SageMath is required.  This module is intentionally not imported by
``apoly.__init__``.
"""

from __future__ import annotations

from dataclasses import dataclass
from functools import lru_cache
from itertools import combinations
from typing import Callable, Sequence

from sage.all import QQ, ZZ, PolynomialRing, identity_matrix, matrix, vector


Diagonal = tuple[int, int]
Cluster = tuple[Diagonal, ...]


@dataclass(frozen=True)
class SmithProfile:
    source_rank: int
    target_rank: int
    rank: int
    kernel_rank: int
    cokernel_free_rank: int
    torsion_invariants: tuple[int, ...]
    nonzero_invariants: tuple[int, ...]
    saturated_image: bool


@dataclass(frozen=True)
class SmithWitness:
    matrix: object
    diagonal: object
    left: object
    right: object
    profile: SmithProfile

    def verifies(self) -> bool:
        try:
            rows, columns = self.matrix.dimensions()
            if (self.matrix.base_ring() != ZZ
                    or self.diagonal.base_ring() != ZZ
                    or self.left.base_ring() != ZZ
                    or self.right.base_ring() != ZZ):
                return False
            if (self.diagonal.dimensions() != (rows, columns)
                    or self.left.dimensions() != (rows, rows)
                    or self.right.dimensions() != (columns, columns)):
                return False
            if self.left * self.matrix * self.right != self.diagonal:
                return False
            if abs(int(self.left.det())) != 1 \
                    or abs(int(self.right.det())) != 1:
                return False
            width = min(rows, columns)
            if any(self.diagonal[row, column] != 0
                   for row in range(rows) for column in range(columns)
                   if row != column):
                return False
            entries = tuple(int(self.diagonal[index, index])
                            for index in range(width))
            if any(value < 0 for value in entries):
                return False
            nonzero = tuple(value for value in entries if value)
            if entries != nonzero + (0,) * (width - len(nonzero)):
                return False
            if any(right % left != 0
                   for left, right in zip(nonzero, nonzero[1:])):
                return False
            if len(nonzero) != self.matrix.rank():
                return False
            return self.profile == _profile_from_diagonal(
                self.matrix, self.diagonal
            )
        except (AttributeError, ArithmeticError, TypeError, ValueError):
            return False


@dataclass(frozen=True)
class CellularData:
    diagonals: tuple[Diagonal, ...]
    clusters: tuple[Cluster, ...]
    edges: tuple[tuple[int, int], ...]
    facets: tuple[tuple[int, ...], ...]
    facet_names: tuple[str, ...]
    incidence: object
    facet_boundaries: object
    top_boundary: object
    cycle_basis: object
    facet_to_cycles: object
    smith_incidence: SmithWitness
    smith_facets: SmithWitness
    smith_top: SmithWitness
    smith_facet_coordinates: SmithWitness


@dataclass(frozen=True)
class DefectData:
    ring: object
    variables: tuple[object, object]
    labels: tuple[object, ...]
    triangles: tuple[tuple[tuple[int, int, int], ...], ...]
    potentials: tuple[object, ...]
    occurrence_defects: tuple[object, ...]
    six_generators: tuple[object, ...]
    occurrence_d1: object
    six_d1: object
    minimal_d1: object
    occurrence_to_six: object
    occurrence_section: object
    six_to_minimal: object
    occurrence_d2: object
    six_d2: object
    minimal_d2: object
    occurrence_to_six_syzygies: object
    six_to_minimal_syzygy: object
    raw_graded_ranks: tuple[tuple[int, int, int], ...]
    six_graded_ranks: tuple[tuple[int, int, int], ...]
    minimal_graded_ranks: tuple[tuple[int, int, int], ...]


@dataclass(frozen=True)
class CoordinateMap:
    name: str
    source: str
    target: str
    matrix: object
    smith: SmithWitness


@dataclass(frozen=True)
class ChainMapCertificate:
    target: str
    f0: object
    f1: object
    f2: object
    f3: object
    target_d1: object
    target_d2: object
    verifies: bool
    induced_h0_multiplier: int


@dataclass(frozen=True)
class ConeHomology:
    comparison: str
    interpretation: str
    h0: str
    h1: str
    h2_and_higher: str


@dataclass(frozen=True)
class HomogeneousChainMap:
    target: str
    ring: object
    ideal_generators: tuple[object, object]
    f0: object
    f1: object
    f2: object
    f3: object
    target_d1: object
    target_d2: object
    map_degree: int
    verifies: bool
    naive_f1_residual: object
    cone_h0: str
    cone_h1: str


@dataclass(frozen=True)
class DihedralAction:
    name: str
    vertex_map: tuple[int, ...]
    diagonal_map: tuple[int, ...]
    vertex_matrix: object
    edge_matrix: object
    facet_matrix: object
    top_sign: int
    cellular_chain_map: bool


@dataclass(frozen=True)
class RelabellingData:
    actions: tuple[DihedralAction, ...]
    generic_strict_stabilizer: tuple[str, ...]
    generic_semilinear_stabilizer: tuple[tuple[str, str], ...]
    equal_parameter_stabilizer: tuple[str, ...]
    all_unit_stabilizer: tuple[str, ...]
    all_unit_defect_rank: int
    semilinear_potential_covariance: bool
    semilinear_occurrence_covariance: bool
    six_natural_permutation: object
    six_covariance_residual: object
    six_covariance_residual_rank: int
    six_strict_covariance: bool
    arbitrary_six_linear_covariance_exists: bool
    six_rowspace_rank: int
    six_augmented_rowspace_rank: int
    six_covariance_homotopy: object
    six_homotopy_koszul_row_zero: bool
    six_residual_killed_by_d1: bool
    six_residual_killed_by_minimalization: bool
    minimal_natural_permutation: object
    minimal_strict_covariance: bool


@dataclass(frozen=True)
class HistoricalComparison:
    old_to_canonical_vertices: tuple[int, ...]
    vertex_transport: object
    edge_transport: object
    facet_transport: object
    cycle_basis_change: object
    cellular_boundaries_match: bool
    defect_rows_match: bool
    profile_table_matches: bool


@dataclass(frozen=True)
class AssociahedralGapData:
    cellular: CellularData
    defect: DefectData
    face_to_cycles: CoordinateMap
    cycles_to_raw: CoordinateMap
    cycles_to_six: CoordinateMap
    cycles_to_minimal: CoordinateMap
    raw_chain_map: ChainMapCertificate
    six_chain_map: ChainMapCertificate
    minimal_chain_map: ChainMapCertificate
    concentrated_cones: tuple[ConeHomology, ...]
    full_cones: tuple[ConeHomology, ...]
    homogeneous_maps: tuple[HomogeneousChainMap, ...]
    relabelling: RelabellingData
    exact_nonclaims: tuple[str, ...]


def _freeze(*matrices: object) -> None:
    for item in matrices:
        if hasattr(item, "set_immutable"):
            item.set_immutable()


def _profile_from_diagonal(original, diagonal) -> SmithProfile:
    values = tuple(
        abs(int(diagonal[i, i]))
        for i in range(min(diagonal.nrows(), diagonal.ncols()))
        if diagonal[i, i] != 0
    )
    rank = len(values)
    torsion = tuple(value for value in values if value > 1)
    return SmithProfile(
        source_rank=original.ncols(),
        target_rank=original.nrows(),
        rank=rank,
        kernel_rank=original.ncols() - rank,
        cokernel_free_rank=original.nrows() - rank,
        torsion_invariants=torsion,
        nonzero_invariants=values,
        saturated_image=not torsion,
    )


def smith_witness(value) -> SmithWitness:
    """Return a full exact ``U*M*V=D`` certificate over ``ZZ``."""

    original = matrix(ZZ, value)
    diagonal, left, right = original.smith_form()
    result = SmithWitness(
        original, diagonal, left, right,
        _profile_from_diagonal(original, diagonal),
    )
    _freeze(original, diagonal, left, right)
    if not result.verifies():
        raise ArithmeticError("Smith witness failed exact replay")
    return result


def _crosses(first: Diagonal, second: Diagonal) -> bool:
    if set(first) & set(second):
        return False
    a, b = first
    c, d = second
    return (a < c < b) != (a < d < b)


def _diagonals() -> tuple[Diagonal, ...]:
    return tuple(
        pair for pair in combinations(range(6), 2)
        if pair[1] != pair[0] + 1 and pair != (0, 5)
    )


def _clusters() -> tuple[Cluster, ...]:
    diagonals = _diagonals()
    return tuple(sorted(
        tuple(chosen)
        for chosen in combinations(diagonals, 3)
        if all(not _crosses(left, right)
               for left, right in combinations(chosen, 2))
    ))


def _edges(clusters: Sequence[Cluster]) -> tuple[tuple[int, int], ...]:
    return tuple(
        (left, right)
        for left, right in combinations(range(len(clusters)), 2)
        if len(set(clusters[left]) & set(clusters[right])) == 2
    )


def _cycle_order(vertices: Sequence[int], edges: Sequence[tuple[int, int]]) \
        -> tuple[int, ...]:
    selected = set(vertices)
    adjacency = {vertex: [] for vertex in vertices}
    for left, right in edges:
        if left in selected and right in selected:
            adjacency[left].append(right)
            adjacency[right].append(left)
    if any(len(adjacency[vertex]) != 2 for vertex in vertices):
        raise ArithmeticError("a facet did not induce a cycle")
    start = min(vertices)
    second = min(adjacency[start])
    order = [start, second]
    previous, current = start, second
    while True:
        following = next(value for value in sorted(adjacency[current])
                         if value != previous)
        if following == start:
            break
        if following in order:
            raise ArithmeticError("facet cycle repeated before closure")
        order.append(following)
        previous, current = current, following
    if set(order) != selected:
        raise ArithmeticError("facet cycle did not cover its induced vertices")
    return tuple(order)


def _path_vector(path: Sequence[int], edges: Sequence[tuple[int, int]]) \
        -> tuple[int, ...]:
    edge_index = {edge: index for index, edge in enumerate(edges)}
    answer = [0] * len(edges)
    for source, target in zip(path, path[1:]):
        if (source, target) in edge_index:
            answer[edge_index[(source, target)]] += 1
        elif (target, source) in edge_index:
            answer[edge_index[(target, source)]] -= 1
        else:
            raise ArithmeticError("path contains a nonedge")
    return tuple(answer)


def _column_matrix(ring, nrows: int, columns: Sequence[Sequence]) -> object:
    if not columns:
        return matrix(ring, nrows, 0)
    return matrix(ring, columns).transpose()


def _fundamental_cycles(vertex_count: int,
                        edges: Sequence[tuple[int, int]]) -> object:
    adjacency = {vertex: [] for vertex in range(vertex_count)}
    for left, right in edges:
        adjacency[left].append(right)
        adjacency[right].append(left)
    root = 0
    queue = [root]
    seen = {root}
    tree: set[tuple[int, int]] = set()
    for vertex in queue:
        for neighbor in sorted(adjacency[vertex]):
            if neighbor not in seen:
                seen.add(neighbor)
                queue.append(neighbor)
                tree.add(tuple(sorted((vertex, neighbor))))
    if len(seen) != vertex_count:
        raise ArithmeticError("flip graph is disconnected")
    tree_adjacency = {vertex: [] for vertex in range(vertex_count)}
    for left, right in tree:
        tree_adjacency[left].append(right)
        tree_adjacency[right].append(left)

    def tree_path(start: int, target: int) -> tuple[int, ...]:
        frontier = [start]
        parent: dict[int, int | None] = {start: None}
        for vertex in frontier:
            if vertex == target:
                break
            for neighbor in sorted(tree_adjacency[vertex]):
                if neighbor not in parent:
                    parent[neighbor] = vertex
                    frontier.append(neighbor)
        result = []
        current: int | None = target
        while current is not None:
            result.append(current)
            current = parent[current]
        return tuple(reversed(result))

    columns = []
    for source, target in edges:
        if tuple(sorted((source, target))) in tree:
            continue
        path = (source, target) + tree_path(target, source)[1:]
        columns.append(_path_vector(path, edges))
    return _column_matrix(ZZ, len(edges), columns)


def _integral_solution(left, right) -> object:
    solution = matrix(QQ, left).solve_right(matrix(QQ, right))
    if any(value not in ZZ for value in solution.list()):
        raise ArithmeticError("comparison coordinates are not integral")
    return matrix(ZZ, solution)


@lru_cache(maxsize=1)
def build_cellular_data() -> CellularData:
    diagonals = _diagonals()
    clusters = _clusters()
    edges = _edges(clusters)
    facets = tuple(
        _cycle_order(
            tuple(index for index, cluster in enumerate(clusters)
                  if diagonal in cluster),
            edges,
        )
        for diagonal in diagonals
    )
    incidence = matrix(ZZ, len(clusters), len(edges), 0)
    for column, (source, target) in enumerate(edges):
        incidence[source, column] = -1
        incidence[target, column] = 1
    facet_boundaries = _column_matrix(
        ZZ, len(edges),
        tuple(_path_vector(facet + (facet[0],), edges) for facet in facets),
    )
    top_kernel = facet_boundaries.right_kernel_matrix()
    if top_kernel.nrows() != 1:
        raise ArithmeticError("facet boundaries do not have a unique relation")
    top = vector(ZZ, top_kernel.row(0))
    common = 0
    for value in top:
        from math import gcd
        common = gcd(common, abs(int(value)))
    if common != 1:
        top //= common
    first_nonzero = next(int(value) for value in top if value)
    if first_nonzero < 0:
        top = -top
    top_boundary = matrix(ZZ, len(facets), 1, list(top))
    cycle_basis = _fundamental_cycles(len(clusters), edges)
    facet_to_cycles = _integral_solution(cycle_basis, facet_boundaries)
    if incidence * facet_boundaries != 0 or facet_boundaries * top_boundary != 0:
        raise ArithmeticError("cellular boundary failed d^2=0")
    if cycle_basis * facet_to_cycles != facet_boundaries:
        raise ArithmeticError("facet coordinates do not replay")
    result = CellularData(
        diagonals=diagonals,
        clusters=clusters,
        edges=edges,
        facets=facets,
        facet_names=tuple(f"diagonal-{a}-{b}" for a, b in diagonals),
        incidence=incidence,
        facet_boundaries=facet_boundaries,
        top_boundary=top_boundary,
        cycle_basis=cycle_basis,
        facet_to_cycles=facet_to_cycles,
        smith_incidence=smith_witness(incidence),
        smith_facets=smith_witness(facet_boundaries),
        smith_top=smith_witness(top_boundary),
        smith_facet_coordinates=smith_witness(facet_to_cycles),
    )
    _freeze(incidence, facet_boundaries, top_boundary, cycle_basis,
            facet_to_cycles)
    return result


def _triangles(cluster: Cluster) -> tuple[tuple[int, int, int], ...]:
    allowed = set(cluster) | {(index, index + 1) for index in range(5)} | {(0, 5)}
    return tuple(
        triangle for triangle in combinations(range(6), 3)
        if all(tuple(sorted(edge)) in allowed
               for edge in combinations(triangle, 2))
    )


def _last_section(mapping, target_rank: int) -> object:
    result = matrix(ZZ, mapping.ncols(), target_rank, 0)
    for row in range(target_rank):
        choices = [column for column in range(mapping.ncols())
                   if mapping[row, column] == 1]
        if not choices:
            raise ArithmeticError("a defect generator has no occurrence")
        result[max(choices), row] = 1
    return result


@lru_cache(maxsize=1)
def build_defect_data() -> DefectData:
    cellular = build_cellular_data()
    ring = PolynomialRing(QQ, names=("a", "b"))
    a, b = ring.gens()
    labels = (ring.one(), a, b, ring.one(), ring.one(), ring.one())
    triangles = tuple(_triangles(cluster) for cluster in cellular.clusters)
    if any(len(row) != 4 for row in triangles):
        raise ArithmeticError("a hexagon triangulation should contain four triangles")
    potentials = tuple(sum(
        (labels[i] * labels[j] * labels[k] for i, j, k in row), ring.zero()
    ) for row in triangles)
    occurrence_defects = tuple(
        potentials[source] - potentials[target]
        for source, target in cellular.edges
    )
    six = (b - 1, a - 1, b - a, a - b, 1 - a, 1 - b)
    occurrence_to_six = matrix(ZZ, 6, 21, 0)
    for column, defect in enumerate(occurrence_defects):
        if defect == 0:
            continue
        try:
            row = six.index(defect)
        except ValueError as exc:
            raise ArithmeticError("unexpected occurrence defect") from exc
        occurrence_to_six[row, column] = 1
    section = _last_section(occurrence_to_six, 6)
    minimalize = matrix(ZZ, [
        [0, 1, -1, 1, -1, 0],
        [1, 0, 1, -1, 0, -1],
    ])
    constant_kernel = matrix(ZZ, [
        [-1, 1, 0, 1],
        [1, -1, 1, 0],
        [1, 0, 0, 0],
        [0, 1, 0, 0],
        [0, 0, 1, 0],
        [0, 0, 0, 1],
    ])
    koszul_lift = matrix(ring, 6, 1, [a - 1, -(b - 1), 0, 0, 0, 0])
    six_d2 = matrix(ring, 6, 5, 0)
    six_d2[:, :4] = matrix(ring, constant_kernel)
    six_d2[:, 4] = koszul_lift.column(0)
    six_d1 = matrix(ring, 1, 6, list(six))
    minimal_d1 = matrix(ring, 1, 2, [a - 1, b - 1])
    minimal_d2 = matrix(ring, 2, 1, [-(b - 1), a - 1])
    occurrence_d1 = matrix(ring, 1, 21, list(occurrence_defects))

    # Fifteen constant kernel columns: two zero occurrences and thirteen
    # differences from the selected last representatives.
    constant_raw_columns = []
    representative_by_row = {
        row: next(column for column in range(21) if section[column, row])
        for row in range(6)
    }
    for column in range(21):
        nonzero_rows = [row for row in range(6)
                        if occurrence_to_six[row, column]]
        if not nonzero_rows:
            basis = [0] * 21
            basis[column] = 1
            constant_raw_columns.append(tuple(basis))
        else:
            row = nonzero_rows[0]
            representative = representative_by_row[row]
            if column != representative:
                basis = [0] * 21
                basis[column] = 1
                basis[representative] = -1
                constant_raw_columns.append(tuple(basis))
    if len(constant_raw_columns) != 15:
        raise ArithmeticError("raw constant kernel should have rank fifteen")
    raw_constant = _column_matrix(ZZ, 21, constant_raw_columns)
    lifted_six = matrix(ring, section) * six_d2
    occurrence_d2 = matrix(ring, 21, 20, 0)
    occurrence_d2[:, :15] = matrix(ring, raw_constant)
    occurrence_d2[:, 15:] = lifted_six
    raw_to_six_syzygies = matrix(ZZ, 5, 20, 0)
    raw_to_six_syzygies[:, 15:] = identity_matrix(ZZ, 5)
    six_to_minimal_syzygy = matrix(ZZ, 1, 5, [0, 0, 0, 0, 1])

    if six_d1 * matrix(ring, occurrence_to_six) != occurrence_d1:
        raise ArithmeticError("occurrence factorization failed")
    if occurrence_to_six * section != identity_matrix(ZZ, 6):
        raise ArithmeticError("occurrence section failed")
    if minimal_d1 * matrix(ring, minimalize) != six_d1:
        raise ArithmeticError("minimalization failed")
    if occurrence_d1 * occurrence_d2 != 0 or six_d1 * six_d2 != 0 \
            or minimal_d1 * minimal_d2 != 0:
        raise ArithmeticError("a defect differential did not square to zero")
    if matrix(ring, occurrence_to_six) * occurrence_d2 \
            != six_d2 * matrix(ring, raw_to_six_syzygies):
        raise ArithmeticError("raw-to-six syzygy chain map failed")
    if matrix(ring, minimalize) * six_d2 \
            != minimal_d2 * matrix(ring, six_to_minimal_syzygy):
        raise ArithmeticError("six-to-minimal syzygy chain map failed")
    result = DefectData(
        ring=ring,
        variables=(a, b),
        labels=labels,
        triangles=triangles,
        potentials=potentials,
        occurrence_defects=occurrence_defects,
        six_generators=six,
        occurrence_d1=occurrence_d1,
        six_d1=six_d1,
        minimal_d1=minimal_d1,
        occurrence_to_six=occurrence_to_six,
        occurrence_section=section,
        six_to_minimal=minimalize,
        occurrence_d2=occurrence_d2,
        six_d2=six_d2,
        minimal_d2=minimal_d2,
        occurrence_to_six_syzygies=raw_to_six_syzygies,
        six_to_minimal_syzygy=six_to_minimal_syzygy,
        raw_graded_ranks=((0, 0, 1), (1, 1, 21), (2, 1, 19), (2, 2, 1)),
        six_graded_ranks=((0, 0, 1), (1, 1, 6), (2, 1, 4), (2, 2, 1)),
        minimal_graded_ranks=((0, 0, 1), (1, 1, 2), (2, 2, 1)),
    )
    _freeze(occurrence_to_six, section, minimalize, constant_kernel,
            occurrence_d1, six_d1, minimal_d1, occurrence_d2, six_d2,
            minimal_d2, raw_to_six_syzygies, six_to_minimal_syzygy)
    return result


def _coordinate_map(name: str, source: str, target: str, value) -> CoordinateMap:
    integral = matrix(ZZ, value)
    result = CoordinateMap(name, source, target, integral,
                           smith_witness(integral))
    _freeze(integral)
    return result


def _chain_map(target: str, f0, f1, f2, target_d1, target_d2,
               cellular: CellularData) -> ChainMapCertificate:
    ring = target_d1.base_ring()
    f3 = matrix(ring, 0, 1)
    valid = (
        target_d1 * f1 == f0 * matrix(ring, cellular.incidence)
        and target_d2 * f2 == f1 * matrix(ring, cellular.facet_boundaries)
        and f2 * matrix(ring, cellular.top_boundary) == 0
    )
    return ChainMapCertificate(
        target, f0, f1, f2, f3, target_d1, target_d2,
        valid, -4,
    )


def _homogenize_degree_two(polynomial, target_ring, variables) -> object:
    a, b, h = variables
    source_a, source_b = polynomial.parent().gens()
    answer = target_ring.zero()
    for (i, j), coefficient in polynomial.dict().items():
        answer += target_ring(coefficient) * a**i * b**j * h**(2 - i - j)
    return answer


def _homogeneous_maps(data: AssociahedralGapData | None,
                      cellular: CellularData, defect: DefectData,
                      raw_f2, six_f2, min_f2) -> tuple[HomogeneousChainMap, ...]:
    homogeneous_ring = PolynomialRing(QQ, names=("a", "b", "h"))
    ha, hb, h = homogeneous_ring.gens()
    a, b = defect.variables
    substitutions = {a: ha, b: hb}
    homogeneous_potentials = tuple(
        _homogenize_degree_two(value, homogeneous_ring, (ha, hb, h))
        for value in defect.potentials
    )
    f0 = matrix(homogeneous_ring, 1, 14,
                [-value for value in homogeneous_potentials])
    six_d1 = matrix(homogeneous_ring, 1, 6,
                    [hb-h, ha-h, hb-ha, ha-hb, h-ha, h-hb])
    min_d1 = matrix(homogeneous_ring, 1, 2, [ha-h, hb-h])
    six_d2 = matrix(homogeneous_ring, 6, 5, 0)
    six_d2[:, :4] = matrix(homogeneous_ring, defect.six_d2[:, :4])
    six_d2[:, 4] = vector(homogeneous_ring,
                          [ha-h, -(hb-h), 0, 0, 0, 0])
    min_d2 = matrix(homogeneous_ring, 2, 1, [-(hb-h), ha-h])
    raw_d2 = matrix(homogeneous_ring, 21, 20, 0)
    raw_d2[:, :15] = matrix(homogeneous_ring, defect.occurrence_d2[:, :15])
    raw_d2[:, 15:] = matrix(homogeneous_ring, defect.occurrence_section) * six_d2
    raw_d1 = six_d1 * matrix(homogeneous_ring, defect.occurrence_to_six)
    ideal = (ha-h, hb-h)
    rows = []
    specifications = (
        ("raw", raw_d1, raw_d2,
         h * identity_matrix(homogeneous_ring, 21),
         h * matrix(homogeneous_ring, raw_f2),
         identity_matrix(homogeneous_ring, 21)),
        ("six", six_d1, six_d2,
         h * matrix(homogeneous_ring, defect.occurrence_to_six),
         h * matrix(homogeneous_ring, six_f2),
         matrix(homogeneous_ring, defect.occurrence_to_six)),
        ("minimal", min_d1, min_d2,
         h * matrix(homogeneous_ring,
                    defect.six_to_minimal * defect.occurrence_to_six),
         h * matrix(homogeneous_ring, min_f2),
         matrix(homogeneous_ring,
                defect.six_to_minimal * defect.occurrence_to_six)),
    )
    for name, d1, d2, f1, f2, naive_f1 in specifications:
        valid = (
            d1 * f1 == f0 * matrix(homogeneous_ring, cellular.incidence)
            and d2 * f2 == f1 * matrix(homogeneous_ring,
                                       cellular.facet_boundaries)
            and f2 * matrix(homogeneous_ring, cellular.top_boundary) == 0
        )
        residual = f0 * matrix(homogeneous_ring, cellular.incidence) \
            - d1 * naive_f1
        rows.append(HomogeneousChainMap(
            name, homogeneous_ring, ideal, f0, f1, f2,
            matrix(homogeneous_ring, 0, 1), d1, d2, 2, valid, residual,
            "QQ[h]/(h^2)", "<a-h,b-h>",
        ))
    return tuple(rows)


def _permutation_matrix(size: int, mapping: Sequence[int]) -> object:
    answer = matrix(ZZ, size, size, 0)
    for source, target in enumerate(mapping):
        answer[target, source] = 1
    return answer


def _dihedral_relabelling(cellular: CellularData,
                          defect: DefectData) -> RelabellingData:
    cluster_index = {cluster: index for index, cluster in enumerate(cellular.clusters)}
    diagonal_index = {diagonal: index for index, diagonal in enumerate(cellular.diagonals)}
    edge_index = {edge: index for index, edge in enumerate(cellular.edges)}
    actions = []
    functions_by_name: dict[str, Callable[[int], int]] = {}
    action_functions: list[tuple[str, Callable[[int], int]]] = []
    for shift in range(6):
        action_functions.append((f"r{shift}", lambda i, shift=shift: (i + shift) % 6))
    for shift in range(6):
        action_functions.append((f"s{shift}", lambda i, shift=shift: (shift - i) % 6))
    for name, function in action_functions:
        functions_by_name[name] = function
        def map_diagonal(diagonal: Diagonal) -> Diagonal:
            return tuple(sorted((function(diagonal[0]), function(diagonal[1]))))
        vertex_map = tuple(cluster_index[tuple(sorted(map_diagonal(item)
                                                       for item in cluster))]
                           for cluster in cellular.clusters)
        diagonal_map = tuple(diagonal_index[map_diagonal(item)]
                             for item in cellular.diagonals)
        vertex_matrix = _permutation_matrix(14, vertex_map)
        edge_matrix = matrix(ZZ, 21, 21, 0)
        for source_index, (left, right) in enumerate(cellular.edges):
            mapped = (vertex_map[left], vertex_map[right])
            canonical = tuple(sorted(mapped))
            target_index = edge_index[canonical]
            edge_matrix[target_index, source_index] = 1 if mapped == canonical else -1
        facet_matrix = matrix(ZZ, 9, 9, 0)
        for source_index, target_index in enumerate(diagonal_map):
            transported = edge_matrix * cellular.facet_boundaries.column(source_index)
            target = cellular.facet_boundaries.column(target_index)
            if transported == target:
                sign = 1
            elif transported == -target:
                sign = -1
            else:
                raise ArithmeticError("dihedral action did not transport a facet")
            facet_matrix[target_index, source_index] = sign
        transported_top = facet_matrix * cellular.top_boundary
        if transported_top == cellular.top_boundary:
            top_sign = 1
        elif transported_top == -cellular.top_boundary:
            top_sign = -1
        else:
            raise ArithmeticError("dihedral action did not transport the top cell")
        valid = (
            matrix(ZZ, cellular.incidence) * edge_matrix
            == vertex_matrix * matrix(ZZ, cellular.incidence)
            and matrix(ZZ, cellular.facet_boundaries) * facet_matrix
            == edge_matrix * matrix(ZZ, cellular.facet_boundaries)
            and matrix(ZZ, cellular.top_boundary) * top_sign
            == facet_matrix * matrix(ZZ, cellular.top_boundary)
        )
        _freeze(vertex_matrix, edge_matrix, facet_matrix)
        actions.append(DihedralAction(
            name, vertex_map, diagonal_map, vertex_matrix, edge_matrix,
            facet_matrix, top_sign, valid,
        ))
    names = tuple(action.name for action in actions)

    def transport_word(word: Sequence[object], name: str) -> tuple[object, ...]:
        answer: list[object | None] = [None] * 6
        function = functions_by_name[name]
        for source, value in enumerate(word):
            answer[function(source)] = value
        return tuple(answer)

    generic_word = (1, "a", "b", 1, 1, 1)
    strict = tuple(name for name in names
                   if transport_word(generic_word, name) == generic_word)
    semilinear = []
    for name in names:
        transported = transport_word(generic_word, name)
        swapped = tuple("b" if value == "a" else "a" if value == "b" else value
                        for value in transported)
        if swapped == generic_word and name not in strict:
            semilinear.append((name, "a<->b"))
    equal_word = (1, "t", "t", 1, 1, 1)
    equal_stabilizer = tuple(name for name in names
                             if transport_word(equal_word, name) == equal_word)
    unit_word = (1,) * 6
    unit_stabilizer = tuple(name for name in names
                            if transport_word(unit_word, name) == unit_word)
    a, b = defect.variables
    swap_parameters = defect.ring.hom([b, a], defect.ring)
    s3 = next(action for action in actions if action.name == "s3")
    semilinear_covariance = all(
        defect.potentials[s3.vertex_map[source]]
        == swap_parameters(defect.potentials[source])
        for source in range(14)
    )
    semilinear_occurrence = (
        defect.occurrence_d1 * matrix(defect.ring, s3.edge_matrix)
        == defect.occurrence_d1.apply_map(swap_parameters)
    )
    six_permutation = _permutation_matrix(6, (1, 0, 3, 2, 5, 4))
    six_residual = (
        matrix(ZZ, defect.occurrence_to_six) * s3.edge_matrix
        - six_permutation * matrix(ZZ, defect.occurrence_to_six)
    )
    six_strict = six_residual == 0
    six_target = matrix(ZZ, defect.occurrence_to_six) * s3.edge_matrix
    six_rowspace_rank = matrix(QQ, defect.occurrence_to_six).rank()
    six_augmented_rank = matrix(QQ, list(
        matrix(ZZ, defect.occurrence_to_six).rows()
        + six_target.rows()
    )).rank()
    arbitrary_six = six_augmented_rank == six_rowspace_rank
    constant_six = matrix(ZZ, defect.six_d2[:, :4])
    homotopy_constant = _integral_solution(constant_six, six_residual)
    six_homotopy = matrix(ZZ, 5, 21, 0)
    six_homotopy[:4, :] = homotopy_constant
    minimal_permutation = _permutation_matrix(2, (1, 0))
    compressed_minimal = matrix(
        ZZ, defect.six_to_minimal * defect.occurrence_to_six
    )
    minimal_strict = (
        minimal_permutation * compressed_minimal
        == compressed_minimal * s3.edge_matrix
    )
    residual_killed_d1 = (
        defect.six_d1 * matrix(defect.ring, six_residual) == 0
    )
    residual_killed_minimal = (
        matrix(ZZ, defect.six_to_minimal) * six_residual == 0
    )
    homotopy_replays = (
        defect.six_d2 * matrix(defect.ring, six_homotopy)
        == matrix(defect.ring, six_residual)
    )
    _freeze(six_permutation, six_residual, six_homotopy,
            minimal_permutation)
    result = RelabellingData(
        actions=tuple(actions),
        generic_strict_stabilizer=strict,
        generic_semilinear_stabilizer=tuple(semilinear),
        equal_parameter_stabilizer=equal_stabilizer,
        all_unit_stabilizer=unit_stabilizer,
        all_unit_defect_rank=0,
        semilinear_potential_covariance=semilinear_covariance,
        semilinear_occurrence_covariance=semilinear_occurrence,
        six_natural_permutation=six_permutation,
        six_covariance_residual=six_residual,
        six_covariance_residual_rank=int(six_residual.rank()),
        six_strict_covariance=six_strict,
        arbitrary_six_linear_covariance_exists=arbitrary_six,
        six_rowspace_rank=int(six_rowspace_rank),
        six_augmented_rowspace_rank=int(six_augmented_rank),
        six_covariance_homotopy=six_homotopy,
        six_homotopy_koszul_row_zero=bool(
            six_homotopy.row(4) == vector(ZZ, [0] * 21)
        ),
        six_residual_killed_by_d1=bool(residual_killed_d1),
        six_residual_killed_by_minimalization=bool(
            residual_killed_minimal
        ),
        minimal_natural_permutation=minimal_permutation,
        minimal_strict_covariance=bool(minimal_strict),
    )
    if (not all(action.cellular_chain_map for action in actions)
            or strict != ("r0",)
            or tuple(semilinear) != (("s3", "a<->b"),)
            or equal_stabilizer != ("r0", "s3")
            or unit_stabilizer != names
            or not semilinear_covariance
            or not semilinear_occurrence
            or six_strict
            or arbitrary_six
            or int(six_residual.rank()) != 3
            or not homotopy_replays
            or not residual_killed_d1
            or not residual_killed_minimal
            or not minimal_strict):
        raise ArithmeticError("a dihedral cellular action failed")
    return result


@lru_cache(maxsize=1)
def build_associahedral_gap() -> AssociahedralGapData:
    cellular = build_cellular_data()
    defect = build_defect_data()
    distinct_cycles = matrix(ZZ,
        defect.occurrence_to_six * cellular.cycle_basis)
    constant_six = matrix(ZZ, defect.six_d2[:, :4])
    constant_coordinates = _integral_solution(constant_six, distinct_cycles)
    cycle_to_six_matrix = matrix(ZZ, 5, 8, 0)
    cycle_to_six_matrix[:4, :] = constant_coordinates
    lifted_cycles = matrix(ZZ, defect.occurrence_section) \
        * constant_six * constant_coordinates
    residual_cycles = matrix(ZZ, cellular.cycle_basis) - lifted_cycles
    raw_constant = matrix(ZZ, defect.occurrence_d2[:, :15])
    residual_coordinates = _integral_solution(raw_constant, residual_cycles)
    cycle_to_raw_matrix = matrix(ZZ, 20, 8, 0)
    cycle_to_raw_matrix[:15, :] = residual_coordinates
    cycle_to_raw_matrix[15:, :] = cycle_to_six_matrix
    if matrix(defect.ring, defect.occurrence_d2) \
            * matrix(defect.ring, cycle_to_raw_matrix) \
            != matrix(defect.ring, cellular.cycle_basis):
        raise ArithmeticError("raw occurrence lift does not replay graph cycles")
    if matrix(defect.ring, defect.six_d2) \
            * matrix(defect.ring, cycle_to_six_matrix) \
            != matrix(defect.ring, distinct_cycles):
        raise ArithmeticError("six-generator lift does not replay graph cycles")
    cycle_to_minimal_matrix = matrix(ZZ,
        defect.six_to_minimal_syzygy * cycle_to_six_matrix)
    face_map = _coordinate_map(
        "facets-to-cycles", "nine oriented facet generators",
        "integral graph-cycle lattice", cellular.facet_to_cycles,
    )
    raw_map = _coordinate_map(
        "cycles-to-raw", "integral graph-cycle lattice",
        "raw occurrence syzygy coordinates", cycle_to_raw_matrix,
    )
    six_map = _coordinate_map(
        "cycles-to-six", "integral graph-cycle lattice",
        "six-generator syzygy coordinates", cycle_to_six_matrix,
    )
    minimal_map = _coordinate_map(
        "cycles-to-minimal", "integral graph-cycle lattice",
        "minimal Koszul syzygy coordinate", cycle_to_minimal_matrix,
    )
    ring = defect.ring
    f0 = matrix(ring, 1, 14, [-value for value in defect.potentials])
    raw_f1 = identity_matrix(ring, 21)
    raw_f2 = matrix(ring, cycle_to_raw_matrix * cellular.facet_to_cycles)
    six_f1 = matrix(ring, defect.occurrence_to_six)
    six_f2 = matrix(ring, defect.occurrence_to_six_syzygies) * raw_f2
    minimal_f1 = matrix(ring,
        defect.six_to_minimal * defect.occurrence_to_six)
    minimal_f2 = matrix(ring, defect.six_to_minimal_syzygy) * six_f2
    raw_chain = _chain_map("raw", f0, raw_f1, raw_f2,
                           defect.occurrence_d1, defect.occurrence_d2, cellular)
    six_chain = _chain_map("six", f0, six_f1, six_f2,
                           defect.six_d1, defect.six_d2, cellular)
    minimal_chain = _chain_map("minimal", f0, minimal_f1, minimal_f2,
                               defect.minimal_d1, defect.minimal_d2, cellular)
    if not (raw_chain.verifies and six_chain.verifies and minimal_chain.verifies):
        raise ArithmeticError("a full affine cellular chain map failed")
    concentrated = (
        ConeHomology("cycles-to-raw", "cone of concentrated free-module map",
                     "R^12", "0", "0"),
        ConeHomology("cycles-to-six", "cone of concentrated free-module map",
                     "R^2", "R^5", "0"),
        ConeHomology("cycles-to-minimal", "cone of concentrated zero map",
                     "R", "R^8", "0"),
    )
    full = tuple(
        ConeHomology(
            f"cellular-to-{target}", "cone of the genuine full affine chain map",
            "0", "I=<a-1,b-1>", "0",
        ) for target in ("raw", "six", "minimal")
    )
    provisional = AssociahedralGapData(
        cellular, defect, face_map, raw_map, six_map, minimal_map,
        raw_chain, six_chain, minimal_chain, concentrated, full, (),
        _dihedral_relabelling(cellular, defect), (),
    )
    homogeneous = _homogeneous_maps(
        provisional, cellular, defect, raw_f2, six_f2, minimal_f2
    )
    if not all(item.verifies and item.naive_f1_residual != 0
               for item in homogeneous):
        raise ArithmeticError("homogeneous chain-map repair failed")
    result = AssociahedralGapData(
        cellular=cellular,
        defect=defect,
        face_to_cycles=face_map,
        cycles_to_raw=raw_map,
        cycles_to_six=six_map,
        cycles_to_minimal=minimal_map,
        raw_chain_map=raw_chain,
        six_chain_map=six_chain,
        minimal_chain_map=minimal_chain,
        concentrated_cones=concentrated,
        full_cones=full,
        homogeneous_maps=homogeneous,
        relabelling=provisional.relabelling,
        exact_nonclaims=(
            "the comparison is for one labelled oriented hexagon presentation",
            "module-concentrated cones are not the cones of the full chain maps",
            "the full cone H1 ideal is not replaced by a free rank count",
            "s3 is strict after minimalization but only syzygy-homotopic in the six-generator compression",
            "no polygon-family, Pluecker-resolution, or polygraphic theorem is inferred",
        ),
    )
    return result


def compare_to_historical_work53(
    data: AssociahedralGapData | None = None,
) -> HistoricalComparison:
    """Transport the independent package to Work 53's stored orderings.

    This deferred function is the only import path from this module to the
    historical matrix package.  It is a regression comparison, never an input
    to :func:`build_associahedral_gap`.
    """

    if data is None:
        data = build_associahedral_gap()
    from . import defect_resolution as historical
    from .secondary import flip_graph, triangulation_diagonals

    old = historical.hexagon_defect_resolution()
    old_graph = flip_graph(6)
    old_triangulations = old_graph["triangulations"]
    old_edges = tuple((left, right) for left, right, _ in old_graph["edges"])
    old_keys = tuple(tuple(sorted(triangulation_diagonals(item, 6)))
                     for item in old_triangulations)
    canonical_index = {cluster: index for index, cluster
                       in enumerate(data.cellular.clusters)}
    old_to_canonical = tuple(canonical_index[key] for key in old_keys)
    vertex_transport = _permutation_matrix(14, old_to_canonical)
    canonical_edge_index = {edge: index for index, edge
                            in enumerate(data.cellular.edges)}
    edge_transport = matrix(ZZ, 21, 21, 0)
    for source_index, (left, right) in enumerate(old_edges):
        mapped = (old_to_canonical[left], old_to_canonical[right])
        canonical = tuple(sorted(mapped))
        target_index = canonical_edge_index[canonical]
        edge_transport[target_index, source_index] = \
            1 if mapped == canonical else -1
    facet_transport = matrix(ZZ, 9, 9, 0)
    for old_column in range(9):
        transported = edge_transport * old.face_boundaries.column(old_column)
        matches = []
        for new_column in range(9):
            target = data.cellular.facet_boundaries.column(new_column)
            if transported == target:
                matches.append((new_column, 1))
            elif transported == -target:
                matches.append((new_column, -1))
        if len(matches) != 1:
            raise ArithmeticError("historical facet did not transport uniquely")
        row, sign = matches[0]
        facet_transport[row, old_column] = sign
    transported_old_cycles = edge_transport * old.cycle_basis
    basis_change = _integral_solution(data.cellular.cycle_basis,
                                      transported_old_cycles)
    profiles = historical.comparison_profiles(old)
    profile_table_matches = (
        (profiles["faces-to-cycles"].rank,
         profiles["faces-to-cycles"].kernel_rank,
         profiles["faces-to-cycles"].cokernel_free_rank)
        == (data.face_to_cycles.smith.profile.rank,
            data.face_to_cycles.smith.profile.kernel_rank,
            data.face_to_cycles.smith.profile.cokernel_free_rank)
        and (profiles["cycles-to-occurrence"].rank,
             profiles["cycles-to-occurrence"].kernel_rank,
             profiles["cycles-to-occurrence"].cokernel_free_rank)
        == (data.cycles_to_raw.smith.profile.rank,
            data.cycles_to_raw.smith.profile.kernel_rank,
            data.cycles_to_raw.smith.profile.cokernel_free_rank)
        and (profiles["cycles-to-distinct"].rank,
             profiles["cycles-to-distinct"].kernel_rank,
             profiles["cycles-to-distinct"].cokernel_free_rank)
        == (data.cycles_to_six.smith.profile.rank,
            data.cycles_to_six.smith.profile.kernel_rank,
            data.cycles_to_six.smith.profile.cokernel_free_rank)
        and (profiles["cycles-to-minimal"].rank,
             profiles["cycles-to-minimal"].kernel_rank,
             profiles["cycles-to-minimal"].cokernel_free_rank)
        == (data.cycles_to_minimal.smith.profile.rank,
            data.cycles_to_minimal.smith.profile.kernel_rank,
            data.cycles_to_minimal.smith.profile.cokernel_free_rank)
    )
    result = HistoricalComparison(
        old_to_canonical,
        vertex_transport,
        edge_transport,
        facet_transport,
        basis_change,
        cellular_boundaries_match=(
            matrix(ZZ, data.cellular.incidence) * edge_transport
            == vertex_transport * old.incidence
            and matrix(ZZ, data.cellular.facet_boundaries) * facet_transport
            == edge_transport * old.face_boundaries
        ),
        defect_rows_match=(
            matrix(data.defect.ring, data.defect.occurrence_d1)
            * matrix(data.defect.ring, edge_transport)
            == matrix(data.defect.ring, old.occurrence_d1)
        ),
        profile_table_matches=profile_table_matches,
    )
    _freeze(vertex_transport, edge_transport, facet_transport, basis_change)
    return result


__all__ = [
    "SmithProfile", "SmithWitness", "CellularData", "DefectData",
    "CoordinateMap", "ChainMapCertificate", "ConeHomology",
    "HomogeneousChainMap", "DihedralAction", "RelabellingData",
    "HistoricalComparison", "AssociahedralGapData", "smith_witness",
    "build_cellular_data", "build_defect_data", "build_associahedral_gap",
    "compare_to_historical_work53",
]
