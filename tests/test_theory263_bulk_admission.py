import unittest
from unittest.mock import patch
from theory263_bulk_admission import assign, decision_contract, supplements

def decision(**kw):
    return {'decision':'supported-source-role','argument':'scoped native declaration',
      'retained_debt':['no actual input supplied'],'relation_role':'source-role',**kw}

class AdmissionTest(unittest.TestCase):
    def setUp(self):
        self.cfg={'family_decisions':[decision(kernel_ids=['k'])],
          'explicit_decisions':[decision(record_ids=['b','c'])]}
    def test_complete(self):
        self.assertEqual(set(assign(self.cfg,{'a':{'kernel_id':'k'}},{'b'},{'c'},{'a','b','c'})),{'a','b','c'})
    def test_missing_family(self):
        self.cfg['family_decisions']=[]
        with self.assertRaises(ValueError):assign(self.cfg,{'a':{'kernel_id':'k'}},{'b'},{'c'},{'a','b','c'})
    def test_missing_observer(self):
        self.cfg['explicit_decisions']=[decision(record_ids=['b'])]
        with self.assertRaises(ValueError):assign(self.cfg,{'a':{'kernel_id':'k'}},{'b'},{'c'},{'a','b','c'})
    def test_duplicate_explicit(self):
        self.cfg['explicit_decisions'].append(decision(record_ids=['b']))
        with self.assertRaises(ValueError):assign(self.cfg,{'a':{'kernel_id':'k'}},{'b'},{'c'},{'a','b','c'})
    def test_authority_rejected(self):
        for key in ('mathematical_claim_verified','executable'):
            with self.assertRaises(ValueError):decision_contract(decision(**{key:True}))
    def test_automatic_promotion_rejected(self):
        with self.assertRaises(ValueError):decision_contract(decision(automatic_promotions=1))
    def test_withheld_is_distinct(self):
        d=decision(decision='withheld');decision_contract(d)
        self.assertEqual(d['decision'],'withheld')
    def test_supplement_payload_tamper(self):
        row={'record_id':'b','payload_sha256':'h','selected_payload':{'x':2},
          'automatic_promotions':0,'mathematical_claim_verified':False}
        with patch('theory263_bulk_admission.read_json',return_value={'records':[row]}):
            with self.assertRaisesRegex(ValueError,'payload changed'):
                supplements({'b':{'payload_sha256':'h','payload':{'x':1}}},{'b'})
    def test_supplement_nested_pin_checked(self):
        with patch('theory263_bulk_admission.read_json',return_value={'source_pins':{'missing':'sha'},'records':[]}), \
             patch('theory263_bulk_admission.verify_pins',side_effect=ValueError('changed pin')):
            with self.assertRaisesRegex(ValueError,'changed pin'):supplements({},set())

if __name__=='__main__':unittest.main()
