"""Exact finite utilities for the Schubert--Bott--Samelson campaign.

All combinatorial indices use one-line permutations and one-based simple
reflection labels.  Sparse polynomials are dictionaries from exponent tuples
to integral coefficients.
"""

from __future__ import annotations

from collections import defaultdict, deque
from fractions import Fraction
from itertools import combinations, permutations, product
from math import prod


def perms(n):
    return tuple(permutations(range(1, n + 1)))


def identity(n):
    return tuple(range(1, n + 1))


def longest(n):
    return tuple(range(n, 0, -1))


def length(w):
    return sum(w[i] > w[j] for i in range(len(w)) for j in range(i + 1, len(w)))


def right_simple(w, i):
    """Right multiply by s_i: swap positions i and i+1 (one based)."""
    ans = list(w); ans[i - 1], ans[i] = ans[i], ans[i - 1]
    return tuple(ans)


def left_simple(w, i):
    """Left multiply by s_i: swap the values i and i+1."""
    return tuple(i + 1 if x == i else i if x == i + 1 else x for x in w)


def compose(u, v):
    """Function composition u after v."""
    return tuple(u[v[i] - 1] for i in range(len(v)))


def inverse(w):
    ans = [0] * len(w)
    for i, value in enumerate(w, 1): ans[value - 1] = i
    return tuple(ans)


def right_descents(w):
    return tuple(i for i in range(1, len(w)) if w[i - 1] > w[i])


def left_descents(w):
    return right_descents(inverse(w))


def lehmer_code(w):
    return tuple(sum(w[i] > w[j] for j in range(i + 1, len(w))) for i in range(len(w)))


def rank_matrix(w):
    n = len(w)
    return tuple(tuple(sum(w[i] <= q for i in range(p)) for q in range(1, n + 1)) for p in range(1, n + 1))


def bruhat_leq(u, v):
    if len(u) != len(v): return False
    ru, rv = rank_matrix(u), rank_matrix(v)
    return all(ru[p][q] >= rv[p][q] for p in range(len(u)) for q in range(len(u)))


def weak_covers(n):
    return tuple((w, right_simple(w, i), i) for w in perms(n)
                 for i in range(1, n) if length(right_simple(w, i)) == length(w) + 1)


def transposition(w, i, j):
    ans = list(w); ans[i - 1], ans[j - 1] = ans[j - 1], ans[i - 1]
    return tuple(ans)


def bruhat_covers(n):
    return tuple((w, transposition(w, i, j), (i, j)) for w in perms(n)
                 for i in range(1, n) for j in range(i + 1, n + 1)
                 if length(transposition(w, i, j)) == length(w) + 1)


def reduced_words(w):
    if w == identity(len(w)): return ((),)
    rows = []
    for i in right_descents(w):
        rows.extend(word + (i,) for word in reduced_words(right_simple(w, i)))
    return tuple(sorted(set(rows)))


def word_product(n, word):
    w = identity(n)
    for i in word: w = right_simple(w, i)
    return w


def pattern(w, indices):
    values = [w[i] for i in indices]
    ordered = {value: rank + 1 for rank, value in enumerate(sorted(values))}
    return tuple(ordered[value] for value in values)


def contains_pattern(w, target):
    return any(pattern(w, indices) == tuple(target)
               for indices in combinations(range(len(w)), len(target)))


def rothe_diagram(w):
    inv = inverse(w)
    return tuple((i, j) for i in range(1, len(w) + 1)
                 for j in range(1, len(w) + 1)
                 if j < w[i - 1] and i < inv[j - 1])


def essential_set(w):
    d = set(rothe_diagram(w))
    return tuple(sorted((i, j) for i, j in d if (i + 1, j) not in d and (i, j + 1) not in d))


# Sparse polynomial arithmetic -------------------------------------------------

def clean(poly):
    return {tuple(m): int(c) for m, c in poly.items() if c}


def zero_poly(): return {}


def one_poly(n): return {(0,) * n: 1}


def monomial(exponents, coefficient=1):
    return clean({tuple(exponents): coefficient})


def var(n, i):
    exps = [0] * n; exps[i - 1] = 1
    return monomial(exps)


