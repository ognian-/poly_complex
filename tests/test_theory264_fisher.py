import sys
from pathlib import Path
import unittest
from fractions import Fraction as Q
sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'apoly'))
from theory264_fisher import fold_information, leaf_fold, pullback, construct, squared_plucker_pilot
from theory263_leaf_information import factor_information, fixture_weights


class FisherFoldTests(unittest.TestCase):
    def test_source_plucker_specialization(self):
        out = squared_plucker_pilot()
        self.assertEqual(out['tree_count'], 9)
        self.assertEqual(out['squared_coordinate_normalizer'], 1444)
        self.assertEqual(out['fisher']['full_rank'], 2)
    def test_total_collapse_and_identity(self):
        for labels, ranks in (([0, 0, 0], (0, 2)), ([0, 1, 2], (2, 0))):
            out = fold_information([1, 2, 3], [[1, 0], [0, 1], [0, 0]], labels)
            self.assertEqual((out['coarse_rank'], out['loss_rank']), ranks)

    def test_same_statistic_feature_is_sufficient(self):
        out = fold_information([1, 7, 3, 5], [[1], [1], [3], [3]], [0, 0, 1, 1])
        self.assertEqual(out['loss'], [[0]])
        self.assertTrue(out['full_information_preserved'])

    def test_leaf_block_erasure(self):
        n, leaves, w = 5, [0, 1], fixture_weights(5)
        full = factor_information(n, leaves, w)
        keep = full['blocks'][0]['indices'] + full['blocks'][1]['indices']
        out = leaf_fold(n, leaves, w, keep)
        self.assertEqual(out['full'], full['covariance'])
        self.assertEqual((out['support_size'], out['full_rank'], out['coarse_rank'], out['loss_rank']), (27, 6, 4, 2))
        erased = set(full['blocks'][2]['indices'])
        for i in range(10):
            for j in range(10):
                self.assertEqual(out['loss'][i][j], full['covariance'][i][j] if i in erased and j in erased else 0)

    def test_rank_not_additive_for_arbitrary_statistic(self):
        out = fold_information([1, 1, 1], [[0], [1], [2]], [0, 0, 1])
        self.assertEqual((out['full_rank'], out['coarse_rank'], out['loss_rank']), (1, 1, 1))
        self.assertEqual(out['loss'], [[Q(1, 6)]])

    def test_nested_loss(self):
        first = fold_information([1, 2, 3, 4], [[0, 0], [1, 0], [0, 1], [1, 1]], [0, 0, 1, 2])
        second = fold_information(first['coarse_masses'], first['coarse_features'], [0, 1, 1])
        direct = fold_information([1, 2, 3, 4], [[0, 0], [1, 0], [0, 1], [1, 1]], [0, 0, 1, 1])
        self.assertEqual(second['coarse'], direct['coarse'])
        self.assertEqual(direct['loss'], [[first['loss'][i][j]+second['loss'][i][j] for j in range(2)] for i in range(2)])

    def test_restricted_parameter_is_lossless(self):
        out = fold_information([1, 2, 3, 4], [[0, 0], [0, 1], [1, 0], [1, 1]], [0, 0, 1, 1])
        self.assertEqual(pullback(out['loss'], [[1, 0]]), [[0]])
        self.assertGreater(pullback(out['loss'], [[0, 1]])[0][0], 0)

    def test_positivity_and_packet_guards(self):
        for masses in ([0, 1], [-1, 2], [True, 1], [0.5, 1], ['1/0', 1], None, 7):
            with self.assertRaises(ValueError): fold_information(masses, [[0], [1]], [0, 1])
        with self.assertRaises(ValueError): construct({'masses': [1], 'features': [[1]], 'labels': [0], 'branch': 'forgotten'})
        with self.assertRaises(ValueError): fold_information([1], [[1]], [True])

    def test_exact_parameter_matrix_guards(self):
        for matrix in (None, [[0.5]], [[True]], [['1/0']], [[1, 2]], [1]):
            with self.assertRaises(ValueError): pullback(matrix, [[1]])
        for columns in (None, [1], [[1, 2]], [[0.5]], [['1/0']]):
            with self.assertRaises(ValueError): pullback([[1]], columns)
        self.assertEqual(pullback([['1/2']], [['2/3']]), [[Q(2,9)]])


if __name__ == '__main__': unittest.main()
