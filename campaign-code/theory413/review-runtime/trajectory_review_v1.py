from independent_runtime_review_v1 import *
from collections import Counter
from itertools import zip_longest
suite=read(P/'frozen-suite-v1.json');ev=read(P/'trajectory/evaluation-v1.json');index=read(ev['canonical_trajectories']['path']);cs={x['id']:x for x in suite['cases']};canonical=lambda x:json.dumps(x,sort_keys=True,separators=(',',':')).encode()
seen=set();bycase={};counts=Counter();pins=set()
def tree(v):
 if type(v)is dict:
  if {'path','bytes','sha256'}<=v.keys():check(v);pins.add(v['path'])
  for a in v.values():tree(a)
 elif type(v)is list:
  for a in v:tree(a)
for row in index['records']:
 tr=read(row['trace']['path']);tree(tr);case=cs[row['case']];state=case['state_before'];need(tr['state_before']==state,'exact frozen prestate');need(tr['state_before_sha256']==sha256(canonical(state)).hexdigest(),'prestate hash');need(tr['state_after_sha256']==sha256(canonical(tr['state_after'])).hexdigest(),'poststate hash');need(tr['source_interface']==state['source_interface']and tr['target_interface']==state['target_interface'],'type join')
 need(tr['automatic_promotions']==0 and tr['manual_mathematical_promotion'] is False,'authority');need(tr['checker_calls']<=state['checker_budget'],'budget');need(tr['state_after']['remaining_checker_budget']==state['checker_budget']-tr['checker_calls'],'remaining budget')
 vis=state['visible_contracts'];comparisons=positions=byte_reads=0;matches=[]
 for k in vis:
  s=contracts[k];good=True
  for a,b in [(case['service_id']or'no-service',s['id']),(case['input_schema'],s['input_schema'])]:
   aa,bb=a.encode(),b.encode();comparisons+=1;positions+=max(len(aa),len(bb));byte_reads+=len(aa)+len(bb);good=good and aa==bb
  if good:matches.append(k)
 action=tr['actions'][0];need((comparisons,positions,byte_reads)==tuple(action[k]for k in ['field_comparisons','utf8_positions','utf8_bytes_read']),'literal scan work');need(len(matches)<=1,'unique match')
 expected='invalid'if case['kind']=='hostile'else'useful-partial'if case['kind']=='partial'else'validated'if case['kind']in['positive','changed']else'bounded-no-path';need(tr['terminal_class']==expected,'terminal')
 rec=tr['checker_receipt'];need(bool(rec)==bool(matches and state['checker_budget']),'execution iff selected and budget')
 if rec:
  raw=gzip.decompress((ROOT/rec['stdout']['path']).read_bytes());need(sha256(raw).hexdigest()==rec['raw_stdout_sha256']and len(raw)==rec['raw_stdout_bytes'],'actual stdout content');out=json.loads(raw);need(out['automatic_promotions']==0,'output authority');need(rec['exit_code']==(2 if case['kind']=='hostile'else 0),'actual exit');need((out['schema']==byfamily[case['family']]['output_schema'])if rec['exit_code']==0 else out['status']=='GUARD_REJECTED','typed output');counts['checker_calls']+=1
 if case['kind']=='partial':need(state['target_interface']['native_continuation']=='missing-required'and state['residual_ast']['kind']=='native-continuation-missing','prospective partial')
 if case['kind']=='temporal':need(vis==[]and rec is None,'temporal mask')
 if case['kind']=='whole-lineage':need(all(contracts[k]['family']!=case['family']for k in vis)and rec is None,'operational-family mask')
 if case['kind']=='zero-budget':need(state['checker_budget']==0 and rec is None,'zero budget')
 counts[expected]+=1;seen.add((row['case'],row['policy']));bycase.setdefault(row['case'],[]).append(tr)
need(len(seen)==64 and len(bycase)==32 and counts['checker_calls']==32,'quotient counts')
for case,twins in bycase.items():
 need(len(twins)==2,'two policy copies');a,b=twins;need(a['state_before']==b['state_before']and a['terminal_class']==b['terminal_class']and a['checker_calls']==b['checker_calls'],'policy agreement')
 if a['checker_receipt']:need(a['checker_receipt']['raw_stdout_sha256']==b['checker_receipt']['raw_stdout_sha256'],'policy output equality')
model=read(P/'trajectory/model-card-v1.json');need(model['training_effective_sample_size']==0 and model['readiness_gate'] is False,'readiness');need(ev['whole_lineage_holdout']['hidden_ancestry_complete_claim']is False and ev['temporal_holdout']['unseen_research_claim']is False,'holdout scope')
old=read(P/'proposed-records-v1.json')['records'][0];new=read(P/'proposed-records-v2.json')['records'][0];changed={k for k in set(old)|set(new)if old.get(k)!=new.get(k)}
need(changed<={'schema','title','reviewed_verdict','root_adjudication_required','independent_review_depth','independent_review_required'},'only qualified inherited metadata changed')
result=dict(schema='Theory413IndependentTrajectoryReview-v1',status='PASS',automatic_promotions=0,root_adjudicated=False,primary_evaluation=pin(P/'trajectory/evaluation-v1.json'),canonical_index=pin(P/'trajectory/canonical-trajectories-v1.json.gz'),frozen_suite=pin(P/'frozen-suite-v1.json'),raw_traces=64,conditioned_typed_states=32,actual_checker_calls=32,executed_operational_families=4,unexecuted_benchmark_labels=4,checked_transitive_pin_paths=len(pins),terminal_counts=dict(counts),two_policy_equal_checker_budgets=True,scan_work_independently_reconstructed=True,prestates_and_output_content_verified=True,prospective_partials_verified=True,training_ESS=0,readiness_gate=False,leakage_audit='Exact caller-provided service IDs and request schemas select actions; output, target, and verdict do not enter the selector. The policy is conditioned and cannot infer mathematical intent. Temporal masks remove all four candidate contracts; operational-family masks do not remove their complete literature/history ancestry. Companion policies and outputs are not independent samples.',metadata_qualification=pin(P/'record-metadata-qualification-v1.json'),changed_record_fields=sorted(changed),metadata_repair_changes_arithmetic=False,additional_wording_qualification='The primary current-producer summary uses entropy contraction. The actual analytic result used here is differential-entropy convergence with its uniform-integrability and tail hypotheses; no monotonic entropy contraction is inferred.',independent_proof_credit='No new research theorem, training example or whole-parent closure comes from this structural/runtime reconstruction.')
dump(D/'independent-trajectory-review-v1.json',result);print(json.dumps(dict(status='PASS',traces=64,states=32,calls=32,pin_paths=len(pins))))
