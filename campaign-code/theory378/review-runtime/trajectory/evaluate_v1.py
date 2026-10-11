"""Fresh advisory deterministic trajectory evaluation; never atlas admission."""
from pathlib import Path
import hashlib,json,subprocess,sys,time,copy,re
R=Path(__file__).resolve().parents[4];D=Path(__file__).resolve().parent;C=R/'campaign-code/theory378'
def pin(p):
 b=p.read_bytes();return {'path':str(p.relative_to(R)),'bytes':len(b),'sha256':hashlib.sha256(b).hexdigest()}
def canon(x):return json.dumps(x,sort_keys=True,separators=(',',':'),allow_nan=False).encode()
def load(p):return json.loads((C/p).read_text())
families=[
 {'id':'integral-cochain-correction','lineage':'integral-normalization','description':'integral cochain correction coefficient bound','impl':'integral-history/finite_cochain_v1.py','args':['correct','--input','{input}'],'positive':'integral-history/native-correction-input-v1.json','changed':'integral-history/native-correction-changed-input-v1.json'},
 {'id':'rational-exterior-kernel','lineage':'integral-higher-relations','description':'rational exterior module kernel signs syzygy','impl':'integral-history/finite_cochain_v1.py','args':['exterior','--input','{input}'],'positive':'integral-history/exterior-input-v1.json','changed':'integral-history/exterior-changed-input-v1.json'},
 {'id':'supplied-cycle-Gram','lineage':'geometric-compiler-cycle-observer','description':'rational coordinates supplied cycle Gram pairings','impl':'geometry/cycle_gram_checker_v1.py','args':['{input}'],'positive':'geometry/gram-E-square-index3-v1.json','changed':'geometry/gram-full-CM-fourth-observer-v1.json'},
 {'id':'finite-entropy-defect','lineage':'RDIC-finite-entropy','description':'finite entropy BKM comparison defect','impl':'analytic/analytic_receivers_v1.py','args':['--input','{input}'],'positive':'analytic/entropy-input-v1.json','changed':'analytic/entropy-changed-input-v1.json'}]
cases=[]
for f in families:
 f['schema']=load(f['positive'])['schema'];f['implementation']=pin(C/f['impl']);f['source_fixtures']=[pin(C/f[k])for k in ['positive','changed']]
 for role in ('positive','changed'):
  inp=load(f[role]);cases.append({'id':f['id']+'--'+role,'family':f['id'],'lineage':f['lineage'],'role':role,'question':f['description'],'input':inp})
 inp=copy.deepcopy(load(f['positive']))
 if f['id']=='integral-cochain-correction':inp['g_norm_bound']='-1'
 elif f['id']=='rational-exterior-kernel':inp['variables']=0
 elif f['id']=='supplied-cycle-Gram':inp['gram']=[[0 for _ in row]for row in inp['gram']]
 else:inp['r']='4/3'
 cases.append({'id':f['id']+'--hostile','family':f['id'],'lineage':f['lineage'],'role':'hostile','question':f['description'],'input':inp})
