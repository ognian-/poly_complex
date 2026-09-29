"""Independent small arithmetic/guard probes of the four root-authored lanes."""
from copy import deepcopy
from fractions import Fraction as F
from itertools import product
from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'apoly'))
import theory317_metric as metric
import theory317_spectral as spectral
import theory317_quotient as quotient
import theory317_corner as corner


class RootMathReview(unittest.TestCase):
    def test_independent_integral_energy_and_all_minimizers(self):
        # This fixed box contains the proof-bounded minimizers for |n|<=22:
        # |center|<=7 and Euclidean displacement<2.
        for n in range(-22, 23):
            candidates = [(48*x*x+20*y*y+25*n*n-32*x*y+32*x*n-20*y*n, [x,y,n])
                          for x,y in product(range(-12,13), repeat=2)]
            minimum = min(value for value,_ in candidates)
            expected = sorted(point for value,point in candidates if value == minimum)
            result = metric.receive_packet({**metric.fixture(), 'boundary':n})
            self.assertEqual(result['minimum'], minimum)
            self.assertEqual(result['minimizers'], expected)
            self.assertEqual(F(result['correction']), minimum-F(200*n*n,11))
        at_one = metric.receive_packet(metric.fixture())
        self.assertEqual(at_one['minimum'],25)
        self.assertEqual(at_one['minimizers'],[[0,0,1],[0,1,1]])

    def test_weight_boundaries_and_output_isolation(self):
        static = spectral.receive_packet({**spectral.fixture(),'exponent':'0'})
        self.assertEqual(static['positive_gap'],8)
        self.assertTrue(static['uniform_integrated_repair'])
        power = spectral.receive_packet({**spectral.fixture(),'exponent':'1/2'})
        self.assertEqual(power['near_zero_exponent'],'1')
        self.assertEqual(power['Mellin_strip']['upper'],'1')
        flat = [spectral.receive_packet({**spectral.fixture(),'family':'flat','exponent':b})
                for b in ('1/2','1','2')]
        self.assertEqual([r['determinant_class'] for r in flat],[True,False,False])
        self.assertTrue(all(r['kernel_trace']=='28/3' and r['positive_gap']==0 for r in flat))
        power['positive_eigenvalues'].append((999,999))
        self.assertEqual(len(spectral.receive_packet(spectral.fixture())['positive_eigenvalues']),4)
        for updates in ({'exponent':True},{'exponent':'1e8'},{'t':'0'},{'family':'flat','exponent':'0'}):
            with self.assertRaises(ValueError):
                spectral.receive_packet({**spectral.fixture(),**updates})

    def test_laurent_covectors_transform_contravariantly(self):
        packet = {'coefficient':'Q','receiver':'two-torus-finite-isogeny-Laurent-forms',
                  'basis':[[2,1],[0,3]],
                  'terms':[{'exponent':[1,-3],'coefficients':[2,-6]}]}
        result = quotient.receive_packet(packet)
        self.assertEqual(result['cover_degree'],6)
        self.assertEqual(result['descended_form'],[{'exponent':[1,-1],'coefficients':['2','-2']}])
        self.assertEqual(result['exact_part_primitive'],[{'exponent':[1,-1],'coefficient':'2'}])
        self.assertTrue(result['global_primitive_exists'])
        packet['terms'].append({'exponent':[0,0],'coefficients':[2,3]})
        result = quotient.receive_packet(packet)
        self.assertTrue(result['closed'])
        self.assertFalse(result['global_primitive_exists'])
        self.assertEqual(result['residue_target'],['1/2','1'])
        with self.assertRaises(ValueError):
            quotient.receive_packet({**packet,'terms':[{'exponent':[1,0],'coefficients':[1,0]}]})

    def test_balanced_relations_are_exact_kernel_and_frames_keep_guards(self):
        rows = corner.relation_rows()
        # Explicit independent basis e01,e10,e00-e11 of kernel(trace pairing).
        basis = [[0,1,0,0],[0,0,1,0],[1,0,0,-1]]
        for row in basis:
            self.assertTrue(row in rows or [-x for x in row] in rows)
        self.assertTrue(all(row[0]+row[3]==0 for row in rows))
        shear = corner.receive_packet(corner.fixture())
        rotation = corner.receive_packet({**corner.fixture(),'frame':[['3/5','-4/5'],['4/5','3/5']]})
        self.assertFalse(shear['standard_metric_preserved'])
        self.assertTrue(rotation['standard_metric_preserved'])
        for result in (shear,rotation):
            self.assertTrue(result['frame_composition_preserved'])
            self.assertTrue(result['changed_coefficient_action_required'])
            self.assertFalse(result['same_object_product_on_pM_supplied'])
            self.assertFalse(result['associative_octonion_composition'])
        with self.assertRaises(ValueError):
            corner.receive_packet({**corner.fixture(),'frame':[[1,2],[2,4]]})
        copy = deepcopy(shear)
        copy['coefficient_balancing']['balanced_dimension'] = 99
        self.assertEqual(corner.receive_packet(corner.fixture())['coefficient_balancing']['balanced_dimension'],1)


if __name__ == '__main__':
    unittest.main(verbosity=2)
