"""Exact finite primitives for Works 2346--2398.

The module deliberately distinguishes source-complex cells, generated strong
matchings, faces of their downward closure, local coefficients, object
cochains, and heuristic routes.  It imports arithmetic already audited by
Theory 105 but contains an independent graph-only C4 census.
"""
from __future__ import annotations

from fractions import Fraction
from itertools import combinations, permutations, product

from witt_cech_strong_morse_common import (
    betti_mod2, face_closure, generated_facets, maximal_faces, qinv, qmul,
    rank_mod, rank_q, simplicial_faces_by_dimension, smith_invariants,
    strong_matchings,
)

Q = Fraction


def matching_key(matching):
    return (len(matching), repr(sorted(matching)))


def boundary_fixed(matching, boundary_faces):
    """Pointwise-fixed boundary: no matched Hasse edge touches a B simplex."""
    boundary_faces = frozenset(boundary_faces)
    return all(frozenset(lower) not in boundary_faces and
               frozenset(upper) not in boundary_faces
               for lower, upper in matching)


def trim_boundary_pairs(matching, boundary_faces):
    """Suppress Hasse-pair vertices touching the pointwise-fixed boundary."""
    boundary_faces = frozenset(boundary_faces)
    return frozenset((lower, upper) for lower, upper in matching
                     if frozenset(lower) not in boundary_faces and
                     frozenset(upper) not in boundary_faces)


def strict_output_relative_matchings(facets, boundary_facets):
    """Hostile variant: reject a whole filtration output if any pair touches B."""
    boundary = face_closure(tuple(frozenset(f) for f in boundary_facets))
    return tuple(sorted((m for m in strong_matchings(facets)
                         if boundary_fixed(m, boundary)), key=matching_key))


def relative_strong_matchings(facets, boundary_facets):
    """Trim each absolute output; its closure equals the induced SM subcomplex."""
    boundary = face_closure(tuple(frozenset(f) for f in boundary_facets))
    trimmed = {trim_boundary_pairs(matching, boundary)
               for matching in strong_matchings(facets)}
    return tuple(sorted(trimmed, key=matching_key))


def relative_sm_facets(facets, boundary_facets, pure=False):
    generated = generated_facets(relative_strong_matchings(facets, boundary_facets))
    if pure and generated:
        maximum = max(map(len, generated))
        return tuple(f for f in generated if len(f) == maximum)
    return generated


def f_vector(facets):
    return tuple(map(len, simplicial_faces_by_dimension(facets)))


def euler_characteristic(facets):
    return sum(((-1) ** i) * n for i, n in enumerate(f_vector(facets)))


def c4_independent_matchings():
    """Graph-only census: a new cycle vertex pairs iff one neighbor is earlier."""
    edges = {frozenset((i, (i + 1) % 4)) for i in range(4)}
    outputs = []
    order_rows = []
    for order in permutations(range(4)):
        earlier = set()
        pairs = set()
        for vertex in order:
            neighbors = sorted(next(iter(edge - {vertex})) for edge in edges if vertex in edge and (edge - {vertex}) <= earlier)
            if len(neighbors) == 1:
                edge = tuple(sorted((vertex, neighbors[0])))
                pairs.add((tuple((vertex,)), edge))
            earlier.add(vertex)
        matching = frozenset(pairs)
        outputs.append(matching)
        order_rows.append((order, matching))
    return tuple(order_rows), tuple(sorted(set(outputs), key=matching_key))


def barycentric_facets(facets):
    """Facets of the order complex of the nonempty face poset."""
    chains = set()
    for facet in facets:
        facet = tuple(sorted(facet))
        for order in permutations(facet):
            chain = tuple(tuple(sorted(order[:i])) for i in range(1, len(order) + 1))
            chains.add(frozenset(chain))
    return maximal_faces(chains)


def order_complex_from_covers(cells, covers):
    """Order complex from a validated finite-poset Hasse cover relation."""
    cells = tuple(cells); covers = tuple(covers)
    up = {x: [] for x in cells}; down = {x: [] for x in cells}
    for lower, upper in covers:
        up[lower].append(upper); down[upper].append(lower)
    minima = tuple(x for x in cells if not down[x])
    chains = []

    def walk(chain):
        successors = up[chain[-1]]
        if not successors:
            chains.append(frozenset(chain)); return
        for nxt in successors:
            walk(chain + (nxt,))

    for minimum in minima:
        walk((minimum,))
    return maximal_faces(chains)


def square_face_poset():
    vertices = tuple(f"v{i}" for i in range(4))
    edges = tuple(f"e{i}" for i in range(4))
    face = ("f",)
    covers = []
    for i, edge in enumerate(edges):
        covers.extend(((vertices[i], edge), (vertices[(i + 1) % 4], edge), (edge, "f")))
    return vertices + edges + face, tuple(covers)


# ---------- finite BQ8 descent groupoid ----------

def cech_cocycle_q8(g01, g12):
    return (g01, g12, qmul(g12, g01))


