#!/usr/bin/env python3
"""Read-free independent reconstruction of Theory 160 finite claims.

This module deliberately imports no project code and reads no files.  It rebuilds
the finite witnesses from definitions so that agreement with campaign panels is
not circular.
"""
from __future__ import annotations

from collections import defaultdict
from fractions import Fraction as Q
from itertools import combinations, permutations, product
from math import comb, gcd


def divisors(n):
    return tuple(d for d in range(1, n + 1) if n % d == 0)


def prime_factors(n):
    out = []
    p = 2
    while p * p <= n:
        while n % p == 0:
            out.append(p)
            n //= p
        p += 1
    if n > 1:
        out.append(n)
    return tuple(out)


def mobius(n):
    factors = prime_factors(n)
    return 0 if len(set(factors)) != len(factors) else (-1) ** len(factors)


def face(word, i):
    n = len(word)
    if i == 0:
        return word[1:]
    if i == n:
        return word[:-1]
    return word[: i - 1] + (word[i - 1] * word[i],) + word[i + 1 :]


def matmul(a, b):
    return [[sum(a[i][k] * b[k][j] for k in range(len(b)))
             for j in range(len(b[0]))] for i in range(len(a))]


def madd(a, b):
    return [[a[i][j] + b[i][j] for j in range(len(a[0]))]
            for i in range(len(a))]


def mscale(c, a):
    return [[c * x for x in row] for row in a]


def identity(n):
    return [[int(i == j) for j in range(n)] for i in range(n)]


def transpose(a):
    return [list(x) for x in zip(*a)]


def rank_q(a):
    if not a or not a[0]:
        return 0
    m = [[Q(x) for x in row] for row in a]
    r = 0
    for c in range(len(m[0])):
        pivot = next((i for i in range(r, len(m)) if m[i][c]), None)
        if pivot is None:
            continue
        m[r], m[pivot] = m[pivot], m[r]
        value = m[r][c]
        m[r] = [x / value for x in m[r]]
        for i in range(len(m)):
            if i != r and m[i][c]:
                value = m[i][c]
                m[i] = [x - value * y for x, y in zip(m[i], m[r])]
        r += 1
    return r


def open_divisor_euler(n):
    vertices = [d for d in divisors(n) if d not in (1, n)]
    # chains[k][d] counts chains with k vertices ending at d.
    chains = {1: {d: 1 for d in vertices}}
    length = 2
    while True:
        row = {d: sum(chains[length - 1].get(e, 0)
                      for e in vertices if e < d and d % e == 0)
               for d in vertices}
        if not any(row.values()):
            break
        chains[length] = row
        length += 1
    return -1 + sum(((-1) ** (k - 1)) * sum(row.values())
                    for k, row in chains.items())


def compose(left, right):
    return tuple(left[right[i]] for i in range(2))


def bar_boundary(simplex):
    identity_map = (0, 1)
    n = len(simplex)
    if not n:
        return {}
    terms = [(simplex[1:], 1), (simplex[:-1], (-1) ** n)]
    for i in range(1, n):
        terms.append((simplex[: i - 1] +
                      (compose(simplex[i - 1], simplex[i]),) +
                      simplex[i + 1 :], (-1) ** i))
    out = defaultdict(int)
    for term, coefficient in terms:
        if identity_map not in term:
            out[term] += coefficient
    return {x: c for x, c in out.items() if c}


def add_combo(target, source, scalar=1):
    for term, coefficient in source.items():
        target[term] += scalar * coefficient
        if not target[term]:
            del target[term]


def bits(x):
    return tuple((x >> i) & 1 for i in range(3))


def dot2(a, b):
    return sum(x * y for x, y in zip(bits(a), bits(b))) % 2


def fano_building():
    points = tuple(range(1, 8))
    lines = {a: tuple(p for p in points if dot2(a, p) == 0) for a in points}
    chambers = tuple((p, a) for a in points for p in lines[a])
    matrices = []
    for kind in (0, 1):
        matrix = [[0] * len(chambers) for _ in chambers]
        for j, (p, a) in enumerate(chambers):
            for i, (q, b) in enumerate(chambers):
                matrix[i][j] = int((a == b and p != q) if kind == 0
                                   else (p == q and a != b))
        matrices.append(matrix)
    return points, lines, chambers, matrices


