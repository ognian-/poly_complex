"""Independent stdlib finite test of the general, three-term Roos correction.

No campaign receiver is imported.  Finite towers continue by zero; these
checks do not infer an all-stage theorem from a finite prefix.
"""
from dataclasses import dataclass
from fractions import Fraction
import unittest


@dataclass(frozen=True)
class Matrix:
    rows: int
    cols: int
    entries: tuple

    def __post_init__(self):
        if len(self.entries) != self.rows or any(len(row) != self.cols for row in self.entries):
            raise ValueError("matrix shape")

    @classmethod
    def make(cls, rows, cols, rule):
        return cls(rows, cols, tuple(tuple(Fraction(rule(i, j)) for j in range(cols))
                                     for i in range(rows)))

    @classmethod
    def zero(cls, rows, cols):
        return cls.make(rows, cols, lambda i, j: 0)

    @classmethod
    def identity(cls, size):
        return cls.make(size, size, lambda i, j: i == j)

    def __matmul__(self, right):
        if self.cols != right.rows:
            raise ValueError("matrix composition")
        return Matrix.make(self.rows, right.cols,
                           lambda i, j: sum(self.entries[i][k] * right.entries[k][j]
                                            for k in range(self.cols)))

    def __add__(self, right):
        if (self.rows, self.cols) != (right.rows, right.cols):
            raise ValueError("matrix sum")
        return Matrix.make(self.rows, self.cols,
                           lambda i, j: self.entries[i][j] + right.entries[i][j])

    def __neg__(self):
        return Matrix.make(self.rows, self.cols, lambda i, j: -self.entries[i][j])

    def __sub__(self, right):
        return self + (-right)

    def is_zero(self):
        return all(x == 0 for row in self.entries for x in row)


def block(a, b, c, d):
    if a.rows != b.rows or c.rows != d.rows or a.cols != c.cols or b.cols != d.cols:
        raise ValueError("block shape")
    return Matrix(a.rows + c.rows, a.cols + b.cols,
                  tuple(a.entries[i] + b.entries[i] for i in range(a.rows)) +
                  tuple(c.entries[i] + d.entries[i] for i in range(c.rows)))


