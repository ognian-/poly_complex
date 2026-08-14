"""Exact ideal-valued state sums for the work-36 restricted ansatz.

This module deliberately studies only the binary-edge, unweighted,
geometric-``S4``-constant tetrahedron weights of work 36.  Its parameter
ring is ``R = QQ[c0,...,c10]`` and its 74 equations are the unweighted
``2 <-> 3`` (pentagon) equations.  It does *not* add branching, quantum
dimensions, unit/bubble equations, pivotal or spherical data, or a gauge
quotient.

The useful distinction is scheme-theoretic:

* ``R/I`` is the universal quotient for the pentagon equations;
* its 20 rational support points are only the reduced numerical theories;
* the complete normalized ``1 <-> 4`` cut uses the polynomial equations
  ``nu*Z1 - Z4`` for all boundary labels, including simultaneous zeros; and
* a normalized closed state sum is ``nu**(-V) Z`` and hence belongs to the
  Laurent quotient in which ``nu`` is invertible.

Sage/Singular is required.  The file is not imported by ``apoly.__init__`` so
ordinary SymPy-only users do not acquire that dependency.
"""

from __future__ import annotations

from dataclasses import dataclass
from functools import lru_cache
from hashlib import sha256
import itertools
from typing import Iterable, Sequence

from sage.all import QQ, PolynomialRing, identity_matrix, matrix


EDGES = ((0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3))
_EDGE_INDEX = {e: i for i, e in enumerate(EDGES)}
_S4 = tuple(itertools.permutations(range(4)))


def _edge_permutation(permutation: tuple[int, ...]) -> tuple[int, ...]:
    result = [0] * 6
    for old_index, (a, b) in enumerate(EDGES):
        aa, bb = permutation[a], permutation[b]
        new_index = _EDGE_INDEX[(aa, bb) if aa < bb else (bb, aa)]
        result[new_index] = old_index
    return tuple(result)


_EDGE_PERMUTATIONS = tuple(sorted({_edge_permutation(p) for p in _S4}))


def canonical_coloring(coloring: Sequence[int]) -> tuple[int, ...]:
    """Canonical geometric-``S4`` representative of a binary K4 coloring."""
    coloring = tuple(coloring)
    return min(tuple(coloring[p[j]] for j in range(6))
               for p in _EDGE_PERMUTATIONS)


ALL_COLORINGS = tuple(itertools.product((0, 1), repeat=6))
ORBIT_REPRESENTATIVES = tuple(sorted({canonical_coloring(c)
                                      for c in ALL_COLORINGS},
                                     key=lambda c: (sum(c), c)))
ORBIT_INDEX = {representative: i
               for i, representative in enumerate(ORBIT_REPRESENTATIVES)}
ORBIT_OF = {coloring: ORBIT_INDEX[canonical_coloring(coloring)]
            for coloring in ALL_COLORINGS}


def six_edge_labels(tetrahedron: Iterable[int], labels: dict) -> tuple:
    """Read the six edge labels of a four-vertex simplex in sorted order."""
    vertices = sorted(tetrahedron)
    if len(vertices) != 4:
        raise ValueError("a tetrahedron must have four distinct vertices")
    return tuple(labels[frozenset((vertices[i], vertices[j]))]
                 for i in range(4) for j in range(i + 1, 4))


@lru_cache(maxsize=1)
def build_pentagon_ideal():
    """Return ``(R, coordinates, I)`` for the exact work-36 quotient ``R/I``."""
    ring = PolynomialRing(QQ, "c", 11, order="degrevlex")
    coordinates = ring.gens()
    boundary_edges = tuple(
        frozenset((i, j))
        for i in range(5) for j in range(i + 1, 5)
        if {i, j} != {3, 4}
    )
    equations = set()
    for values in itertools.product((0, 1), repeat=9):
        labels = dict(zip(boundary_edges, values))
        z_two = (
            coordinates[ORBIT_OF[six_edge_labels((0, 1, 2, 3), labels)]]
            * coordinates[ORBIT_OF[six_edge_labels((0, 1, 2, 4), labels)]]
        )
        z_three = ring.zero()
        for internal_label in (0, 1):
            extended = dict(labels)
            extended[frozenset((3, 4))] = internal_label
            z_three += (
                coordinates[ORBIT_OF[six_edge_labels((0, 1, 3, 4), extended)]]
                * coordinates[ORBIT_OF[six_edge_labels((1, 2, 3, 4), extended)]]
                * coordinates[ORBIT_OF[six_edge_labels((0, 2, 3, 4), extended)]]
            )
        equations.add(ring(z_two - z_three))
    ordered = sorted(equations, key=str)
    return ring, coordinates, ring.ideal(ordered)


