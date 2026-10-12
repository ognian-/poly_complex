#!/usr/bin/env python3
"""Bounded genuine-original-checker tests; never run the repository ledger."""
from contextlib import redirect_stdout
from hashlib import sha256
import io
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

import research_commitments_cached_v1 as wrapper


def pin(path, name=None):
    raw = path.read_bytes()
    return dict(path=name or path.name, sha256=sha256(raw).hexdigest(), bytes=len(raw))


class CacheTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name) / 'repo'
        self.root.mkdir()
        self.file = self.root / 'evidence'
        self.file.write_bytes(b'actual evidence')
        self.ref = pin(self.file)
        self.module, _ = wrapper.load_checker()
        self.cache = wrapper.LocalEvidenceCache(self.module)

    def test_project_exact_equality_and_one_initial_hash(self):
        event = dict(schema='ResearchCommitmentEvent-v1', sequence=1,
                     automatic_promotions=0, event='register', commitment_id='one',
                     question='The full question', next_action='Probe next case',
                     completion_test='Full completion test', lines=['line'],
                     origin=[self.ref] * 100, status='pending', dependencies=[],
                     watch_lines=['line'], watch_inputs=['producer'])
        expected = self.module.project([event], self.root)
        with self.cache.installed():
            self.assertEqual(expected, self.module.project([event], self.root))
            self.assertEqual(expected, self.module.project([event], self.root))
            self.cache.finish()
        self.assertEqual(self.cache.stats['check_ref_calls'], 200)
        self.assertEqual(self.cache.stats['cache_hits'], 199)
        self.assertEqual(self.cache.stats['first_validations'], 1)
        self.assertEqual(self.cache.stats['finish_validations'], 1)
        self.assertEqual(self.cache.stats['first_local_bytes'] +
                         self.cache.stats['finish_local_bytes'], 2 * self.ref['bytes'])

    def main_fixture(self):
        register = dict(schema='ResearchCommitmentEvent-v1', sequence=1,
                        automatic_promotions=0, event='register', commitment_id='one',
                        question='Full question', next_action='Next probe',
                        completion_test='Full answer', lines=['line'], origin=[self.ref],
                        status='pending', dependencies=[], watch_lines=['line'],
                        watch_inputs=['producer'])
        attempt = dict(schema='ResearchCommitmentEvent-v1', sequence=2,
                       automatic_promotions=0, event='attempt', commitment_id='one',
                       scope_id='fixture', question_addressed='Full question',
                       outcome='partial', result='A bounded genuine attempt',
                       evidence=[self.ref] * 5, next_action='Keep the parent pending',
                       atlas_disposition=dict(status='unchanged', reason='Fixture only'),
                       revisit_triggers=['producer'],
                       changes=dict(lines=['line'], inputs=[], commitment_ids=[]))
        rows = [(json.dumps(e) + '\n').encode() for e in [register, attempt]]
        raw = b''.join(rows)
        ledger = self.root / 'ledger.jsonl'
        ledger.write_bytes(raw)
        def scope(count):
            prefix = b''.join(rows[:count])
            return dict(schema='ResearchCommitmentScope-v1', scope_id='fixture',
                        automatic_promotions=0, opening_event_count=count,
                        opening_prefix=dict(bytes=len(prefix), sha256=sha256(prefix).hexdigest()),
                        carried_commitment_ids=['one'], must_attempt_commitment_ids=['one'],
                        execution_batches=[dict(commitment_ids=['one'])],
                        primary_deliverable='searchable typed atlas')
        successor = self.root / 'successor.json'
        successor.write_text(json.dumps(scope(2)))
        current = scope(1)
        current['closure_evidence'] = {lane: [self.ref] for lane in
                                      ['prospective_search', 'source_mechanisms', 'atlas_publication']}
        current['closure_evidence']['successor_scope'] = [pin(successor)]
        current_path = self.root / 'scope.json'
        current_path.write_text(json.dumps(current))
        parent_path = self.root / 'parent.json'
        parent_path.write_text(json.dumps(dict(event_prefix=pin(ledger), frozen_baseline_pins=[])))
        manifest = self.root / 'discovery-frontier/manifest-v2.json'
        manifest.parent.mkdir()
        manifest.write_text(json.dumps(dict(parent_manifest=pin(parent_path), pins=[self.ref])))
        pointer = dict(frontier_manifest=pin(manifest, 'discovery-frontier/manifest-v2.json'),
                       scope=pin(current_path), commitment_scope=pin(current_path))
        (self.root / 'research-frontier-current.json').write_text(json.dumps(pointer))
        self.module.ROOT = self.root
        self.module.EVENTS = 'ledger.jsonl'
        return current_path

    def original_main_output(self, command):
        old = sys.argv
        output = io.StringIO()
        try:
            sys.argv = ['original-checker', command, '--scope', 'scope.json']
            with redirect_stdout(output):
                self.module.main()
            return output.getvalue()
        finally:
            sys.argv = old

    def test_original_validate_main_output_identical(self):
        self.main_fixture()
        expected = self.original_main_output('validate')
        actual = wrapper.buffered_main(self.module, ['validate', '--scope', 'scope.json'], self.cache)
        self.assertEqual(actual, expected)
        self.assertEqual(json.loads(actual)['status'], 'PASS')
        self.assertTrue(self.cache.finished)

    def test_original_closure_main_output_identical(self):
        self.main_fixture()
        expected = self.original_main_output('closure')
        actual = wrapper.buffered_main(self.module, ['closure', '--scope', 'scope.json'], self.cache)
        self.assertEqual(actual, expected)
        self.assertEqual(json.loads(actual)['pending'], ['one'])
        self.assertTrue(self.cache.finished)

    def test_original_closure_guard_still_rejects_undeclared_line(self):
        self.main_fixture()
        with self.assertRaisesRegex(ValueError, 'unrecorded changed lineage'):
            wrapper.buffered_main(self.module, ['closure', '--scope', 'scope.json',
                                                '--changed-line', 'undeclared'], self.cache)

    def test_first_use_bad_digest_rejected(self):
        with self.assertRaisesRegex(ValueError, 'changed evidence'):
            self.cache.check_ref(self.root, dict(self.ref, sha256='0' * 64))

    def test_cached_path_different_digest_rejected(self):
        self.cache.check_ref(self.root, self.ref)
        with self.assertRaisesRegex(ValueError, 'changed evidence'):
            self.cache.check_ref(self.root, dict(self.ref, sha256='0' * 64))
        self.assertEqual(self.cache.stats['cache_hits'], 0)

    def test_content_change_rejected(self):
        self.cache.check_ref(self.root, self.ref)
        self.file.write_bytes(b'changed evidence')
        with self.assertRaises(wrapper.EvidenceStabilityError):
            self.cache.check_ref(self.root, self.ref)

    def test_same_size_restored_mtime_rejected(self):
        before = self.file.stat()
        self.cache.check_ref(self.root, self.ref)
        self.file.write_bytes(b'x' * self.ref['bytes'])
        os.utime(self.file, ns=(before.st_atime_ns, before.st_mtime_ns))
        self.assertEqual(self.file.stat().st_mtime_ns, before.st_mtime_ns)
        self.assertNotEqual(self.file.stat().st_ctime_ns, before.st_ctime_ns)
        with self.assertRaises(wrapper.EvidenceStabilityError):
            self.cache.check_ref(self.root, self.ref)

    def test_atomic_replacement_same_bytes_rejected(self):
        self.cache.check_ref(self.root, self.ref)
        replacement = self.root / 'replacement'
        replacement.write_bytes(self.file.read_bytes())
        replacement.replace(self.file)
        with self.assertRaises(wrapper.EvidenceStabilityError):
            self.cache.check_ref(self.root, self.ref)

    def test_symlink_retarget_same_bytes_rejected(self):
        other = self.root / 'other'
        other.write_bytes(self.file.read_bytes())
        link = self.root / 'link'
        link.symlink_to(self.file.name)
        ref = dict(self.ref, path='link')
        self.cache.check_ref(self.root, ref)
        link.unlink()
        link.symlink_to(other.name)
        with self.assertRaises(wrapper.EvidenceStabilityError):
            self.cache.check_ref(self.root, ref)

    def test_missing_after_cache_rejected(self):
        self.cache.check_ref(self.root, self.ref)
        self.file.unlink()
        with self.assertRaisesRegex(ValueError, 'missing evidence'):
            self.cache.check_ref(self.root, self.ref)

    def test_change_during_first_upstream_validation_rejected(self):
        original = self.module.check_ref
        def check_then_change(root, ref):
            original(root, ref)
            self.file.write_bytes(b'mutated')
        self.module.check_ref = check_then_change
        cache = wrapper.LocalEvidenceCache(self.module)
        with self.assertRaisesRegex(wrapper.EvidenceStabilityError, 'during validation'):
            cache.check_ref(self.root, self.ref)

    def test_finish_rehashes_original_digest(self):
        calls = []
        original = self.module.check_ref
        def counted(root, ref):
            calls.append(dict(ref))
            original(root, ref)
        self.module.check_ref = counted
        cache = wrapper.LocalEvidenceCache(self.module)
        cache.check_ref(self.root, self.ref)
        cache.check_ref(self.root, self.ref)
        cache.finish()
        self.assertEqual(calls, [self.ref, self.ref])

    def test_change_after_last_use_withholds_original_pass_and_restores(self):
        original = self.module.check_ref
        def fake_main():
            self.module.check_ref(self.root, self.ref)
            print('{"status": "PASS"}')
            self.file.write_bytes(b'mutated after last use')
        self.module.main = fake_main
        visible = io.StringIO()
        with redirect_stdout(visible):
            with self.assertRaises(wrapper.EvidenceStabilityError):
                wrapper.buffered_main(self.module, ['closure'], self.cache)
        self.assertEqual(visible.getvalue(), '')
        self.assertIs(self.module.check_ref, original)
        self.assertFalse(self.cache.finished)

    def test_change_of_prior_entry_during_final_hash_detected(self):
        later = self.root / 'z'
        later.write_bytes(b'other evidence')
        later_ref = pin(later)
        original = self.module.check_ref
        calls = []
        def check_and_change_earlier(root, ref):
            original(root, ref)
            calls.append(ref['path'])
            if calls == ['evidence', 'z', 'evidence', 'z']:
                self.file.write_bytes(b'late mutation')
        self.module.check_ref = check_and_change_earlier
        cache = wrapper.LocalEvidenceCache(self.module)
        cache.check_ref(self.root, self.ref)
        cache.check_ref(self.root, later_ref)
        with self.assertRaisesRegex(wrapper.EvidenceStabilityError, 'final sweep'):
            cache.finish()

    def test_external_qualified_witness_and_registry_uncached(self):
        outside = dict(self.ref, path='../original-external-evidence')
        registry = self.root / self.module.EVIDENCE_ADDRESS_QUALIFICATIONS
        registry.parent.mkdir()
        data = dict(schema='ResearchEvidenceAddressQualifications-v1',
                    adjudicated_by='root', automatic_promotions=0,
                    entries=[dict(original_evidence_ref=outside,
                                  repository_witness=self.ref)])
        registry.write_text(json.dumps(data))
        with self.cache.installed():
            self.module.check_ref(self.root, outside)
            self.assertEqual(len(self.cache.entries), 0)
            data['entries'] = []
            registry.write_text(json.dumps(data))
            with self.assertRaisesRegex(ValueError, 'unqualified evidence'):
                self.module.check_ref(self.root, outside)

    def test_unqualified_external_ref_rejected(self):
        with self.assertRaisesRegex(ValueError, 'evidence outside repository'):
            self.cache.check_ref(self.root, dict(self.ref, path='../outside'))

    def test_commit_reference_delegated_each_time(self):
        def git(*args):
            return subprocess.check_output(['git', *args], cwd=self.root,
                                           stderr=subprocess.DEVNULL).decode().strip()
        git('init', '-q')
        git('add', 'evidence')
        git('-c', 'user.name=Fixture', '-c', 'user.email=fixture@example.invalid',
            'commit', '-qm', 'fixture')
        ref = dict(self.ref, commit=git('rev-parse', 'HEAD'))
        self.file.write_bytes(b'working file differs from committed evidence')
        self.cache.check_ref(self.root, ref)
        self.cache.check_ref(self.root, ref)
        self.cache.finish()
        self.assertEqual(len(self.cache.entries), 0)
        self.assertEqual(self.cache.stats['delegated_calls'], 2)

    def test_finished_cache_cannot_be_reused(self):
        self.cache.check_ref(self.root, self.ref)
        self.cache.finish()
        with self.assertRaises(wrapper.EvidenceStabilityError):
            self.cache.check_ref(self.root, self.ref)
        with self.assertRaises(wrapper.EvidenceStabilityError):
            self.cache.finish()


if __name__ == '__main__':
    unittest.main(verbosity=2)
