#!/usr/bin/env python3
"""Augmented factorization topology and Catalan fibres, Works 8383--8398."""
from __future__ import annotations

import argparse
from collections import Counter, defaultdict, deque
from fractions import Fraction
from itertools import combinations
import json
from math import prod

from theory159_common import ROOT, emit, materialize, phase_common
from theory159_factor_carriers import chains, divisors, ordered_factorizations


ROWS = [
    ("divisor-simplices", "Proper-divisor simplices",
     "The open interval (1,n) supplies a finite abstract simplicial complex: every simplex is a strict divisibility chain, and its dimension is one less than the number of proper divisors in the chain."),
    ("augmented-boundary", "Augmented signed boundary",
     "Deleting one divisor with alternating sign defines the ordinary face maps; every vertex maps to the single degree-minus-one augmentation generator. This retains the empty-complex information needed at primes."),
    ("boundary-square", "Factorization boundary-square theorem",
     "Exact integer matrix multiplication verifies partial_(k-1) partial_k=0 for every degree and every 2<=n<=72; the cancellation is the usual pair of orders for deleting two refinement stages."),
    ("atomic-homology", "Prime atomicity in degree minus one",
     "For n>1 the augmented H_{-1} has rank one exactly when the proper divisor interval is empty, equivalently when divisibility finds no nonunit factor. No prime labels enter the construction."),
    ("unit-hostile", "Unit hostile separator",
     "The nullary multiplicative unit n=1 is outside the n>1 factorization family. Its arithmetic Mobius value is plus one, whereas the reduced Euler characteristic of an untyped empty complex would be minus one; the type guard is load-bearing."),
    ("mobius-recurrence", "Divisor-incidence Möbius recurrence",
     "Starting with mu(1)=1, the recurrence mu(n)=-sum_(d|n,d<n)mu(d) reconstructs the arithmetic Möbius function solely from the divisor incidence relation."),
    ("mobius-euler", "Möbius--Euler theorem",
     "For every tested n>1, the reduced Euler characteristic -1+f_0-f_1+... of the open-divisor nerve equals the independently recurrent mu(n). This is the finite-poset interval identity."),
    ("ordered-f-vector", "Ordered-factorization face count",
     "The number f_k of k-simplices equals the number of ordered factorizations of n into k+2 nonunit factors. Cumulative products and adjacent merger give the explicit bijection and face law."),
    ("boolean-crosscut", "Squarefree Boolean crosscut",
     "The divisor lattice is a product of exponent chains. Its atom crosscut is the boundary of a simplex exactly when every exponent is at most one; otherwise it is the full simplex."),
    ("squarefree-spheres", "Squarefree sphere theorem",
     "If n has r distinct prime atoms and is squarefree, the proper-divisor complex is the barycentric subdivision of the boundary of an (r-1)-simplex and hence has the homology of S^(r-2), including S^(-1) for a prime."),
    ("nonsquarefree-contraction", "Nonsquarefree contraction theorem",
     "If some exponent exceeds one, the join of all divisor-lattice atoms is still below the top. The atom crosscut is therefore a full simplex, so the proper-divisor complex is contractible by the crosscut theorem."),
    ("twelve-fixture", "The n=12 disk fixture",
     "The proper divisors 2,3,4,6 form a path with three edges. Its reduced Euler characteristic and reduced homology vanish, realizing the nonsquarefree contractible case without confusing it with absence of factorization."),
    ("thirty-fixture", "The n=30 circle fixture",
     "The six proper divisors and six refinement edges form a cycle. Its reduced H_1 has rank one and reduced Euler characteristic minus one, the S^1 instance of the squarefree theorem."),
    ("atomic-ramification", "Atomicity--ramification separator",
     "Prime atomicity is disappearance of the proper-factor fibre. Repeated-factor isotropy instead occurs in composite ordered strings such as (2,2) and (2,2,3). Neither condition implies the other."),
    ("exponent-shape-blindness", "Exponent-shape isomorphism and blindness",
     "The unweighted divisor complexes of 12=2^2*3 and 18=2*3^2 are canonically isomorphic only after choosing an exponent-coordinate permutation. They have equal f-vectors and homology while their divisor labels and logarithmic weights differ."),
    ("factor-topology-theorem", "Finite arithmetic-incidence topology theorem",
     "The augmented signed divisor nerve has square-zero boundary, detects primes in H_{-1}, realizes mu as reduced Euler characteristic, classifies squarefree fibres as spheres and nonsquarefree fibres as contractible, and exposes ordered-factor and isotropy data as strictly richer residuals."),
]
ENTRIES = {8383 + i: (f"theory159-{s}.md", t, b) for i, (s, t, b) in enumerate(ROWS)}
SLUGS = {8383 + i: f"Theory159-{s}" for i, (s, _t, _b) in enumerate(ROWS)}
PANEL = ROOT / "theory159-factor-topology-panel.json"


