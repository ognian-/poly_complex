import json
from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'apoly'))
import theory316_geometry as g


class ThreeFaceGeometry(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.receipt = g.certificate()

    def test_actual_triple_obstruction_survives_relative_quotient(self):
        m = g.ThreeFaceComplex()
        state = {(): {g.HOSTILE: 1}}
        self.assertEqual(m.differential(m.differential(state, 2), 2),
                         {(0, 1, 2): {(6,): -1}})
        self.assertFalse(m.differential(m.differential(state)))
        self.assertFalse(g.cap(state[()], g.triple_primitive, 4))
        self.assertEqual(g.cap(g.boundary(state[()]), g.triple_primitive, 4), {(6,): -1})

    def test_all_basis_and_support_checks(self):
        c = self.receipt['checks']
        self.assertEqual(c['closed_cochain_checks'], 105)
        self.assertEqual(c['pair_coboundary_checks'], 63)
        self.assertEqual(c['primitive_coboundary_checks'], 7)
        self.assertGreater(c['absolute_total_square_checks'], 127)
        self.assertGreater(c['relative_total_square_checks'], 63)

    def test_general_integer_linear_combinations(self):
        m = g.ThreeFaceComplex()
        for fixed, simplices in m.strata.items():
            state = {fixed: {s: (-1)**len(s)*(i+1) for i, s in enumerate(sorted(simplices))}}
            self.assertFalse(m.differential(m.differential(state)))
        self.assertFalse(m.differential(m.differential({(): {g.HOSTILE: 2**1024}})))

    def test_wrong_triple_sign_doubles_hostile(self):
        m = g.ThreeFaceComplex()
        def wrong(state):
            full = m.differential(state)
            pair = m.differential(state, 2)
            out = {a: dict(c) for a, c in pair.items()}
            for a, ch in pair.items():
                for s, c in ch.items():
                    out[a][s] += c
            for a, ch in full.items():
                target = out.setdefault(a, {})
                for s, c in ch.items():
                    target[s] = target.get(s, 0)-c
            return m.project(out)
        self.assertEqual(wrong(wrong({(): {g.HOSTILE: 1}})), {(0, 1, 2): {(6,): -2}})

    def test_graph_product_is_actual_forward_chain_map(self):
        graph = self.receipt['hostile_receipt']['graph_product']
        self.assertEqual(graph['chain_map_generator_checks'], 27)
        self.assertEqual(graph['top_cell_count'], 512)
        self.assertFalse(graph['same_receiver_as_simplex_chart'])
        self.assertFalse(graph['arbitrary_PL_to_Chow_return'])
        self.assertEqual(len(graph['top_boundary']), 6)
        for endpoints in ([0, 1, -3, 2, 8, 13], [100, -100, 0, 2, 3, 7]):
            self.assertEqual(g.graph_product_comparison(endpoints)['chain_map_generator_checks'], 27)

    def test_literal_receiver_and_coefficient_guards(self):
        for mutation in ({'coefficient': 'Q'}, {'model': 'theory314-derived-ball'},
                         {'schema': 'derived-result'}, {'extra': 'trusted'},
                         {'relative_subcomplex': 'boundary'},
                         {'graph_parameters': [0, 0, 2, 3, 4, 5]},
                         {'graph_parameters': [True, 2, 3, 5, 7, 11]},
                         {'graph_parameters': (0, 2, 3, 5, 7, 11)}):
            with self.assertRaises(ValueError):
                g.receive_packet({**g.fixture(), **mutation})
        for order in (True, 2.0, 0, 4):
            with self.assertRaises(ValueError):
                g.ThreeFaceComplex().differential({}, order)

    def test_explicit_chain_guards_and_result_isolation(self):
        packet = g.fixture()
        packet['chain'] = {'kind': 'explicit', 'terms': [[list(g.HOSTILE), -7]]}
        self.assertEqual(g.receive_packet(packet)['two_homotopy_only_square'][0]['chain'], [[[6], 7]])
        for rows in ([[[0, True, 6], 1]], [[[0, 0], 1]], [[[0, 7], 1]],
                     [[[6], 0]], [[[6], True]], [[[6], 1.0]], [[[6], 2**256]],
                     [[[6], 1], [[6], 1]]):
            packet['chain']['terms'] = rows
            with self.assertRaises(ValueError):
                g.receive_packet(packet)
        a = g.receive_packet(g.fixture())
        a['graph_product']['graphs'][0]['parameters'][0] = 99
        self.assertEqual(g.receive_packet(g.fixture())['graph_product']['graphs'][0]['parameters'][0], 0)

    def test_frozen_receipt(self):
        path = Path(__file__).resolve().parents[1] / 'theory316-geometry.json'
        self.assertEqual(json.loads(path.read_text()), self.receipt)


if __name__ == '__main__':
    unittest.main()
