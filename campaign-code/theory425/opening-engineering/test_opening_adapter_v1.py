"""Small administrative hostile controls. No synthetic mathematical authority."""
from copy import deepcopy
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch
import json
import unittest
import opening_adapter_v1 as A

class FakeStore:
    def __init__(self,rows):self.rows=rows
    def checked(self,ref):return self.rows[ref['path']]
    def check_tree(self,node):pass

class Guards(unittest.TestCase):
    def test_changed_dependency(self):
        with TemporaryDirectory(dir=A.HERE)as d:
            root=Path(d);(root/A.OWNED).mkdir(parents=True)
            (root/'input.py').write_bytes(b'changed')
            ref=A.physical_pin('input.py',b'original')
            (root/A.DEPENDENCIES).write_text(json.dumps(dict(repository_commit=A.BASELINE,implementations=[ref])))
            with self.assertRaisesRegex(ValueError,'Changed dependency'):A.checked_dependencies(root)
    def test_repinned_predecessor_payload(self):
        with TemporaryDirectory(dir=A.HERE)as d:
            root=Path(d);(root/'source.json').write_bytes(b'{"changed":true}')
            ref=A.physical_pin('source.json',(root/'source.json').read_bytes())
            with patch.object(A,'blob',return_value=b'{"original":true}'):
                with self.assertRaisesRegex(ValueError,'Predecessor differs from committed baseline'):A.Inputs(root).checked(ref)
    def fixture(self):
        s=A.physical_pin('source.json',b'x');r=A.physical_pin('routing.json',b'y')
        ref=lambda p,i:dict(manifest=p,json_pointer='/rows/'+str(i),full_record_preserved=True)
        rows={'source.json':dict(rows=[dict(source_kind='literal',source_id=0,consumer_test_ordinal=1),dict(source_kind='literal',source_id=1,consumer_test_ordinal=2)]),
              'routing.json':dict(rows=[dict(current_changed_producer_test_ordinals=[1]),dict(current_changed_producer_test_ordinals=[2])])}
        portfolio=dict(source_consumer_probes=s,complete_receiver_routing=r,tests=[dict(ordinal=1,source_specific_consumer_followups=[dict(source_kind='literal',source_id=0,current_result=ref(s,0))],complete_literal_binding_obligations=[ref(r,0)])])
        return portfolio,FakeStore(rows)
    def test_exact_source_projection(self):
        p,s=self.fixture();self.assertEqual(A.exact_source_projection(p,s),dict(source_receiver_projections=1,literal_receiver_projections=1))
    def test_source_projection_substitution(self):
        p,s=self.fixture();p['tests'][0]['source_specific_consumer_followups'][0]['current_result']['json_pointer']='/rows/1'
        with self.assertRaisesRegex(ValueError,'Source current_result'):A.exact_source_projection(p,s)
    def test_literal_projection_substitution(self):
        p,s=self.fixture();p['tests'][0]['complete_literal_binding_obligations'][0]['json_pointer']='/rows/1'
        with self.assertRaisesRegex(ValueError,'Literal obligation'):A.exact_source_projection(p,s)
    def test_wrong_root_admission(self):
        with self.assertRaisesRegex(ValueError,'Explicit root'):A.check_admission(dict(schema='Theory425OpeningAdapterAdmission-v1',campaign=425,root_adjudicated=True,adjudicated_by='agent',authorize_opening=True),FakeStore({}),{})
    def test_missing_blind(self):
        with self.assertRaisesRegex(ValueError,'Fresh blind root adjudication'):A.C.validate_blind({},FakeStore({}),A.BASELINE)
    def test_legacy_write(self):
        with self.assertRaisesRegex(ValueError,'admitted new425 root path'):A.add_artifact({},A.T.LEGACY,{})
    def test_transport_write(self):
        with self.assertRaisesRegex(ValueError,'admitted new425 root path'):A.add_artifact({},A.T.ALIAS,{})
    def test_apply_needs_root_flag(self):
        with self.assertRaisesRegex(ValueError,'root-only'):A.apply_opening({}, {}, {}, False)
    def test_explicit_count_mapping(self):
        counts=A.C.EXPECTED_CURRENT424
        self.assertEqual(counts[A.COUNT_MAPPING['mandatory_tests']],89)
        self.assertEqual(counts[A.COUNT_MAPPING['bindings']],2272)
        self.assertEqual(counts[A.COUNT_MAPPING['contexts']],5353)
        self.assertEqual(counts[A.COUNT_MAPPING['completed_inputs']],158)
    def test_root_role_counts(self):
        self.assertEqual(sum(A.ROLE_COUNTS.values()),89)

if __name__=='__main__':unittest.main(verbosity=2)
