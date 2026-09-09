"""Exact finite laboratory for Works 2300--2337.

Only standard-library arithmetic is used.  Strong matching routines implement
the vertex-filtration construction and then take the downward closure required
by SM(K); they do not encode any of the source paper's homotopy answers.
"""
from __future__ import annotations

from fractions import Fraction
from itertools import combinations, permutations, product
from math import factorial, gcd

Q = Fraction


# ---------- finite matrices and coefficient-sensitive chain data ----------

def transpose(matrix):
    return tuple(tuple(matrix[i][j] for i in range(len(matrix))) for j in range(len(matrix[0]))) if matrix else ()


def matmul(left, right):
    if not left or not right:
        return ()
    return tuple(tuple(sum(left[i][k] * right[k][j] for k in range(len(right)))
                       for j in range(len(right[0]))) for i in range(len(left)))


def matvec(matrix, vector):
    return tuple(sum(a * b for a, b in zip(row, vector)) for row in matrix)


def determinant(matrix):
    """Bareiss determinant over Z."""
    n = len(matrix)
    if n == 0:
        return 1
    a = [list(map(int, row)) for row in matrix]
    sign, previous = 1, 1
    for k in range(n - 1):
        pivot = next((i for i in range(k, n) if a[i][k]), None)
        if pivot is None:
            return 0
        if pivot != k:
            a[k], a[pivot] = a[pivot], a[k]
            sign *= -1
        q = a[k][k]
        for i in range(k + 1, n):
            for j in range(k + 1, n):
                a[i][j] = (a[i][j] * q - a[i][k] * a[k][j]) // previous
        previous = q
    return sign * a[n - 1][n - 1]


def rank_q(matrix):
    if not matrix or not matrix[0]:
        return 0
    a = [[Q(x) for x in row] for row in matrix]
    rank = 0
    for col in range(len(a[0])):
        pivot = next((i for i in range(rank, len(a)) if a[i][col]), None)
        if pivot is None:
            continue
        a[rank], a[pivot] = a[pivot], a[rank]
        q = a[rank][col]
        a[rank] = [x / q for x in a[rank]]
        for i in range(len(a)):
            if i != rank and a[i][col]:
                q = a[i][col]
                a[i] = [x - q * y for x, y in zip(a[i], a[rank])]
        rank += 1
    return rank


def rank_mod(matrix, prime=2):
    if not matrix or not matrix[0]:
        return 0
    a = [[int(x) % prime for x in row] for row in matrix]
    rank = 0
    for col in range(len(a[0])):
        pivot = next((i for i in range(rank, len(a)) if a[i][col]), None)
        if pivot is None:
            continue
        a[rank], a[pivot] = a[pivot], a[rank]
        inv = pow(a[rank][col], -1, prime)
        a[rank] = [(x * inv) % prime for x in a[rank]]
        for i in range(len(a)):
            if i != rank and a[i][col]:
                q = a[i][col]
                a[i] = [(x - q * y) % prime for x, y in zip(a[i], a[rank])]
        rank += 1
    return rank


