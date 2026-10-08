import unittest
from copy import deepcopy
from fractions import Fraction as F
import theory357_diffuse as d

class DiffuseGammaTests(unittest.TestCase):
    def test_actual_off_diagonal_operator_is_retained(self):
        r=d.receive_packet(d.fixture())['construction']
        self.assertEqual(r['A_a'],[['3/2','1/2'],['1/2','5/2']])
        self.assertEqual(r['gap_squared'],'2')
        self.assertFalse(r['multiplier_heat_identified_with_commutator_heat'])

    def test_endpoint_channel_is_diagonal_and_has_no_uniform_rate(self):
        p=d.fixture();p['a']='0'
        r=d.receive_packet(p)['construction']
        self.assertEqual(r['matrix_unit_actions'][1]['E_a'],[['0','0'],['0','0']])
        self.assertEqual(r['relative_decay'],'no positive uniform rate')

    def test_conditional_expectation_orthogonality(self):
        r=d.receive_packet(d.fixture())['construction']
        e=[[[F(x) for x in row] for row in a['E_a']] for a in r['matrix_unit_actions']]
        for i in range(4):
            for j in range(4):
                # Superoperator is selfadjoint for the actual matrix trace.
                self.assertEqual(e[j][i//2][i%2],e[i][j//2][j%2])

    def test_guard_casts_reject(self):
        for k,v in [('a',True),('x','0'),('u','-1'),('trace','Tr81/81'),
                    ('generator','Psi(A_a)'),('domain','all bounded functions'),
                    ('automatic_promotions',True),('a','1.0')]:
            p=deepcopy(d.fixture());p[k]=v
            with self.assertRaises((ValueError,TypeError)):d.receive_packet(p)
