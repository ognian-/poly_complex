#!/usr/bin/env python3
"""Bounded transport and canonical-predicate regression controls; temp roots only."""
from copy import deepcopy
from hashlib import sha256
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch
import json
import sys
import unittest

import segmented_ledger_v1 as ledger
import research_commitments_segmented_v1 as checker
import compact_segment_suffix_v1 as compact_adapter


def raw_events(events):
    return b''.join(ledger.encode(e) for e in events)


def register(sequence, cid):
    return dict(schema='ResearchCommitmentEvent-v1', sequence=sequence, event='register',
                automatic_promotions=0, commitment_id=cid, question='question '+cid,
                next_action='attempt '+cid, completion_test='test '+cid, lines=['line'],
                origin=[dict(path='proof.json', bytes=3, sha256=sha256(b'{}\n').hexdigest())],
                status='pending', dependencies=[], watch_lines=['line'], watch_inputs=['input'])


def attempt(sequence, cid):
    return dict(schema='ResearchCommitmentEvent-v1', sequence=sequence, event='attempt',
                automatic_promotions=0, commitment_id=cid, question_addressed='question '+cid,
                scope_id='campaign', outcome='partial', result='bounded pass',
                evidence=[dict(path='proof.json', bytes=3, sha256=sha256(b'{}\n').hexdigest())],
                next_action='continue', atlas_disposition=dict(status='unchanged', reason='bounded'),
                revisit_triggers=['input'], changes=dict(lines=[], inputs=[], commitment_ids=[]))


def scope(events, prefix):
    return dict(schema='ResearchCommitmentScope-v1', scope_id='campaign', automatic_promotions=0,
                opening_event_count=events, opening_prefix=prefix,
                carried_commitment_ids=['a', 'b'], must_attempt_commitment_ids=['a', 'b'],
                execution_batches=[dict(commitment_ids=['a', 'b'])], primary_deliverable='searchable typed atlas')


