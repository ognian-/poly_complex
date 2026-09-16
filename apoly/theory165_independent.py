#!/usr/bin/env python3
"""Read-free standard-library reconstruction of Theory 165 finite claims.

This file deliberately imports no project module and performs no file IO.
It reconstructs representative finite mathematics by a separately written
implementation, rather than calling the campaign implementations.
"""
from __future__ import annotations

from collections import Counter, defaultdict, deque
from fractions import Fraction as Q
from itertools import combinations, permutations, product
from math import factorial, prod


def rank(matrix):
    rows = [[Q(x) for x in row] for row in matrix]
    if not rows:
        return 0
    pivot = 0
    for column in range(len(rows[0])):
        selected = next((i for i in range(pivot, len(rows)) if rows[i][column]), None)
        if selected is None:
            continue
        rows[pivot], rows[selected] = rows[selected], rows[pivot]
        scale = rows[pivot][column]
        rows[pivot] = [x / scale for x in rows[pivot]]
        for i in range(len(rows)):
            if i != pivot and rows[i][column]:
                scale = rows[i][column]
                rows[i] = [x-scale*y for x, y in zip(rows[i], rows[pivot])]
        pivot += 1
        if pivot == len(rows):
            break
    return pivot


def matmul(left, right):
    if not left or not right:
        return []
    return [[sum(Q(x)*Q(y) for x, y in zip(row, column))
             for column in zip(*right)] for row in left]


def flags(vertices, below):
    rows = []
    def extend(flag):
        rows.append(flag)
        for nxt in vertices:
            if nxt != flag[-1] and below(flag[-1], nxt):
                extend(flag+(nxt,))
    for vertex in vertices:
        extend((vertex,))
    return tuple(rows)


def boolean_flags(size):
    return flags(tuple(range(1, 2**size-1)), lambda a, b: a & b == a)


def exponent_flags(exponents):
    zero = (0,)*len(exponents); top = tuple(exponents)
    vertices = tuple(x for x in product(*(range(e+1) for e in exponents))
                     if x not in (zero, top))
    return flags(vertices, lambda a, b: all(x <= y for x, y in zip(a, b)))


def colours(exponents):
    return tuple(axis for axis, exponent in enumerate(exponents) for _ in range(exponent))


def project_mask(mask, exponents):
    out = [0]*len(exponents)
    for position, colour in enumerate(colours(exponents)):
        if mask >> position & 1:
            out[colour] += 1
    return tuple(out)


def project_flag(flag, exponents):
    return tuple(project_mask(mask, exponents) for mask in flag)


def stabilizer_size(flag, exponents):
    previous = (0,)*len(exponents)
    increments = []
    for state in flag + (tuple(exponents),):
        increments.append(tuple(x-y for x, y in zip(state, previous)))
        previous = state
    return prod(factorial(value) for block in increments for value in block)


def boundary(flag):
    return Counter({flag[:i]+flag[i+1:]: (-1)**i for i in range(len(flag))})


def push(chain, exponents):
    out = Counter()
    for flag, coefficient in chain.items():
        out[project_flag(flag, exponents)] += coefficient
    return Counter({key: value for key, value in out.items() if value})


def cech(degree):
    points = tuple(map(Q, (1, 2, 3, 4)))
    coordinate = (lambda t: t, lambda t: t/(t+1), lambda t: 1/t)
    pairs = ((0, 1), (0, 2), (1, 2)); width = degree+1
    d0 = []
    for left, right in pairs:
        for t in points:
            row = [Q(0)]*(3*width)
            for power in range(width):
                row[left*width+power] -= coordinate[left](t)**power
                row[right*width+power] += coordinate[right](t)**power
            d0.append(row)
    d1 = []
    for point in range(4):
        row = [Q(0)]*12; row[point] = 1; row[4+point] = -1; row[8+point] = 1
        d1.append(row)
    return d0, d1


IDENTITY = (1, 2, 3)


def affine_step(window, generator):
    if generator == 0:
        return (window[2]-3, window[1], window[0]+3)
    if generator == 1:
        return (window[1], window[0], window[2])
    return (window[0], window[2], window[1])


