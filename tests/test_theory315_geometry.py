import copy
import json
from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'apoly'))
import theory314_geometry as old
from theory313_geometry import ZERO, boundary
from theory315_geometry import (RelativeThomComplex, algebraic_local_comparison,
    certificate, homotopy, hostile, receive_packet)


class Geometry315Tests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.receipt = certificate()

    def packet(self, kind='hostile-simplex'):
        return {'schema': 'Theory315RelativeChainInput-v1',
                'model': 'theory314-derived-ball', 'parameters': [0, 2, 3, 5],
                'relative_subcomplex': 'boundary', 'chain': {'kind': kind}}

    def test_all_chain_identity_and_relative_preservation(self):
        c = self.receipt['checks']
        self.assertEqual(c['cochain_spanning_pair_checks'], 100)
        self.assertEqual(c['homotopy_identities'], 80644)
        self.assertEqual(c['homotopy_support_checks'], 80644)
        self.assertEqual(c['nonzero_homotopies'], 20)
        self.assertEqual(c['noncommuting_simplices'], 2)
        self.assertGreater(c['absolute_total_square_checks'], 20000)
        self.assertGreater(c['relative_total_square_checks'], 8000)
        self.assertGreater(c['relative_subcomplex_preservation_checks'], 20000)

    def test_actual_homotopy_on_boundary_of_hostile(self):
        c = hostile()
        expected = {((old.CORNER,),): -1}
        self.assertFalse(homotopy(c))
        self.assertEqual(homotopy(boundary(c)), expected)
        self.assertFalse(old.cap(old.cap(c, 0, ZERO), 1, ZERO))
        self.assertEqual(old.cap(old.cap(c, 1, ZERO), 0, ZERO),
                         {((old.CORNER,),): 1})

    def test_relative_quotient_does_not_hide_hostile(self):
        module = RelativeThomComplex()
        state = {(): hostile()}
        self.assertFalse(module.differential(module.differential(state)))
        naive = module.differential(module.differential(state, False), False)
        self.assertEqual(naive, {((0, ZERO), (1, ZERO)): {((old.CORNER,),): -1}})
        self.assertTrue(receive_packet(self.packet())['uncorrected_square'])

    def test_whole_strict_submodule_unchanged(self):
        B = old.ball()
        module = RelativeThomComplex('empty')
        for chain in (B, boundary(B)):
            state = {(): chain}
            self.assertFalse(homotopy(chain))
            self.assertEqual(module.differential(state), module.differential(state, False))
        relative = RelativeThomComplex('boundary')
        self.assertFalse(relative.project({(): boundary(B)}))
        self.assertFalse(receive_packet(self.packet('boundary'))['chain'])

    def test_all_coefficients_and_linear_combination(self):
        module = RelativeThomComplex()
        chain = {s: -7*c for s, c in old.ball().items()}
        for s, c in hostile().items():
            chain[s] = chain.get(s, 0)+11*c
        state = {(): chain}
        self.assertFalse(module.differential(module.differential(state)))
        packet = self.packet()
        packet['chain'] = {'kind': 'explicit', 'terms': module.encode_chain(chain)}
        receipt = receive_packet(packet)
        self.assertEqual(receipt['chain'], module.encode(module.project(state)))
        self.assertEqual(receipt['output_sort'], 'NativeCoherentRelativeThomComplex')

    def test_actual_algebraic_graph_boundary_comparison(self):
        for a, b in ((0, 2), (-7, 5), (100, -100)):
            result = algebraic_local_comparison(a, b)
            self.assertEqual(result['algebraic_boundary'], [[a, 1], [b, -1]])
            self.assertEqual(result['algebraic_boundary'], result['betti_cap_boundary'])
            self.assertTrue(result['comparison_commutes_with_boundary'])
            self.assertEqual(result['mobius_determinant'], a-b)
            self.assertFalse(result['arbitrary_PL_to_Chow_return'])

    def test_closedness_is_essential_hostile(self):
        from theory315_geometry import cup_one
        # Unclosed alpha supported on012, beta on234: H vanishes on all
        # tetrahedral faces but the cup commutator on01234 is1.
        alpha = lambda s: int(s == (0, 1, 2))
        beta = lambda s: int(s == (2, 3, 4))
        s = tuple(range(5))
        dH = sum((-1)**i*cup_one(alpha, beta, s[:i]+s[i+1:]) for i in range(5))
        self.assertEqual(dH, 0)
        self.assertEqual(alpha(s[:3])*beta(s[2:])-beta(s[:3])*alpha(s[2:]), 1)

    def test_packet_type_and_model_guards(self):
        for value in (True, 0.0, '0'):
            packet = self.packet()
            packet['parameters'][0] = value
            with self.assertRaises(ValueError):
                receive_packet(packet)
        for change in ({'extra': 'unverified'}, {'schema': 'derived-service-result'},
                       {'model': 'arbitrary-variety'}, {'relative_subcomplex': 'arbitrary-support'},
                       {'parameters': [0, 0, 3, 5]}, {'chain': {'kind': 'Chow-cycle'}}):
            with self.assertRaises(ValueError):
                receive_packet({**self.packet(), **change})
        with self.assertRaises(ValueError):
            receive_packet({**self.packet(), 'parameters': (0, 2, 3, 5)})

    def test_explicit_chain_and_address_hostiles(self):
        module = RelativeThomComplex()
        rows = module.encode_chain(hostile())
        for bad in ([[[True], 1]], [[[-1], 1]], [[rows[0][0], True]],
                    [[rows[0][0], 1.0]], rows+rows, [[[0, 0], 1]]):
            with self.assertRaises(ValueError):
                module.decode_chain(bad)
        simplex = next(iter(hostile()))
        for state in ({(): {simplex: True}}, {(): {simplex: 0}},
                      {((0, ZERO),): {simplex: 1}},
                      {((True, ZERO),): {simplex: 1}}):
            with self.assertRaises(ValueError):
                module.differential(state)
        for pole in (True, 4.0, -1):
            with self.assertRaises(ValueError):
                homotopy({}, pole)

    def test_frozen_receipt(self):
        path = Path(__file__).resolve().parents[1] / 'theory315-geometry.json'
        self.assertEqual(json.loads(path.read_text()), self.receipt)


if __name__ == '__main__':
    unittest.main()
