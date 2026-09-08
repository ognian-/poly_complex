"""Exact finite helpers for Works 2118--2148.

The Work 2145 independent reconstruction must not import this module.
"""
from __future__ import annotations

from collections import defaultdict
from fractions import Fraction
from itertools import product
from math import gcd


def det2(u, v):
    return int(u[0]) * int(v[1]) - int(u[1]) * int(v[0])


def primitive(v):
    g = gcd(abs(int(v[0])), abs(int(v[1])))
    return tuple(int(x) // g for x in v) if g else tuple(v)


def cone_index(rays):
    if len(rays) != 2:
        return 0
    return abs(det2(primitive(rays[0]), primitive(rays[1])))


def dot(u, v):
    return sum(int(a) * int(b) for a, b in zip(u, v))


def dual_monoid_points(rays, bound):
    """Enumerate sigma-dual lattice points in a symmetric finite box."""
    return tuple(
        m for m in product(range(-bound, bound + 1), repeat=len(rays[0]))
        if all(dot(m, ray) >= 0 for ray in rays)
    )


def is_face_ray(ray, cone_rays):
    r = primitive(ray)
    return any(primitive(v) == r for v in cone_rays)


def transitive_closure(objects, arrows):
    reach = {(x, x) for x in objects} | set(arrows)
    changed = True
    while changed:
        changed = False
        additions = {(a, d) for a, b in reach for c, d in reach if b == c}
        if not additions <= reach:
            reach |= additions
            changed = True
    return frozenset(reach)


def comma_left(source_objects, source_order, target_objects, target_order, mapping, target):
    """Objects (c, Kc -> target) of (K down target) for finite posets."""
    src = transitive_closure(source_objects, source_order)
    dst = transitive_closure(target_objects, target_order)
    objects = tuple(c for c in source_objects if (mapping[c], target) in dst)
    arrows = tuple((c, d) for c in objects for d in objects if (c, d) in src)
    return objects, arrows


def comma_right(source_objects, source_order, target_objects, target_order, mapping, target):
    """Objects (target -> Kc) of (target down K) for finite posets."""
    src = transitive_closure(source_objects, source_order)
    dst = transitive_closure(target_objects, target_order)
    objects = tuple(c for c in source_objects if (target, mapping[c]) in dst)
    arrows = tuple((c, d) for c in objects for d in objects if (c, d) in src)
    return objects, arrows


def connected_components(objects, arrows):
    neighbors = {x: set() for x in objects}
    for a, b in arrows:
        neighbors[a].add(b); neighbors[b].add(a)
    components = []
    unseen = set(objects)
    while unseen:
        seed = min(unseen, key=str); stack = [seed]; component = set()
        while stack:
            x = stack.pop()
            if x in component: continue
            component.add(x); unseen.discard(x); stack.extend(neighbors[x] - component)
        components.append(tuple(sorted(component, key=str)))
    return tuple(components)


def nerve_euler(objects, arrows):
    """Euler shadow of a finite poset nerve through nonidentity 2-chains."""
    strict = tuple((a, b) for a, b in arrows if a != b)
    triangles = {(a, b, c) for a, b in strict for x, c in strict if b == x and a != c}
    return len(objects) - len(strict) + len(triangles)


def set_colimit_cardinality(objects, arrows, fibres, maps):
    """Exact finite Set-colimit cardinality by quotienting tagged elements."""
    tagged = tuple((o, x) for o in objects for x in fibres[o])
    parent = {x: x for x in tagged}
    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]; x = parent[x]
        return x
    def union(a, b):
        a, b = find(a), find(b)
        if a != b: parent[max(a, b, key=str)] = min(a, b, key=str)
    for a, b in arrows:
        if a == b: continue
        for x in fibres[a]: union((a, x), (b, maps[(a, b)][x]))
    return len({find(x) for x in tagged})


def set_limit_tuples(objects, arrows, fibres, maps):
    """Exact finite Set-limit as compatible tuples."""
    if not objects:
        return ((),)
    answer = []
    for values in product(*(fibres[o] for o in objects)):
        assignment = dict(zip(objects, values))
        if all(a == b or maps[(a, b)][assignment[a]] == assignment[b] for a, b in arrows):
            answer.append(values)
    return tuple(answer)


def permutation_kernel(permutations, observed):
    """Return permutations acting trivially after an observer map."""
    return tuple(p for p in permutations if all(observed[p[i]] == observed[i] for i in range(len(p))))


def monomial_image(exponent, columns):
    return tuple(sum(exponent[j] * columns[j][i] for j in range(len(columns))) for i in range(len(columns[0])))


def integer_kernel_moves(columns, degree_bound):
    """Enumerate primitive signed kernel moves in a finite coefficient box."""
    moves = set()
    for z in product(range(-degree_bound, degree_bound + 1), repeat=len(columns)):
        if not any(z) or any(sum(z[j] * columns[j][i] for j in range(len(columns))) for i in range(len(columns[0]))):
            continue
        g = 0
        for x in z: g = gcd(g, abs(x))
        if g != 1: continue
        first = next(x for x in z if x)
        moves.add(tuple(-x for x in z) if first < 0 else tuple(z))
    return tuple(sorted(moves))


def matrix_rank_q(matrix):
    if not matrix: return 0
    work = [[Fraction(x) for x in row] for row in matrix]
    rank = 0
    for column in range(len(work[0])):
        pivot = next((i for i in range(rank, len(work)) if work[i][column]), None)
        if pivot is None: continue
        work[rank], work[pivot] = work[pivot], work[rank]
        q = work[rank][column]; work[rank] = [x / q for x in work[rank]]
        for i in range(len(work)):
            if i != rank and work[i][column]:
                q = work[i][column]; work[i] = [x - q*y for x, y in zip(work[i], work[rank])]
        rank += 1
    return rank


FANS = {
    "A1": (((1,),),),
    "P1": (((1,),), ((-1,),)),
    "A2": (((1, 0), (0, 1)),),
    "P2": (((1, 0), (0, 1)), ((0, 1), (-1, -1)), ((-1, -1), (1, 0))),
    "Q2": (((1, 0), (1, 2)),),
    "BlA2": (((1, 0), (1, 1)), ((1, 1), (0, 1))),
}