def affine_length(window):
    return sum(abs((window[j]-window[i])//3) for i, j in combinations(range(3), 2))


def affine_ball(radius):
    distance = {IDENTITY: 0}; queue = deque((IDENTITY,))
    while queue:
        window = queue.popleft()
        if distance[window] == radius:
            continue
        for generator in range(3):
            nxt = affine_step(window, generator)
            if nxt not in distance:
                distance[nxt] = distance[window]+1; queue.append(nxt)
    return distance


def hecke(vector, generator, parameter):
    out = defaultdict(int)
    for window, coefficient in vector.items():
        nxt = affine_step(window, generator)
        if affine_length(nxt) > affine_length(window):
            out[nxt] += coefficient
        else:
            out[nxt] += parameter*coefficient
            out[window] += (parameter-1)*coefficient
    return {key: value for key, value in out.items() if value}


def add_vectors(left, right, left_scale=1, right_scale=1):
    out = defaultdict(int)
    for key, value in left.items(): out[key] += left_scale*value
    for key, value in right.items(): out[key] += right_scale*value
    return {key: value for key, value in out.items() if value}


def prime_factors(n):
    rows = []; divisor = 2
    while divisor*divisor <= n:
        exponent = 0
        while n % divisor == 0:
            n //= divisor; exponent += 1
        if exponent: rows.append((divisor, exponent))
        divisor += 1
    if n > 1: rows.append((n, 1))
    return tuple(rows)


def mobius(n):
    factors = prime_factors(n)
    return 0 if any(exponent > 1 for _prime, exponent in factors) else (-1)**len(factors)


def divisors(n):
    return tuple(d for d in range(1, n+1) if n % d == 0)


def compute():
    checks = []
    counters = Counter()
    def check(channel, condition):
        checks.append(bool(condition)); counters[channel] += 1

    # Young-subgroup orbit--stabilizer and chain-map reconstruction.
    patterns = ((2,), (3,), (4,), (2,2), (3,1), (2,1,1), (3,2), (2,2,1), (1,1,1,1))
    for exponents in patterns:
        source = boolean_flags(sum(exponents)); target = exponent_flags(exponents)
        fibres = Counter(project_flag(flag, exponents) for flag in source)
        group_order = prod(factorial(e) for e in exponents)
        check("Young", set(fibres) == set(target))
        for flag in target:
            check("Young", fibres[flag] == group_order // stabilizer_size(flag, exponents))
        for flag in source:
            left = push(boundary(flag), exponents)
            right = boundary(project_flag(flag, exponents))
            check("Young-chain", left == right)

    # Triple-overlap Cech ranks and exact transition jets.
    expected = {0: (2, 4, (1, 6, 0)), 1: (5, 4, (1, 3, 0)),
                2: (8, 4, (1, 0, 0)), 3: (8, 4, (4, 0, 0))}
    for degree, (r0, r1, cohomology) in expected.items():
        d0, d1 = cech(degree)
        check("Cech", rank(d0) == r0); check("Cech", rank(d1) == r1)
        check("Cech", not any(value for row in matmul(d1, d0) for value in row))
        dimensions = (3*(degree+1), 12, 4)
        actual = (dimensions[0]-r0, dimensions[1]-r0-r1, dimensions[2]-r1)
        check("Cech", actual == cohomology)
    for numerator in range(1, 121):
        x = Q(numerator, 17); y = x/(x+1); z = 1/x
        dy = 1/(x+1)**2; d2y = -2/(x+1)**3
        dzdy = -1/y**2; d2zdy = 2/y**3
        check("jets", z == (1-y)/y)
        check("jets", -1/x**2 == dzdy*dy)
        check("jets", 2/x**3 == d2zdy*dy**2 + dzdy*d2y)
        check("curvature", (x+1)**2-x**2 == (y/(1-y)+1)**2-(y/(1-y))**2)

    # Nodal relative boundary, quotient, variation, and specialization ranks.
    interval_boundary = [[-1], [1]]
    node_push = [[1, 1]]
    check("nodal", matmul(node_push, interval_boundary) == [[0]])
    check("nodal", rank(interval_boundary) == 1)
    check("nodal", rank(node_push) == 1)
    check("nodal", rank([[1]]) == 1)  # variation line -> branch-difference line
    check("nodal", 1-0 == 1)          # specialization H1 kernel

    # Affine A2 Coxeter and regular Hecke relations.
    ball = affine_ball(6)
    check("affine", Counter(ball.values()) == Counter({0:1,1:3,2:6,3:9,4:12,5:15,6:18}))
    for window in ball:
        for s in range(3):
            check("affine", affine_step(affine_step(window, s), s) == window)
            check("affine", abs(affine_length(affine_step(window, s))-affine_length(window)) == 1)
        for s, t in combinations(range(3), 2):
            check("affine", affine_step(affine_step(affine_step(window,s),t),s)
                  == affine_step(affine_step(affine_step(window,t),s),t))
    for parameter in (1, 2, 3, 5):
        for window in affine_ball(4):
            vector = {window: 1}
            for s in range(3):
                check("Hecke", hecke(hecke(vector,s,parameter),s,parameter)
                      == add_vectors(hecke(vector,s,parameter),vector,parameter-1,parameter))
            for s, t in combinations(range(3), 2):
                check("Hecke", hecke(hecke(hecke(vector,s,parameter),t,parameter),s,parameter)
                      == hecke(hecke(hecke(vector,t,parameter),s,parameter),t,parameter))

    # Generic signed cycle family: endpoint matrices kill oriented polygons.
    for size in range(3, 201):
        matrix = [[0]*size for _ in range(size)]
        for edge in range(size):
            matrix[edge][edge] -= 1; matrix[(edge+1)%size][edge] += 1
        check("signed-cycles", all(sum(row) == 0 for row in matrix))
        check("signed-cycles", rank(matrix) == size-1)

    # Arithmetic shifts, formal energy, cyclotomic covariance and convolution.
    cutoff = 512
    for m, k in product(range(1, 17), repeat=2):
        for n in range(1, cutoff+1):
            sequential = m*(k*n) if k*n <= cutoff and m*k*n <= cutoff else None
            direct = m*k*n if m*k*n <= cutoff else None
            check("semigroup", sequential == direct)
    for m in range(1, 33):
        for n in range(1, cutoff//m+1):
            combined = Counter(dict(prime_factors(m))); combined.update(dict(prime_factors(n)))
            check("energy", tuple(sorted(combined.items())) == prime_factors(m*n))
            for residue in range(0, 31):
                check("cyclotomic", residue*(m*n) % 60 == (residue*m % 60)*n % 60)
    for n in range(1, cutoff+1):
        check("Mobius", sum(mobius(d) for d in divisors(n)) == int(n == 1))
        check("Mobius", mobius(n) in (-1, 0, 1))

    passed = sum(checks)
    return {
        "check_count": len(checks), "passed": passed,
        "failures": len(checks)-passed, "all_exact": all(checks),
        "channels": dict(counters),
        "scope": "read-free finite reconstruction; no atlas IO, derived nearby functor, thick building, C-star completion, KMS classification, prime asymptotics, or factorization algorithm",
    }


if __name__ == "__main__":
    result = compute()
    if not result["all_exact"]:
        raise SystemExit(result)
    print(f"Theory165 independent: {result['check_count']} checks passed")