def reduced_support(ideal=None, coordinates=None) -> tuple[tuple, ...]:
    """The 20 rational support points, sorted by their coordinate tuples."""
    if ideal is None or coordinates is None:
        _, coordinates, ideal = build_pentagon_ideal()
    points = [tuple(QQ(point[x]) for x in coordinates)
              for point in ideal.variety(ring=QQ)]
    return tuple(sorted(points))


def point_families() -> dict[str, tuple[tuple, ...]]:
    """Coordinate names for all 20 support points (names are not gauge orbits)."""
    z = QQ.zero()
    o = (z,) * 11
    e = [tuple(QQ.one() if i == j else z for i in range(11))
         for j in range(11)]
    families: dict[str, tuple[tuple, ...]] = {
        "O": (o,),
        "A": (e[0],),
        "B": (e[10],),
        "AB": (tuple(e[0][i] + e[10][i] for i in range(11)),),
    }
    f_points, c_points, fi_points, ci_points = [], [], [], []
    for sign in (-1, 1):
        f = tuple(QQ(x) for x in (1, 0, 0, 0, 0, sign, 0, 0, 1, 0, 0))
        c = tuple(QQ(x) for x in (0, 0, 0, 1, sign, 0, 0, 0, 0, 0, 1))
        f_points.append(f)
        c_points.append(c)
        fi_points.append(tuple(f[i] + e[10][i] for i in range(11)))
        ci_points.append(tuple(c[i] + e[0][i] for i in range(11)))
    families.update({"F": tuple(f_points), "C": tuple(c_points),
                     "FI": tuple(fi_points), "CI": tuple(ci_points)})
    half_points, d_points = [], []
    for s, t in itertools.product((-1, 1), repeat=2):
        half_points.append(tuple(QQ(x) / 2
                                 for x in (1, 1, s, 1, t, s, 1, t, 1, 1, 1)))
        d_points.append(tuple(QQ(x)
                              for x in (1, 0, 0, 1, s, t, 0, 0, 1, 0, 1)))
    families.update({"H": tuple(half_points), "D": tuple(d_points)})
    return families


def family_of_point(point: Sequence) -> str:
    point = tuple(QQ(x) for x in point)
    for name, points in point_families().items():
        if point in points:
            return name
    raise ValueError("point is not in the work-36 reduced support")


@dataclass
class LocalArtinData:
    """Exact local algebra at one rational support point.

    ``basis`` and the eleven ``multiplication_matrices`` give a fully usable
    multiplication table: matrix ``i`` is multiplication by ``c_i-p_i`` in
    the displayed basis (columns are inputs).  ``maximal_faces`` is the much
    smaller equivalent squarefree-monomial summary for this particular
    scheme.
    """

    point: tuple
    primary_ideal: object
    local_ring: object
    local_ideal: object
    basis: tuple
    multiplication_matrices: tuple
    filtration_dimensions: tuple[int, ...]
    hilbert_function: tuple[int, ...]
    tangent_dimension: int
    nilpotency_index: int
    socle_basis: tuple
    tangent_cone_ideal: object
    tangent_cone_groebner: tuple
    active_variables: tuple[int, ...]
    maximal_faces: tuple[tuple[int, ...], ...]
    multiplication_digest: str

    @property
    def length(self) -> int:
        return len(self.basis)

    @property
    def socle_dimension(self) -> int:
        return len(self.socle_basis)


def _point_of_primary(primary, coordinates) -> tuple:
    variety = primary.radical().variety(ring=QQ)
    if len(variety) != 1:
        raise ArithmeticError("expected a rational point-supported primary ideal")
    return tuple(QQ(variety[0][x]) for x in coordinates)


