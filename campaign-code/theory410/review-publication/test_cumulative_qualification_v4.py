"""Second-generation lineage references advance while prior mathematics remains exact."""
import copy,hashlib,importlib.util,json,unittest
from pathlib import Path
R=Path(__file__).resolve().parents[3];D=Path(__file__).resolve().parent

def module(version):
 p=R/f'campaign-code/theory410/publication-engineering/assemble_authorized_inputs_v{version}.py';s=importlib.util.spec_from_file_location('serializer'+str(version),p);m=importlib.util.module_from_spec(s);s.loader.exec_module(m);return m
OLD=module(3);NEW=module(4)
def root_qualification():
 return dict(record_id='historical-record',historical_record_sha256='a'*64,historical_record_manifest=dict(path='record.json',bytes=1,sha256='b'*64),native_execution=False,automatic_promotions=0,root_adjudicated=True,adjudicated_by='root',current_statement='Original scoped statement.',current_guards=['Original receiver guard'],evidence=[dict(path='proof.json',bytes=1,sha256='c'*64)],retained_residual='Original retained mathematical predicate',authority='Scoped written result; no native composition')
def extend(prior):
 item=copy.deepcopy(prior);item.update(previous_qualification=copy.deepcopy(prior),previous_qualification_sha256=hashlib.sha256(NEW.canonical(prior)).hexdigest(),qualification_revision_reason='Append new current qualification',qualification_precedence='Explicit current field supersedes old display only',current_statement=prior['current_statement']+' Qualified current continuation.',current_guards=prior['current_guards']+['Additional exact receiver guard'],evidence=prior['evidence']+[dict(path='later-proof.json',bytes=2,sha256='d'*64)])
 return item
class CumulativeQualificationTests(unittest.TestCase):
 def setUp(self):
  self.first=root_qualification();self.prior=extend(self.first);self.current=extend(self.prior);self.current['current_remaining_operand']='Current narrower residual; original retained text remains immutable'
 def reject(self,item):
  with self.assertRaises(ValueError):NEW.validate_cumulative_qualification(self.prior,item)
 def test_old_version_reproduces_second_generation_failure(self):
  with self.assertRaisesRegex(ValueError,'Unrelated prior qualification field changed: previous_qualification'):OLD.validate_cumulative_qualification(self.prior,self.current)
 def test_first_generation_is_still_accepted(self):
  self.assertTrue(OLD.validate_cumulative_qualification(self.first,self.prior));self.assertTrue(NEW.validate_cumulative_qualification(self.first,self.prior))
 def test_second_generation_retains_full_prior_and_exact_mathematics(self):
  before=copy.deepcopy((self.prior,self.current));self.assertTrue(NEW.validate_cumulative_qualification(self.prior,self.current));self.assertEqual((self.prior,self.current),before);self.assertEqual(self.current['previous_qualification']['previous_qualification'],self.first);self.assertEqual(self.current['retained_residual'],self.first['retained_residual'])
 def test_wrong_immediate_prior_is_rejected(self):
  x=copy.deepcopy(self.current);x['previous_qualification']=copy.deepcopy(self.first);self.reject(x)
 def test_wrong_immediate_prior_digest_is_rejected(self):
  x=copy.deepcopy(self.current);x['previous_qualification_sha256']='0'*64;self.reject(x)
 def test_prior_guard_mutation_is_rejected(self):
  x=copy.deepcopy(self.current);x['current_guards'][0]='Changed receiver';self.reject(x)
 def test_prior_evidence_mutation_is_rejected(self):
  x=copy.deepcopy(self.current);x['evidence'][0]['sha256']='0'*64;self.reject(x)
 def test_prior_statement_mutation_is_rejected(self):
  x=copy.deepcopy(self.current);x['current_statement']='Replaced historical statement';self.reject(x)
 def test_retained_mathematical_field_mutation_is_rejected(self):
  x=copy.deepcopy(self.current);x['retained_residual']='Erased original predicate';self.reject(x)
 def test_authority_mutation_is_rejected(self):
  x=copy.deepcopy(self.current);x['automatic_promotions']=1;self.reject(x)
 def test_unrelated_prior_semantic_field_mutation_is_rejected(self):
  x=copy.deepcopy(self.current);x['authority']='Native globally proved result';self.reject(x)
 def test_absent_new_guard_is_rejected(self):
  x=copy.deepcopy(self.current);x['current_guards']=copy.deepcopy(self.prior['current_guards']);self.reject(x)
if __name__=='__main__':unittest.main()
