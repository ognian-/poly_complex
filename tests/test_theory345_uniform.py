from copy import deepcopy
from unittest.mock import patch
from pathlib import Path
import io
import json
import hashlib
import unittest
import theory345_uniform as u

class Reentry(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.manifest,cls.rows=u.read_capture(u.MANIFEST,u.file_sha(u.ROOT/u.MANIFEST))

    def test_all8127_complete_signed_columns(self):
        r=u.verify_rows(self.manifest,self.rows)
        self.assertEqual(r['columns'],8127)
        self.assertTrue(r['all_input_faces_preserved'])
        self.assertTrue(r['contraction_gauges_preserved'])

    def test_complete_not_digest_only(self):
        self.assertEqual(sum(x['count'] for x in self.manifest['chunks']),8127)
        self.assertEqual(self.manifest['raw_bytes'],8092950)
        self.assertTrue(any(x['H'] for x in self.rows))
        self.assertTrue(any(x['input_boundary'] for x in self.rows))

    def test_missing_reordered_duplicate_rows(self):
        for rows in (self.rows[1:],self.rows[::-1],self.rows+[self.rows[-1]]):
            with self.assertRaises(ValueError):u.verify_rows(self.manifest,rows)

    def test_boolean_and_orientation_rejected(self):
        row=next(i for i,r in enumerate(self.rows) if r['H'])
        x=deepcopy(self.rows);x[row]['H'][0][2]=True
        with self.assertRaises(ValueError):u.verify_rows(self.manifest,x)
        x=deepcopy(self.rows);x[0]['input_boundary_sign']*=-1
        with self.assertRaises(ValueError):u.verify_rows(self.manifest,x)

    def test_loss_of_gauge_or_cell_face(self):
        x=deepcopy(self.rows);row=next(i for i,r in enumerate(x) if r['gauge']);x[row]['gauge'][0]['lift_sign']*=-1
        with self.assertRaises(ValueError):u.verify_rows(self.manifest,x)
        x=deepcopy(self.rows);row=next(i for i,r in enumerate(x) if r['cell']['boundary']);x[row]['cell']['boundary'].pop()
        with self.assertRaises(ValueError):u.verify_rows(self.manifest,x)

    def test_storage_is_separate_inline_guard_unchanged(self):
        from theory316_services import literal
        with self.assertRaises(ValueError):literal(list(range(5001)))
        p=u.fixture();p['manifest']='/tmp/forged.json'
        with self.assertRaises(ValueError):u.receive_packet(p)
        with self.assertRaises(ValueError):u.decode_tensor([[[1],[2],True]])
        with self.assertRaises(ValueError):u.receive_packet([])

    def test_forged_aggregate_rejected_before_chunk_reads(self):
        forged=deepcopy(self.manifest);forged['raw_bytes']=1
        raw=json.dumps(forged).encode();digest=hashlib.sha256(raw).hexdigest()
        with patch.object(u,'bounded_read',return_value=raw) as reader:
            with self.assertRaises(ValueError):u.read_capture(u.MANIFEST,digest)
            self.assertEqual(reader.call_count,1)
        forged=deepcopy(self.manifest);forged['chunks'][0]['count']=True
        raw=json.dumps(forged).encode();digest=hashlib.sha256(raw).hexdigest()
        with patch.object(u,'bounded_read',return_value=raw) as reader:
            with self.assertRaises(ValueError):u.read_capture(u.MANIFEST,digest)
            self.assertEqual(reader.call_count,1)

    def test_oversized_packed_and_manifest_reads_bounded(self):
        class FakePath:
            def open(self,mode):return io.BytesIO(b'x'*21)
        with self.assertRaises(ValueError):u.bounded_read(FakePath(),20)
        self.assertEqual(u.bounded_read(FakePath(),21),b'x'*21)

if __name__=='__main__':unittest.main()
