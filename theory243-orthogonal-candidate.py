"""Exact advisory character and Fermat-line checks for Theory 243.

This is deliberately independent of the Theory 242 checkers.  It prints
integer counts only and makes no native global-cycle comparison.
"""

from collections import Counter
from itertools import product


UNITS = (1, 3, 5, 7)
PAIRS = ((0, 1), (0, 2), (0, 3))


def unit_action(a, u):
    return tuple((u * x - 1) % 8 + 1 for x in a)


def paired(a, i, j):
    return (a[i] + a[j]) % 8 == 0


def line_gram(i, j):
    a, b = i
    c, d = j
    if i == j:
        return -6
    return int(a == c) + int(b == d)


def gram_action(v):
    indices = list(product(range(8), repeat=2))
    return tuple(
        sum((8 * line_gram(i, j) - 1) * v[j] for j in indices)
        for i in indices
    )


def main():
    chars = {
        a for a in product(range(1, 8), repeat=4) if sum(a) % 8 == 0
    }
    bands = Counter(sum(a) for a in chars)
    assert bands == {8: 35, 16: 231, 24: 35}

    middle = {a for a in chars if sum(a) == 16}
    hodge = {a for a in middle if sum(unit_action(a, 3)) == 16}
    selected = {a for a in middle if paired(a, 0, 1)}
    line_union = {a for a in middle if any(paired(a, *p) for p in PAIRS)}
    nonpair_hodge = hodge - line_union
    assert len(hodge) == 175
    assert len(selected) == 49
    assert len(line_union) == 127
    assert line_union <= hodge
    assert len(nonpair_hodge) == 48
    assert Counter(tuple(sorted(a)) for a in nonpair_hodge) == {
        (1, 4, 5, 6): 24,
        (2, 3, 4, 7): 24,
    }
    for p, q in product(PAIRS, repeat=2):
        count = sum(paired(a, *p) and paired(a, *q) for a in middle)
        assert count == (49 if p == q else 7)
    assert sum(all(paired(a, *p) for p in PAIRS) for a in middle) == 1

    orbits = []
    remaining = set(chars)
    while remaining:
        a = min(remaining)
        orbit = {unit_action(a, u) for u in UNITS}
        assert orbit <= remaining
        remaining -= orbit
        orbits.append(orbit)
    signatures = Counter(
        tuple(sum(sum(a) == degree for a in orbit) for degree in (8, 16, 24))
        for orbit in orbits
    )
    assert signatures == {
        (0, 4, 0): 39,
        (0, 2, 0): 9,
        (0, 1, 0): 1,
        (1, 2, 1): 28,
        (2, 0, 2): 3,
        (1, 0, 1): 1,
    }

    # The 64 lines in one pairing have Gram matrix
    # G = -8 I + J tensor I + I tensor J.  After subtracting H/8 from
    # each line, 8G_prim = 8G-J_64.  Test an exact tensor eigenbasis.
    constant = {(i, j): 1 for i, j in product(range(8), repeat=2)}
    assert gram_action(constant) == (0,) * 64
    for k in range(1, 8):
        row = {(i, j): int(i == k) - int(i == 0)
               for i, j in product(range(8), repeat=2)}
        col = {(i, j): int(j == k) - int(j == 0)
               for i, j in product(range(8), repeat=2)}
        assert gram_action(row) == (0,) * 64
        assert gram_action(col) == (0,) * 64
        for ell in range(1, 8):
            tensor = {(i, j): (int(i == k) - int(i == 0))
                      * (int(j == ell) - int(j == 0))
                      for i, j in product(range(8), repeat=2)}
            image = gram_action(tensor)
            assert image == tuple(-64 * tensor[i]
                                  for i in product(range(8), repeat=2))

    print("minus-one bands:", dict(sorted(bands.items())))
    print("rational Hodge characters:", len(hodge))
    print("selected / three line pairings / extra line directions:",
          len(selected), len(line_union), len(line_union - selected))
    print("non-pairing rational Hodge characters:", len(nonpair_hodge))
    print("residual rational Hodge / non-Hodge:",
          len(hodge) - len(selected), len(chars) - len(hodge))
    print("residual non-Hodge middle / outer:",
          len(middle - hodge), bands[8] + bands[24])
    print("Galois orbit signatures:", dict(sorted(signatures.items())))
    print("one-pairing primitive line Gram rank: 49 (exact eigenbasis)")


if __name__ == "__main__":
    main()