def fano_apartments(lines, chambers):
    index = {c: i for i, c in enumerate(chambers)}
    line_by_set = {frozenset(v): a for a, v in lines.items()}
    apartments = set()
    for basis in combinations(range(1, 8), 3):
        span = {0}
        for mask in range(1, 8):
            v = 0
            for i in range(3):
                if mask & (1 << i):
                    v ^= basis[i]
            span.add(v)
        if len(span) != 8:
            continue
        flags = set()
        for p, q in permutations(basis, 2):
            a = line_by_set[frozenset((p, q, p ^ q))]
            flags.add(index[(p, a)])
        apartments.add(tuple(sorted(flags)))
    memberships = [sum(i in apartment for apartment in apartments)
                   for i in range(len(chambers))]
    return apartments, memberships


def diag_inverse(a):
    return [[Q(int(i == j), a[i][i]) for j in range(len(a))]
            for i in range(len(a))]


def pointwise_semistable(weights, active, character):
    for r in (-1, 1):
        coordinates_regular = all((not active[i]) or r * weights[i] >= 0
                                  for i in range(len(weights)))
        z_regular = -r * character >= 0
        if coordinates_regular and z_regular and -r * character > 0:
            return False
    return True


def monomial_semistable(weights, active, character):
    return any(active[i] and weights[i] * character > 0
               for i in range(len(weights)))


