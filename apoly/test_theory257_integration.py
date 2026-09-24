"""Manufactured live-wrapper/merge regressions, not mathematical evidence."""
from copy import deepcopy
import json
import unittest
from unittest.mock import patch

import test_theory257_interfaces as fixtures
from theory257_adjudication import ROOT
from theory257_merge import normalize, review_complete
from theory257_search import CampaignSearch


class CampaignBoundaryTests(unittest.TestCase):
    def setUp(self):
        self.fixture=fixtures.ReviewedInterfaceTests('test_record_is_searchable_but_never_an_operation')
        self.fixture.setUp()
        self.addCleanup(self.fixture.doCleanups)
        self.registry=self.fixture.registry()
        self.engine=CampaignSearch.__new__(CampaignSearch)
        self.engine.interfaces=self.registry
        self.engine._artifact_pins={}
        self.engine._campaign_pins=self.registry.source_versions()
        self.engine.adapters=lambda reviewed:self.engine.interfaces._adapters(
            allow_missing=True,limit=4,index_limit=128)
        self.state=self.fixture.state(self.registry)
        self.first=self.engine.run(self.state,round_id='integration-first')
        self.event={'id':'integration-probe','candidate_id':self.first['portfolio'][0]['id'],
                    'evidence':'manufactured receiver judgment','outcome':'missing-native-input',
                    'guard_updates':{'same-receiver':'unknown'}}

    def test_valid_feedback_retains_freeze_and_nonexecuting_scope(self):
        result=self.engine.feedback(self.first,self.event,round_id='integration-next')
        self.assertEqual(result['campaign_freeze_digest'],self.engine._round_digest(result))
        self.assertEqual(result['campaign_registry_digest'],self.registry.registry_digest)
        self.assertEqual(result['state']['events'],[self.event])
        self.assertEqual(result['state']['objects'],self.state['objects'])
        self.assertEqual(result['automatic_promotions'],0)

    def test_tampered_question_or_portfolio_is_rejected(self):
        for field in ('question','portfolio'):
            changed=deepcopy(self.first)
            if field=='question':changed['state']['question']='changed after freeze'
            else:changed['portfolio'][0]['move']={'kind':'changed after freeze'}
            with self.subTest(field=field),self.assertRaisesRegex(ValueError,'frozen campaign'):
                self.engine.feedback(changed,self.event)

    def test_feedback_rejects_reviewed_source_pin_update(self):
        event={**self.event,'source_version_updates':{'records.jsonl':'0'*64}}
        with self.assertRaisesRegex(ValueError,'source pin'):
            self.engine.feedback(self.first,event)

    def test_feedback_cannot_switch_registry_or_arm(self):
        with self.assertRaisesRegex(ValueError,'arm or budget'):
            self.engine.feedback(self.first,self.event,reviewed=False)
        changed=deepcopy(self.fixture.record)
        changed['operative_claim']='another reviewed disposition'
        self.engine.interfaces=self.fixture.registry(records=[changed])
        with self.assertRaisesRegex(ValueError,'registry changed'):
            self.engine.feedback(self.first,self.event)

    def test_registry_artifact_is_pinned_and_cannot_change_in_place(self):
        self.engine._artifact_pins={'manufactured-ledger.json':'1'*64}
        self.engine._campaign_pins['manufactured-ledger.json']='1'*64
        with self.assertRaisesRegex(ValueError,'campaign input'):
            self.engine.run(self.state)
        state=deepcopy(self.state)
        state['source_versions']['manufactured-ledger.json']='1'*64
        with patch('theory257_search.file_sha',return_value='2'*64):
            with self.assertRaisesRegex(ValueError,'artifact changed'):
                self.engine.run(state)


class MergeCompletionTests(unittest.TestCase):
    def row(self,**updates):
        return {'record_id':'fixture','operative_claim':'A native comparison remains unconstructed.',
                'evidence':['manufactured-proof.md'],'remaining_native_input':'same-object chain map',
                'automatic_promotions':0,**updates}

    def test_absent_or_false_completion_does_not_count(self):
        for updates in ({},{'review_complete':False},{'semantic_review_complete':False},
                        {'review_complete':True,'semantic_review_complete':False},
                        {'mathematical_claim_verified':True}):
            with self.subTest(updates=updates):
                self.assertFalse(review_complete(self.row(**updates),'unreviewed.jsonl'))

    def test_complete_review_of_open_obligation_is_accepted(self):
        row=self.row(review_complete=True,decision='reviewed-unresolved-native-contract')
        self.assertTrue(review_complete(row,'advisory.jsonl'))
        source={'record_id':'fixture','collection':'residual_signatures','stratum':'fixture',
                'source_address':{'path':'source.json','sha256':'0'*64},
                'source_locator':{'json_pointer':'/0'},'payload_sha256':'1'*64}
        result=normalize(source,[{'path':'advisory.jsonl','sha256':'2'*64,'row':row}])
        self.assertTrue(result['semantic_review_complete'])
        self.assertFalse(result['mathematical_claim_verified'])
        self.assertFalse(result['executable'])
        self.assertIn('same-object chain map',result['retained_debt'])
        row['review_complete']=False
        with self.assertRaisesRegex(ValueError,'incomplete source review'):
            normalize(source,[{'path':'advisory.jsonl','sha256':'2'*64,'row':row}])

    def test_role_review_and_evidenced_address_rejection_are_not_proofs(self):
        row=self.row(record_role_verified=True,mathematical_claim_verified=False)
        self.assertTrue(review_complete(row,'role.json'))
        for disposition in ('reviewed-role-rejection','rejected-address-binding'):
            rejected=self.row(record_role_verified=False,mathematical_claim_verified=False,
                              disposition=disposition,retained_debt=['repair exact address'])
            self.assertTrue(review_complete(rejected,'role.json'))
        self.assertFalse(review_complete(self.row(record_role_verified=False,
                         disposition='unresolved-role-schema'),'role.json'))

    def test_frozen_legacy_calibration_formats_remain_admissible(self):
        for path in ('theory257-main-calibration.jsonl','theory257-calibration-incidence.jsonl',
                     'theory257-calibration-observers.jsonl','theory257-observer-frame-v2.jsonl'):
            with self.subTest(path=path):
                rows=[json.loads(line) for line in (ROOT/path).read_text().splitlines()]
                self.assertTrue(all(review_complete(row,path) for row in rows))


if __name__=='__main__':unittest.main()