def _translated_primary(primary, coordinates, point, order="degrevlex"):
    local_ring = PolynomialRing(QQ, "y", 11, order=order)
    y = local_ring.gens()
    substitution = tuple(y[i] + point[i] for i in range(11))
    generators = [local_ring(f(*substitution)) for f in primary.gens()]
    return local_ring, y, local_ring.ideal(generators)


def _monomial_exponent(monomial) -> tuple[int, ...]:
    terms = monomial.dict()
    if len(terms) != 1:
        raise ArithmeticError("normal basis was expected to consist of monomials")
    exponent, coefficient = next(iter(terms.items()))
    if coefficient != 1:
        raise ArithmeticError("normal monomials were expected to be monic")
    return tuple(exponent)


def _column_basis(value):
    if value.ncols() == 0:
        return matrix(QQ, value.nrows(), 0)
    return value.column_space().basis_matrix().transpose()


def _augment_all(matrices, row_count):
    if not matrices:
        return matrix(QQ, row_count, 0)
    result = matrices[0]
    for value in matrices[1:]:
        result = result.augment(value)
    return result


def _matrix_digest(basis, matrices) -> str:
    pieces = [str(_monomial_exponent(b)) for b in basis]
    for value in matrices:
        pieces.append(";".join(
            ",".join(str(value[i, j]) for j in range(value.ncols()))
            for i in range(value.nrows())
        ))
    return sha256("|".join(pieces).encode("ascii")).hexdigest()


def local_artin_data(primary, coordinates) -> LocalArtinData:
    """Compute local Hilbert, tangent, socle, cone, and multiplication data."""
    point = _point_of_primary(primary, coordinates)
    local_ring, y, local_ideal = _translated_primary(
        primary, coordinates, point, order="degrevlex"
    )
    basis = tuple(sorted(local_ideal.normal_basis(),
                         key=lambda b: (b.degree(), _monomial_exponent(b))))
    index = {_monomial_exponent(b): i for i, b in enumerate(basis)}
    length = len(basis)

    multiplication = []
    for variable in y:
        value = matrix(QQ, length, length)
        for column, monomial in enumerate(basis):
            normal = local_ideal.reduce(variable * monomial)
            for exponent, coefficient in normal.dict().items():
                value[index[tuple(exponent)], column] = coefficient
        multiplication.append(value)
    multiplication = tuple(multiplication)

    filtration = identity_matrix(QQ, length)
    filtration_dimensions = [length]
    while filtration_dimensions[-1] != 0:
        images = [value * filtration for value in multiplication]
        filtration = _column_basis(_augment_all(images, length))
        filtration_dimensions.append(filtration.ncols())
        if len(filtration_dimensions) > length + 2:
            raise ArithmeticError("maximal-ideal filtration did not terminate")
    hilbert = tuple(filtration_dimensions[i] - filtration_dimensions[i + 1]
                    for i in range(len(filtration_dimensions) - 1))

    stacked = multiplication[0]
    for value in multiplication[1:]:
        stacked = stacked.stack(value)
    socle_vectors = stacked.right_kernel_matrix().rows()
    socle = tuple(local_ideal.reduce(sum((v[i] * basis[i]
                                          for i in range(length)),
                                         local_ring.zero()))
                   for v in socle_vectors)

    # A local negative-degree standard basis gives the lowest-degree initial
    # forms.  For this scheme these forms equal the centered homogeneous
    # squarefree monomial ideal, but the construction does not assume that.
    negative_ring, _, negative_ideal = _translated_primary(
        primary, coordinates, point, order="negdegrevlex"
    )
    tangent_ring = PolynomialRing(QQ, "t", 11, order="degrevlex")
    initial_forms = []
    for polynomial in negative_ideal.groebner_basis():
        minimum_degree = min(sum(exponent) for exponent in polynomial.dict())
        initial_forms.append(tangent_ring({tuple(exponent): coefficient
                                           for exponent, coefficient
                                           in polynomial.dict().items()
                                           if sum(exponent) == minimum_degree}))
    tangent_cone = tangent_ring.ideal(initial_forms)
    tangent_groebner = tuple(tangent_cone.groebner_basis())

    exponents = tuple(_monomial_exponent(b) for b in basis)
    faces = {tuple(i for i, power in enumerate(exponent) if power)
             for exponent in exponents}
    if any(any(power not in (0, 1) for power in exponent)
           for exponent in exponents):
        raise ArithmeticError("the local face-basis regression failed")
    maximal_faces = tuple(sorted(
        (face for face in faces
         if not any(set(face) < set(other) for other in faces)),
        key=lambda face: (len(face), face)
    ))
    active = tuple(sorted({i for face in faces for i in face}))

    return LocalArtinData(
        point=point,
        primary_ideal=primary,
        local_ring=local_ring,
        local_ideal=local_ideal,
        basis=basis,
        multiplication_matrices=multiplication,
        filtration_dimensions=tuple(filtration_dimensions),
        hilbert_function=hilbert,
        tangent_dimension=hilbert[1] if len(hilbert) > 1 else 0,
        nilpotency_index=len(hilbert),
        socle_basis=socle,
        tangent_cone_ideal=tangent_cone,
        tangent_cone_groebner=tangent_groebner,
        active_variables=active,
        maximal_faces=maximal_faces,
        multiplication_digest=_matrix_digest(basis, multiplication),
    )


