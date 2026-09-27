"""Exact finite controls for the written native regular-commutator theorem.

No matrix in this file is identified with E1. The matrix hostile refutes
the quadratic-only proof route; separator matrices test ordinary linear
algebra only. Actual receiver authority belongs to the written proof.
"""

from __future__ import annotations

from fractions import Fraction as F
from functools import lru_cache
import hashlib
import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
BASELINE = "4a719a077e991d952d7a7a534bce4a0eb481b29b"


def power_guard(n):
    if type(n) is not int or not 1 <= n <= 8:
        raise ValueError("literal integer power in 1..8 required")
    return n


def add(*polys):
    out = {}
    for poly in polys:
        for word, coeff in poly.items():
            out[word] = out.get(word, F(0)) + coeff
    return {word: coeff for word, coeff in out.items() if coeff}


def scale(coeff, poly):
    return {word: coeff * value for word, value in poly.items() if coeff * value}


def multiply(a, b):
    return add(*({wa + wb: ca * cb} for wa, ca in a.items()
                 for wb, cb in b.items()))


def reduce_polynomial(poly, rules, alphabet):
    """Apply only the explicitly supplied terminating native identities."""
    @lru_cache(None)
    def reduce_word(word):
        if len(word) > 24 or any(x not in alphabet for x in word):
            raise ValueError("word outside the frozen length/alphabet guard")
        for before, after in rules:
            pos = word.find(before)
            if pos >= 0:
                return add(*(scale(c, reduce_word(word[:pos] + w + word[pos + len(before):]))
                             for w, c in after))
        return {word: F(1)}
    return add(*(scale(c, reduce_word(w)) for w, c in poly.items()))


def native_identity_controls():
    # U=Psi(u), H=Psi(h), S=s, US=B+A, HB=D+E.
    right_rules = (("UH", (("HU", 1),)),
                   ("US", (("B", 1), ("A", 1))),
                   ("HA", (("AH", 1),)),
                   ("HB", (("D", 1), ("E", 1))))
    right = reduce_polynomial({"UHS": F(1), "USH": F(-1)},
                              right_rules, "UHSBADE")
    assert right == {"D": F(1), "E": F(1), "BH": F(-1)}
    # L=ell, HL=B+A, AS=D+E, and only scalar pairs commute.
    left_rules = (("SL", (("LS", 1),)),
                  ("HL", (("B", 1), ("A", 1))),
                  ("AS", (("D", 1), ("E", 1))),
                  ("BS", (("SB", 1),)))
    left = reduce_polynomial({"HSLU": F(1), "SHLU": F(-1)},
                             left_rules, "HSLUBADE")
    assert left == {"DU": F(1), "EU": F(1), "SAU": F(-1)}
    # These are deliberately NOT among the rewrite rules.
    assert reduce_polynomial({"SH": F(1)}, right_rules, "UHSBADE") != \
        reduce_polynomial({"HS": F(1)}, right_rules, "UHSBADE")
    assert reduce_polynomial({"AS": F(1)}, right_rules, "UHSBADE") != \
        reduce_polynomial({"SA": F(1)}, right_rules, "UHSBADE")
    return {"right_identity_normal_form": {w: str(c) for w, c in right.items()},
            "left_identity_normal_form": {w: str(c) for w, c in left.items()},
            "unlicensed_commutation_hostiles": 2}


QUADRATIC_RULES = (("Xs", (("ss", 1), ("N", 1))),
                   ("XN", (("NX", 1),)))


def quadratic_power(n):
    power_guard(n)
    c = {"ss": F(1), "N": F(1), "sX": F(-1)}
    out = {"": F(1)}
    for _ in range(n):
        out = reduce_polynomial(multiply(out, c), QUADRATIC_RULES, "sXN")
    return out


def quadratic_controls():
    counts = {str(n): len(quadratic_power(n)) for n in range(1, 9)}
    assert counts["2"] == 5 and counts["3"] == 11 and counts["4"] == 21
    c = {"ss": F(1), "N": F(1), "sX": F(-1)}
    g = {"X": F(1), "s": F(-1)}
    relation = add(multiply(g, c), scale(-1, multiply(c, {"s": F(1)})))
    assert reduce_polynomial(relation, QUADRATIC_RULES, "sXN") == {}
    return {"reduced_word_counts": counts, "G_c_equals_c_s": True,
            "word_nonzero_is_not_native_nonvanishing": True}


def matrix(a):
    if not a or any(len(row) != len(a[0]) for row in a):
        raise ValueError("nonempty rectangular matrix required")
    return tuple(tuple(F(x) for x in row) for row in a)


def mm(a, b):
    if len(a[0]) != len(b):
        raise ValueError("matrix inner dimensions differ")
    return tuple(tuple(sum(a[i][k] * b[k][j] for k in range(len(b)))
                       for j in range(len(b[0]))) for i in range(len(a)))


