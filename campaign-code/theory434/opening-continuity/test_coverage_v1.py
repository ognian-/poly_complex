#!/usr/bin/env python3
"""Synthetic consistency tests, never mathematical execution receipts."""
import copy
import importlib.util
import unittest
from pathlib import Path
from hashlib import sha256
ROOT=Path(__file__).resolve().parents[3]
s=importlib.util.spec_from_file_location('gate',Path(__file__).with_name('check_paper_coverage_v1.py'))
m=importlib.util.module_from_spec(s);s.loader.exec_module(m)

class CoverageTests(unittest.TestCase):
    def setUp(self):
        self.f={'facet_id':'x','commitment_id':'c','kind':'source-triage','question':'q','completion_test':'ct'}
        p=Path(__file__).relative_to(ROOT).as_posix(); raw=(ROOT/p).read_bytes()
        self.r=dict(facet_id='x',commitment_id='c',kind='source-triage',automatic_promotions=0,adjudicated_by='root',question_addressed='q',completion_test_addressed='ct',source_statement_location='synthetic only',source_hypotheses='synthetic',actual_receiver='synthetic',receiver_local_assessment='synthetic',reopening_conditions=['changed source'],next_action='synthetic',outcome='partial',atlas_disposition='unchanged',evidence=[dict(path=p,bytes=len(raw),sha256=sha256(raw).hexdigest())],broader_parent_closed=False,triage_disposition='bounded-nonmatch')
        self.successor=dict(pending_facet_ids=['x'],carried_commitment_ids=['c'])
    def runcheck(self,r=None,successor=None):return m.check({'facets':[self.f]},{'rows':[r or self.r]},successor or self.successor)
    def test_valid_pending(self):self.assertEqual(self.runcheck()['pending_facets'],1)
    def test_reject_empty(self):
        with self.assertRaises(ValueError):m.check({'facets':[self.f]},{'rows':[]},self.successor)
    def test_reject_duplicate(self):
        with self.assertRaises(ValueError):m.check({'facets':[self.f]},{'rows':[self.r,self.r]},self.successor)
    def test_reject_fake_triage_receiver_transfer(self):
        r=copy.deepcopy(self.r);r['kind']='receiver-transfer'
        with self.assertRaises(ValueError):self.runcheck(r)
    def test_reject_dropped_pending_child(self):
        with self.assertRaises(ValueError):self.runcheck(successor=dict(pending_facet_ids=['x'],carried_commitment_ids=[]))
    def test_reject_unregistered_receiver_followup(self):
        r=copy.deepcopy(self.r);r.update(triage_disposition='receiver-followup',registered_receiver_followup_ids=['absent'])
        with self.assertRaises(ValueError):self.runcheck(r)
    def test_reject_broad_parent_closure(self):
        r=copy.deepcopy(self.r);r['broader_parent_closed']=True
        with self.assertRaises(ValueError):self.runcheck(r)
    def test_reject_changed_source_evidence(self):
        r=copy.deepcopy(self.r);r['evidence'][0]['sha256']='0'*64
        with self.assertRaises(ValueError):self.runcheck(r)
if __name__=='__main__':unittest.main()