def all_local_artin_data(ideal=None, coordinates=None) -> tuple[LocalArtinData, ...]:
    """Compute and point-sort the 20 primary local algebras."""
    if ideal is None or coordinates is None:
        _, coordinates, ideal = build_pentagon_ideal()
    primary = ideal.primary_decomposition()
    data = [local_artin_data(component, coordinates) for component in primary]
    return tuple(sorted(data, key=lambda item: item.point))


@lru_cache(maxsize=1)
def build_normalized_cut():
    """Return the exact normalized ``1 <-> 4`` polynomial cut.

    The return value is ``(S, c, nu, K, cut_equations)``.  There are 64
    boundary conditions but only 11 distinct orbit equations.  No ratio is
    taken, so conditions with ``Z1=Z4=0`` remain visible.
    """
    ring, old_coordinates, pentagon = build_pentagon_ideal()
    extended = PolynomialRing(
        QQ, names=tuple(f"c{i}" for i in range(11)) + ("nu",),
        order="degrevlex"
    )
    generators = extended.gens()
    coordinates, nu = generators[:11], generators[11]
    lifted_pentagons = [extended(f(*coordinates)) for f in pentagon.gens()]
    boundary_edges = tuple(frozenset(edge)
                           for edge in itertools.combinations(range(4), 2))
    internal_edges = tuple(frozenset((i, 4)) for i in range(4))
    cut_equations = set()
    subdivided = ((0, 1, 2, 4), (0, 1, 3, 4),
                  (0, 2, 3, 4), (1, 2, 3, 4))
    for values in itertools.product((0, 1), repeat=6):
        labels = dict(zip(boundary_edges, values))
        z_one = coordinates[ORBIT_OF[six_edge_labels((0, 1, 2, 3), labels)]]
        z_four = extended.zero()
        for internal_values in itertools.product((0, 1), repeat=4):
            extended_labels = dict(labels)
            extended_labels.update(dict(zip(internal_edges, internal_values)))
            product = extended.one()
            for tetrahedron in subdivided:
                product *= coordinates[
                    ORBIT_OF[six_edge_labels(tetrahedron, extended_labels)]
                ]
            z_four += product
        cut_equations.add(extended(nu * z_one - z_four))
    cut = tuple(sorted(cut_equations, key=str))
    ideal = extended.ideal(lifted_pentagons + list(cut))
    return extended, coordinates, nu, ideal, cut


def normalized_cut_components(original_primary=None):
    """Stable exact component description of the mixed-dimensional cut.

    Returns the predicted components and their intersection.  This avoids
    depending on the output order of a mixed-dimensional primary
    decomposition.  The components are 15 reduced nonzero points, the
    reduced zero-weight line, and ``Q_O + (nu)`` at the embedded origin.
    """
    ring, coordinates, pentagon = build_pentagon_ideal()
    extended, c_ext, nu, cut, _ = build_normalized_cut()
    if original_primary is None:
        original_primary = pentagon.primary_decomposition()
    zero_primary = next(q for q in original_primary
                        if _point_of_primary(q, coordinates) == (QQ.zero(),) * 11)
    zero_lift = [extended(f(*c_ext)) for f in zero_primary.gens()]
    components = [extended.ideal(c_ext), extended.ideal(zero_lift + [nu])]
    families = point_families()
    normalized = []
    for name, points in families.items():
        if name in {"A", "B", "AB"}:
            normalized.extend((point, QQ.one()) for point in points)
        elif name in {"F", "C", "H", "D"}:
            normalized.extend((point, QQ(2)) for point in points)
    for point, nu_value in sorted(normalized):
        components.append(extended.ideal(
            [c_ext[i] - point[i] for i in range(11)] + [nu - nu_value]
        ))
    intersection = components[0]
    for component in components[1:]:
        intersection = intersection.intersection(component)
    return tuple(components), intersection


