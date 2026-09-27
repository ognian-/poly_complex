import json
import unittest
from types import SimpleNamespace
from theory257_adjudication import ROOT
from theory284_search import source_role as old
from theory284_search_v2 import source_role


class PinGateTests(unittest.TestCase):
    def setUp(self):
        self.record = SimpleNamespace(id='r', label_tokens=frozenset(),
            feature_tokens=frozenset(['pole']),route_tokens=frozenset(),
            guard_tokens=frozenset(),status='scoped',pointer={'payload_digest':'a'*64,'source_digest':'b'*64})
        self.role = {'name':'producer','positive_tokens':['pole']}
        self.question = {'id':'q','receiver':'R'}
        self.review = {'record_id':'r','role':'producer','question':'q','receiver':'R',
            'payload_digest':'a'*64,'source_digest':'b'*64,'reviewer':'external human fixture',
            'source_anchor':'proof:1','guards':['fixture only'],'classification':'reviewed-partial-producer'}

    def test_original_failure_and_new_rejection(self):
        self.record.pointer = {'unrelated':'nonempty'}
        del self.review['payload_digest']; del self.review['source_digest']
        self.assertTrue(old(self.record,self.role,self.question,self.review)['source_role_supported'])
        self.assertFalse(source_role(self.record,self.role,self.question,self.review)['source_role_supported'])

    def test_pins_are_mandatory_and_literal(self):
        for key in ('payload_digest','source_digest'):
            for value in (None,'',True,0,'payload','A'*64,'a'*63,[],{}):
                with self.subTest(key=key,value=value):
                    original=self.record.pointer[key]; self.record.pointer[key]=value
                    self.review[key]=value
                    self.assertFalse(source_role(self.record,self.role,self.question,self.review)['source_role_supported'])
                    self.record.pointer[key]=original; self.review[key]=original

    def test_good_attestation_is_not_binding(self):
        out=source_role(self.record,self.role,self.question,self.review)
        self.assertTrue(out['source_role_supported']); self.assertFalse(out['native_binding'])
        self.assertEqual(out['automatic_promotions'],0)

    def test_malformed_review_rejected(self):
        for value in ([],True,'text',0):
            self.assertFalse(source_role(self.record,self.role,self.question,value)['source_role_supported'])


if __name__ == '__main__': unittest.main()
