from copy import deepcopy
import unittest
from theory257_adjudication import selected
from theory257_canonical_declarations import CanonicalDeclarations

class CanonicalDeclarationTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.k=CanonicalDeclarations()
        cls.rows=[r for r in selected() if r['stratum']=='canonical-base' and r['collection'] in ('nodes','edges','grammar')]

    def test_all_actual_declarations_keep_realization_debt(self):
        out=[self.k.adjudicate(r) for r in self.rows]
        self.assertEqual(len(out),719)
        self.assertTrue(all(r['review_complete'] and r['retained_debt'] for r in out))
        self.assertFalse(any(r['mathematical_claim_verified'] for r in out))
        self.assertTrue(any(r['retained_claim'].get('production_contact',{}).get('matching_source_slots') for r in out))
        self.assertTrue(all(not r['retained_claim'].get('production_contact',{}).get('binding_verified',False) for r in out))
        for r in out:
            contact=r['retained_claim'].get('production_contact')
            if contact:
                self.assertEqual(contact['uninstantiated_slots'],
                                 [{'slot':i,'sort':s} for i,s in enumerate(contact['ordered_coinputs'])])

    def test_payload_and_receiver_mutation_rejected(self):
        for original in self.rows[:5]:
            r=deepcopy(original);r['payload']['carrier']='manufactured different receiver'
            with self.assertRaises(ValueError):self.k.adjudicate(r)