def nonzero_normalized_cut():
    """Saturate away the zero tensor; return ``(K_nonzero, exponent)``.

    Saturation is by the irrelevant ideal ``(c0,...,c10)``, not by the
    coordinate product (which would incorrectly remove sparse solutions).
    Every point left has ``nu=1`` or ``2``, so ``nu`` is automatically a unit
    on this finite cut.  Closed state sums nevertheless use its inverse.
    """
    extended, coordinates, _, cut, _ = build_normalized_cut()
    return cut.saturation(extended.ideal(coordinates))


def boundary_nilpotent_witness(ideal=None, coordinates=None):
    """A state-sum nilpotent in the *original* quotient ``R/I``.

    ``W=c1`` is a one-tetrahedron fixed-boundary amplitude.  The polynomial
    ``W^2-W/2`` (two disjoint copies minus one copy) vanishes at all 20
    reduced points, but has a nonzero square-zero class in ``R/I``.
    """
    if ideal is None or coordinates is None:
        _, coordinates, ideal = build_pentagon_ideal()
    polynomial = coordinates[1] ** 2 - QQ(1) / 2 * coordinates[1]
    normal_form = ideal.reduce(polynomial)
    square_normal_form = ideal.reduce(normal_form ** 2)
    return polynomial, normal_form, square_normal_form


def boundary_four_simplex() -> tuple[frozenset[int], ...]:
    """The five-tetrahedron boundary of a 4-simplex, a triangulated S^3."""
    return tuple(frozenset(t) for t in itertools.combinations(range(5), 4))


def stellar_subdivide_tetrahedron(tetrahedra, index=0, new_vertex=None):
    """Perform a simplicial ``1 -> 4`` subdivision of one tetrahedron."""
    tetrahedra = tuple(tetrahedra)
    vertices = set().union(*tetrahedra)
    if new_vertex is None:
        new_vertex = max(vertices) + 1
    if new_vertex in vertices:
        raise ValueError("the stellar vertex must be new")
    chosen = tetrahedra[index]
    replacement = tuple(frozenset((set(chosen) - {v}) | {new_vertex})
                        for v in sorted(chosen))
    return tetrahedra[:index] + tetrahedra[index + 1:] + replacement


def suspension_tetrahedral_sphere() -> tuple[frozenset[int], ...]:
    """The suspension of the tetrahedral 2-sphere, another S^3 triangulation."""
    triangles = itertools.combinations(range(4), 3)
    return tuple(frozenset(set(triangle) | {apex})
                 for triangle in triangles for apex in (4, 5))


def join_triangle_cycles() -> tuple[frozenset[int], ...]:
    """The join ``C3*C3 = S^1*S^1``, a nine-tetrahedron S^3."""
    first = tuple((i, (i + 1) % 3) for i in range(3))
    second = tuple((3 + i, 3 + (i + 1) % 3) for i in range(3))
    return tuple(frozenset(a + b) for a in first for b in second)