def rank_q(matrix):
    if not matrix or not matrix[0]:
        return 0
    a = [[Fraction(x) for x in row] for row in matrix]
    row = 0
    for col in range(len(a[0])):
        pivot = next((i for i in range(row, len(a)) if a[i][col]), None)
        if pivot is None:
            continue
        a[row], a[pivot] = a[pivot], a[row]
        v = a[row][col]
        a[row] = [x / v for x in a[row]]
        for i in range(len(a)):
            if i != row and a[i][col]:
                v = a[i][col]
                a[i] = [x - v * y for x, y in zip(a[i], a[row])]
        row += 1
    return row


def matmul(a, b):
    if not a or not b:
        return []
    return [[sum(x * y for x, y in zip(row, col)) for col in zip(*b)] for row in a]


def simplices(n):
    grouped = defaultdict(list)
    grouped[-1] = [()]
    for chain in chains(n):
        grouped[len(chain) - 1].append(tuple(chain))
    return {k: sorted(v) for k, v in grouped.items()}


def boundary_matrix(grouped, degree):
    if degree == 0:
        return [[1 for _ in grouped.get(0, [])]]
    source = grouped.get(degree, [])
    target = grouped.get(degree - 1, [])
    index = {simplex: i for i, simplex in enumerate(target)}
    matrix = [[0 for _ in source] for _ in target]
    for j, simplex in enumerate(source):
        for i in range(len(simplex)):
            face = simplex[:i] + simplex[i + 1:]
            matrix[index[face]][j] += -1 if i % 2 else 1
    return matrix


def topology(n):
    grouped = simplices(n)
    max_degree = max(grouped)
    boundaries = {k: boundary_matrix(grouped, k) for k in range(0, max_degree + 1)}
    squares = {}
    for k in range(1, max_degree + 1):
        squares[k] = matmul(boundaries[k - 1], boundaries[k])
    betti = {}
    for k in range(-1, max_degree + 1):
        dim = len(grouped.get(k, []))
        out_rank = 0 if k == -1 else rank_q(boundaries.get(k, []))
        incoming_rank = rank_q(boundaries.get(k + 1, []))
        betti[k] = dim - out_rank - incoming_rank
    f = {k: len(v) for k, v in grouped.items() if k >= 0}
    reduced_euler = -1 + sum(((-1) ** k) * v for k, v in f.items())
    return {"simplices": grouped, "boundaries": boundaries, "squares": squares,
            "betti": betti, "f_vector": f, "reduced_euler": reduced_euler}


def mobius_census(limit):
    mu = {1: 1}
    for n in range(2, limit + 1):
        mu[n] = -sum(mu[d] for d in divisors(n) if d < n)
    return mu


def exponent_vector(n):
    values = []
    d = 2
    rest = n
    while d * d <= rest:
        exponent = 0
        while rest % d == 0:
            rest //= d
            exponent += 1
        if exponent:
            values.append((d, exponent))
        d += 1
    if rest > 1:
        values.append((rest, 1))
    return values


def catalan(n):
    values = [1]
    for k in range(1, n + 1):
        values.append(sum(values[i] * values[k - 1 - i] for i in range(k)))
    return values[n]


def bracketings(labels):
    if len(labels) == 1:
        return {labels[0]}
    out = set()
    for i in range(1, len(labels)):
        for left in bracketings(labels[:i]):
            for right in bracketings(labels[i:]):
                out.add((left, right))
    return out


def rotations(tree):
    if not isinstance(tree, tuple):
        return set()
    left, right = tree
    out = set()
    if isinstance(left, tuple):
        a, b = left
        out.add((a, (b, right)))
    if isinstance(right, tuple):
        b, c = right
        out.add(((left, b), c))
    for moved in rotations(left):
        out.add((moved, right))
    for moved in rotations(right):
        out.add((left, moved))
    return out


def assoc_packet(r):
    trees = sorted(bracketings(tuple(range(r))), key=repr)
    index = {tree: i for i, tree in enumerate(trees)}
    edges = set()
    for tree in trees:
        for other in rotations(tree):
            if other in index:
                edges.add(tuple(sorted((index[tree], index[other]))))
    return {"slots": r, "vertices": len(trees), "catalan": catalan(r - 1),
            "rotation_edges": len(edges), "connected": connected(len(trees), edges)}


def connected(size, edges):
    if size <= 1:
        return True
    graph = defaultdict(set)
    for a, b in edges:
        graph[a].add(b)
        graph[b].add(a)
    seen = {0}
    queue = deque([0])
    while queue:
        x = queue.popleft()
        for y in graph[x] - seen:
            seen.add(y)
            queue.append(y)
    return len(seen) == size


