import unittest

import theory327_artin as r


def matmul_mod(a, b, ell):
    return [[sum(x*y for x, y in zip(row, col)) % ell for col in zip(*b)] for row in a]


class DerivedArtinTests(unittest.TestCase):
    def test_actual_differential_squared_and_homology(self):
        g, b, m, ell = 1, 1, 2, 2
        d1, d2 = [r.differential(g, b, m, degree, ell) for degree in (1, 2)]
        self.assertTrue(all(x == 0 for row in matmul_mod(d1, d2, ell) for x in row))
        ranks = [0, r.rank_mod(d1, ell), r.rank_mod(d2, ell), 0]
        self.assertEqual([len(r.basis(g, b, m, i))-ranks[i]-ranks[i+1] for i in range(3)], [1, 2, 1])
        for degree in (1, 2):
            d = r.differential(g, b, m, degree, ell)
            address = {c: i for i, c in enumerate(r.basis(g, b, m, degree))}
            self.assertTrue(all(drow[address[c]] == 0 for c in r.section(g, b, m, degree) for drow in d))

    def test_quotient_chain_map_independently(self):
        g, b, old, new, ell = 1, 1, 2, 4, 2
        for degree in (1, 2):
            old_source, new_source = r.basis(g, b, old, degree), r.basis(g, b, new, degree)
            old_target, new_target = r.basis(g, b, old, degree-1), r.basis(g, b, new, degree-1)
            def quotient_matrix(source, target):
                address = {c: i for i, c in enumerate(target)}
                out = [[0]*len(source) for _ in target]
                for j, c in enumerate(source):
                    if all(x < old for x in c[1]):
                        out[address[c]][j] = 1
                return out
            qs, qt = quotient_matrix(new_source, old_source), quotient_matrix(new_target, old_target)
            self.assertEqual(matmul_mod(qt, r.differential(g, b, new, degree, ell), ell),
                             matmul_mod(r.differential(g, b, old, degree, ell), qs, ell))

    def test_transverse_growth_and_trace_not_pullback(self):
        p = {**r.fixture(), "g": 2, "b": 1}
        a = r.receive_packet(p)
        self.assertEqual([x["cohomology_dimension"] for x in a["finite_level_rows"]], [4, 8, 4])
        self.assertEqual([x["trace_transition_rank"] for x in a["finite_level_rows"]], [4, 0, 0])
        # Rows are Tor order: ordinary degrees 2,1,0, NOT degrees 0,1,2.
        self.assertEqual([x["ordinary_degree"] for x in a["finite_level_rows"]], [2, 1, 0])
        self.assertEqual(a["trace_limit_only_cohomology_degree"], 1)
        self.assertEqual(a["pullback_colimit_only_cohomology_degree"], -1)
        self.assertFalse(a["finite_level_rows"][0]["section_is_Sm_linear"])

    def test_skyscraper_and_zero_level(self):
        a = r.receive_packet({**r.fixture(), "b": 0, "level": 0})
        self.assertEqual(a["finite_level_rows"][0]["trace_transition_rank"], 1)
        self.assertEqual(a["finite_free_term_ranks"], [1])
        self.assertTrue(a["finite_level_rows"][0]["section_is_Sm_linear"])

    def test_wrong_variance_degree_and_extra_field_reject(self):
        for key, value in (("variance", "pullback"), ("degree_conversion", "i=r-b"), ("coefficient", "Q_ell")):
            self.assertRaises(ValueError, r.receive_packet, {**r.fixture(), key: value})
        self.assertRaises(ValueError, r.receive_packet, {**r.fixture(), "perfectoid": True})
        self.assertRaises(ValueError, r.receive_packet, {**r.fixture(), "ell": 4})


if __name__ == "__main__":
    unittest.main()
