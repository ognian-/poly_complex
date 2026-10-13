from common_v1 import *
from fractions import Fraction as F
audit=read('campaign-code/theory395/integral-history/source23-changed-services-v1.json')
rows=[]
for r in audit['rows']:
 p='campaign-code/theory395/integral-history/source23-'+r['policy']+'-'+r['id']+'-stdout-v1.json'
 assert pin(p)['sha256']==r['stdout_sha256']
 z=read(p);assert z['automatic_promotions']==0 and z['native_source_port'] is False and z['atlas_mutated'] is False
 assert z['status']==('checked'if r['role']=='positive'else'guard-rejected')
 if r['id']=='hpl-valid':
  assert F(z['output']['second_order_effective_entry'])==F(10,21)
  assert z['output']['Euclidean_chain_commutator_rank']==1
 rows.append(dict(policy=r['policy'],case=r['id'],service=z['service'],status=z['status'],output=pin(p)))
stage=read('campaign-code/theory395/integral-history/source23-stage-analysis-v1.json')
assert stage['owner_query_exit']==124 and stage['reviewed_query_completed'] is True
assert stage['stages']['owner'][0]['stage']=='wrapper-verified'
save('source23-independent-review-v1.json',dict(schema='Theory395Source23IndependentRuntimeReview-v1',status='PASS',rows=rows,actual_calls=8,allocated_per_policy=6,actual_per_policy=4,hostiles_per_policy=2,validated_per_policy=2,missing_per_policy=2,
 qualification='Both named policies in the source23 script use the same fixed service binding; no ranking function is computed there. The receipts support exact dispatch and equal checker budgets, not ranking efficacy.',
 source_evaluation=pin('campaign-code/theory395/integral-history/source23-changed-services-v1.json'),source_code=pin('campaign-code/theory395/integral-history/source23_changed_services_v1.py'),question_freeze=pin('campaign-code/theory395/integral-history/source23-frozen-new-questions-v1.json'),runtime_stages=pin('campaign-code/theory395/integral-history/source23-stage-analysis-v1.json'),view_prepare=pin('campaign-code/theory395/integral-history/source23-view-prepare-v2.json'),view_postcheck=pin('campaign-code/theory395/integral-history/source23-view-postcheck-v1.json'),
 owner_scope='Exact lexical sibling view declaration passed wrapper verification. Owner stopped during reviewed-library verification, before a completed Source-owner query; observed timing does not isolate a sole responsible stage.',
 missing_producers='Normalized integral bar3 incoming d2 and full initial W3/Nygaard producers remain absent in the tested service slice; absence is not a theorem.',
 independent_executed_families=2,training_ESS=0,readiness_gate=False,automatic_promotions=0))
print('PASS source23:8 pinned actual outputs, budgets and qualified runtime stages')
