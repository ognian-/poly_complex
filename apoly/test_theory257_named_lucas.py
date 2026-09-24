from copy import deepcopy
import json
import unittest
from pathlib import Path
from theory193_recursive_lucas import recursive_verify
from theory257_named_lucas import verify_named

ROOT=Path(__file__).resolve().parents[1]


class NamedLucasTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        source=json.loads((ROOT/'theory192-lucas-n-plus-one-certificates.json').read_text())
        cls.packets={p['N']:p for p in source['odd_prime_clients'] if p['N'] in [3,17]}

    def test_actual_packet_family(self):
        self.assertTrue(verify_named(17,self.packets)['accepted'])
        self.assertTrue(verify_named(3,self.packets)['accepted'])
        self.assertTrue(verify_named(2,{})['accepted'])

    def test_historical_key_substitution(self):
        spoof={9:self.packets[3]}
        self.assertTrue(recursive_verify(9,spoof))
        result=verify_named(9,spoof)
        self.assertFalse(result['accepted'])
        self.assertEqual(result['reason'],'root-packet-identity-mismatch')

    def test_missing_child(self):
        self.assertEqual(verify_named(17,{17:self.packets[17]})['reason'],'missing-factor-certificate')

    def test_incomplete_factors(self):
        p=deepcopy(self.packets);p[17]['factorization_N_plus_1']=p[17]['factorization_N_plus_1'][:1]
        self.assertFalse(verify_named(17,p)['accepted'])

    def test_noninteger_fields(self):
        p=deepcopy(self.packets);p[17]['N']=17.0
        self.assertFalse(verify_named(17,p)['accepted'])
        self.assertFalse(verify_named(True,{})['accepted'])

    def test_no_trusted_external_cache(self):
        with self.assertRaises(TypeError):verify_named(9,{},cache={9:True})

    def test_budget_is_not_impossibility(self):
        self.assertEqual(verify_named(17,self.packets,node_budget=1)['reason'],'budget-stop')


if __name__=='__main__':unittest.main()