def smith_invariants(matrix):
    """Nonzero Smith invariant factors from determinantal divisors.

    This exact minor method is intended for the campaign's small matrices.
    """
    if not matrix or not matrix[0]:
        return ()
    rows, cols = len(matrix), len(matrix[0])
    rank = rank_q(matrix)
    divisors = [1]
    for k in range(1, rank + 1):
        delta = 0
        for rr in combinations(range(rows), k):
            for cc in combinations(range(cols), k):
                minor = tuple(tuple(matrix[i][j] for j in cc) for i in rr)
                delta = gcd(delta, abs(determinant(minor)))
        divisors.append(delta)
    return tuple(divisors[k] // divisors[k - 1] for k in range(1, len(divisors)))


def homology_dimensions_field(chain_dims, boundaries, prime=2):
    """Betti dimensions for d_q:C_q -> C_{q-1}."""
    answer = []
    for q, dim in enumerate(chain_dims):
        outgoing = rank_mod(boundaries.get(q, ()), prime) if q in boundaries else 0
        incoming = rank_mod(boundaries.get(q + 1, ()), prime) if q + 1 in boundaries else 0
        answer.append(dim - outgoing - incoming)
    return tuple(answer)


# ---------- Q8, its V4 quotient, and section carry ----------

_BASIS_PRODUCT = {
    (0, 0): (1, 0), (0, 1): (1, 1), (0, 2): (1, 2), (0, 3): (1, 3),
    (1, 0): (1, 1), (2, 0): (1, 2), (3, 0): (1, 3),
    (1, 1): (-1, 0), (2, 2): (-1, 0), (3, 3): (-1, 0),
    (1, 2): (1, 3), (2, 3): (1, 1), (3, 1): (1, 2),
    (2, 1): (-1, 3), (3, 2): (-1, 1), (1, 3): (-1, 2),
}


def qencode(sign, basis):
    return basis if sign == 1 else basis + 4


def qdecode(value):
    return (1, value) if value < 4 else (-1, value - 4)


def qmul(left, right):
    sl, bl = qdecode(left); sr, br = qdecode(right)
    s, b = _BASIS_PRODUCT[(bl, br)]
    return qencode(sl * sr * s, b)


def qinv(value):
    return next(x for x in range(8) if qmul(value, x) == qmul(x, value) == 0)


def v4add(left, right):
    return left ^ right


def qsection(value):
    return value


def qcarry(left, right):
    return qmul(qmul(qsection(left), qsection(right)), qinv(qsection(v4add(left, right))))


def qcarry_sign(left, right):
    value = qcarry(left, right)
    assert value in (0, 4)
    return 1 if value == 0 else -1


def qcarry_cocycle(a, b, c):
    return qcarry_sign(a, b) * qcarry_sign(v4add(a, b), c) == qcarry_sign(b, c) * qcarry_sign(a, v4add(b, c))


# ---------- valuations, Witt digits, ghosts, and Hensel lifting ----------

def vp_integer(value, prime=2):
    if value == 0:
        return None
    value, answer = abs(value), 0
    while value % prime == 0:
        value //= prime; answer += 1
    return answer


def vp(value, prime=2):
    value = Q(value)
    if value == 0:
        return None
    return vp_integer(value.numerator, prime) - vp_integer(value.denominator, prime)


def bits(value, length):
    return tuple((int(value) >> i) & 1 for i in range(length))


def from_bits(row):
    return sum(int(x) << i for i, x in enumerate(row))


def witt_add(left, right):
    n = len(left)
    return bits((from_bits(left) + from_bits(right)) % (2 ** n), n)


def witt_mul(left, right):
    n = len(left)
    return bits((from_bits(left) * from_bits(right)) % (2 ** n), n)


def binary_add_receipt(left, right, length):
    a, b = bits(left, length), bits(right, length)
    carry, output, carries = 0, [], []
    for x, y in zip(a, b):
        total = x + y + carry
        output.append(total % 2)
        carry = total // 2
        carries.append(carry)
    return tuple(output), tuple(carries), carry


def ghost(row):
    return tuple(sum((2 ** i) * (row[i] ** (2 ** (k - i))) for i in range(k + 1)) for k in range(len(row)))


def hensel_roots(max_power=8):
    """Compatible root of f=x^2+x+2 starting at 0 mod 2."""
    roots = []
    previous = 0
    for n in range(1, max_power + 1):
        modulus = 2 ** n
        candidates = tuple(x for x in range(modulus) if (x * x + x + 2) % modulus == 0 and
                           (x == 0 if n == 1 else x % (modulus // 2) == previous))
        assert len(candidates) == 1
        previous = candidates[0]
        roots.append(previous)
    return tuple(roots)


def normalized_unit(value):
    valuation = vp_integer(value)
    if valuation is None:
        return None, 0
    return valuation, value // (2 ** valuation)


# ---------- simplicial and strong-discrete-Morse strategy complexes ----------

def all_nonempty_subsets(vertices):
    vertices = tuple(sorted(vertices))
    return tuple(frozenset(c) for k in range(1, len(vertices) + 1) for c in combinations(vertices, k))


def face_closure(facets):
    return frozenset(face for facet in facets for face in all_nonempty_subsets(facet))


def maximal_faces(faces):
    faces = tuple(set(faces))
    return tuple(sorted((f for f in faces if not any(f < g for g in faces)), key=lambda x: (len(x), tuple(sorted(x)))))


def induced_faces(faces, vertices):
    vertices = frozenset(vertices)
    return frozenset(face for face in faces if face <= vertices)


def dominators(prefix_faces, vertex):
    facets = maximal_faces(f for f in prefix_faces if vertex in f)
    active = set().union(*prefix_faces) if prefix_faces else set()
    return tuple(sorted(a for a in active if a != vertex and facets and all(a in facet for facet in facets)))


def strong_matchings(facets):
    """Enumerate filtration-generated strong matchings, including empty."""
    faces = face_closure(tuple(frozenset(f) for f in facets))
    vertices = tuple(sorted(set().union(*faces)))
    found = set()
    for order in permutations(vertices):
        states = {frozenset()}
        prefix = []
        for vertex in order:
            prefix.append(vertex)
            local = induced_faces(faces, prefix)
            choices = dominators(local, vertex)
            if not choices:
                continue
            next_states = set()
            for matching in states:
                for apex in choices:
                    pairs = frozenset((tuple(sorted(face)), tuple(sorted(face | {apex})))
                                      for face in local if vertex in face and apex not in face and (face | {apex}) in local)
                    next_states.add(matching | pairs)
            states = next_states
        found.update(states)
    return tuple(sorted(found, key=lambda m: (len(m), repr(sorted(m)))))


def generated_facets(matchings):
    nonempty = tuple(m for m in set(matchings) if m)
    return maximal_faces(nonempty)


def sm_facets(facets, pure=False):
    generated = generated_facets(strong_matchings(facets))
    if pure and generated:
        maximum = max(map(len, generated))
        return tuple(f for f in generated if len(f) == maximum)
    return generated


def simplicial_faces_by_dimension(facets):
    closure = face_closure(facets)
    if not closure:
        return ()
    maximum = max(len(f) for f in closure)
    return tuple(tuple(sorted((f for f in closure if len(f) == k + 1), key=lambda x: repr(sorted(x)))) for k in range(maximum))


def boundary_mod2(higher, lower):
    index = {face: i for i, face in enumerate(lower)}
    matrix = [[0 for _ in higher] for _ in lower]
    for j, face in enumerate(higher):
        for sub in combinations(tuple(face), len(face) - 1):
            matrix[index[frozenset(sub)]][j] ^= 1
    return tuple(tuple(row) for row in matrix)


def betti_mod2(facets):
    levels = simplicial_faces_by_dimension(facets)
    if not levels:
        return ()
    ranks = [0] * len(levels)
    for k in range(1, len(levels)):
        ranks[k] = rank_mod(boundary_mod2(levels[k], levels[k - 1]), 2)
    return tuple(len(levels[k]) - ranks[k] - (ranks[k + 1] if k + 1 < len(levels) else 0) for k in range(len(levels)))


def path_facets(edges):
    return tuple((i, i + 1) for i in range(edges))


def cycle_facets(vertices):
    return tuple((i, (i + 1) % vertices) for i in range(vertices))


def star_facets(leaves):
    return tuple((0, i) for i in range(1, leaves + 1))


def simplex_facets(dimension):
    return (tuple(range(dimension + 1)),)


def simplex_boundary_facets(dimension):
    vertices = tuple(range(dimension + 1))
    return tuple(tuple(v for v in vertices if v != missing) for missing in vertices)


def complete_graph_facets(vertices):
    return tuple(combinations(range(vertices), 2))


def graph_morse_facets(edges):
    """Facets of all graph Morse matchings via directed rooted forests."""
    edges = tuple(tuple(sorted(e)) for e in edges)
    arcs = tuple((v, edge) for edge in edges for v in edge)
    valid = []
    for mask in range(1, 1 << len(arcs)):
        chosen = tuple(arcs[i] for i in range(len(arcs)) if mask & (1 << i))
        if len({v for v, _ in chosen}) < len(chosen) or len({e for _, e in chosen}) < len(chosen):
            continue
        successor = {v: (e[1] if e[0] == v else e[0]) for v, e in chosen}
        cyclic = False
        for start in successor:
            seen, cursor = set(), start
            while cursor in successor:
                if cursor in seen:
                    cyclic = True; break
                seen.add(cursor); cursor = successor[cursor]
            if cyclic:
                break
        if not cyclic:
            valid.append(frozenset((tuple((v,)), tuple(e)) for v, e in chosen))
    return maximal_faces(valid)


# ---------- partial-apartment and metric residual helpers ----------

def mat2mul(left, right):
    return tuple(tuple(sum(left[i][k] * right[k][j] for k in range(2)) for j in range(2)) for i in range(2))


def mat2transpose(matrix):
    return ((matrix[0][0], matrix[1][0]), (matrix[0][1], matrix[1][1]))


def mat2det(matrix):
    return matrix[0][0] * matrix[1][1] - matrix[0][1] * matrix[1][0]


def mat2inv(matrix):
    d = mat2det(matrix)
    return ((Q(matrix[1][1], d), Q(-matrix[0][1], d)), (Q(-matrix[1][0], d), Q(matrix[0][0], d)))


def quadratic(matrix, vector):
    return sum(vector[i] * matrix[i][j] * vector[j] for i in range(2) for j in range(2))


def residual_transport(matrix, residual=((0, 1), (1, 0))):
    inverse = mat2inv(matrix)
    return mat2mul(mat2transpose(inverse), mat2mul(residual, inverse))


def floyd_warshall(vertices, weighted_edges):
    inf = Q(10**9)
    distance = {(a, b): (Q(0) if a == b else inf) for a in vertices for b in vertices}
    for a, b, weight in weighted_edges:
        distance[a, b] = distance[b, a] = min(distance[a, b], Q(weight))
    for k in vertices:
        for i in vertices:
            for j in vertices:
                distance[i, j] = min(distance[i, j], distance[i, k] + distance[k, j])
    return distance


# ---------- finite p-adic series valuation probes ----------

def exp_term_valuations(x, terms=10):
    return tuple(vp(Q(x) ** k / factorial(k)) for k in range(1, terms + 1))


def log_term_valuations(z, terms=10):
    return tuple(vp(Q(z) ** k / k) for k in range(1, terms + 1))
