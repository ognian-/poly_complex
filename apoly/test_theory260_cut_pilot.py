"""Fresh secondary-review controls; no held-out benchmark material imported."""
import unittest

from theory260_cut_pilot import discrete_row, poset, run
from theory260_equipment import FiniteProfunctor, finality, representability
from theory260_reflection import arrow_input, block, roundtrip, other_roundtrip
from theory258_constructors import matrix
from theory260_search import AtlasConstructiveSearch


def incidence_row(B, relations, support):
    """Covariant row on B, explicitly encoded as point -> B^op."""
    A = poset((0,), {(0, 0)})
    Bop = poset(B, {(y, x) for x, y in relations})
    fibers = {(0, b): (0,) if b in support else () for b in B}
    return FiniteProfunctor(A, Bop, fibers,
        {((0, 0), b, 0): 0 for b in support},
        {(0, g, 0): 0 for g in Bop.arrows if Bop.target[g] in support})


def family_rows(B, relations, support):
    """Independent minimal-support computation and displayed Yoneda sum."""
    minima = tuple(x for x in B if x in support
                   and not any(y in support and y != x and (y, x) in relations for y in B))
    sums = {b: tuple(u for u in minima if (u, b) in relations) for b in B}
    return minima, sums


class CutSecondaryTests(unittest.TestCase):
    def test_discrete_empty_unary_and_branching(self):
        self.assertEqual(representability(discrete_row(0))["status"], "not_representable")
        self.assertEqual(representability(discrete_row(1))["status"], "represented")
        self.assertEqual(representability(discrete_row(2))["status"], "not_representable")

    def test_opposite_variance_on_nondiscrete_target(self):
        B, rel = (1, 2), {(1, 1), (2, 2), (1, 2)}
        row = incidence_row(B, rel, {1, 2})
        self.assertEqual(row.B.source[(2, 1)], 2)
        self.assertEqual(row.B.target[(2, 1)], 1)
        self.assertEqual(row.right[0, (2, 1), 0], 0)
        represented = representability(row)
        self.assertEqual(represented["status"], "represented")
        self.assertEqual(represented["functor"].object_map[0], 1)

    def test_empty_support_even_with_nonempty_target(self):
        B, rel = (1, 2), {(1, 1), (2, 2), (1, 2)}
        row = incidence_row(B, rel, set())
        self.assertEqual(representability(row)["status"], "not_representable")
        self.assertEqual(family_rows(B, rel, set()), ((), {1: (), 2: ()}))

    def test_disjoint_branch_support_and_naturality(self):
        B = (1, 2, 3, 4, 5)
        rel = {(x, x) for x in B} | {(1, 3), (2, 4)}
        support = {1, 2, 3, 4}  # The unreachable fifth object stays empty.
        row = incidence_row(B, rel, support)
        minima, sums = family_rows(B, rel, support)
        self.assertEqual(minima, (1, 2))
        self.assertEqual(representability(row)["status"], "not_representable")
        for b in B:
            self.assertEqual(len(sums[b]), len(row.fibers[0, b]))
        for b, c in rel:
            # Covariant Yoneda sends the summand label u to the same u.
            for u in sums[b]:
                self.assertIn(u, sums[c])
                self.assertEqual(sums[b], sums[c])

    def test_overlap_is_surjective_but_not_injective(self):
        B = (1, 2, 3)
        rel = {(x, x) for x in B} | {(1, 3), (2, 3)}
        row = incidence_row(B, rel, set(B))
        minima, sums = family_rows(B, rel, set(B))
        self.assertEqual(minima, (1, 2))
        self.assertEqual(sums[3], (1, 2))
        self.assertEqual(len(row.fibers[0, 3]), 1)
        self.assertTrue(all(len(sums[b]) >= len(row.fibers[0, b]) for b in B))
        self.assertEqual(representability(row)["status"], "not_representable")

    def test_initial_object_contraction_does_not_make_right_adjoint(self):
        receipt = run()
        self.assertTrue(receipt["V_to_point_finality"]["ordinary_final"])
        self.assertEqual(receipt["V_to_point_finality"]["homotopy_status"], "unknown")
        self.assertEqual(receipt["V_to_point_conjoint"]["status"], "not_representable")
        V = poset((0, 1, 2), {(0, 0), (1, 1), (2, 2), (0, 1), (0, 2)})
        for e in V.arrows:
            self.assertEqual(V.comp(e, (0, V.source[e])), (0, V.target[e]))
        self.assertFalse(any(all(len(V.hom(x, t)) == 1 for x in V.objects) for t in V.objects))

    def test_both_reflection_comparisons_natural_on_nonidentity_square(self):
        C = {"coefficient": "Q", "ranks": {"0": 1, "1": 1}, "differentials": {"0": [[1]]}}
        f = arrow_input({"source": C, "target": C, "map": {"0": [[1]], "1": [[1]]}})
        fp = arrow_input({"source": C, "target": C, "map": {"0": [[2]], "1": [[2]]}})
        # a=3, b=6 is a nonidentity square because b f = f' a.
        scalar = lambda rank, value: matrix([[value * int(i == j) for j in range(rank)]
                                             for i in range(rank)], rank, rank)
        a = lambda n: scalar(f.X.rank(n), 3)
        b = lambda n: scalar(f.Y.rank(n), 6)
        ts, j, r, h = roundtrip(f)
        tsp, jp, rp, hp = roundtrip(fp)
        M = {n: block([f.Y.rank(n-1), f.X.rank(n), f.Y.rank(n)],
                      [f.Y.rank(n-1), f.X.rank(n), f.Y.rank(n)],
                      {(0, 0): b(n-1), (1, 1): a(n), (2, 2): b(n)}) for n in ts.degrees()}
        for n in ts.degrees():
            self.assertEqual(M[n] * j[n], jp[n] * a(n))
            self.assertEqual(rp[n] * M[n], a(n) * r[n])
            if n+1 in M:
                self.assertEqual(tsp.X.d(n) * M[n], M[n+1] * ts.X.d(n))
            if n-1 in M:
                self.assertEqual(M[n-1] * h[n], hp[n] * M[n])
        self.assertNotEqual(ts.f(0), f.f(0) * r[0])
        st, j, r, h = other_roundtrip(f)
        stp, jp, rp, hp = other_roundtrip(fp)
        N = {n: block([f.X.rank(n), f.Y.rank(n), f.X.rank(n+1)],
                      [f.X.rank(n), f.Y.rank(n), f.X.rank(n+1)],
                      {(0, 0): a(n), (1, 1): b(n), (2, 2): a(n+1)}) for n in st.degrees()}
        for n in st.degrees():
            self.assertEqual(rp[n] * N[n], b(n) * r[n])
            self.assertEqual(N[n] * j[n], jp[n] * b(n))
            if n+1 in N:
                self.assertEqual(stp.Y.d(n) * N[n], N[n+1] * st.Y.d(n))
            if n-1 in N:
                self.assertEqual(N[n-1] * h[n], hp[n] * N[n])

    def test_source_card_never_supplies_constructor_inputs(self):
        # Do not open the real atlas, any held-out questions, or answer keys.
        engine = AtlasConstructiveSearch.__new__(AtlasConstructiveSearch)
        engine.pins = {}
        source = {"text": "Use a rational chain with ranks [1] and no boundaries",
                  "payload": {"ranks": [1], "boundaries": [], "coefficient": "Q"}}
        engine.query = lambda question: {**source, "question": question}
        no_input = engine.propose("rational homology", goal="RationalHomology")
        self.assertEqual(no_input["construction_plans"]["given"], [])
        self.assertEqual(no_input["construction_plans"]["portfolio"], [])
        supplied = [{"id": "raw", "type": "RationalChain", "value": source["payload"]}]
        explicit = engine.propose("rational homology", given=supplied, goal="RationalHomology")
        self.assertTrue(explicit["construction_plans"]["portfolio"])
        candidate = explicit["construction_plans"]["portfolio"][0]["id"]
        result = engine.run(explicit, candidate, reviewer="secondary-review", evidence="explicit local fixture")
        self.assertEqual(result["status"], "constructed")
        with self.assertRaisesRegex(ValueError, "question mismatch"):
            engine.run({**explicit, "question": "different outer assertion"}, candidate,
                       reviewer="secondary-review", evidence="explicit local fixture")


if __name__ == "__main__":
    unittest.main()
