"""Small exact controls, not a proof of either paper or an atlas constructor."""
from fractions import Fraction
from itertools import permutations
from math import gcd
import json


def rank(matrix, prime=None):
    rows = [[x % prime if prime else Fraction(x) for x in row] for row in matrix]
    pivot = 0
    for column in range(len(rows[0]) if rows else 0):
        selected = next((i for i in range(pivot, len(rows)) if rows[i][column]), None)
        if selected is None:
            continue
        rows[pivot], rows[selected] = rows[selected], rows[pivot]
        value = rows[pivot][column]
        inverse = pow(value, -1, prime) if prime else 1 / value
        rows[pivot] = [(x * inverse) % prime if prime else x * inverse for x in rows[pivot]]
        for i in range(len(rows)):
            if i != pivot:
                value = rows[i][column]
                rows[i] = [(x - value * y) % prime if prime else x - value * y
                           for x, y in zip(rows[i], rows[pivot])]
        pivot += 1
    return pivot


def adjacency(cells):
    return [[int(abs(i - k) + abs(j - l) == 1) for k, l in cells] for i, j in cells]


def main():
    for m in range(1, 9):
        for n in range(1, 9):
            matrix = adjacency([(i, j) for i in range(m - 1) for j in range(n - 1)])
            for field in [None, 2, 3, 5]:
                assert len(matrix) - rank(matrix, field) == gcd(m, n) - 1
    hole = [[1, 0, 1, 0, 0], [1, 1, 0, 0, 0], [0, 1, 0, 0, 1],
            [0, 0, 1, 1, 0], [0, 0, 0, 1, 1]]
    determinant = 0
    for permutation in permutations(range(5)):
        term = (-1) ** sum(permutation[i] > permutation[j]
                           for i in range(5) for j in range(i + 1, 5))
        for i in range(5):
            term *= hole[i][permutation[i]]
        determinant += term
    assert determinant == 2 and rank(hole) == 5 and rank(hole, 2) == 4
    laplacian = [[2 if i == j else -1 for j in range(3)] for i in range(3)]
    assert 3 - rank(laplacian) == 1 and 3 - rank(laplacian, 3) == 2
    print(json.dumps({
        "schema": "SeptemberFiniteControl-v1", "paper_id": "2609.16533v1",
        "authority": "computational-local-only", "automatic_promotions": 0,
        "checks": [
            {"control": "rectangular inner grid", "sizes": "1<=m,n<=8",
             "fields": ["Q", "F2", "F3", "F5"], "cases": 256,
             "nullity_formula": "gcd(m,n)-1", "status": "PASS"},
            {"control": "hole biadjacency", "determinant": 2, "rank_Q": 5,
             "rank_F2": 4, "conclusion": "Coefficient transport fails without disk/unimodular hypotheses",
             "status": "PASS"},
            {"control": "ordinary Laplacian is not a field-independent orbit observer",
             "graph": "K3", "nullity_Q": 1, "nullity_F3": 2, "status": "PASS"}],
        "non_claims": ["No independent billiard-medial bijection proof",
                       "No Saldanha-Tomei theorem verification",
                       "No global enumeration or asymptotic theorem verification"]}))


if __name__ == "__main__":
    main()
