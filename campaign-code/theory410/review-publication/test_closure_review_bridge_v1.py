"""Use actual frozen review bytes with an in-memory root-adoption envelope only."""
from pathlib import Path
from hashlib import sha256
import copy,gzip,json,sys,unittest
R=Path(__file__).resolve().parents[3];sys.path.insert(0,str(R/'campaign-code/theory410/publication-engineering'))
import closure_review_adoption_v1 as B

def read(p):
 raw=(R/p).read_bytes();return json.loads(gzip.decompress(raw)if p.endswith('.gz')else raw)
def pin(p):
 b=(R/p).read_bytes();return dict(path=p,bytes=len(b),sha256=sha256(b).hexdigest())
class ClosureReviewBridgeTests(unittest.TestCase):
 def setUp(self):
  self.contract=read('campaign-code/theory410/root/publication-contract-v1.json');self.decision=read(self.contract['root_publication_decisions']['path']);self.original=self.decision['local_binding_independent_review'];self.selected=pin('campaign-code/theory410/root/selected-records-input-v1.json');self.opening=read('campaign-code/theory410/root/execution-scope-v1.json')['operative_binding_view']
  self.adoption=dict(schema='Theory410ClosureReviewAdoption-v1',root_adjudicated=True,adjudicated_by='root',automatic_promotions=0,mathematical_authority_changed=False,arithmetic_or_execution_changed=False,root_publication_decisions=self.contract['root_publication_decisions'],original_review=self.original,selected_records=self.selected,opening_operative_view=self.opening,implementation=pin(B.IMPLEMENTATION),closure_implementation=pin(B.CLOSURE_IMPLEMENTATION),replacement_review=pin('campaign-code/theory410/review-publication/local-binding-review-v1.json'),schema_review=pin('campaign-code/theory410/review-publication/closure-schema-review-v1.json'))
 def reader(self,p):return copy.deepcopy(self.adoption)if p==B.ADOPTION else read(p)
 def run_bridge(self):return B.resolve_closure_review(self.contract,self.original,self.selected,self.opening,self.reader,pin)
 def reject(self):
  with self.assertRaises((ValueError,FileNotFoundError,KeyError)):self.run_bridge()
 def test_exact_root_envelope_accepts_actual_fresh_partition_review(self):
  before=copy.deepcopy(self.adoption);self.assertEqual(self.run_bridge(),self.adoption['replacement_review']['path']);self.assertEqual(before,self.adoption)
 def test_missing_root_admission_rejects(self):
  def missing(p):
   if p==B.ADOPTION:raise FileNotFoundError(p)
   return read(p)
  with self.assertRaises(FileNotFoundError):B.resolve_closure_review(self.contract,self.original,self.selected,self.opening,missing,pin)
 def test_unadjudicated_envelope_rejects(self):self.adoption['root_adjudicated']=False;self.reject()
 def test_wrong_original_pin_rejects(self):self.adoption['original_review']['sha256']='0'*64;self.reject()
 def test_wrong_root_decision_pin_rejects(self):self.adoption['root_publication_decisions']=self.original;self.reject()
 def test_wrong_selection_pin_rejects(self):self.adoption['selected_records']=self.original;self.reject()
 def test_wrong_opening_pin_rejects(self):self.adoption['opening_operative_view']=self.original;self.reject()
 def test_wrong_replacement_pin_rejects(self):self.adoption['replacement_review']['sha256']='0'*64;self.reject()
 def test_original_audit_cannot_masquerade_as_replacement(self):self.adoption['replacement_review']=self.original;self.reject()
 def test_wrong_implementation_pin_rejects(self):self.adoption['implementation']['sha256']='0'*64;self.reject()
 def test_authority_expansion_rejects(self):self.adoption['mathematical_authority_changed']=True;self.reject()
 def test_schema_review_substitution_rejects(self):self.adoption['schema_review']=self.original;self.reject()
if __name__=='__main__':unittest.main()