def gauge_cocycle_q8(cocycle, gauges):
    g01, g12, g02 = cocycle
    h0, h1, h2 = gauges
    return (
        qmul(qmul(h1, g01), qinv(h0)),
        qmul(qmul(h2, g12), qinv(h1)),
        qmul(qmul(h2, g02), qinv(h0)),
    )


def q8_weak_descent_objects():
    return tuple(cech_cocycle_q8(a, b) for a in range(8) for b in range(8))


def q8_trivial_orbit():
    trivial = cech_cocycle_q8(0, 0)
    return frozenset(gauge_cocycle_q8(trivial, h) for h in product(range(8), repeat=3))


def q8_trivial_stabilizer():
    trivial = cech_cocycle_q8(0, 0)
    return tuple(h for h in product(range(8), repeat=3) if gauge_cocycle_q8(trivial, h) == trivial)


def v4_transition(potentials):
    return tuple(potentials[i] ^ potentials[j] for i, j in ((0, 1), (1, 2), (0, 2)))


# ---------- strategy/object totalization ----------

def sign_local_system_boundary(monodromy=-1):
    return monodromy - 1


def strategy_object_total_boundary(object_coefficient=2, monodromy=-1):
    """Boundary for a,b -> c,d after the signed zigzag convention."""
    twist = -(monodromy - 1)
    return ((object_coefficient, -twist), (0, object_coefficient))


def field_betti_of_two_term(matrix, prime):
    rows = len(matrix); cols = len(matrix[0]) if matrix else 0
    rank = rank_mod(matrix, prime)
    return (cols - rank, rows - rank)


# ---------- finite inverse towers ----------

def residue_tower_tuple(top, prime, levels):
    return tuple(top % (prime ** n) for n in range(1, levels + 1))


def residue_tower_tuples(prime=2, levels=6):
    return tuple(residue_tower_tuple(top, prime, levels) for top in range(prime ** levels))


def finite_delta(vector, prime=2):
    return tuple((vector[n] - vector[n + 1]) % (prime ** (n + 1)) for n in range(len(vector) - 1))


def finite_delta_preimage(target, prime=2):
    """A recursive preimage for Delta(x)_n=x_n-red(x_{n+1})."""
    levels = len(target) + 1
    values = [0] * levels
    values[-1] = 0
    for n in range(levels - 2, -1, -1):
        modulus = prime ** (n + 1)
        values[n] = (target[n] + values[n + 1]) % modulus
    return tuple(values)


# ---------- a finite Eisenstein pi^2=2 coefficient tower ----------

def ramified_moduli(level):
    if level % 2 == 0:
        m = level // 2
        return 2 ** m, 2 ** m
    m = level // 2
    return 2 ** (m + 1), 2 ** m


def ramified_normalize(value, level):
    ma, mb = ramified_moduli(level)
    return (value[0] % ma, value[1] % mb)


def ramified_elements(level):
    ma, mb = ramified_moduli(level)
    return tuple(product(range(ma), range(mb)))


def ramified_add(left, right, level):
    return ramified_normalize((left[0] + right[0], left[1] + right[1]), level)


def ramified_mul(left, right, level):
    # (a+b*pi)(c+d*pi), pi^2=2
    return ramified_normalize((left[0] * right[0] + 2 * left[1] * right[1],
                               left[0] * right[1] + left[1] * right[0]), level)


def ramified_reduce(value, lower_level):
    return ramified_normalize(value, lower_level)


# ---------- rank-two connection tensors ----------

def m2mul(left, right):
    return tuple(tuple(sum(left[i][k] * right[k][j] for k in range(2))
                       for j in range(2)) for i in range(2))


def m2add(left, right, scale=1):
    return tuple(tuple(left[i][j] + scale * right[i][j] for j in range(2)) for i in range(2))


def m2transpose(matrix):
    return ((matrix[0][0], matrix[1][0]), (matrix[0][1], matrix[1][1]))


def m2det(matrix):
    return matrix[0][0] * matrix[1][1] - matrix[0][1] * matrix[1][0]


def m2inv(matrix):
    determinant = m2det(matrix)
    return ((Q(matrix[1][1], determinant), Q(-matrix[0][1], determinant)),
            (Q(-matrix[1][0], determinant), Q(matrix[0][0], determinant)))


def tensor_transport(frame, tensor):
    inverse = m2inv(frame)
    return m2mul(m2transpose(inverse), m2mul(tensor, inverse))


def connection_residual(frame, source_metric, target_metric):
    return m2add(target_metric, tensor_transport(frame, source_metric), -1)


def covariant_coboundary(a01, a12, a02, g0, g1, g2):
    r01 = connection_residual(a01, g0, g1)
    r12 = connection_residual(a12, g1, g2)
    r02 = connection_residual(a02, g0, g2)
    return m2add(m2add(r02, r12, -1), tensor_transport(a12, r01), -1)


def gauge_frame(frame, source_gauge, target_gauge):
    return m2mul(target_gauge, m2mul(frame, m2inv(source_gauge)))


def zero2():
    return ((Q(0), Q(0)), (Q(0), Q(0)))


def identity2():
    return ((Q(1), Q(0)), (Q(0), Q(1)))