def triangulation_record(tetrahedra) -> dict[str, int | bool]:
    """Exact incidence certificate for a closed simplicial 3-manifold.

    In dimension three, connected closed vertex links with every link edge
    incident to two link triangles and Euler characteristic two are 2-spheres.
    The returned ``manifold`` flag checks precisely those finite conditions.
    """
    tetrahedra = tuple(frozenset(t) for t in tetrahedra)
    vertices = set().union(*tetrahedra)
    edges = {frozenset(e) for t in tetrahedra for e in itertools.combinations(t, 2)}
    triangles = [frozenset(f) for t in tetrahedra
                 for f in itertools.combinations(t, 3)]
    triangle_counts = {f: triangles.count(f) for f in set(triangles)}
    closed = bool(triangle_counts) and all(n == 2 for n in triangle_counts.values())

    link_spheres = True
    for vertex in vertices:
        link_triangles = [frozenset(set(t) - {vertex})
                          for t in tetrahedra if vertex in t]
        link_vertices = set().union(*link_triangles)
        link_edges = [frozenset(e) for f in link_triangles
                      for e in itertools.combinations(f, 2)]
        link_edge_counts = {e: link_edges.count(e) for e in set(link_edges)}
        adjacency = {v: set() for v in link_vertices}
        for edge in set(link_edges):
            a, b = tuple(edge)
            adjacency[a].add(b)
            adjacency[b].add(a)
        reached = set()
        if link_vertices:
            stack = [next(iter(link_vertices))]
            while stack:
                current = stack.pop()
                if current not in reached:
                    reached.add(current)
                    stack.extend(adjacency[current] - reached)
        euler = len(link_vertices) - len(set(link_edges)) + len(link_triangles)
        link_spheres &= (reached == link_vertices and euler == 2
                         and all(n == 2 for n in link_edge_counts.values()))
    return {
        "vertices": len(vertices),
        "edges": len(edges),
        "triangles": len(set(triangles)),
        "tetrahedra": len(tetrahedra),
        "euler": len(vertices) - len(edges) + len(set(triangles)) - len(tetrahedra),
        "closed": closed,
        "vertex_links_are_spheres": bool(link_spheres),
        "manifold": bool(closed and link_spheres),
    }


def state_sum_polynomial(tetrahedra, ring=None, coordinates=None):
    """Unnormalized binary edge state-sum polynomial of a small complex."""
    if ring is None or coordinates is None:
        ring, coordinates, _ = build_pentagon_ideal()
    tetrahedra = tuple(frozenset(t) for t in tetrahedra)
    edges = tuple(sorted(
        {frozenset(edge) for tet in tetrahedra
         for edge in itertools.combinations(tet, 2)},
        key=lambda edge: tuple(sorted(edge))
    ))
    if len(edges) > 20:
        raise ValueError("exact enumeration is intentionally limited to 20 edges")
    coefficient_by_exponent: dict[tuple[int, ...], int] = {}
    for values in itertools.product((0, 1), repeat=len(edges)):
        labels = dict(zip(edges, values))
        exponent = [0] * 11
        for tetrahedron in tetrahedra:
            exponent[ORBIT_OF[six_edge_labels(tetrahedron, labels)]] += 1
        key = tuple(exponent)
        coefficient_by_exponent[key] = coefficient_by_exponent.get(key, 0) + 1
    return ring(coefficient_by_exponent)


def normalized_partition_value(tetrahedra, point, nu, polynomial=None):
    """Evaluate ``nu^(-V) Z`` for a normalized nonzero support point."""
    ring, coordinates, _ = build_pentagon_ideal()
    if polynomial is None:
        polynomial = state_sum_polynomial(tetrahedra, ring, coordinates)
    vertices = len(set().union(*tetrahedra))
    return QQ(polynomial(*tuple(point))) / QQ(nu) ** vertices


def partition_function_class(point: Sequence) -> str:
    """The induced closed partition function, not a coordinate equivalence.

    For a closed combinatorial 3-manifold ``M``, write ``b0`` for its number
    of components and ``h1 = |H^1(M; F2)|``.  The return strings mean:

    ``one``: 1; ``components``: 2^b0;
    ``half_h1``: 2^(-b0) h1; ``h1``: h1.
    """
    family = family_of_point(point)
    if family in {"A", "B", "H"}:
        return "one"
    if family == "AB":
        return "components"
    if family in {"F", "C"}:
        return "half_h1"
    if family == "D":
        return "h1"
    raise ValueError("the point does not define a nonzero normalized theory")


def partition_formula_value(class_name: str, b0: int, h1_size: int):
    """Evaluate one of the four exact closed partition-function formulas."""
    if class_name == "one":
        return QQ.one()
    if class_name == "components":
        return QQ(2) ** b0
    if class_name == "half_h1":
        return QQ(h1_size) / QQ(2) ** b0
    if class_name == "h1":
        return QQ(h1_size)
    raise ValueError(f"unknown partition-function class: {class_name}")
