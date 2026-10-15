#!/usr/bin/env python3
"""Independent actual-receipt validation plus repinned hostile in-memory cases."""
from pathlib import Path
from hashlib import sha256
from copy import deepcopy
import json,gzip,sys
sys.dont_write_bytecode=True
R=Path(__file__).resolve().parents[3];D='campaign-code/theory417/';O=D+'review-publication/'
sys.path.insert(0,str(R/D/'publication-prep'))
import trajectory_schema_v1 as helper
reads={};pins={}
def read(p):
 if p not in reads:
  b=(R/p).read_bytes();reads[p]=json.loads(gzip.decompress(b)if p.endswith('.gz')else b)
 return deepcopy(reads[p])
def pin(p):
 if p not in pins:
  b=(R/p).read_bytes();pins[p]=dict(path=p,bytes=len(b),sha256=sha256(b).hexdigest())
 return deepcopy(pins[p])
def put(p,j):
 assert p.startswith(O);(R/p).write_text(json.dumps(j,sort_keys=True,indent=2)+'\n');return pin(p)
p=D+'runtime/normalized-v1/trajectory/evaluation-v2.json';actual=read(p);checks=[]
def accept(n,fn):
 out=fn();checks.append(dict(name=n,expectation='accept',passed=True));return out
def reject(n,fn):
 try:fn()
 except(ValueError,AssertionError,KeyError,TypeError)as e:checks.append(dict(name=n,expectation='reject',passed=True,error=str(e)))
 else:raise AssertionError('Hostile accepted: '+n)
summary=accept('actual78trace/39case/3ancestry zero-training receipt',lambda:helper.validate(actual,read,pin))
def mutation(fn):
 j=deepcopy(actual);fn(j);return helper.validate(j,read,pin)
for key,value in [('schema','Theory416TrajectoryEvaluation-v1'),('automatic_promotions',False),('training_effective_sample_size',False),('training_effective_sample_size',1),('training_performed',True),('learned_model_used',True),('readiness_gate',True),('reinforcement_learning',True),('return_conditioning',True),('ranking_gain_claimed',True),('policy_outputs_mutate_atlas',True),('canonical_cases',40),('raw_trajectory_records',77),('actual_checker_calls',55),('canonical_mathematical_families',39),('operational_targets',3)]:
 reject('evaluation/'+key,lambda k=key,v=value:mutation(lambda j:j.__setitem__(k,v)))
for field,key,value in [('temporal_holdout','unseen_research_claim',True),('whole_lineage_holdout','hidden_ancestry_complete_claim',True),('leakage_audit','future_outputs_in_features',True),('leakage_audit','independent_generalization_claim',True),('bounded_no_path','reopening',[])]:
 reject(field+'/'+key,lambda f=field,k=key,v=value:mutation(lambda j:j[f].__setitem__(k,v)))
reject('policy identity missing',lambda:mutation(lambda j:j['policy_results'].pop('typed-reverse-full-scan')))
reject('one policy callback budget hidden increase',lambda:mutation(lambda j:j['policy_results']['typed-reverse-full-scan']['outcomes'][0].__setitem__('checker_budget',999)))
reject('one policy missing actual case',lambda:mutation(lambda j:j['policy_results']['typed-reverse-full-scan']['outcomes'].pop()))
reject('stale pinned canonical index',lambda:mutation(lambda j:j['canonical_trajectories'].__setitem__('sha256','0'*64)))

def canonical_mutation(fn):
 j=deepcopy(actual);path=j['canonical_trajectories']['path'];idx=read(path);fn(idx)
 b=json.dumps(idx,sort_keys=True).encode();ref=dict(path=path,bytes=len(b),sha256=sha256(b).hexdigest());j['canonical_trajectories']=ref
 return helper.validate(j,lambda p:deepcopy(idx)if p==path else read(p),lambda p:ref if p==path else pin(p))
for name,fn in [('duplicate canonical case',lambda j:j['rows'].__setitem__(0,j['rows'][1])),('companion independent training episode',lambda j:j['rows'][0].__setitem__('independent_training_episode',True)),('wrong quotient size',lambda j:j['rows'][0].__setitem__('quotient_size',1)),('false raw case count',lambda j:j.__setitem__('raw_records',79)),('false independence claim',lambda j:j.__setitem__('statistical_independence_claim',True))]:reject(name,lambda fn=fn:canonical_mutation(fn))
r=dict(schema='Theory417IndependentTrajectoryHelperReview-v1',status='PASS-ADVISORY',automatic_promotions=0,root_adjudicated=False,independent_of_primary=True,actual_evaluation=pin(p),installed_helper=pin(D+'publication-prep/trajectory_schema_v1.py'),audit_program=pin(O+'audit_trajectory_schema_v1.py'),actual_receipt_summary=summary,checks=checks,positive_checks=sum(c['expectation']=='accept'for c in checks),hostile_checks=sum(c['expectation']=='reject'for c in checks),authority='Serialization, exact payload pins and bounded schema checks only. No independently learned policy or mathematical proof; no actual publication inferred.',limits=['Training ESS is zero; no fitting/ranking/generalization gains','Temporal and whole-current-ancestry masks remain bounded receipt-level tests','Callback budgets do not imply equal primitive runtime costs across different target families','Actual root publication and full closure checks remain separate'],substantive_research_effort=0,protected_paper_to_execution_effort=0)
put(O+'trajectory-helper-review-v1.json',r)
print(json.dumps({k:r[k]for k in ('status','positive_checks','hostile_checks','actual_receipt_summary')}))
