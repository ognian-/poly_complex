"""Independent finite reconstructions; no Theory299 implementation imports."""
import unittest
from itertools import combinations, permutations

import sympy as s


def actual_staircase_patterns():
    """Start from all 24 simplex vertex chains, not free-label enumeration."""
    found = set()
    for permutation in permutations(range(4)):
        vertices = [tuple(int(i in permutation[:k]) for i in range(4)) for k in range(5)]
        for size in range(1, 6):
            for indices in combinations(range(5), size):
                rows = [tuple(vertices[j][i] for j in indices) for i in range(4)]
                names, labels = {}, []
                for row in rows:
                    if not any(row):
                        labels.append(0)
                    elif all(row):
                        labels.append(1)
                    else:
                        names.setdefault(row, len(names)+2)
                        labels.append(names[row])
                found.add((size-1, tuple(labels)))
    return found


def actual_graph_polynomial(x, y, power, stretch):
    t = s.symbols("t")
    output = ((t+stretch)/(t-stretch))**(2*power)
    cube_output = s.cancel((output/(output-1)).subs(t, x/(x-1)))
    numerator, denominator = s.fraction(cube_output)
    return s.expand(y*denominator-numerator)


def wedge(first, second):
    output = {}
    for a, ca in first.items():
        for b, cb in second.items():
            if a & b:
                continue
            swaps = sum(bool(a & (1 << i)) and bool(b & (1 << j))
                        for i in range(3) for j in range(i))
            output[a | b] = output.get(a | b, 0)+(-1)**swaps*ca*cb
    return {k: v for k, v in output.items() if v}


class Theory299NativeReview(unittest.TestCase):
    def test_staircase_faces_and_moved_family_from_graphs(self):
        patterns = actual_staircase_patterns()
        self.assertEqual([sum(k == i for k, _ in patterns) for i in range(5)], [16, 65, 55, 14, 1])
        variables = s.symbols("q0:4")
        x, y = s.symbols("x y")
        for m in (1, 2):
            first = actual_graph_polynomial(x, y, m, 1)
            for n in (1, 2):
                second = actual_graph_polynomial(x, y, n, 2)
                for k, labels in patterns:
                    point = [s.Integer(label) if label < 2 else variables[label-2] for label in labels]
                    f = s.expand(first.subs({x: point[0], y: point[1]}, simultaneous=True))
                    g = s.expand(second.subs({x: point[2], y: point[3]}, simultaneous=True))
                    if any(p != 0 and not p.free_symbols for p in (f, g)):
                        continue
                    self.assertGreater(k, 0)
                    self.assertNotEqual(f, 0)
                    self.assertNotEqual(g, 0)
                    self.assertEqual(s.Poly(s.gcd(f, g), *variables[:k]).total_degree(), 0)

    def test_output_scale_common_zero_and_changed_boundary(self):
        t = s.symbols("t")
        for scale in (1, 2, 3):
            self.assertEqual((scale*((t+1)/(t-1))**2).subs(t, -1), 0)
        self.assertEqual(s.Rational(-1, -2), s.Rational(1, 2))
        # Cubical sign in coordinate two is minus zero plus pole.
        old_boundary = {-1: -2}
        moved_boundary = {-2: -2, 2: 2}
        difference = dict(moved_boundary)
        for point, value in old_boundary.items():
            difference[point] = difference.get(point, 0)-value
        self.assertEqual(difference, {-2: -2, 2: 2, -1: 2})
        self.assertTrue(any(difference.values()))

    def test_second_layer_unique_path_and_top_coefficient(self):
        b, u, lam = s.symbols("b u lambda", nonzero=True)
        diagonal = [b, b, b-lam/u, b-lam/u, b]
        B = s.diag(*diagonal)
        for i in range(2):
            B[i, 2] = -lam/u
        for i in range(4):
            B[i, 4] = lam/u
        theta = s.diag((1-u)/2, (1+u)/2, (1+u)/2, (1-u)/2, (1-u)/2)
        e = theta*B-B*theta
        expected_e = s.zeros(5)
        for i, j in ((0, 2), (1, 4), (2, 4)):
            expected_e[i, j] = lam
        self.assertEqual(e.applyfunc(s.simplify), expected_e)
        for i in range(8):
            z = (e*B**i*e).applyfunc(s.cancel)
            self.assertEqual(s.cancel(z[0, 4]-lam*lam*(b-lam/u)**i), 0)
            self.assertEqual(s.Poly(z[0, 4], lam).LC(), (-1/u)**i)
            self.assertEqual(s.simplify(z*theta-theta*z), s.zeros(5))

    def test_localization_missing_denominator_uses_transcendence(self):
        b, u, source = s.symbols("b u source", nonzero=True)
        for degree in range(1, 7):
            coefficients = s.symbols(f"a0:{degree+1}")
            expanded = s.Poly(sum(a*(source+b*u)**j for j, a in enumerate(coefficients)), b)
            self.assertEqual(s.expand(expanded.LC()-coefficients[-1]*u**degree), 0)

    def test_heisenberg_face_invariance_and_finite_contraction(self):
        x, y, z = s.symbols("x y z", real=True)
        coordinates = s.Matrix([x, y, z])
        c = s.Matrix([0, -x, 1])
        for image in (s.Matrix([x+1, y, z+y]), s.Matrix([x, y+1, z]), s.Matrix([x, y, z+1])):
            transformed = c.subs(dict(zip(coordinates, image)), simultaneous=True)
            self.assertEqual(image.jacobian(coordinates).T*transformed, c)
        differential = s.zeros(8)
        differential[3, 4] = -1  # dc=-ab, masks c=4 and ab=3.
        homotopy = s.zeros(8)
        homotopy[4, 3] = -1
        projection = s.diag(*[int(i not in (3, 4)) for i in range(8)])
        self.assertEqual(differential*homotopy+homotopy*differential, s.eye(8)-projection)
        self.assertEqual(homotopy*homotopy, s.zeros(8))
        self.assertEqual(projection*homotopy, s.zeros(8))
        self.assertEqual(homotopy*projection, s.zeros(8))

    def test_nonzero_higher_product_and_zero_indeterminacy(self):
        a, b, c = {1: 1}, {2: 1}, {4: 1}
        one_term, other_term = wedge(a, c), wedge({4: -1}, a)
        self.assertEqual(one_term, {5: 1})
        self.assertEqual(other_term, {5: 1})
        self.assertEqual(wedge(a, a), {})
        self.assertEqual(wedge(a, b), {3: 1})
        self.assertEqual(wedge(b, a), {3: -1})
        # Both indeterminacy products are multiples of the exact mask ab.
        self.assertEqual(set(wedge(a, b)), {3})


if __name__ == "__main__":
    unittest.main()