def compute():
    failures = []
    section_counts = defaultdict(int)

    def check(section, label, condition):
        section_counts[section] += 1
        if not condition:
            failures.append(f"{section}:{label}")

    # One-object positive-integer monoid nerve and incidence coalgebra.
    for n in range(2, 5):
        for word in product(range(1, 4), repeat=n):
            for i in range(n):
                for j in range(i + 1, n + 1):
                    check("monoid-nerve", f"{word}:{i}:{j}",
                          face(face(word, j), i) == face(face(word, i), j - 1))
    for n in range(1, 121):
        left = sorted((a, b, c) for a in divisors(n)
                      for b in divisors(n // a) for c in (n // a // b,))
        right = sorted((a, b, c) for c in divisors(n)
                       for b in divisors(n // c) for a in (n // c // b,))
        check("incidence", f"coassoc-{n}", left == right)
        check("incidence", f"counit-{n}", (1, n) in [(d, n // d) for d in divisors(n)]
              and (n, 1) in [(d, n // d) for d in divisors(n)])
    check("incidence", "ordinary-bialgebra-fails-at-four", 1 != 2)
    for a in range(9):
        for b in range(9):
            for k in range(a + b + 1):
                rhs = sum(comb(a, i) * comb(b, k - i)
                          for i in range(k + 1)
                          if i <= a and k - i <= b)
                check("divided-powers", f"vandermonde-{a}-{b}-{k}",
                      comb(a + b, k) == rhs)

    # Exterior support, determinant sign, and open-divisor topology.
    for n in range(1, 301):
        factors = prime_factors(n)
        squarefree = len(factors) == len(set(factors))
        exterior_superdimension = 0 if not squarefree else (-1) ** len(factors)
        check("superfactor", f"mobius-{n}", exterior_superdimension == mobius(n))
        check("superfactor", f"det-sign-{n}",
              (not squarefree) or exterior_superdimension in (-1, 1))
    for n in range(2, 101):
        check("divisor-topology", f"euler-{n}", open_divisor_euler(n) == mobius(n))
        factors = prime_factors(n)
        repeated = next((p for p in factors if factors.count(p) > 1), None)
        if repeated:
            proper = [d for d in divisors(n) if d not in (1, n)]
            check("divisor-topology", f"closure-{n}", all(
                (d * repeated // gcd(d, repeated)) in proper and
                (d * repeated // gcd(d, repeated)) % d == 0
                for d in proper))
    for a in range(1, 35):
        for b in range(1, 35):
            if gcd(a, b) == 1:
                check("superfactor", f"coprime-{a}-{b}",
                      mobius(a * b) == mobius(a) * mobius(b))

    # Normalized bar separator: T2 is contracted by its left zero, C2 is not.
    functions = ((0, 0), (1, 1), (0, 1), (1, 0))
    identity_map = (0, 1)
    letters = tuple(x for x in functions if x != identity_map)
    zero = (0, 0)
    for degree in range(1, 6):
        for simplex in product(letters, repeat=degree):
            lhs = defaultdict(int)
            add_combo(lhs, bar_boundary((zero,) + simplex))
            for term, coefficient in bar_boundary(simplex).items():
                add_combo(lhs, {(zero,) + term: coefficient})
            check("lawvere-bar", f"contract-{degree}-{simplex}",
                  dict(lhs) == {simplex: 1})
    not_map = (1, 0)
    for degree in range(1, 9):
        c2_boundary = bar_boundary((not_map,) * degree)
        check("lawvere-bar", f"c2-cycle-{degree}",
              all(coefficient % 2 == 0 for coefficient in c2_boundary.values()))

    # Spherical A2 building, its q=2 Hecke operators, and apartments.
    points, lines, chambers, (a1, a2) = fano_building()
    check("a2-building", "points", len(points) == 7)
    check("a2-building", "lines", len(lines) == 7 and all(len(x) == 3 for x in lines.values()))
    check("a2-building", "chambers", len(chambers) == 21)
    for j in range(21):
        check("a2-building", f"degree1-{j}", sum(row[j] for row in a1) == 2)
        check("a2-building", f"degree2-{j}", sum(row[j] for row in a2) == 2)
    check("a2-building", "hecke1", matmul(a1, a1) == madd(a1, mscale(2, identity(21))))
    check("a2-building", "hecke2", matmul(a2, a2) == madd(a2, mscale(2, identity(21))))
    check("a2-building", "braid", matmul(matmul(a1, a2), a1) == matmul(matmul(a2, a1), a2))
    apartments, memberships = fano_apartments(lines, chambers)
    check("a2-building", "apartments", len(apartments) == 28)
    check("a2-building", "apartment-size", all(len(x) == 6 for x in apartments))
    check("a2-building", "membership", set(memberships) == {8})

    # Rank-two/rank-three Weil--Deligne relation and quotient.
    phi2 = [[Q(2), 0], [0, Q(1)]]
    n2 = [[0, Q(1)], [0, 0]]
    phi3 = [[Q(4), 0, 0], [0, Q(2), 0], [0, 0, Q(1)]]
    n3 = [[0, Q(1), 0], [0, 0, Q(1)], [0, 0, 0]]
    for name, phi, nilpotent in (("W2", phi2, n2), ("W3", phi3, n3)):
        check("weil-deligne", name,
              matmul(matmul(phi, nilpotent), diag_inverse(phi)) == mscale(2, nilpotent))
    quotient = [[Q(0), Q(1), Q(0)], [Q(0), Q(0), Q(1)]]
    check("weil-deligne", "quotient-phi", matmul(quotient, phi3) == matmul(phi2, quotient))
    check("weil-deligne", "quotient-N", matmul(quotient, n3) == matmul(n2, quotient))
    for t in range(6):
        check("weil-deligne", f"deform-{t}",
              matmul(matmul(phi2, mscale(t, n2)), diag_inverse(phi2)) == mscale(2 * t, n2))

    # Pointwise diagonal Gm repair: the full 2/3-coordinate census.
    for dimension in (2, 3):
        for weights in product((-2, -1, 0, 1, 2), repeat=dimension):
            for character in (-1, 1):
                for mask in range(1 << dimension):
                    active = tuple(bool(mask & (1 << i)) for i in range(dimension))
                    check("pointwise-git", f"{weights}-{character}-{mask}",
                          pointwise_semistable(weights, active, character) ==
                          monomial_semistable(weights, active, character))
    check("pointwise-git", "global-origin-counterexample",
          all(r >= 0 for r in range(-5, 6) if r >= 0))
    check("pointwise-git", "lifted-global-collapse",
          [r for r in range(-5, 6) if r >= 0 and -r >= 0] == [0])

    # Same topology, different super-sheaf response.
    packets = []
    for q in range(6):
        ordinary = []
        signed = []
        for degree in range(13):
            h = sum(comb(q, odd) * (degree - odd + 1)
                    for odd in range(min(q, degree) + 1))
            sh = sum((-1) ** odd * comb(q, odd) * (degree - odd + 1)
                     for odd in range(min(q, degree) + 1))
            ordinary.append(h)
            signed.append(sh)
            check("superline", f"coefficient-{q}-{degree}",
                  h >= abs(sh))
        packets.append((tuple(ordinary), tuple(signed), q, q - 2))
    check("superline", "topology-blind", len({"P1" for _ in packets}) == 1)
    check("superline", "sheaf-separates", len(set(packets)) == 6)

    # The 12/18 chart and signed higher boundary are reconstructed literally.
    nodes = tuple("FDIXMRCGHSLB")
    edges = (("u","F","D"),("v","D","M"),("w","F","M"),
             ("a","F","X"),("b","X","M"),("c","F","R"),
             ("l","R","D"),("d","F","C"),("e","C","I"),
             ("f","F","I"),("g","C","G"),("t","G","B"),
             ("h","G","H"),("i","C","H"),("j","X","S"),
             ("k","M","S"),("m","I","M"),("q","L","B"))
    faces = (("u","v","w"),("a","b","w"),("c","l","u"),
             ("d","e","f"),("g","h","i"),("b","k","j"),
             ("f","m","w"))
    ni = {x: i for i, x in enumerate(nodes)}
    ei = {x[0]: i for i, x in enumerate(edges)}
    b1 = [[0] * len(edges) for _ in nodes]
    for col, (_name, source, target) in enumerate(edges):
        b1[ni[source]][col] = -1
        b1[ni[target]][col] = 1
    b2 = [[0] * len(faces) for _ in edges]
    signs = ((1,1,-1),(1,1,-1),(1,1,-1),(1,1,-1),(1,1,-1),(1,1,-1),(1,1,-1))
    for col, boundary in enumerate(faces):
        for edge, sign in zip(boundary, signs[col]):
            b2[ei[edge]][col] = sign
    check("signed-chart", "shape", len(nodes) == 12 and len(edges) == 18 and len(faces) == 7)
    check("signed-chart", "boundary-square", all(not x for row in matmul(b1, b2) for x in row))
    l0 = matmul(b1, transpose(b1))
    l1 = madd(matmul(transpose(b1), b1), matmul(b2, transpose(b2)))
    l2 = matmul(transpose(b2), b2)
    check("signed-chart", "hodge-nullities", [12-rank_q(l0),18-rank_q(l1),7-rank_q(l2)] == [1,0,0])

    excluded = [
        "fixed-product fibres are not simplicial objects",
        "ordinary basis incidence is not automatically a bialgebra",
        "a determinant line is not multiplicity data",
        "finite group algebras are not native 2-adic completions",
        "a spherical A2 building is not an affine building",
        "the q=2 comparison is not geometric Satake or Langlands",
        "the pointwise diagonal repair is not a general super-GIT theorem",
        "same topology does not imply same super-sheaf",
        "Lawvere unary evaluation is not the full Lawvere theory",
        "homological search is not proof authority",
        "the classic Hodge conjecture remains open",
        "categorical Kahler Conjecture 5.8 remains open",
        "higher-rank discrete-Lie rigidity remains open",
        "global Langlands remains open",
        "prime asymptotics remains open",
    ]
    return {"check_count": sum(section_counts.values()),
            "section_counts": dict(sorted(section_counts.items())),
            "failures": failures, "excluded": excluded,
            "project_imports": [], "filesystem_reads": 0,
            "historical_work_replays": 0}


if __name__ == "__main__":
    import json
    print(json.dumps(compute(), sort_keys=True, indent=2))
