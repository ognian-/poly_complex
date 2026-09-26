"""Independent integer-matrix checks of the supplied product boundary only."""
from itertools import product
from math import comb
import json


def multiply(a, b):
    columns = list(zip(*b))
    return [[sum(x*y for x, y in zip(row, col)) for col in columns] for row in a]


def identity(n):
    return [[int(i == j) for j in range(n)] for i in range(n)]


def matrix(r, n):
    points = list(product(range(n), repeat=r))
    addresses = {p: i for i, p in enumerate(points)}
    size = len(points)
    d = identity(size)
    for axis in range(r):
        factor = identity(size)
        for col, point in enumerate(points):
            target = list(point)
            target[axis] = (target[axis] + 1) % n
            factor[addresses[tuple(target)]][col] -= 1
        d = multiply(factor, d)
    return multiply(list(map(list, zip(*d))), d)


def check(r, n):
    a = matrix(r, n)
    size = len(a)
    power = identity(size)
    traces, elementary = [size], [1]
    for k in range(1, size + 1):
        power = multiply(power, a)
        traces.append(sum(power[i][i] for i in range(size)))
        numerator = sum((-1)**(j-1) * elementary[k-j] * traces[j] for j in range(1, k+1))
        assert numerator % k == 0
        elementary.append(numerator // k)
    rank = max(i for i, coefficient in enumerate(elementary) if coefficient)
    assert rank == (n-1)**r
    expected_pdet = (n*n)**(r*(n-1)**(r-1))
    assert elementary[rank] == expected_pdet
    moments = []
    for m in range(min(n+1, size+1)):
        infinite = comb(2*m, m)**r
        equal = traces[m] == size * infinite
        if n > m:
            assert equal
        if m == n:
            assert not equal
        moments.append({"m": m, "finite_trace_numerator": traces[m],
                        "denominator": size, "infinite_moment": infinite,
                        "equal": equal, "no_alias_guard": n > m})
    return {"r": r, "N": n, "matrix_size": size, "nullity": size-rank,
            "pseudodeterminant": elementary[rank], "ordinary_determinant": elementary[-1],
            "moments": moments, "method": "actual integer shift matrices and Newton identities"}


if __name__ == "__main__":
    cases = [(1,2), (1,3), (1,4), (1,5), (2,2), (2,3), (2,4), (3,2), (3,3)]
    print(json.dumps({"schema": "Theory275IndependentSpectralMatrixReview-v1",
                      "cases": [check(r,n) for r,n in cases], "automatic_promotions": 0,
                      "analytic_theorems_proved_by_this_script": False}, indent=2, sort_keys=True))
