"""Bounded serializer controls; synthetic documents never enter the atlas."""
from pathlib import Path
from hashlib import sha256
import copy,importlib.util,json,tempfile,unittest
HERE=Path(__file__).resolve().parent
spec=importlib.util.spec_from_file_location('adapter',HERE/'assemble_authorized_inputs_v2.py');a=importlib.util.module_from_spec(spec);spec.loader.exec_module(a)
def fixtures(root):
 def save(p,j):
  t=Path(root)/p;t.parent.mkdir(parents=True,exist_ok=True);t.write_bytes(a.encode(j))
 def pin(p):
  b=(Path(root)/p).read_bytes();return dict(path=p,bytes=len(b),sha256=sha256(b).hexdigest())
 rows=[dict(id='r'+str(i),ordinal=i,record_kind='scoped-result',root_adjudicated=True,automatic_promotions=0,full_parent_closed=False,native_ports=0,semantic_executable=False)for i in range(1,75)]
 save(a.H+'selected-records-input-v2.json',dict(root_adjudicated=True,automatic_promotions=0,records=rows))
 save('synthetic-review.json',dict(status='PASS',automatic_promotions=0));review=pin('synthetic-review.json')
 save('old-qualifications.json',dict(root_adjudicated=True,automatic_promotions=0));save('campaign-code/theory394/root/publication-contract-v1.json',dict(reviewed_record_qualifications=pin('old-qualifications.json')))
 note=Path(root)/a.H/'mathematical-adjudication-v1.md';note.write_text('Synthetic explicit root authority.\n')
 d=dict(root_adjudicated=True,automatic_promotions=0,work_groups=[dict(number=42122+i,title='Synthetic work '+str(i),record_ids=['r'+str(i+1)]if i<12 else['r'+str(n)for n in range(13,75)])for i in range(13)],families={r['id']:r['id']for r in rows},coordinates=[['synthetic-coordinate','r1',{'finite_value':1}]],reviews=[review],lane_advisories=[review],effort_rows=[dict(work='synthetic source implementation',total=4,protected=1,evidence=review)],source_context=dict(literal_source_actions=46,additional_source_followups=20,inherited_supplemental_prefix=18),halo=dict(clients=['classical-hodge','categorical-kahler','discrete-lie','condensed-perfectoid'],hard_gates=15,hard_gates_closed=0))
 save(a.DECISIONS,d);return d,save
class Controls(unittest.TestCase):
 def test_preview_has_no_filesystem_effect(self):
  with tempfile.TemporaryDirectory()as tmp:
   fixtures(tmp);before={str(p.relative_to(tmp)):p.read_bytes()for p in Path(tmp).rglob('*')if p.is_file()};p=a.Plan(tmp);a.prepare_inputs(p);self.assertEqual(len(p.outputs),7);self.assertEqual(before,{str(p.relative_to(tmp)):p.read_bytes()for p in Path(tmp).rglob('*')if p.is_file()})
 def test_apply_requires_root_and_is_exact(self):
  with tempfile.TemporaryDirectory()as tmp:
   fixtures(tmp);p=a.Plan(tmp);a.prepare_inputs(p)
   with self.assertRaises(ValueError):p.apply()
   p.apply(True)
   for name,data in p.outputs.items():self.assertEqual((Path(tmp)/name).read_bytes(),data)
   p.apply(True)
 def test_current_service_canonical_bytes_match_executor(self):
  import sys
  sys.path.insert(0,str(a.ROOT/'apoly'));from checked_source_service import canonical
  for v in [{'unicode':'λ²'}, {'nested':[False,0,{'x':'Γ'}]}]:self.assertEqual(a.canonical(v),canonical(v))
 def reject(self,mutate):
  with tempfile.TemporaryDirectory()as tmp:
   d,save=fixtures(tmp);mutate(d);save(a.DECISIONS,d)
   with self.assertRaises((ValueError,KeyError)):a.prepare_inputs(a.Plan(tmp))
 def test_missing_root_authority(self):self.reject(lambda d:d.update(root_adjudicated=False))
 def test_automatic_promotion(self):self.reject(lambda d:d.update(automatic_promotions=True))
 def test_missing_record_work(self):self.reject(lambda d:d['work_groups'][-1]['record_ids'].pop())
 def test_duplicated_record_work(self):self.reject(lambda d:d['work_groups'][-1]['record_ids'].append('r1'))
 def test_wrong_work_range(self):self.reject(lambda d:d['work_groups'][0].update(number=42121))
 def test_family_invention(self):self.reject(lambda d:d['families'].update(r1='not-a-record'))
 def test_unknown_coordinate_record(self):self.reject(lambda d:d['coordinates'][0].__setitem__(1,'not-a-record'))
 def test_paper_floor(self):self.reject(lambda d:d['effort_rows'][0].update(protected='0.99'))
 def test_paper_exceeds_work(self):self.reject(lambda d:d['effort_rows'][0].update(protected=5))
 def test_unadmitted_hard_gate(self):self.reject(lambda d:d['halo'].update(hard_gates_closed=1))
 def test_changed_source_count(self):self.reject(lambda d:d['source_context'].update(additional_source_followups=19))
 def test_changed_pin(self):self.reject(lambda d:d['reviews'][0].update(sha256='0'*64))
 def test_confined_output(self):
  with tempfile.TemporaryDirectory()as tmp:
   p=a.Plan(tmp)
   for path in ['search-current.json','../outside.json','/tmp/foreign.json','atlas-deltas/theory394/checked-source-services-v1.json']:
    with self.assertRaises(ValueError):p.write(path,{})
 def test_existing_output_does_not_change(self):
  with tempfile.TemporaryDirectory()as tmp:
   p=a.Plan(tmp);p.write(a.H+'sample.json',{'a':1});p.apply(True)
   with self.assertRaises(ValueError):a.Plan(tmp).write(a.H+'sample.json',{'a':2})
 def test_new_receiver_authority_rejected(self):
  with tempfile.TemporaryDirectory()as tmp:
   fixtures(tmp);p=a.Plan(tmp);j=p.read(a.H+'selected-records-input-v2.json');j['records'][0]['semantic_executable']=True;(Path(tmp)/a.H/'selected-records-input-v2.json').write_bytes(a.encode(j))
   with self.assertRaises(ValueError):a.prepare_inputs(p)