class ThreeTermTower:
    """At every stage C0=<a>, C1=<b,c,h>, C2=<e>; da=b, dc=e.

    H1=<h>; s(b)=a,s(e)=c.  Bonding in degree one is
    [[alpha,m,u],[0,delta,0],[0,v,beta]], so sFs(e)=m*a.
    Actual finite tower edges may have different parameters.
    """
    dimensions = {0: 1, 1: 3, 2: 1}

    def __init__(self, edges):
        self.edges = tuple(edges)
        self.stages = len(edges) + 1

    def cd(self, q):
        return self.stages * self.dimensions.get(q, 0)

    def hd(self, q):
        return self.stages if q == 1 else 0

    def repeat(self, row_degree, col_degree, entries, hrow=False, hcol=False):
        rd = (1 if row_degree == 1 else 0) if hrow else self.dimensions.get(row_degree, 0)
        cd = (1 if col_degree == 1 else 0) if hcol else self.dimensions.get(col_degree, 0)
        return Matrix.make(self.stages * rd, self.stages * cd,
                           lambda i, j: entries[i % rd][j % cd] if i // rd == j // cd else 0)

    def d(self, q):
        if q == 0:
            return self.repeat(1, 0, ((1,), (0,), (0,)))
        if q == 1:
            return self.repeat(2, 1, ((0, 1, 0),))
        return Matrix.zero(self.cd(q + 1), self.cd(q))

    def s(self, q):
        if q == 1:
            return self.repeat(0, 1, ((1, 0, 0),))
        if q == 2:
            return self.repeat(1, 2, ((0,), (1,), (0,)))
        return Matrix.zero(self.cd(q - 1), self.cd(q))

    def i(self, q):
        if q == 1:
            return self.repeat(1, 1, ((0,), (0,), (1,)), hcol=True)
        return Matrix.zero(self.cd(q), self.hd(q))

    def p(self, q):
        if q == 1:
            return self.repeat(1, 1, ((0, 0, 1),), hrow=True)
        return Matrix.zero(self.hd(q), self.cd(q))

    def f(self, q):
        size = self.dimensions.get(q, 0)
        def entry(i, j):
            stage, source = i // size, j // size
            if source != stage + 1 or stage >= len(self.edges):
                return 0
            alpha, delta, beta, m, u, v = self.edges[stage]
            values = ((alpha,),) if q == 0 else ((delta,),) if q == 2 else (
                (alpha, m, u), (0, delta, 0), (0, v, beta))
            return values[i % size][j % size]
        return Matrix.make(self.cd(q), self.cd(q), entry)

    def fh(self, q):
        return self.p(q) @ self.f(q) @ self.i(q)

    def dc(self, q):
        return block(self.d(q), Matrix.zero(self.cd(q + 1), self.cd(q - 1)),
                     Matrix.identity(self.cd(q)) - self.f(q), -self.d(q - 1))

    def dh(self, q):
        return block(Matrix.zero(self.hd(q + 1), self.hd(q)),
                     Matrix.zero(self.hd(q + 1), self.hd(q - 1)),
                     Matrix.identity(self.hd(q)) - self.fh(q),
                     Matrix.zero(self.hd(q), self.hd(q - 1)))

    def inclusion(self, q):
        return block(self.i(q), Matrix.zero(self.cd(q), self.hd(q - 1)),
                     -(self.s(q) @ self.f(q) @ self.i(q)), self.i(q - 1))

    def projection(self, q):
        return block(self.p(q), Matrix.zero(self.hd(q), self.cd(q - 1)),
                     self.p(q - 1) @ self.f(q - 1) @ self.s(q), self.p(q - 1))

    def homotopy(self, q, correction=-1):
        b = self.s(q - 1) @ self.f(q - 1) @ self.s(q)
        if correction == -1:
            b = -b
        elif correction == 0:
            b = Matrix.zero(b.rows, b.cols)
        elif correction != 1:
            raise ValueError("correction is -1,0,+1")
        return block(self.s(q), Matrix.zero(self.cd(q - 1), self.cd(q - 1)),
                     b, -self.s(q - 1))

    def defect(self, q, correction=-1):
        return self.dc(q - 1) @ self.homotopy(q, correction) + self.homotopy(q + 1, correction) @ self.dc(q) - (
            Matrix.identity(self.cd(q) + self.cd(q - 1)) - self.inclusion(q) @ self.projection(q))


class GeneralRoosTests(unittest.TestCase):
    def towers(self):
        return [ThreeTermTower(((1, 1, 1, 1, 2, 3),)),
                ThreeTermTower(((2, -1, 3, 5, -2, 7), (-3, 4, -2, -1, 6, 2))),
                ThreeTermTower(((1, 1, 1, 0, 2, 3),))]

    def test_actual_three_term_normalized_stage_contractions(self):
        for t in self.towers():
            for q in range(-1, 4):
                self.assertTrue((t.d(q + 1) @ t.d(q)).is_zero())
                self.assertEqual(t.p(q) @ t.i(q), Matrix.identity(t.hd(q)))
                self.assertEqual(t.d(q - 1) @ t.s(q) + t.s(q + 1) @ t.d(q),
                                 Matrix.identity(t.cd(q)) - t.i(q) @ t.p(q))
                self.assertTrue((t.s(q) @ t.i(q)).is_zero())
                self.assertTrue((t.p(q - 1) @ t.s(q)).is_zero())
                self.assertTrue((t.s(q - 1) @ t.s(q)).is_zero())
                self.assertEqual(t.d(q) @ t.f(q), t.f(q + 1) @ t.d(q))

    def test_both_corrected_maps_and_all_sdr_identities(self):
        for t in self.towers():
            for q in range(-1, 5):
                self.assertTrue((t.dc(q + 1) @ t.dc(q)).is_zero())
                self.assertTrue((t.dh(q + 1) @ t.dh(q)).is_zero())
                self.assertEqual(t.dc(q) @ t.inclusion(q), t.inclusion(q + 1) @ t.dh(q))
                self.assertEqual(t.projection(q + 1) @ t.dc(q), t.dh(q) @ t.projection(q))
                self.assertEqual(t.projection(q) @ t.inclusion(q),
                                 Matrix.identity(t.hd(q) + t.hd(q - 1)))
                self.assertTrue(t.defect(q).is_zero())
                self.assertTrue((t.homotopy(q) @ t.inclusion(q)).is_zero())
                self.assertTrue((t.projection(q - 1) @ t.homotopy(q)).is_zero())
                self.assertTrue((t.homotopy(q - 1) @ t.homotopy(q)).is_zero())

    def test_nonzero_sfs_and_exact_diagonal_failure(self):
        t = self.towers()[0]
        sfs = t.s(1) @ t.f(1) @ t.s(2)
        self.assertEqual(sfs.entries, ((0, 1), (0, 0)))
        # c at source stage 1 produces +a at target stage 0 in degree-one defect.
        q1 = t.defect(1, 0)
        self.assertEqual(q1.entries[t.cd(1)][4], 1)
        # e at source stage 1 produces -b at target stage 0 in degree-two defect.
        q2 = t.defect(2, 0)
        self.assertEqual(q2.entries[t.cd(2)][1], -1)
        self.assertFalse(q1.is_zero())
        self.assertFalse(q2.is_zero())
        self.assertTrue(t.defect(1, -1).is_zero())
        self.assertTrue(t.defect(2, -1).is_zero())

    def test_wrong_sign_doubles_the_defect(self):
        for t in self.towers()[:2]:
            for q in (1, 2):
                bad = t.defect(q, 0)
                self.assertEqual(t.defect(q, 1), bad + bad)
                self.assertFalse(bad.is_zero())

    def test_diagonal_form_recovers_when_sfs_zero(self):
        t = self.towers()[2]
        self.assertTrue((t.s(1) @ t.f(1) @ t.s(2)).is_zero())
        for q in range(4):
            self.assertTrue(t.defect(q, 0).is_zero())


if __name__ == "__main__":
    unittest.main()
