"""Native Sage checks supplementing the independent Sage-free certificate."""
import json
import unittest

from sage.all import ZZ, GF, matrix, vector
from theory257_adjudication import ROOT
from theory304_lattice import unpack_matrix
from theory308_integral import receiver, native_address
from theory309_integral import native_group, sharp_section, choose_carry
from theory309_selection import select_native_sharp


class NativeFullCoordinateTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.p = json.loads((ROOT / 'theory309-integral.json').read_text())
        cls.d = receiver()
        cls.group, cls.table = native_group(cls.d)

    def test_all_native_isometries_and_123_actions(self):
        d = self.d
        self.assertEqual(self.table, self.p['multiplication_table'])
        full = matrix(GF(2), d['L'])
        for g, receipt in zip(self.group, self.p['group_elements']):
            S = matrix.identity(ZZ, 175)
            A = matrix.identity(GF(2), 123)
            for letter in receipt['word']:
                S = d['actions'][letter] * S
                A = d['binary_actions'][letter] * A
            self.assertEqual(S.transpose() * d['Q'] * S, d['Q'])
            self.assertEqual(S * d['R'], d['R'] * g['P'])
            self.assertEqual(matrix(GF(2), S) * full, full * A)
            self.assertEqual(g['V'], matrix(GF(2), unpack_matrix(receipt['syndrome_action'])))
            self.assertEqual(g['delta'], matrix(GF(2), unpack_matrix(receipt['sign_carry_matrix'])))
        native = self.p['pure_selection_receiver']
        self.assertEqual(matrix(ZZ, unpack_matrix(native['twice_rational_frame'])), 2 * d['R'])
        self.assertEqual(matrix(GF(2), unpack_matrix(native['full_123_to_175_parity_embedding'])), full)

    def test_actual_sharp_full_vectors_and_corrections(self):
        d = self.d
        for sample in self.p['exact_section_samples']:
            for selected in (sharp_section(d, self.group, sample['tail']), select_native_sharp(sample['tail'])):
                v = vector(ZZ, selected['twice_half_vector'])
                w = vector(ZZ, selected['signed_frame_word'])
                self.assertEqual(v, d['R'] * w)
                self.assertEqual(v * d['Q'] * v / 4, selected['exact_minimum'])
                self.assertEqual(selected['exact_minimum'], 4 * sum(sample['tail']))
                self.assertEqual(selected['full_123_address_hex'], sample['full_123_address_hex'])
                self.assertTrue(all(value % 2 == 0 for value in d['Q'] * v))
        indexed = {s['full_123_address_hex']: s for s in self.p['exact_section_samples']}
        for receipt in self.p['native_full_coordinate_samples']:
            source = indexed[receipt['source_full_123_hex']]
            v = vector(ZZ, source['twice_half_vector'])
            target = vector(ZZ, receipt['target']['twice_half_vector'])
            correction = vector(ZZ, receipt['integral_175_correction'])
            self.assertEqual(d['actions'][receipt['generator_index']] * v, target + 2 * correction)

    def test_fresh_dense_tail_native_equivariance(self):
        d = self.d
        for seed in range(12):
            a = vector(GF(2), [((j + 11) * (seed + 3) >> (j % 5)) & 1 for j in range(44)])
            tail = list(map(int, a * d['C']))
            s = choose_carry(d, self.group, tail)
            pure = select_native_sharp(tail)
            self.assertEqual(s['carry'], pure['carry'])
            for j in range(3):
                pp, kk = native_address(d, j, tail, s['carry'])
                self.assertEqual(choose_carry(d, self.group, pp)['carry'], kk)


if __name__ == '__main__':
    unittest.main()