def continuity_fixture(root,save):
 p=a.Plan(root);roles={'validation':'validation-v2.json','complete_binding_supplement':'complete-binding-supplement-v2.json.gz','residual_decisions':'residual-decisions-advisory-v2.json','residual_handoff':'residual-handoff-advisory-v2.json','local_debt_lifecycle':'local-debt-lifecycle-advisory-v2.json','successor_test_portfolio':'successor-test-portfolio-v2.json','current_parent_passes':'parent-substantive-passes-v3.json','source_followups':'source-followups-v2.json','source_action_addenda':'source-action-addenda-v2.json','successor_preservation':'successor-preservation-v2.json'}
 packet=dict(schema='Theory395ContinuityFinalAdvisory-v1',status='PASS-ADVISORY',automatic_promotions=0,new_whole_binding_closures=0,root_selected=p.pin(p.selected_path))
 for key,name in roles.items():save(a.C+name,{'synthetic':key});packet[key]=p.pin(a.C+name)
 path=a.C+'advisory-packet-v2.json';save(path,packet);return path,packet
class ExplicitRevisionControls(unittest.TestCase):
 def test_reject_implicit_historical_selection(self):
  with tempfile.TemporaryDirectory()as tmp:
   with self.assertRaises(ValueError):a.Plan(tmp,selection_path=a.H+'selected-records-input-v1.json')
 def test_role_map_is_exact_and_parent_revision_need_not_match(self):
  with tempfile.TemporaryDirectory()as tmp:
   d,save=fixtures(tmp);path,packet=continuity_fixture(tmp,save);p=a.Plan(tmp,continuity_inputs=path)
   self.assertEqual(p.continuity_path('current_parent_passes'),a.C+'parent-substantive-passes-v3.json')
   self.assertEqual(p.continuity_path('validation'),a.C+'validation-v2.json')
 def rejected_map(self,mutate):
  with tempfile.TemporaryDirectory()as tmp:
   d,save=fixtures(tmp);path,packet=continuity_fixture(tmp,save);mutate(packet);save(path,packet)
   with self.assertRaises(ValueError):a.Plan(tmp,continuity_inputs=path).continuity_path('validation')
 def test_old_selected_pin_rejected(self):self.rejected_map(lambda j:j['root_selected'].update(path=a.H+'selected-records-input-v1.json'))
 def test_changed_continuity_bytes_rejected(self):self.rejected_map(lambda j:j['validation'].update(sha256='0'*64))
 def test_wrong_role_rejected(self):self.rejected_map(lambda j:j.update(validation=j['source_followups']))
 def test_unpassed_continuity_rejected(self):self.rejected_map(lambda j:j.update(status='PENDING'))
 def test_no_map_no_adoption(self):
  with tempfile.TemporaryDirectory()as tmp:
   fixtures(tmp)
   with self.assertRaises(ValueError):a.Plan(tmp).continuity_path('validation')
 def test_explicit_decision_revision_preserved(self):
  with tempfile.TemporaryDirectory()as tmp:
   d,save=fixtures(tmp);path=a.H+'publication-decisions-v3.json';save(path,d);p=a.Plan(tmp,decisions_path=path);a.prepare_inputs(p)
   self.assertEqual(p.read(a.H+'reviewed-mathematics-freeze-v1.json')['root_decisions']['path'],path)
if __name__=='__main__':unittest.main(verbosity=2)
