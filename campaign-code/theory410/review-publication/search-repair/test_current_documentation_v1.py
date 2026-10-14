"""Exact real snapshot bytes with an explicitly synthetic official-check envelope."""
from pathlib import Path
from hashlib import sha256
import copy,json,sys,unittest
R=Path(__file__).resolve().parents[4]
sys.path.insert(0,str(R/'campaign-code/theory410/publication-engineering'))
import current_documentation_v1 as M

def encoded(x):return (json.dumps(x,sort_keys=True,ensure_ascii=False,indent=2)+'\n').encode()

class CurrentDocumentationTests(unittest.TestCase):
 def setUp(self):
  self.overlay={p:(Path(__file__).parent/Path(p).name).read_bytes()for p in M.CURRENT_PATHS.values()}
  self.official=M.D+'root/official-successor-check-v3.json'
  self.overlay[self.official]=encoded(dict(status='PASS',fixture_only=True))
  self.admission=dict(schema='Theory410CurrentDocumentationAdmission-v1',root_adjudicated=True,adjudicated_by='root',automatic_promotions=0,mathematical_records_unchanged=True,qualifications_unchanged=True,service_domains_unchanged=True,native_guards_unchanged=True,literal_questions_predicates_and_ledger_unchanged=True,mathematical_authority_changed=False,new_research_credit=False,goal_complete=False)
  for key,paths in [('original',M.ORIGINAL_PATHS),('intermediate',M.INTERMEDIATE_PATHS),('current',M.CURRENT_PATHS)]:self.admission[key]={k:self.pin(p)for k,p in paths.items()}
  for key,p in [('implementation',M.IMPLEMENTATION),('closure_implementation',M.FINALIZER),('operator',M.OPERATOR),('publication','theory410-scoped-math-publication-v1.json'),('services','atlas-deltas/theory410/checked-source-services-v1.json'),('qualifications',M.D+'root/reviewed-record-receiver-qualifications-v1.json'),('official_successor_review',self.official),('original_native_admission',M.ORIGINAL_NATIVE),('current_native_admission',M.CURRENT_NATIVE),('candidate_public_route_preflight',M.D+'review-publication/search-repair/candidate-v3-probes/review-v1.json'),('original_closure_review_adoption',M.D+'root/closure-review-adoption-v1.json')]:self.admission[key]=self.pin(p)
 def raw(self,p):return self.overlay[p]if p in self.overlay else(R/p).read_bytes()
 def pin(self,p):
  b=self.raw(p);return dict(path=p,bytes=len(b),sha256=sha256(b).hexdigest())
 def read(self,p):return copy.deepcopy(self.admission)if p==M.ADMISSION else json.loads(self.raw(p))
 def run_resolver(self):return M.resolve_current_documents(self.read,self.pin,lambda p:self.raw(p).decode())
 def reject(self):
  with self.assertRaises((ValueError,KeyError,FileNotFoundError)):self.run_resolver()
 def update(self,p,value):self.overlay[p]=encoded(value)
 def test_exact_reviewed_transforms_and_root_envelope_pass(self):
  before=copy.deepcopy(self.admission);self.assertEqual(self.run_resolver(),M.CURRENT_PATHS);self.assertEqual(before,self.admission)
 def test_missing_admission_rejects(self):
  def reader(p):
   if p==M.ADMISSION:raise FileNotFoundError(p)
   return self.read(p)
  with self.assertRaises(FileNotFoundError):M.resolve_current_documents(reader,self.pin,lambda p:self.raw(p).decode())
 def test_unadjudicated_rejects(self):self.admission['root_adjudicated']=False;self.reject()
 def test_boolean_promotion_count_rejects(self):self.admission['automatic_promotions']=False;self.reject()
 def test_wrong_original_pin_rejects(self):self.admission['original']['configuration']['sha256']='0'*64;self.reject()
 def test_wrong_current_pin_rejects(self):self.admission['current']['configuration']['sha256']='0'*64;self.reject()
 def test_wrong_role_path_rejects(self):self.admission['current']['manual']=self.admission['original']['manual'];self.reject()
 def test_wrong_helper_pin_rejects(self):self.admission['implementation']['sha256']='0'*64;self.reject()
 def test_wrong_finalizer_pin_rejects(self):self.admission['closure_implementation']['sha256']='0'*64;self.reject()
 def test_wrong_official_pin_rejects(self):self.admission['official_successor_review']['sha256']='0'*64;self.reject()
 def test_failed_official_check_even_when_repinned_rejects(self):
  self.update(self.official,dict(status='FAIL'));self.admission['official_successor_review']=self.pin(self.official);self.reject()
 def test_authority_expansion_rejects(self):self.admission['mathematical_authority_changed']=True;self.reject()
 def test_resealed_configuration_semantic_change_rejects(self):
  p=M.CURRENT_PATHS['configuration'];x=self.read(p);x['data']['atlas']='other.json';self.update(p,x);self.admission['current']['configuration']=self.pin(p);self.reject()
 def test_resealed_successor_question_change_rejects(self):
  p=M.CURRENT_PATHS['successor'];x=self.read(p);x['questions']=[];self.update(p,x);self.admission['current']['successor']=self.pin(p);self.reject()
 def test_resealed_native_rule_change_rejects(self):
  p=M.CURRENT_NATIVE;x=self.read(p);x['rules'].append('unadmitted-rule');self.update(p,x);self.admission['current_native_admission']=self.pin(p)
  p=M.CURRENT_PATHS['configuration'];x=self.read(p);x['native_composition_extension']['admission']=self.admission['current_native_admission'];self.update(p,x);self.admission['current']['configuration']=self.pin(p);self.reject()
 def test_resealed_manual_extra_claim_rejects(self):
  p=M.CURRENT_PATHS['manual'];self.overlay[p]=self.raw(p)+b'All parents closed.\n';self.admission['current']['manual']=self.pin(p);self.reject()
 def test_resealed_dropped_dependency_rejects(self):
  p=M.CURRENT_PATHS['configuration'];x=self.read(p);x['reviewed_frontier']['operator_dependencies'].pop();self.update(p,x);self.admission['current']['configuration']=self.pin(p);self.reject()
 def test_exact_inherited_native_extension_only_accepts_one_admission_substitution(self):
  old=self.read(M.ORIGINAL_PATHS['configuration'])['native_composition_extension'];current=self.read(M.CURRENT_PATHS['configuration'])['native_composition_extension']
  self.assertTrue(M.unchanged_native_extension(current,old,self.pin));changed=copy.deepcopy(current);changed['native_execution']=True;self.assertFalse(M.unchanged_native_extension(changed,old,self.pin))

if __name__=='__main__':unittest.main()