def padd(a, b, scale=1):
    ans = defaultdict(int); ans.update(a)
    for mon, coefficient in b.items(): ans[mon] += scale * coefficient
    return clean(ans)


def pscale(a, scalar): return clean({m: scalar * c for m, c in a.items()})


def pmul(a, b):
    ans = defaultdict(int)
    for ma, ca in a.items():
        for mb, cb in b.items(): ans[tuple(x + y for x, y in zip(ma, mb))] += ca * cb
    return clean(ans)


def ppow(a, exponent):
    ans = one_poly(len(next(iter(a))) if a else 0)
    for _ in range(exponent): ans = pmul(ans, a)
    return ans


def swap_variables(poly, i):
    ans = {}
    for mon, coefficient in poly.items():
        out = list(mon); out[i - 1], out[i] = out[i], out[i - 1]
        ans[tuple(out)] = ans.get(tuple(out), 0) + coefficient
    return clean(ans)


def divided_difference(poly, i):
    """Integral BGG divided difference (f-s_i f)/(x_i-x_{i+1})."""
    ans = defaultdict(int)
    for mon, coefficient in poly.items():
        a, b = mon[i - 1], mon[i]
        if a > b:
            for k in range(a - b):
                out = list(mon); out[i - 1] = a - 1 - k; out[i] = b + k
                ans[tuple(out)] += coefficient
        elif a < b:
            for k in range(b - a):
                out = list(mon); out[i - 1] = b - 1 - k; out[i] = a + k
                ans[tuple(out)] -= coefficient
    return clean(ans)


def isobaric_difference(poly, i):
    return divided_difference(pmul(var(len(next(iter(poly))), i), poly), i) if poly else {}


def polynomial_degree(poly):
    values = {sum(m) for m in poly}
    return values.pop() if len(values) == 1 else None


def evaluate(poly, values):
    return sum(c * prod(values[i] ** exponent for i, exponent in enumerate(mon))
               for mon, c in poly.items())


def serialize_poly(poly):
    return tuple({"exponents": mon, "coefficient": coefficient}
                 for mon, coefficient in sorted(poly.items()))


def schubert_path(w):
    """A deterministic descending right-weak path from w0 to w."""
    n = len(w); start = longest(n)
    queue = deque([(start, ())]); seen = {start}
    while queue:
        current, path = queue.popleft()
        if current == w: return path
        for i in right_descents(current):
            nxt = right_simple(current, i)
            if nxt not in seen:
                seen.add(nxt); queue.append((nxt, path + (i,)))
    raise ValueError("target not reached")


def schubert_polynomial(w):
    n = len(w)
    poly = monomial(tuple(range(n - 1, -1, -1)))
    for i in schubert_path(w): poly = divided_difference(poly, i)
    return poly


def compatible_sequences(word):
    if not word: return ((),)
    rows = []
    for values in product(*(range(1, a + 1) for a in word)):
        if any(values[k] > values[k + 1] for k in range(len(values) - 1)): continue
        if any(word[k] < word[k + 1] and values[k] >= values[k + 1] for k in range(len(values) - 1)): continue
        rows.append(tuple(values))
    return tuple(rows)


def compatible_polynomial(w):
    n = len(w); ans = defaultdict(int); witnesses = []
    for word in reduced_words(w):
        for sequence in compatible_sequences(word):
            exps = [0] * n
            for value in sequence: exps[value - 1] += 1
            ans[tuple(exps)] += 1
            witnesses.append((word, sequence, tuple(exps)))
    return clean(ans), tuple(witnesses)


def subword_facets(n, word, target):
    l = length(target); facets = set()
    for chosen in combinations(range(len(word)), l):
        subword = tuple(word[i] for i in chosen)
        if word_product(n, subword) == target:
            facets.add(tuple(i for i in range(len(word)) if i not in chosen))
    return tuple(sorted(facets))


def all_faces(facets):
    faces = {()}
    for facet in facets:
        for size in range(1, len(facet) + 1): faces.update(combinations(facet, size))
    return tuple(sorted(faces, key=lambda f: (len(f), f)))