# One external-schema hostile is no-path only within this frozen portfolio.
cases.append({'id':'missing-Hodge-source--hostile','family':'missing-producer-control','lineage':'geometric-compiler-cycle-observer','role':'hostile','question':'Construct algebraic Hodge cycle from a complex period','input':{'schema':'UnsuppliedCycleFromComplexPeriod-v1','period':'1'}})
policies=['schema-first-then-id','lexical-overlap-then-id'];budget=2
freeze={'schema':'Theory378AdvisoryTrajectoryFreeze-v1','status':'FROZEN-BEFORE-EXECUTION','automatic_promotions':0,'families':families,'cases':cases,'policies':policies,'checker_budget_per_question_per_policy':budget,'typed_schema_gate':'exact schema only; no source card casting','untrusted_ranking_authority':'candidate order only; exact checker or schema gate decides','baseline_commit':subprocess.check_output(['git','rev-parse','HEAD'],cwd=R,text=True).strip(),'evaluator':pin(Path(__file__))}
fp=D/'frozen-v1.json';fp.write_text(json.dumps(freeze,indent=2)+'\n');freeze_pin=pin(fp)
outputs=[]
for case in cases:
 for policy in policies:
  tokens=set(re.findall(r'[a-z]+',case['question'].lower()))
  if policy.startswith('schema'):
   ranked=sorted(families,key=lambda f:(f['schema']!=case['input']['schema'],f['id']))
  else:
   ranked=sorted(families,key=lambda f:(-len(tokens&set(re.findall(r'[a-z]+',f['description'].lower()))),f['id']))
  trace=[];calls=0;accepted=False
  ip=D/(case['id']+'-input.json');ip.write_bytes(canon(case['input']))
  for f in ranked:
   if f['schema']!=case['input']['schema']:
    trace.append({'action':f['id'],'feedback':'typed-schema-rejection','checker_calls':0});continue
   if calls>=budget:
    trace.append({'action':f['id'],'feedback':'budget-stop','mathematical_obstruction_claimed':False});break
   assert pin(C/f['impl'])==f['implementation'];calls+=1
   cmd=[sys.executable,str(C/f['impl']),*[str(ip)if a=='{input}'else a for a in f['args']]]
   t=time.monotonic();result=subprocess.run(cmd,cwd=R,text=True,capture_output=True,timeout=20);elapsed=time.monotonic()-t
   assert pin(C/f['impl'])==f['implementation'];out=json.loads(result.stdout)
   assert out.get('automatic_promotions')==0
   if result.returncode==0:
    feedback='checked-instance';accepted=True
   elif result.returncode==2 and out.get('status') in ('guard-rejected','rejected','GUARD_REJECTED'):
    feedback='guard-rejected'
   else:raise AssertionError((case['id'],result.returncode,result.stdout,result.stderr))
   trace.append({'action':f['id'],'feedback':feedback,'checker_calls':1,'exit_code':result.returncode,'elapsed_seconds':elapsed,'output':out,'stderr':result.stderr})
   if accepted:break
  expected=case['role']!='hostile';assert accepted==expected,(case['id'],policy,trace)
  outputs.append({'case':case['id'],'canonical_family':case['family'],'lineage':case['lineage'],'policy':policy,'question':case['question'],'input':pin(ip),'proposal_order':[f['id']for f in ranked],'checker_budget':budget,'checker_calls':calls,'accepted_instance':accepted,'hostile_abstention':case['role']=='hostile' and not accepted,'trace':trace,'automatic_promotions':0,'advisory_only':True})
assert pin(fp)==freeze_pin
jsonl=D/'trajectories-v1.jsonl';jsonl.write_text(''.join(json.dumps(x,sort_keys=True)+'\n'for x in outputs))
counts={p:{'questions':len(cases),'accepted_instances':sum(x['accepted_instance']for x in outputs if x['policy']==p),'hostile_abstentions':sum(x['hostile_abstention']for x in outputs if x['policy']==p),'checker_calls':sum(x['checker_calls']for x in outputs if x['policy']==p),'checker_budget_per_question':budget}for p in policies}
receipt={'schema':'Theory378FreshTrajectoryEvaluation-v1','status':'PASS','freeze':freeze_pin,'trajectories':pin(jsonl),'policy_results':counts,'automatic_promotions':0,'canonical_mathematical_families':4,'distinct_missing_producer_control_families':1,'raw_case_count':len(cases),'raw_trace_count':len(outputs),'training_effective_sample_size':0,'training_performed':False,'learned_model_used':False,'reinforcement_readiness':False,'training_readiness_reason':'small correlated implementation smoke corpus; no held-out learned-policy evidence','temporal_holdout':{'status':'UNSCORED','reason':'No trained policy and no temporal training split; all current fixtures are explicitly visible to symbolic baselines.'},'whole_lineage_holdout':{'status':'UNSCORED','reason':'No fitted policy; four canonical families, variants are not independent samples.'},'leakage_audit':{'status':'PASS-DECLARED-VISIBILITY','no_test_independence_claim':True,'input_role_never_used_for_ranking':True,'expected_outcome_used_only_after_execution':True,'all_fixture_variants_grouped_by_family':True},'ranking_gain_claimed':False,'comparison_limit':'Each valid input schema selects one of these four families, so equal results do not estimate learning or ranking performance. This checks guard discipline and literal execution only.','useful_partial_constructions':'Gram rational coordinates, exterior full finite Q kernel, corrected finite cochain and finite entropy comparison remain bounded receiver computations, not missing geometric or analytic constructions.','bounded_no_path':{'case':'missing-Hodge-source--hostile','scope':'these four pinned implementations, exact schema gate, two-checker budget, no model, visible supplied input only','reopen_on':['new source constructor','new reviewed service schema','actual geometric receiver/producer supplied']},'authority':'fresh advisory evaluator; root alone adjudicates publication'}
(D/'evaluation-v1.json').write_text(json.dumps(receipt,indent=2)+'\n');print(json.dumps({'status':'PASS','policy_results':counts,'families':4}))
