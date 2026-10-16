"""Small integration fixtures; writes only disposable children of this packet."""
from copy import deepcopy
from hashlib import sha256
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch
import campaign_ledger_adapter_v1 as adapter

L = adapter.transport

def event(n, kind='change'):
    return dict(schema='ResearchCommitmentEvent-v1', sequence=n, event=kind,
                automatic_promotions=0, full_parent_closed=False)


class AdapterTests(unittest.TestCase):
    def setUp(self):
        self.tmp = TemporaryDirectory(prefix='fixture-', dir=adapter.HERE)
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)
        (self.root/'.git').mkdir()
        (self.root/'discovery-frontier').mkdir()
        self.raw = b''.join(L.encode(event(n)) for n in (1, 2))
        (self.root/L.LEGACY).write_bytes(self.raw)
        rollover = L.prepare_rollover(self.root)
        with L.root_lock(self.root) as lock:
            L.install(rollover, lock)
        self.handle = adapter.CampaignLedger(self.root)

    def install_opening(self):
        result = self.handle.stage_opening([event(3)])
        with L.root_lock(self.root) as lock:
            self.handle.install_staged({'scope.json': L.encode(result)}, lock)
        return result

    def publication(self):
        codec = adapter.compact_adapter.load_codec()
        rows = L.encode(dict(rows=[dict(commitment_id='a')]))
        rowref = dict(L.pin_bytes('rows.json', rows), json_pointer='/rows/0')
        full = dict(event(3, 'attempt'), commitment_id='a', outcome='partial',
                    adjudicated_by='root', evidence=[rowref],
                    next_action='supply original interface', revisit_triggers=['changed-input'])
        proposal = L.encode(dict(original_prefix=self.handle.ledger_prefix(), events=[full]))
        ref = L.pin_bytes('proposal.json', proposal)
        artifacts = {'rows.json': rows, 'proposal.json': proposal}
        encoded = [codec.compact_event(full, 0, ref)]
        return artifacts, ref, encoded

    def test_opening_capture_and_unchanged_legacy(self):
        before = self.handle.ledger_prefix()
        opened = self.install_opening()
        current = adapter.CampaignLedger(self.root)
        capture = dict(pre_opening_ledger_prefix=before, ledger_prefix=opened['opening_prefix'],
                       ledger_events=3, opening_ledger_suffix_events=1,
                       opening_ledger_suffix_sha256=opened['opening_ledger_suffix_sha256'])
        self.assertEqual(current.verify_opening_capture(capture, opened)['events'], 1)
        self.assertEqual((self.root/L.LEGACY).read_bytes(), self.raw)
        current.finish()

    def test_old_physical_capture_is_confined_to_legacy(self):
        ref = dict(L.pin_bytes(L.LEGACY, self.raw), events=2)
        self.assertEqual(self.handle.verify_prefix(ref, 2),
                         {k: ref[k] for k in ('bytes', 'sha256')})
        for mutation in [dict(ref, path='other.jsonl'), dict(ref, events=True),
                         dict(ref, address_type=L.ADDRESS), dict(ref, bytes=len(self.raw)+1)]:
            with self.assertRaises(ValueError):
                self.handle.verify_prefix(mutation, 2)
        self.install_opening()
        current = adapter.CampaignLedger(self.root)
        logical = current.ledger_prefix()
        with self.assertRaises(ValueError):
            current.verify_prefix({k: logical[k] for k in ('bytes', 'sha256')}, 3)

    def test_no_logical_pin_is_stripped(self):
        ref = self.handle.ledger_prefix()
        self.assertEqual(self.handle.verify_prefix(ref, 2), ref)
        with self.assertRaises(ValueError):
            self.handle.verify_prefix(dict(ref, path=L.LEGACY), 2)

    def test_stage_once_and_reject_sequence_or_authority(self):
        for bad in [event(4), dict(event(3), automatic_promotions=True),
                    dict(event(3), full_parent_closed=True)]:
            h = adapter.CampaignLedger(self.root)
            with self.assertRaises(ValueError):
                h.stage_opening([bad])
        self.handle.stage_opening([event(3)])
        with self.assertRaises(ValueError):
            self.handle.stage_opening([event(4)])

    def test_publication_exact_expansion_and_installed_closure(self):
        opening = self.handle.ledger_prefix()
        artifacts, ref, encoded = self.publication()
        result = self.handle.stage_compact_publication(ref, encoded, artifacts.__getitem__)
        successor = dict(opening_event_count=result['closing_events'],
                         opening_prefix=result['successor_opening_prefix'])
        self.assertTrue(self.handle.verify_finalized(successor, result, staged=True))
        with L.root_lock(self.root) as lock:
            self.handle.install_staged(artifacts, lock)
        installed = adapter.CampaignLedger(self.root)
        checked = installed.verify_installed_compact_suffix(opening, 2, ref)
        self.assertEqual(checked['events'], 1)
        self.assertTrue(checked['full_expansion_equal'])
        self.assertTrue(installed.verify_finalized(successor, result))
        self.assertEqual((self.root/L.LEGACY).read_bytes(), self.raw)

    def test_compact_wrong_parent_is_rejected_before_staging(self):
        artifacts, ref, encoded = self.publication()
        changed = deepcopy(encoded)
        changed[0]['commitment_id'] = 'other'
        with self.assertRaises(ValueError):
            self.handle.stage_compact_publication(ref, changed, artifacts.__getitem__)
        self.assertIsNone(self.handle.plan)

    def test_encoding_opening_does_not_accept_physical_cast(self):
        prefix = self.handle.ledger_prefix()
        scope = dict(opening_prefix=prefix, opening_event_count=2)
        self.assertTrue(self.handle.verify_encoding_opening(dict(opening_prefix=prefix), scope))
        with self.assertRaises(ValueError):
            self.handle.verify_encoding_opening(dict(opening_prefix=L.pin_bytes(L.LEGACY, self.raw)), scope)

    def test_artifacts_prechecked_and_transport_paths_forbidden(self):
        self.handle.stage_opening([event(3)])
        (self.root/'conflict.json').write_bytes(b'old\n')
        with L.root_lock(self.root) as lock:
            with self.assertRaises(ValueError):
                self.handle.install_staged({'new.json': b'new\n', 'conflict.json': b'bad\n'}, lock)
            self.assertFalse((self.root/'new.json').exists())
            for path in [L.LEGACY, L.ALIAS, L.DIRECTORY+'/fake.json']:
                with self.assertRaises(ValueError):
                    self.handle.install_staged({path: b'bad\n'}, lock)
        self.assertEqual(adapter.CampaignLedger(self.root).event_count, 2)

    def test_install_requires_live_shared_lock_and_is_repeatable(self):
        self.handle.stage_opening([event(3)])
        with self.assertRaises(ValueError):
            self.handle.install_staged({}, None)
        with L.root_lock(self.root) as lock:
            self.assertEqual(self.handle.install_staged({}, lock)['status'], 'INSTALLED')
            self.assertEqual(self.handle.install_staged({}, lock)['status'], 'ALREADY-INSTALLED')
        with self.assertRaises(ValueError):
            self.handle.install_staged({}, lock)

    def test_alias_race_invalidates_invocation(self):
        old = adapter.CampaignLedger(self.root)
        self.install_opening()
        with self.assertRaises(ValueError):
            old.finish()

    def test_wrong_finalized_count_or_manifest_rejected(self):
        result = self.handle.stage_opening([event(3)])
        successor = dict(opening_prefix=result['opening_prefix'], opening_event_count=3)
        with self.assertRaises(ValueError):
            self.handle.verify_finalized(successor, dict(closing_events=2), staged=True)
        successor['opening_prefix'] = self.handle.ledger_prefix()
        with self.assertRaises(ValueError):
            self.handle.verify_finalized(successor, dict(closing_events=3), staged=True)

    def test_legacy_preview_cannot_write_or_stage(self):
        (self.root/L.ALIAS).unlink()
        preview = adapter.CampaignLedger.preview_legacy(self.root)
        self.assertEqual(preview.event_count, 2)
        preview.finish()
        with self.assertRaises(ValueError):
            preview.stage_opening([event(3)])
        self.assertFalse((self.root/L.ALIAS).exists())

    def test_source_prefix_contract_and_root_growth_admission(self):
        old = dict(source_actions=[dict(id=0, exact='literal')], additional_source_followups=[dict(id='old')])
        new = deepcopy(old)
        self.assertEqual(adapter.source_growth_contract(old, new, None, {}, {}, [], []), [])
        new['source_actions'][0]['exact'] = 'rewritten'
        with self.assertRaises(ValueError):
            adapter.source_growth_contract(old, new, None, {}, {}, [], [])
        new = deepcopy(old);new['additional_source_followups'].append(dict(id='new'))
        with self.assertRaises(ValueError):
            adapter.source_growth_contract(old, new, None, {}, {}, [], [])
        accepted = dict(id='new', record_id='r', successor_test_id='t',
                        evidence=[dict(path='e.json', bytes=3, sha256='0'*64)])
        admission = dict(root_adjudicated=True, adjudicated_by='root', automatic_promotions=0,
                         old_sources={'path':'old'}, new_sources={'path':'new'}, accepted=[accepted])
        tests = [dict(id='t', consumes_record_ids=['r'])]
        self.assertEqual(adapter.source_growth_contract(old,new,admission,{'path':'old'},{'path':'new'},['r'],tests), [accepted])
        new['additional_source_followups'][0]['changed'] = True
        with self.assertRaises(ValueError):
            adapter.source_growth_contract(old,new,admission,{'path':'old'},{'path':'new'},['r'],tests)


if __name__ == '__main__':
    unittest.main(verbosity=2)