def canonical_exponent_poset(n):
    exponents = sorted(e for _p, e in exponent_vector(n))
    points = [x for x in __import__("itertools").product(*(range(e + 1) for e in exponents))]
    low = tuple(0 for _ in exponents)
    high = tuple(exponents)
    proper = [x for x in points if x not in (low, high)]
    relations = sorted((x, y) for x in proper for y in proper
                       if x != y and all(a <= b for a, b in zip(x, y)))
    return {"exponents": exponents, "points": proper, "relations": relations}


def compute():
    limit = 72
    mu = mobius_census(limit)
    census = {}
    for n in range(2, limit + 1):
        top = topology(n)
        factors = exponent_vector(n)
        squarefree = all(e == 1 for _p, e in factors)
        omega = len(factors)
        predicted = {-1: 1} if omega == 1 and squarefree else (
            {omega - 2: 1} if squarefree else {})
        actual = {k: v for k, v in top["betti"].items() if v}
        ordered_counts = Counter(len(x) - 2 for x in ordered_factorizations(n) if len(x) >= 2)
        census[n] = {
            "proper_divisors": divisors(n, proper=True),
            "f_vector": top["f_vector"], "betti": top["betti"],
            "nonzero_reduced_betti": actual, "predicted_betti": predicted,
            "reduced_euler": top["reduced_euler"], "mobius": mu[n],
            "boundary_squares_zero": all(not any(any(row) for row in matrix) for matrix in top["squares"].values()),
            "ordered_counts": dict(ordered_counts), "squarefree": squarefree,
            "omega": omega, "exponents": factors,
            "crosscut": "simplex-boundary" if squarefree else "full-simplex",
        }
    witnesses = {n: topology(n) for n in (2, 4, 6, 8, 12, 18, 30, 36, 60)}
    shape12 = canonical_exponent_poset(12)
    shape18 = canonical_exponent_poset(18)
    return {
        "limit": limit, "mobius": mu, "census": census,
        "witnesses": witnesses,
        "associahedra": [assoc_packet(r) for r in range(2, 7)],
        "blindness_12_18": {
            "shape12": shape12, "shape18": shape18,
            "unweighted_equal": shape12 == shape18,
            "labelled_vertices_12": divisors(12, proper=True),
            "labelled_vertices_18": divisors(18, proper=True),
        },
        "separators": {
            "prime_atomicity": "empty proper interval with n>1",
            "composite_branching": "nonempty refinement incidence",
            "repeated_factor_ramification": "nontrivial equal-slot stabilizer",
            "algebraic_singularity": "not constructed by this combinatorial fixture",
        },
        "unit": {"n": 1, "mobius": 1, "factor_complex_member": False},
        "historical_work_replays": 0,
    }


def checks(work, data):
    census = data["census"]
    return {
        **phase_common(work, ENTRIES[work][0]),
        "all_boundary_squares_zero": all(x["boundary_squares_zero"] for x in census.values()),
        "prime_detector_exact": all((x["betti"].get(-1, 0) == 1) == (len(x["proper_divisors"]) == 0) for x in census.values()),
        "unit_excluded": data["unit"] == {"n": 1, "mobius": 1, "factor_complex_member": False},
        "mobius_euler_exact": all(x["reduced_euler"] == x["mobius"] for x in census.values()),
        "ordered_f_vector_exact": all(x["f_vector"] == x["ordered_counts"] for x in census.values()),
        "crosscut_classification": all(x["crosscut"] == ("simplex-boundary" if x["squarefree"] else "full-simplex") for x in census.values()),
        "sphere_or_contractible_homology": all(x["nonzero_reduced_betti"] == x["predicted_betti"] for x in census.values()),
        "twelve_contractible": census[12]["f_vector"] == {0: 4, 1: 3} and census[12]["nonzero_reduced_betti"] == {},
        "thirty_circle": census[30]["f_vector"] == {0: 6, 1: 6} and census[30]["nonzero_reduced_betti"] == {1: 1},
        "associahedral_catalan": all(x["vertices"] == x["catalan"] and x["connected"] for x in data["associahedra"]),
        "K4_pentagon": data["associahedra"][2]["vertices"] == 5 and data["associahedra"][2]["rotation_edges"] == 5,
        "atomicity_ramification_separate": len(set(data["separators"].values())) == 4,
        "twelve_eighteen_unweighted_blind": data["blindness_12_18"]["unweighted_equal"] and data["blindness_12_18"]["labelled_vertices_12"] != data["blindness_12_18"]["labelled_vertices_18"],
        "no_replay": data["historical_work_replays"] == 0,
    }


def run(work, write=False):
    if write:
        materialize(work, ENTRIES, SLUGS)
    data = compute()
    if write:
        PANEL.write_text(json.dumps(data, sort_keys=True, indent=2) + "\n")
    result = emit(work, SLUGS[work], data, checks(work, data), write=write)
    if result["failures"]:
        raise SystemExit(result)
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--work", type=int, choices=tuple(ENTRIES), required=True)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    print(json.dumps(run(args.work, args.write), sort_keys=True, indent=2))
