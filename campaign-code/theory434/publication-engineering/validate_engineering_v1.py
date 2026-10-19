"""Bounded hostile tests for publication guards; no mathematical replay or admission."""
from common_v1 import *
from publish_admitted_v1 import validate_record
from pathlib import Path

def run():
 checks=[]
 def reject(label, fn):
  try:fn()
  except (ValueError,TypeError,KeyError):checks.append(dict(test=label,status='PASS',result='refused'));return
  raise AssertionError('Guard accepted '+label)
 reject('duplicate-json-key',lambda:parse('{"x":1,"x":2}'))
 reject('nonfinite-json',lambda:parse('{"x":NaN}'))
 reject('escape-repository',lambda:location('../external'))
 reject('boolean-pin-byte-count',lambda:norm_pin(dict(path=OWN+'common_v1.py',bytes=True,sha256='0'*64)))
 reject('over-100MB-input',lambda:norm_pin(dict(path=OWN+'common_v1.py',bytes=CAP,sha256='0'*64)))
 record=dict(id='hostile-fixture',actual_receiver='Explicit finite receiver',statement='Fixture only',authority_class='fixture',remaining_operand='Broader question stays open',next_exact_test='Check exact remaining operand',canonical_family='fixture',guards=['Fixed fixture only'],parents=['parent'],evidence=[pin(OWN+'common_v1.py')],record_kind='scoped-result',root_adjudicated=True,full_parent_closed=False,semantic_executable=False,native_ports=0,automatic_promotions=0,consumer_test_ordinals=[1,89])
 validate_record(record);checks.append(dict(test='explicit-independent-record-fields',status='PASS',original_receiver_inferred=False))
 for label,field,value in [('infer-original','original_receiver',''),('missing-actual','actual_receiver',''),('drop-residual','remaining_operand',''),('claim-native','native_ports',1),('bool-native','native_ports',False),('parent-closure','full_parent_closed',True),('semantic-execution','semantic_executable',True),('bool-ordinal','consumer_test_ordinals',[True]),('zero-ordinal','consumer_test_ordinals',[0]),('duplicate-parent','parents',['parent','parent'])]:
  candidate=dict(record);candidate[field]=value;reject(label,lambda c=candidate:validate_record(c))
 return dict(schema='Theory434PublicationEngineeringValidation-v1',authority='Engineering guard tests only; no mathematical promotion',checks=checks,status='PASS',automatic_promotions=0,root_admission_required=True)
if __name__=='__main__':
 print(json.dumps(write_owned(OWN+'engineering-validation-v1.json',run()),indent=2))