class LedgerTests(unittest.TestCase):
    def setUp(self):
        self.temp = TemporaryDirectory()
        self.root = Path(self.temp.name)
        (self.root/'.git').mkdir()
        (self.root/'discovery-frontier').mkdir()
        (self.root/'proof.json').write_bytes(b'{}\n')
        self.events = [register(1, 'a'), register(2, 'b'), attempt(3, 'a'), attempt(4, 'b')]
        self.initial = raw_events(self.events[:2])
        (self.root/ledger.LEGACY).write_bytes(self.initial)
        self.rollover = ledger.prepare_rollover(self.root)
        with ledger.root_lock(self.root) as lock:
            ledger.install(self.rollover, lock)
        self.original = ledger.LedgerSnapshot(self.root)
        self.plan = ledger.prepare_append(self.original, raw_events(self.events[2:]))
        with ledger.root_lock(self.root) as lock:
            ledger.install(self.plan, lock)
        self.snapshot = ledger.LedgerSnapshot(self.root)

    def tearDown(self):
        self.temp.cleanup()

    def rewritten(self, manifest):
        raw = ledger.encode(manifest)
        ref = ledger.pin_bytes(self.snapshot.manifest_ref['path'], raw)
        return ledger.LedgerSnapshot(self.root, ref, overlay={ref['path']:raw})

    def test_exact_bytes_events_projection_and_boundaries(self):
        canonical, _, _ = checker.load_canonical()
        self.assertEqual(b''.join(self.snapshot.iter_records()), raw_events(self.events))
        self.assertEqual(list(self.snapshot.iter_events()), self.events)
        self.assertEqual(canonical.project(list(self.snapshot.iter_events())), canonical.project(self.events))
        for count in (1, 2, 3, 4):
            prefix = self.snapshot.prefix(count)
            expected = raw_events(self.events[:count])
            self.assertEqual((prefix['bytes'],prefix['sha256']), (len(expected),sha256(expected).hexdigest()))
            self.snapshot.verify_prefix(prefix, count)
        self.snapshot.verify_prefix({k:self.original.prefix(1)[k] for k in ('bytes','sha256')},1)
        self.snapshot.verify_prefix(self.original.prefix(2),2)
        self.assertEqual((self.root/ledger.LEGACY).read_bytes(), self.initial)

    def test_missing_segment(self):
        (self.root/self.snapshot.manifest['segments'][1]['path']).unlink()
        with self.assertRaises((ValueError,OSError)): ledger.LedgerSnapshot(self.root)

    def test_missing_reordered_duplicated_segment_entries(self):
        for mutation in ('missing','reorder','duplicate'):
            with self.subTest(mutation=mutation):
                m=deepcopy(self.snapshot.manifest)
                if mutation=='missing': m['segments'].pop()
                if mutation=='reorder': m['segments'].reverse()
                if mutation=='duplicate': m['segments'].append(m['segments'][1])
                with self.assertRaises(ValueError): self.rewritten(m)

    def test_wrong_length_digest_and_offset(self):
        for field,value in [('bytes',10),('sha256','0'*64),('global_byte_start',9),('events',9)]:
            with self.subTest(field=field):
                m=deepcopy(self.snapshot.manifest);m['segments'][1][field]=value
                with self.assertRaises(ValueError):self.rewritten(m)

    def test_sequence_gap_duplicate_bool(self):
        for seq in (4,6,True):
            with self.subTest(sequence=seq):
                events=deepcopy(self.events[2:]);events[0]['sequence']=seq
                with self.assertRaises(ValueError):ledger.prepare_append(self.snapshot,raw_events(events))

    def test_append_authority_guards(self):
        for event in (dict(sequence=5),dict(sequence=5,automatic_promotions=True),
                      dict(sequence=5,automatic_promotions=1),
                      dict(sequence=5,automatic_promotions=0,full_parent_closed=True)):
            with self.subTest(event=event):
                with self.assertRaises(ValueError):ledger.prepare_append(self.snapshot,ledger.encode(event))

    def test_truncated_final_newline(self):
        with self.assertRaises(ValueError):ledger.prepare_append(self.snapshot,ledger.encode(dict(sequence=5,automatic_promotions=0))[:-1])

    def test_changed_legacy_prefix(self):
        (self.root/ledger.LEGACY).write_bytes(self.initial.replace(b'question',b'Question'))
        with self.assertRaises(ValueError):ledger.LedgerSnapshot(self.root)

    def test_ambiguous_address(self):
        for ref in (dict(self.snapshot.prefix(),path=ledger.LEGACY),
                    {k:self.snapshot.prefix()[k] for k in ('bytes','sha256')},
                    dict(self.snapshot.prefix(),address_type='physical-prefix')):
            with self.subTest(ref=ref):
                with self.assertRaises(ValueError):self.snapshot.verify_prefix(ref,4)

    def test_symlink_escape(self):
        path=self.root/self.snapshot.manifest['segments'][1]['path']
        raw=path.read_bytes();path.unlink()
        with TemporaryDirectory() as directory:
            outside=Path(directory)/'events';outside.write_bytes(raw);path.symlink_to(outside)
            with self.assertRaises(ValueError):ledger.LedgerSnapshot(self.root)

    def test_cap_is_strict_and_physical(self):
        raw=ledger.encode(dict(sequence=1,payload='x'*3000))
        with patch.object(ledger,'CAP',len(raw)):
            with self.assertRaises(ValueError):ledger.segment_row(self.root,'unused',raw=raw)
        s=self.snapshot.manifest['segments'][0]
        with patch.object(ledger,'CAP',s['bytes']):
            with self.assertRaises(ValueError):ledger.LedgerSnapshot(self.root)
        # Lower artificial cap remains above each segment + manifest but below
        # the concatenated stream in a large-event fixture.
        event=dict(sequence=5,automatic_promotions=0,payload='x'*3000)
        plan=ledger.prepare_append(self.snapshot,ledger.encode(event))
        cap=max(max(x['bytes'] for x in plan.snapshot.manifest['segments']),
                max(len(x) for x in plan.outputs.values()))+1
        self.assertGreaterEqual(plan.snapshot.manifest['logical']['bytes'],cap)
        with patch.object(ledger,'CAP',cap):
            checked=ledger.LedgerSnapshot(self.root,plan.manifest_ref,overlay=plan.outputs)
            checked.finish()

    def test_manifest_change_during_invocation(self):
        alias=self.root/ledger.ALIAS;raw=alias.read_bytes();alias.write_bytes(raw)
        with self.assertRaises(ValueError):self.snapshot.finish()

    def test_versioned_manifest_change_during_invocation(self):
        path=self.root/self.snapshot.manifest_ref['path'];path.write_bytes(path.read_bytes())
        with self.assertRaises(ValueError):self.snapshot.finish()

    def test_interrupted_append_retry_and_repeat_install(self):
        next_plan=ledger.prepare_append(self.snapshot,ledger.encode(dict(sequence=5,automatic_promotions=0)))
        original_write=ledger.atomic_write
        def interrupted(root,path,raw,*,immutable):
            if path==ledger.ALIAS:raise OSError('simulated interrupt before alias switch')
            return original_write(root,path,raw,immutable=immutable)
        with ledger.root_lock(self.root) as lock:
            with patch.object(ledger,'atomic_write',side_effect=interrupted):
                with self.assertRaises(OSError):ledger.install(next_plan,lock)
            self.assertEqual(ledger.LedgerSnapshot(self.root).manifest_ref,self.snapshot.manifest_ref)
            self.assertEqual(ledger.install(next_plan,lock)['status'],'INSTALLED')
            self.assertEqual(ledger.install(next_plan,lock)['status'],'ALREADY-INSTALLED')
        self.assertEqual((self.root/ledger.LEGACY).read_bytes(),self.initial)

    def test_stale_append_and_expired_lock(self):
        p1=ledger.prepare_append(self.snapshot,ledger.encode(dict(sequence=5,automatic_promotions=0,kind='one')))
        p2=ledger.prepare_append(self.snapshot,ledger.encode(dict(sequence=5,automatic_promotions=0,kind='two')))
        with ledger.root_lock(self.root) as lock:
            ledger.install(p1,lock)
            with self.assertRaises(ValueError):ledger.install(p2,lock)
        with self.assertRaises(ValueError):ledger.install(p1,lock)

    def canonical_fixture(self, successor_change=None):
        oldprefix={k:self.snapshot.prefix(2)[k] for k in ('bytes','sha256')}
        current=scope(2,oldprefix)
        successor=scope(4,self.snapshot.prefix())
        if successor_change:successor_change(successor)
        raw=ledger.encode(successor);(self.root/'successor.json').write_bytes(raw)
        successor_ref=ledger.pin_bytes('successor.json',raw)
        proof=ledger.pin_bytes('proof.json',b'{}\n')
        current['closure_evidence']={k:[proof] for k in ('prospective_search','source_mechanisms','atlas_publication')}
        current['closure_evidence']['successor_scope']=[successor_ref]
        return current

    def test_canonical_closure_all_root_branches_and_semantics(self):
        canonical,_,_=checker.load_canonical()
        controls=[('good',None,None,()),
          ('missing-attempt',lambda s:s.update(scope_id='wrong'),None,()),
          ('unrecorded-change',None,None,('unrecorded',)),
          ('missing-lane',lambda s:s['closure_evidence'].pop('source_mechanisms'),None,()),
          ('missing-closure',lambda s:s.pop('closure_evidence'),None,()),
          ('two-successors',lambda s:s['closure_evidence']['successor_scope'].append(s['closure_evidence']['successor_scope'][0]),None,()),
          ('changed-lane-proof',lambda s:s['closure_evidence']['atlas_publication'][0].update(sha256='0'*64),None,()),
          ('changed-successor-proof',lambda s:s['closure_evidence']['successor_scope'][0].update(sha256='0'*64),None,()),
          ('old-successor',None,lambda s:s.update(opening_event_count=2,opening_prefix={k:self.snapshot.prefix(2)[k] for k in ('bytes','sha256')}),()),
          ('bad-successor-prefix',None,lambda s:s['opening_prefix'].update(sha256='0'*64),()),
          ('lost-successor-parent',None,lambda s:s['carried_commitment_ids'].pop(),()),
          ('missing-required-parent',lambda s:s['must_attempt_commitment_ids'].pop(),None,()),
          ('missing-batch-parent',lambda s:s['execution_batches'][0]['commitment_ids'].pop(),None,()),
          ('wrong-primary',lambda s:s.update(primary_deliverable='benchmark'),None,()),
          ('scope-promotion',lambda s:s.update(automatic_promotions=1),None,()),
          ('scope-schema',lambda s:s.update(schema='other'),None,())]
        for name,change,successor_change,changed_lines in controls:
            with self.subTest(control=name):
                s=self.canonical_fixture(successor_change)
                if change:change(s)
                # Canonical physical input lives in a different tiny root.
                with TemporaryDirectory() as directory:
                    oldroot=Path(directory);(oldroot/'discovery-frontier').mkdir()
                    (oldroot/ledger.LEGACY).write_bytes(raw_events(self.events))
                    for name2 in ('proof.json','successor.json'):
                        (oldroot/name2).write_bytes((self.root/name2).read_bytes())
                    def outcome(fn):
                        try:return ('PASS',fn())
                        except (ValueError,KeyError,OSError,TypeError) as exc:return ('REJECT',type(exc).__name__)
                    old=outcome(lambda:canonical.closure_check(self.events,s,oldroot,changed_lines))
                    new=outcome(lambda:checker.closure(canonical,self.snapshot,self.events,s,changed_lines))
                    self.assertEqual(old,new)
                    self.assertEqual(old[0],'PASS' if name=='good' else 'REJECT')

    def test_origin_and_attempt_evidence_rejected(self):
        canonical,_,_=checker.load_canonical()
        s=self.canonical_fixture()
        for index,field in [(0,'origin'),(2,'evidence')]:
            events=deepcopy(self.events);events[index][field][0]['sha256']='0'*64
            with self.assertRaises(ValueError):checker.closure(canonical,self.snapshot,events,s)

    def test_manifest_ancestry_and_alias_escape(self):
        m=deepcopy(self.snapshot.manifest);m['parent_manifest']['sha256']='0'*64
        with self.assertRaises(ValueError):self.rewritten(m)
        alias=self.root/ledger.ALIAS;raw=alias.read_bytes();alias.unlink()
        with TemporaryDirectory() as directory:
            outside=Path(directory)/'alias';outside.write_bytes(raw);alias.symlink_to(outside)
            with self.assertRaises(ValueError):ledger.LedgerSnapshot(self.root)

    def test_compact_codec_exact_expansion_and_hostile_guards(self):
        codec=compact_adapter.load_codec()
        rows=ledger.encode(dict(rows=[dict(commitment_id='a')]))
        (self.root/'rows.json').write_bytes(rows)
        row_ref=dict(ledger.pin_bytes('rows.json',rows),json_pointer='/rows/0')
        full=attempt(5,'a');full.update(adjudicated_by='root',full_parent_closed=False,evidence=[row_ref])
        for kind in ('good','wrong-row','closed-parent','nonroot','promotion','wrong-sequence','closed-outcome'):
            with self.subTest(control=kind):
                event=deepcopy(full)
                if kind=='wrong-row':event['commitment_id']='b'
                if kind=='closed-parent':event['full_parent_closed']=True
                if kind=='nonroot':event['adjudicated_by']='agent'
                if kind=='promotion':event['automatic_promotions']=1
                if kind=='wrong-sequence':event['sequence']=6
                if kind=='closed-outcome':event['outcome']='closed'
                proposal=ledger.encode(dict(original_prefix=self.snapshot.prefix(),events=[event]))
                (self.root/'proposal.json').write_bytes(proposal)
                ref=ledger.pin_bytes('proposal.json',proposal)
                compact=codec.compact_event(event,0,ref)
                if kind=='good':
                    receipt,suffix=compact_adapter.validate_suffix(self.snapshot,ref,[compact])
                    self.assertEqual(suffix,codec.canonical(compact)+b'\n')
                    self.assertEqual(codec.expand_event(compact,self.root),event)
                    self.assertTrue(receipt['full_expansion_equal'])
                else:
                    with self.assertRaises(ValueError):compact_adapter.validate_suffix(self.snapshot,ref,[compact])


if __name__=='__main__':
    unittest.main(verbosity=2)
