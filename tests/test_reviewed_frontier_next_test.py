"""Current next-test corrections preserve exact admitted historical records."""
import copy
from hashlib import sha256
import json
from pathlib import Path
import tempfile
import unittest

from reviewed_frontier_qualified import QualifiedReviewedFrontier, canonical


class QualifiedNextTestTests(unittest.TestCase):
    def setUp(self):
        self.directory = tempfile.TemporaryDirectory()
        self.addCleanup(self.directory.cleanup)
        self.root = Path(self.directory.name)
        self.record = dict(
            id='historical-observer', statement='Historical scoped result',
            guards=['Fixed original receiver'], parents=['original-observer'],
            next_exact_test='Prove the original truncation TV bound',
            remaining_operand='Original native arithmetic remains',
            record_kind='scoped-result', status='ADMITTED-SCOPED-WITH-GUARDS',
            original_completion_tests_pending=True, evidence=[],
            automatic_promotions=0, semantic_executable=False,
            full_parent_closed=False, native_ports=0)

    def write(self, name, value):
        raw = canonical(value)
        (self.root / name).write_bytes(raw)
        return dict(path=name, bytes=len(raw), sha256=sha256(raw).hexdigest())

    def owner(self, extra):
        records = self.write('records.json', dict(
            schema='ReviewedFrontierRecords-v1', records=[self.record]))
        admission = self.write('admission.json', dict(
            schema='ReviewedFrontierAdmission-v1', adjudicated_by='root',
            status='ADMITTED-SCOPED-WITH-GUARDS', automatic_promotions=0,
            decisions=[dict(id=self.record['id'],
                            record_sha256=sha256(canonical(self.record)).hexdigest())]))
        manifest = self.write('manifest.json', dict(
            schema='ReviewedFrontierManifest-v1', automatic_promotions=0,
            libraries=[dict(records=records, admission=admission)]))
        qualification = dict(
            record_id=self.record['id'],
            historical_record_sha256=sha256(canonical(self.record)).hexdigest(),
            current_statement='Original truncation TV bound is a completed input',
            current_guards=['Fixed original receiver'], evidence=[],
            native_execution=False, automatic_promotions=0, **extra)
        qualifications = self.write('qualifications.json', dict(
            schema='ReviewedRecordReceiverQualifications-v1',
            adjudicated_by='root', root_adjudicated=True,
            automatic_promotions=0, qualifications=[qualification]))
        owner = QualifiedReviewedFrontier(dict(reviewed_frontier=dict(
            automatic_promotions=0, native_execution=False,
            entrypoint='apoly/reviewed_frontier_qualified.py', manifest=manifest,
            current_receiver_qualifications=qualifications,
            required_qualification_record_ids=[self.record['id']])), root=self.root)
        self.addCleanup(owner.close)
        return owner

    def test_query_projects_explicit_next_test_without_rewriting_history(self):
        original = copy.deepcopy(self.record)
        before = canonical(original)
        current = 'Construct the effective selected-law normalizer'
        owner = self.owner(dict(current_next_exact_test=current))
        view = owner.query(self.record['id'])['matches'][0]['record']
        self.assertEqual(view['next_exact_test'], current)
        self.assertEqual(view['historical_next_exact_test'], original['next_exact_test'])
        self.assertEqual(view['current_receiver_qualification']['current_next_exact_test'], current)
        for key in ('status', 'original_completion_tests_pending', 'automatic_promotions',
                    'semantic_executable', 'full_parent_closed', 'native_ports'):
            self.assertEqual(view[key], original[key])
        view['next_exact_test'] = 'Caller mutation'
        self.assertEqual(owner.query(self.record['id'])['matches'][0]['record']['next_exact_test'], current)
        self.assertEqual(canonical(owner._records[0]), before)
        self.assertEqual(json.loads((self.root / 'records.json').read_bytes())['records'][0], original)

    def test_qualification_without_next_test_keeps_historical_fallback(self):
        owner = self.owner({})
        view = owner.query(self.record['id'])['matches'][0]['record']
        self.assertEqual(view['next_exact_test'], self.record['next_exact_test'])
        self.assertNotIn('historical_next_exact_test', view)

    def test_current_residual_takes_priority_without_rewriting_retained_residual(self):
        retained = 'Prove the original TV theorem; construct native arithmetic'
        current = 'Construct effective normalization and native arithmetic'
        owner = self.owner(dict(retained_residual=retained,
                                current_remaining_operand=current))
        view = owner.query(self.record['id'])['matches'][0]['record']
        self.assertEqual(view['remaining_operand'], current)
        self.assertEqual(view['historical_remaining_operand'], self.record['remaining_operand'])
        self.assertEqual(view['current_receiver_qualification']['retained_residual'], retained)
        self.assertEqual(owner._qualifications[self.record['id']]['retained_residual'], retained)
        self.assertEqual(owner._records[0], self.record)
        self.assertTrue(view['original_completion_tests_pending'])
        self.assertFalse(view['full_parent_closed'])

    def test_current_residual_can_be_supplied_without_legacy_retained_field(self):
        current = 'Construct effective normalization'
        owner = self.owner(dict(current_remaining_operand=current))
        view = owner.query(self.record['id'])['matches'][0]['record']
        self.assertEqual(view['remaining_operand'], current)
        self.assertEqual(view['historical_remaining_operand'], self.record['remaining_operand'])
        self.assertNotIn('retained_residual', view['current_receiver_qualification'])

    def test_legacy_retained_residual_fallback_stays_effective(self):
        retained = 'Retained qualified obligation'
        owner = self.owner(dict(retained_residual=retained))
        view = owner.query(self.record['id'])['matches'][0]['record']
        self.assertEqual(view['remaining_operand'], retained)
        self.assertEqual(view['historical_remaining_operand'], self.record['remaining_operand'])

    def test_invalid_current_residual_does_not_fall_back_to_legacy_field(self):
        for value in ('', ' \n ', None, False, 7, [], {}):
            with self.subTest(value=value):
                with self.assertRaisesRegex(ValueError, 'Invalid current remaining operand qualification'):
                    self.owner(dict(retained_residual='Valid legacy residual',
                                    current_remaining_operand=value))

    def test_invalid_explicit_next_test_rejects_at_initialization(self):
        for value in ('', ' \n ', None, False, 7, [], {}):
            with self.subTest(value=value):
                with self.assertRaisesRegex(ValueError, 'Invalid current next exact test qualification'):
                    self.owner(dict(current_next_exact_test=value))


if __name__ == '__main__':
    unittest.main()