def ma(a, b, sign=1):
    if len(a) != len(b) or len(a[0]) != len(b[0]):
        raise ValueError("matrix dimensions differ")
    return tuple(tuple(x + sign * y for x, y in zip(ar, br))
                 for ar, br in zip(a, b))


def commutator(a, b):
    return ma(mm(a, b), mm(b, a), -1)


def rank(a):
    work = [list(row) for row in a]
    row = 0
    for col in range(len(work[0])):
        pivot = next((i for i in range(row, len(work)) if work[i][col]), None)
        if pivot is None:
            continue
        work[row], work[pivot] = work[pivot], work[row]
        value = work[row][col]
        work[row] = [x / value for x in work[row]]
        for i in range(len(work)):
            if i != row and work[i][col]:
                value = work[i][col]
                work[i] = [x - value * y for x, y in zip(work[i], work[row])]
        row += 1
        if row == len(work):
            break
    return row


def tensor_identity(a, size):
    return tuple(tuple(a[i // size][j // size] if i % size == j % size else F(0)
                       for j in range(len(a[0]) * size))
                 for i in range(len(a) * size))


def separator_controls():
    cases = 0
    for dim in range(1, 6):
        for value in range(-8, 9):
            b = matrix([[int(i == j) if i < dim else value ** j
                         for j in range(dim)] for i in range(dim + 1)])
            q = matrix([[int(i == j) if i < dim + 1 else (value + 1) ** j
                         for j in range(dim + 1)] for i in range(dim + 3)])
            composite = mm(q, b)
            assert rank(b) == dim and rank(q) == dim + 1
            assert rank(composite) == dim
            for tensor_dim in range(1, 4):
                assert rank(tensor_identity(composite, tensor_dim)) == dim * tensor_dim
                cases += 1
    # Drop injectivity of one coefficient map: tensoring cannot repair it.
    singular = matrix([[1, 0], [0, 0], [0, 0]])
    assert rank(tensor_identity(singular, 3)) == 3 < 6
    return {"exact_tensor_injectivity_cases": cases,
            "lost_injectivity_hostiles": 1,
            "finite_matrices_are_only_linear_algebra_controls": True}


def nilpotent_quadratic_hostile():
    g = matrix([[1, 0, 0], [0, 2, 0], [0, 0, 3]])
    s = matrix([[4, 1, F(-1, 2)], [0, 1, 1], [0, 0, 2]])
    x, n = ma(g, s), mm(g, s)
    c = commutator(x, s)
    zero = matrix([[0] * 3 for _ in range(3)])
    assert ma(mm(x, s), ma(mm(s, s), n), -1) == zero
    assert commutator(x, n) == zero
    assert mm(g, c) == mm(c, s)
    assert mm(c, c) != zero and mm(mm(c, c), c) == zero
    return {"ordinary_hostile_only": True, "c_squared_nonzero": True,
            "c_cubed_zero": True, "X_s_equals_s_squared_plus_N": True,
            "X_N_equals_N_X": True,
            "c": [[str(x) for x in row] for row in c],
            "native_normal_tensor_package_asserted": False}


def run():
    rejected = 0
    for bad in [True, False, -1, 0, 9, 1.0, "3", None, [], {}, F(1)]:
        try:
            power_guard(bad)
        except ValueError:
            rejected += 1
        else:
            raise AssertionError("malformed power accepted")
    files = ["theory287-solid-design.json", "theory287-solid.md",
             "apoly/theory287_solid.py", "apoly/test_theory287_solid.py",
             "theory286-solid.md", "theory286-main-proof-review.md",
             "theory285-solid.md", "theory285-solid-review.md",
             "theory284-solid.md", "theory284-solid-native-addendum.md"]
    return {"schema": "Theory287-solid-companion-v1", "baseline": BASELINE,
            "authority": "finite exact companions; all-parameter theorem is written mathematics",
            "automatic_promotions": 0,
            "pins": {name: hashlib.sha256((ROOT / name).read_bytes()).hexdigest()
                     for name in files},
            "native_identities": native_identity_controls(),
            "quadratic_only_route": quadratic_controls(),
            "separators": separator_controls(),
            "quadratic_nilpotence_hostile": nilpotent_quadratic_hostile(),
            "malformed_rejections": rejected,
            "independent_mathematical_families": 1,
            "native_category_executed": False,
            "arbitrary_coefficient_splitting_executed": False,
            "non_claims": ["E1 is a domain", "I1 is idempotent",
                           "strict ideal-power filtration", "geometric realization"],
            "passed": True}


if __name__ == "__main__":
    print(json.dumps(run(), indent=2, sort_keys=True))
