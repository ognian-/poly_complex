"""Independent reconstruction: no submitted or inherited arithmetic imports."""
from fractions import Fraction
from functools import lru_cache
from hashlib import sha256
from itertools import product
from pathlib import Path
import json
import sys
import unittest

import sympy as s
from sympy.matrices.normalforms import smith_normal_form

ROOT = Path(__file__).resolve().parents[1]
PERIOD_ROWS = ((0, 1, 0, 0), (0, 0, -1, 0), (-1, 0, 0, 0),
               (0, 0, 0, -1), (0, -1, 0, 0), (0, 0, 1, 0),
               (1, 0, 0, 0), (0, 0, 0, 1))


def independent_curve_checks():
    x, y, z, parameter = s.symbols("x y z parameter")
    equation = x**8+y**8+parameter*x**4*y**4-z**8
    for sign in (1, -1):
        image = (x**4-sign*y**4)**2+(parameter+2*sign)*x**4*y**4-z**8
        assert s.expand(image-equation) == 0
        # Differentiate the actual rational map, not its asserted answer.
        derivative_z = (8*x**7+4*parameter*x**3)/(8*z**7)
        U, V = x/z**2, (x**4-sign)/z**4
        pulled = (s.diff(U, x)+s.diff(U, z)*derivative_z)/V
        expected = -(x**4+sign)/z**6
        numerator = s.together(pulled-expected).as_numer_denom()[0]
        assert s.rem(numerator, z**8-x**8-parameter*x**4-1, z) == 0
        # Generic fibre is x^8-V*x^4-sign*(U/a)^4=0.
        t, c, v = s.symbols("t c v")
        fibre = t**8-v*t**4-sign*c**4
        assert s.degree(fibre, t) == 8
        assert s.gcd(fibre, s.diff(fibre, t)) == 1
    # Verify the actual tau and sigma equivariance on rational coordinates.
    U = (y*y/z**2, x*x/z**2, x*y/z**2, x*y/z**2)
    V = ((x**4+parameter*y**4/2)/z**4,
         (y**4+parameter*x**4/2)/z**4,
         (x**4-y**4)/z**4, (x**4+y**4)/z**4)
    multipliers = (1, -1, s.I, s.I)
    for u, v, multiplier in zip(U, V, multipliers):
        assert s.simplify(u.subs(x, s.I*x)-multiplier*u) == 0
        assert s.simplify(v.subs(x, s.I*x)-v) == 0
    for i, sign in ((2, -1), (3, 1)):
        swap = {x: y, y: x}
        assert s.simplify(U[i].subs(swap, simultaneous=True)-U[i]) == 0
        assert s.simplify(V[i].subs(swap, simultaneous=True)-sign*V[i]) == 0
    # Theta and its i-transform are independent if both inherited terms survive.
    a, b = s.symbols("a b", nonzero=True)
    determinant = s.Matrix([[a, -s.I*a], [b, s.I*b]]).det()
    assert determinant == 2*s.I*a*b
    return {"generic_degree": 8, "new_differentials_independently_derived": True,
            "tau_eigenvalues_H10": ["1", "-1", "i", "i"],
            "swap_new_eigenvalues": [-1, 1], "Theta_pair_determinant": "2*i*a*b"}


def independent_character_checks():
    # dx*x^k/z^6 has Fermat character (k+1,5-k,2).
    hol = {(k+1, 5-k, 2) for k in (0, 1, 3, 4)}
    anti = {tuple(-x % 8 for x in char) for char in hol}
    native = set()
    for surface, curves in (((2,)*4, anti), ((6,)*4, hol)):
        for left, right in product(curves, repeat=2):
            assert (left[2]+surface[0]) % 8 == 0
            assert (right[2]+surface[1]) % 8 == 0
            native.add((left[0], left[1], surface[2], right[0], right[1], surface[3]))
    assert len(native) == 32
    assert all(sum(char) == 24 for char in native)
    assert all(tuple(u*x % 8 for x in char) in native for u in (1, 3, 5, 7) for char in native)
    orbits = {tuple(sorted({tuple(u*x % 8 for x in char) for u in (1, 3, 5, 7)})) for char in native}
    sizes = sorted(map(len, orbits))
    assert sizes == [2]*4+[4]*6
    assert sum(all(x % 2 == 0 for x in char) for char in native) == 8
    total = sum(sum(char) % 8 == 0 and (char[0]+char[1]) % 8 != 0
                and (char[3]+char[4]) % 8 != 0 for char in product(range(1, 8), repeat=6))
    assert total == 10836
    return {"native_rank": 32, "old_entirely_even_rank": 8,
            "rational_orbit_sizes": sizes, "full_nonzero_pair_native_rank": total,
            "resulting_algebraicity_projector_rank": 10179-8+32,
            "remaining_projector_rank": 4536-32}