def rank_mod2(matrix):
    a = [[int(x) & 1 for x in row] for row in matrix]; rank = 0
    for col in range(len(a[0]) if a else 0):
        pivot = next((r for r in range(rank, len(a)) if a[r][col]), None)
        if pivot is None: continue
        a[rank], a[pivot] = a[pivot], a[rank]
        for r in range(len(a)):
            if r != rank and a[r][col]: a[r] = [x ^ y for x, y in zip(a[r], a[rank])]
        rank += 1
    return rank


def simplicial_f_vector_and_betti(facets):
    faces = all_faces(facets)
    by_dim = {-1: [()]}
    for face in faces:
        if face: by_dim.setdefault(len(face) - 1, []).append(face)
    max_dim = max(by_dim)
    ranks = {}
    for d in range(1, max_dim + 1):
        source, target = by_dim.get(d, []), by_dim.get(d - 1, [])
        index = {face: i for i, face in enumerate(target)}
        matrix = [[0] * len(source) for _ in target]
        for j, face in enumerate(source):
            for k in range(len(face)): matrix[index[face[:k] + face[k + 1:]]][j] = 1
        ranks[d] = rank_mod2(matrix)
    # unreduced H_0 and ordinary higher Betti
    betti = []
    for d in range(max_dim + 1):
        n = len(by_dim.get(d, [])); down = ranks.get(d, 0); up = ranks.get(d + 1, 0)
        betti.append(n - down - up)
    fvector = tuple(len(by_dim.get(d, [])) for d in range(max_dim + 1))
    return fvector, tuple(betti)


def convex_hull_vertices(points):
    """Discard points that are rational convex combinations of the others.

    Brute-force Caratheodory search is sufficient for the tiny campaign
    supports (dimension at most four).
    """
    points = tuple(sorted(set(tuple(p) for p in points)))
    if len(points) <= 2: return points
    vertices = []
    for point in points:
        others = tuple(p for p in points if p != point)
        inside = False
        # Search affine subsets up to ambient dimension+1 and solve exactly.
        for size in range(1, min(len(point) + 1, len(others)) + 1):
            for subset in combinations(others, size):
                # Solve A lambda = (point,1) by rational row reduction.
                matrix = [[Fraction(subset[j][i]) for j in range(size)] + [Fraction(point[i])] for i in range(len(point))]
                matrix.append([Fraction(1) for _ in range(size)] + [Fraction(1)])
                row = 0; pivots = []; inconsistent = False
                for col in range(size):
                    pivot = next((r for r in range(row, len(matrix)) if matrix[r][col]), None)
                    if pivot is None: continue
                    matrix[row], matrix[pivot] = matrix[pivot], matrix[row]
                    q = matrix[row][col]; matrix[row] = [x / q for x in matrix[row]]
                    for r in range(len(matrix)):
                        if r != row and matrix[r][col]:
                            q = matrix[r][col]; matrix[r] = [x - q * y for x, y in zip(matrix[r], matrix[row])]
                    pivots.append(col); row += 1
                if any(all(x == 0 for x in r[:-1]) and r[-1] for r in matrix): inconsistent = True
                if inconsistent or len(pivots) < size: continue
                solution = [Fraction(0)] * size
                for r, col in enumerate(pivots): solution[col] = matrix[r][-1]
                if all(x >= 0 for x in solution): inside = True; break
            if inside: break
        if not inside: vertices.append(point)
    return tuple(vertices)


def weak_compositions(total, n):
    if n == 1: return ((total,),)
    return tuple((first,) + rest for first in range(total + 1) for rest in weak_compositions(total - first, n - 1))


def integer_points_in_convex_hull(points):
    points = tuple(points)
    if not points: return ()
    total = sum(points[0]); candidates = weak_compositions(total, len(points[0]))
    # A candidate lies in the hull iff it is not separated by any subset-sum
    # inequality observed on vertices; exhaustive subsets suffice in dimension 4.
    answer = []
    for q in candidates:
        if all(min(sum(p[i] for i in subset) for p in points) <= sum(q[i] for i in subset) <= max(sum(p[i] for i in subset) for p in points)
               for size in range(1, len(q)) for subset in combinations(range(len(q)), size)):
            answer.append(q)
    return tuple(answer)
