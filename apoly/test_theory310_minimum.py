import json,unittest
from theory257_adjudication import ROOT
from theory310_minimum import certificate
class Minimum(unittest.TestCase):
    def setUp(self):
        self.packet=json.loads((ROOT/'theory310-residual.json').read_text())
        self.value={'coefficient':'Z','receiver':'actual-octic-nonframe-minimum-six','parity_hex':self.packet['minimum_six']['full_parity_hex']}
    def test_orbit(self):
        self.assertEqual(len(self.packet['minimum_six']['orbit']),12)
        for row in self.packet['minimum_six']['orbit']:
            self.assertEqual(certificate({**self.value,'parity_hex':row['full_parity_hex']})['minimum'],6)
    def test_guards(self):
        for field,value in [('coefficient','R'),('receiver','abstract-lattice'),('parity_hex','0x0'),('parity_hex',True)]:
            with self.assertRaises(ValueError):certificate({**self.value,field:value})
    def test_exact_witness(self):
        from fractions import Fraction
        from theory304_lattice import unpack_matrix
        p=json.loads((ROOT/'theory305-integral.json').read_text());Q=unpack_matrix(p['reduced_gram'])
        for row in self.packet['minimum_six']['orbit']:
            v=row['twice_half_vector'];support=[i for i,a in enumerate(v) if a]
            self.assertEqual(-sum(Fraction(v[i]*Q[i][j]*v[j],4) for i in support for j in support),6)
            self.assertFalse(any(v[127:]))
    def test_incomplete_not_used(self):
        self.assertFalse(self.packet['incomplete_control']['minimum_claim'])
        self.assertTrue(self.packet['minimum_six']['exact_enumeration']['complete'])
    def test_fresh_dependency_after_warm_call(self):
        from unittest.mock import patch
        certificate(self.value)
        with patch('theory310_minimum.file_sha',return_value='changed'):
            with self.assertRaises(ValueError):certificate(self.value)
    def test_changed_packet_rejected(self):
        from unittest.mock import patch
        from pathlib import Path
        certificate(self.value)
        with patch.object(Path,'read_bytes',return_value=b'{}'):
            with self.assertRaises(ValueError):certificate(self.value)
