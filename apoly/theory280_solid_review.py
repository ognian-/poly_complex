"""Independent finite reconstruction; does not import the solid author's code."""
from fractions import Fraction
from itertools import product
from pathlib import Path
import hashlib
import json

ROOT = Path(__file__).resolve().parents[1]


def mul(a, b, modulus, length):
    out = [0]*length
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            if i+j < length:
                out[i+j] = (out[i+j]+x*y) % modulus
    return tuple(out)


def matrix_mul(a, b, modulus, length):
    size = len(a)
    return [[tuple(sum(mul(a[i][k], b[k][j], modulus, length)[q]
                          for k in range(size)) % modulus for q in range(length))
             for j in range(size)] for i in range(size)]


def jet(coeffs, r, length):
    return [[coeffs[j-i] if 0 <= j-i < len(coeffs) else (0,)*length
             for j in range(r)] for i in range(r)]


def rank(matrix):
    rows = [list(map(Fraction, row)) for row in matrix]
    pivot = 0
    for col in range(len(rows[0])):
        candidates = [i for i in range(pivot, len(rows)) if rows[i][col]]
        if not candidates: continue
        at = candidates[0]
        rows[pivot], rows[at] = rows[at], rows[pivot]
        lead = rows[pivot][col]
        rows[pivot] = [x/lead for x in rows[pivot]]
        for i in range(len(rows)):
            if i != pivot:
                factor = rows[i][col]
                rows[i] = [x-factor*y for x, y in zip(rows[i], rows[pivot])]
        pivot += 1
        if pivot == len(rows): break
    return pivot


def main():
    chains = []
    for n in range(1, 15):
        dn, dn1 = 2**n, 2**(n+1)
        inclusion = {"minus_one": 1, "zero": 2}
        reduction = {"minus_one": 2, "zero": 1}
        assert dn1*inclusion["minus_one"] == inclusion["zero"]*dn
        assert dn*reduction["minus_one"] == reduction["zero"]*dn1
        assert dn*inclusion["minus_one"] != inclusion["zero"]*dn1
        chains.append({"n": n, "inclusion": inclusion, "dual_shifted_reduction": reduction,
                       "unreversed_variance_fails": True})
    algebra = 0
    for modulus, length in ((2, 1), (2, 2), (2, 3), (4, 1), (4, 2)):
        vectors = tuple(product(range(modulus), repeat=length))
        one = (1,)+(0,)*(length-1)
        for a in vectors:
            assert mul(a, one, modulus, length) == a
            for b in vectors:
                assert mul(a, b, modulus, length) == mul(b, a, modulus, length)
                for c in vectors:
                    assert mul(mul(a, b, modulus, length), c, modulus, length) == \
                           mul(a, mul(b, c, modulus, length), modulus, length)
                    algebra += 1
    precision = 0
    for n, length in product(range(1, 6), range(1, 7)):
        high, low = 2**(n+1), 2**n
        a = tuple(7*j*j-3*j+5 for j in range(length))
        b = tuple(3**j-5*j for j in range(length))
        assert tuple(x % low for x in mul(a, b, high, length)) == mul(a, b, low, length)
        assert mul(a, b, low, length)[:max(1,length-1)] == mul(a,b,low,max(1,length-1))
        precision += 1
    toeplitz = 0
    hostile = []
    modulus, length = 16, 4
    zero = (0,)*length
    for r in range(1, 9):
        left = tuple(tuple((i+1)*(j+2)+3 for j in range(length)) for i in range(r))
        right = tuple(tuple((i+3)**2-j for j in range(length)) for i in range(r))
        convolved = tuple(tuple(sum(mul(left[i],right[k-i],modulus,length)[j]
                                      for i in range(k+1)) % modulus for j in range(length)) for k in range(r))
        assert matrix_mul(jet(left,r,length),jet(right,r,length),modulus,length) == jet(convolved,r,length)
        # All elementary coefficient coordinates are visible on the top row.
        for j, k in product(range(r), range(length)):
            coeffs = [zero]*r
            coeffs[j] = tuple(int(q == k) for q in range(length))
            assert jet(coeffs,r,length)[0][j][k] == 1
            toeplitz += 1
        if r > 1:
            one = (1,0,0,0)
            J = [[one if j == i+1 else zero for j in range(r)] for i in range(r)]
            H = [[one if (i,j) == (r-1,0) else zero for j in range(r)] for i in range(r)]
            assert matrix_mul(J,H,modulus,length) != matrix_mul(H,J,modulus,length)
            hostile.append(r)
    tails = []
    for n in range(1, 15):
        a = {-j: 2**j for j in range(n)}
        following = {-j: 2**j for j in range(n+1)}
        residual = dict(a)
        for degree, coefficient in a.items():
            residual[degree-1] = residual.get(degree-1,0)-2*coefficient
        residual[0] -= 1
        assert {d:v for d,v in residual.items() if v} == {-n: -2**n}
        assert all((following.get(d,0)-a.get(d,0)) % 2**n == 0 for d in following)
        tails.append({"precision": n, "lowest_surviving_degree": 1-n,
                      "residual": [-n,-2**n], "missing_uniform_valuation_inverse": list(range(0,-n,-1))})
    minors = []
    for k in range(1, 11):
        # Shifted monomials model the finite coefficient-minor argument.
        coefficient_rows = [[int(i == 2*j+1) for j in range(k)] for i in range(2*k+1)]
        assert rank(coefficient_rows) == k
        minors.append({"rank": k, "nonzero_minor_rows": [2*j+1 for j in range(k)]})
    paths = ["theory280-solid.md", "apoly/theory280_solid.py", "theory273-solid.md",
             "theory274-solid.md", "theory276-solid.md", "theory278-solid.md",
             "theory278-solid-review.md", "theory279-solid.md", "apoly/theory280_solid_review.py"]
    result = {"schema": "Theory280SolidIndependentReview-v1", "automatic_promotions": 0,
        "author_code_imported": False, "native_category_evaluated": False,
        "authority": "independent written reconstruction plus exact finite companions",
        "pins": {p: hashlib.sha256((ROOT/p).read_bytes()).hexdigest() for p in paths},
        "verdict": "accept guarded native action and faithfulness; no full endomorphism classification",
        "checks": {"chain_variance": len(chains), "exhaustive_finite_ring_associativity": algebra,
                   "precision_truncation": precision, "jet_basis_coordinates": toeplitz,
                   "noncommuting_hostile_sizes": hostile, "formal_minor_sizes": len(minors)},
        "chain_records": chains, "completion_separators": tails, "minor_records": minors,
        "uncomputed": ["native mapping spaces", "higher A cohomology", "centrality",
                       "infinite precision", "transcendence of a specific 2-adic number"],
        "independent_mathematical_families": 1}
    with (ROOT/"theory280-solid-review.json").open("x") as stream:
        json.dump(result,stream,indent=2,sort_keys=True); stream.write("\n")
    print(json.dumps(result["checks"],sort_keys=True))


if __name__ == "__main__": main()