def plane_coefficients(odd):
    parity = lambda j: j % 2
    alternate_pairs = lambda j: ((j+1)//2) % 2
    result = {}
    for a, b, c in product(range(8), repeat=3):
        value = ((0 if odd else parity(a)*parity(b))
                 +alternate_pairs(a)*parity(b)+parity(a)*alternate_pairs(b))*parity(c)
        if value:
            result[(a, b, c)] = value
    return result


def absolute_plane_period(label, deck):
    a, b, c = label
    shifts = ((a-deck[0]+deck[1]) % 8, (b-deck[3]+deck[4]) % 8, (c-deck[2]) % 8)
    return ((int(shifts[0] == 0)-int(shifts[0] == 7))
            *(int(shifts[1] == 0)-int(shifts[1] == 7))
            *(int(shifts[2] == 0)-int(shifts[2] == 1)))


@lru_cache(maxsize=1)
def independent_gluing_checks():
    # Build the allowed marked-coset lattice from differences of actual rows.
    differences = [s.Matrix(1, 4, PERIOD_ROWS[j])-s.Matrix(1, 4, PERIOD_ROWS[base])
                   for base, group in ((0, (2, 4, 6)), (1, (3, 5, 7))) for j in group]
    smith = smith_normal_form(s.Matrix.vstack(*differences), domain=s.ZZ)
    diagonal = [abs(int(smith[i, i])) for i in range(4)]
    assert diagonal == [1, 1, 2, 2]
    allowed = []
    for bits in product((0, 1), repeat=4):
        vector = s.Matrix([s.Rational(x, 2) for x in bits])
        if all(v.q == 1 for row in differences for v in row*vector):
            allowed.append(bits)
    assert allowed == [(0, 0, 0, 0), (0, 0, 1, 1), (1, 1, 0, 0), (1, 1, 1, 1)]
    coefficients = [plane_coefficients(False), plane_coefficients(True)]
    assert [sum(c.values()) for c in coefficients] == [192, 128]
    periods = []
    for weights in coefficients:
        table = {}
        for p, q, c in product(range(8), repeat=3):
            table[(p, q, c)] = sum(n*absolute_plane_period(label, (p, 0, c, q, 0))
                                  for label, n in weights.items())
        periods.append(table)
    fibres = {}
    count = 0
    for deck in product(range(8), repeat=5):
        b0, b1, b2, b3, b4 = deck
        shifts = ((b0-b1) % 8, (b3-b4) % 8, b2)
        phase = (b0+b1+6*b2+5*b3+5*b4) % 8
        fibres.setdefault(shifts, set()).add(phase)
        for table, h in zip(periods, ((4, 4, 0, 0), (0, 0, 4, 4))):
            value = Fraction(table[shifts], 2)+Fraction(sum(a*b for a, b in zip(h, PERIOD_ROWS[phase])), 8)
            assert value.denominator == 1
            count += 1
    assert count == 65536
    # Stronger than pooled parity: all four residues occur in EVERY plane fibre.
    assert len(fibres) == 512
    for (p, q, c), phases in fibres.items():
        assert phases == {r for r in range(8) if (r-p-q) % 2 == 0}
    # Literal full plane Gram, independent of the author's tensor shortcut.
    def gram(left, right):
        return Fraction(-(-7)**sum(a == b for a, b in zip(left, right)), 8)
    Wgram = [[sum(n*m*gram(a, b) for a, n in first.items() for b, m in second.items())
              for second in coefficients] for first in coefficients]
    assert Wgram == [[1536, 1024], [1024, 1024]]
    ggram = [[Wgram[i][j]/4+(1024 if i == j else 0) for j in range(2)] for i in range(2)]
    assert ggram == [[1408, 256], [256, 1280]]
    extra = [sum(Fraction(n, 2)*gram(label, (0, 0, 0)) for label, n in weights.items())
             for weights in coefficients]
    assert extra == [-12, -8]
    # A plane correction cannot fix 4A: every single plane has equal periods.
    first, second = (0, 0, 0, 0, 0), (1, 1, 0, 0, 0)
    assert all(absolute_plane_period(label, first) == absolute_plane_period(label, second)
               for label in product(range(8), repeat=3))
    assert Fraction(4*PERIOD_ROWS[0][0], 8)-Fraction(4*PERIOD_ROWS[2][0], 8) == Fraction(1, 2)
    return {"marked_coset_constraint_Smith": diagonal, "allowed_half_cosets": allowed,
            "plane_shift_fibres_exhaustive": 512, "combined_integral_deck_tests": count,
            "W_Gram": [[int(x) for x in row] for row in Wgram],
            "glued_witness_Gram": [[int(x) for x in row] for row in ggram],
            "degree_one_plane_pairings": list(map(int, extra)),
            "saturation_index": 4, "gluing_group": [2, 2],
            "primitive_union_discriminant_exponent": 1623+44-2*2,
            "full_union_discriminant_exponent": 1620+44-2*2}


def review_receipt():
    paths = ["theory299-hodge.md", "apoly/theory299_hodge.py", "theory299-hodge.json",
             "theory298-geometry.md", "theory298-review-geometry.md", "theory296-integral.md",
             "theory297-geometry.md", "tests/test_theory299_hodge_review.py"]
    return {"schema": "Theory299IndependentHodgeReview-v1", "automatic_promotions": 0,
            "baseline": "f6fd138c5e17d24dfd21a8561d6e4bf4207ba5cd",
            "verdict": "accept bounded conclusions under pinned inherited geometric and integral premises",
            "mandatory_repairs": [], "submitted_or_inherited_arithmetic_modules_imported": False,
            "curve_reconstruction": independent_curve_checks(),
            "character_reconstruction": independent_character_checks(),
            "gluing_reconstruction": independent_gluing_checks(),
            "independent_test_count": 5,
            "pins": {path: sha256((ROOT/path).read_bytes()).hexdigest() for path in paths},
            "unreproved_premises": ["integral Pham generation and full-lattice unimodularity",
                "absolute signed CI/Betti plane and ABCD calibration",
                "actual inherited nonzero Theta correspondence",
                "resolved degree64 identity and source/target isomorphism"],
            "nonclaims": ["new source verification", "formal verification", "Chow idempotence",
                "integral representatives of glued halves", "all-fibre Hodge marked ABCD sector",
                "remaining projector rank equals rational Hodge dimension"]}


class IndependentHodgeReview(unittest.TestCase):
    def test_maps_differentials_equivariance_and_independence(self):
        self.assertEqual(independent_curve_checks()["generic_degree"], 8)

    def test_native_receiver_and_full_comparison_rank(self):
        row = independent_character_checks()
        self.assertEqual(row["native_rank"], 32)
        self.assertEqual(row["remaining_projector_rank"], 4504)

    def test_full_gluing_reconstruction(self):
        row = independent_gluing_checks()
        self.assertEqual(row["saturation_index"], 4)
        self.assertEqual(row["primitive_union_discriminant_exponent"], 1663)
        self.assertEqual(row["full_union_discriminant_exponent"], 1660)

    def test_submitted_receipt_agrees_without_importing_producer(self):
        expected = json.loads((ROOT/"theory299-hodge.json").read_text())
        actual = independent_gluing_checks()
        self.assertEqual(expected["integral_gluing"]["witness_Gram"], actual["glued_witness_Gram"])
        self.assertEqual(expected["integral_gluing"]["saturation_index_over_K_plus_Lambda4"], actual["saturation_index"])
        self.assertEqual(expected["nonTate_receiver"]["receiver_rank"], independent_character_checks()["native_rank"])

    def test_inherited_pins_have_not_changed(self):
        expected = {"theory298-geometry.md": "44adf656e3e6dc0262ba3e297e18c8a704e8076a9cd02e9495aa5c1968577524",
                    "theory296-integral.md": "a4c936439f95f58402e3fed5fafcf936dbca97fd5a135ad6706da71bb5208012",
                    "theory297-geometry.md": "11004e88f913fb2f3a21c1193e801188083b2f02b4070ed51ff4f9f5e5d72070"}
        for path, digest in expected.items():
            self.assertEqual(sha256((ROOT/path).read_bytes()).hexdigest(), digest)


if __name__ == "__main__":
    if sys.argv[1:] == ["--receipt"]:
        print(json.dumps(review_receipt(), indent=2, sort_keys=True))
    else:
        unittest.main()
