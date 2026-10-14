from pathlib import Path
from hashlib import sha256
from collections import Counter
from itertools import zip_longest
import json,gzip,subprocess,time,sys
D=Path(__file__).resolve().parent;ROOT=D.parents[2];T=D/'trajectory';O=D/'responses'
def pin(p):
 p=Path(p);p=p if p.is_absolute()else ROOT/p;b=p.read_bytes();return dict(path=str(p.relative_to(ROOT)),bytes=len(b),sha256=sha256(b).hexdigest())
def dump(p,x):p.write_text(json.dumps(x,indent=2,sort_keys=True)+'\n')
def packed(raw,ext):
 p=O/(sha256(raw).hexdigest()+'.'+ext+'.gz')
 if not p.exists():p.write_bytes(gzip.compress(raw,mtime=0))
 return pin(p)
config=json.loads((ROOT/'theory411-search-current-v1.json').read_bytes());suite=json.loads((D/'frozen-suite-v1.json').read_bytes());assert pin(suite['contracts']['path'])==suite['contracts'];services=json.loads((ROOT/suite['contracts']['path']).read_bytes())['services'];byfamily={s['family']:s for s in services}
def invoke(c):
 s=byfamily[c['family']];assert pin(c['input']['path'])==c['input'];cmd=([str(ROOT/'campaign-code/theory361/run-python.sh'),'-B']if s['environment']=='sage'else['python3','-B'])+[s['implementation']['path'],'--input',c['input']['path']];t=time.monotonic();p=subprocess.run(cmd,cwd=ROOT,capture_output=True,timeout=s['timeout_seconds']);elapsed=time.monotonic()-t
 try:out=json.loads(p.stdout)
 except Exception:raise AssertionError((c['id'],p.returncode,p.stdout[:400],p.stderr[:1000]))
 status='checked'if p.returncode==0 else'guard-rejected'if p.returncode==2 and out.get('status')=='GUARD_REJECTED'else'failed';assert status!='failed',(c['id'],p.returncode,str(out)[:300],p.stderr[:500]);assert out.get('automatic_promotions')==0
 primitive={}
 if 'recorder'in out:primitive={k:out['recorder'][k]for k in['original_steps','local_steps','all_seven_rule_counts']}
 if 'source_steps'in out:primitive.update(source_steps=out['source_steps'],recorder_steps=out['recorder_steps'],rule_counts=out['rule_counts'])
 if 'quadrature_calls'in out:primitive.update(quadrature_calls=out['quadrature_calls'],cutoff=out['cutoff'])
 if 'pair'in out:primitive.update(output_degree=out['degree'],output_cochain_coefficients=len(out['pair']['coarse']))
 if 'relation_coordinates'in out:primitive.update(relation_rank=len(out['relation_coordinates']),factor_count=len(out['function']['factors']),function_degree=out['function']['numerator_degree_before_cancellation'])
 return dict(command=cmd,exit_code=p.returncode,status=status,output_status=out.get('status'),stdout=packed(p.stdout,'json'),stderr=packed(p.stderr,'txt'),raw_stdout_bytes=len(p.stdout),raw_stdout_sha256=sha256(p.stdout).hexdigest(),raw_stderr_bytes=len(p.stderr),wall_seconds=elapsed,primitive_execution_counts=primitive)
audit=[]
for c in suite['malformed_cases']:
 r=invoke(c);assert r['status']=='guard-rejected';audit.append(dict(case=c['id'],input=c['input'],**r));print(c['id'],'REJECT',flush=True)
dump(D/'standalone-runtime-audit-v1.json',dict(schema='Theory412StandaloneRuntimeAudit-v1',status='PASS',automatic_promotions=0,controls=len(audit),cases=audit))
traces=[];results={}
for policy in suite['policies']:
 outcomes=[]
 for c in suite['cases']:
  visible=list(range(len(services)))
  if c['kind']=='temporal':visible=[]
  elif c['kind']=='whole-lineage':visible=[i for i in visible if services[i]['family']!=c['family']]
  order=visible if policy=='typed-forward-full-scan'else list(reversed(visible));matches=[];comparisons=positions=reads=0
  for i in order:
   equal=True
   for a,b in zip([c['service_id']or'no-service',c['input_schema']],[services[i]['id'],services[i]['input_schema']]):
    aa,bb=a.encode(),b.encode();same=True
    for x,y in zip_longest(aa,bb,fillvalue=-1):same=bool(same&(x==y))
    equal=bool(equal&same);comparisons+=1;positions+=max(len(aa),len(bb));reads+=len(aa)+len(bb)
   if equal:matches.append(i)
  assert len(matches)<=1
  budget=0 if c['kind']in['zero-budget','temporal','whole-lineage','benchmark']else 1
  receipt=None;terminal='bounded-no-path';residual='No exact visible action in the pinned three-service slice. Restore its visibility or supply the actual typed native producer.'
  if matches and budget:
   receipt=invoke(c);terminal='invalid'if receipt['status']=='guard-rejected'else'useful-partial'if c['kind']=='partial'else'validated'
   residual='Rejected literal input; correct its actual field/domain/lattice guard.'if terminal=='invalid'else'Detached exact instance established under independent mathematical review; native composition and general geometric/physical comparison remain.'
  elif c['kind']=='zero-budget':residual='Exact typed action is retained; no execution budget was granted. Allocate one checker call.'
  expect='invalid'if c['kind']=='hostile'else'useful-partial'if c['kind']=='partial'else'validated'if c['kind']in['positive','changed']else'bounded-no-path';assert terminal==expect,(c['id'],terminal)
  state=dict(source_interface=c['input_schema'],target_interface='native-tail-unsupplied'if c['kind']=='partial'else c['input_schema'],visible_contracts=visible,checker_budget=budget,coefficient_domain_branch_marking='Exact supplied receiver guards; no transport inferred',residual_ast=dict(kind='receiver-local-missing-producer',text=residual));canonical=lambda x:json.dumps(x,sort_keys=True,separators=(',',':')).encode()
  tr=dict(schema='AtlasTrajectory-v1',trajectory_id=policy+'-'+c['id'],campaign='Theory412',frozen_commit='07182a66fcb5303cf1746ae851e5e5b76b43e08d',origin_class='conditioned-prospective-runtime',family=c['family'],configuration=suite['configuration'],grammar=suite['grammar'],source_interface=state['source_interface'],target_interface=state['target_interface'],initially_visible_atlas_slice=visible,construction_ast=dict(operation='invoke-detached-checker',service=c['service_id'],native_tail='missing'if c['kind']=='partial'else'not-requested'),dependency_partial_order=['strict-request','exact-contract-match','bounded-execution','manual-mathematics-adjudication'],state_before=state,state_before_sha256=sha256(canonical(state)).hexdigest(),actions=[dict(kind='full-scan',policy=policy,field_comparisons=comparisons,utf8_positions=positions,utf8_bytes_read=reads)],checker_request=c['input'],checker_receipt=receipt,terminal_class=terminal,authority_before='candidate',authority_after='runtime-checked-instance-only'if receipt and terminal!='invalid'else'candidate',automatic_promotions=0,manual_decision='pending root',blind=False,learned_model=None,decoding_budget=budget,guard_retention=True,reopening=residual)
  tr.update(atlas=config['current_written_atlas'],grammar=config['current_written_grammar'],coordinates=config['current_written_coordinates'],benchmark=pin('campaign-code/theory412/halo/blind/advisory-packet-v1.json'),environment=dict(executor=pin(D/'run_suite_v1.py'),contracts=suite['contracts'],strict_adapter=pin(D/'strict_adapter_v1.py'),model=None),retained_guards=byfamily[c['family']]['guards']if c['family']in byfamily else['Original native benchmark producer missing.']);tr['state_after']=dict(state,remaining_checker_budget=budget-int(receipt is not None),terminal_class=terminal);tr['state_after_sha256']=sha256(canonical(tr['state_after'])).hexdigest();tp=T/'traces'/(policy+'-'+c['id']+'-v1.json');dump(tp,tr);idx=len(traces);traces.append(tr);outcomes.append(dict(case=c['id'],family=c['family'],terminal_class=terminal,allocated_checker_budget=budget,checker_calls=int(receipt is not None),field_comparisons=comparisons,utf8_positions=positions,utf8_bytes_read=reads,execution=receipt,canonical_trace_index=idx,trace=pin(tp),checker_budget=budget,case_class=c['kind']));print(policy,c['id'],terminal,flush=True)
 results[policy]=dict(outcomes=outcomes,actual_checker_calls=sum(x['checker_calls']for x in outcomes),allocated_checker_budget=sum(x['allocated_checker_budget']for x in outcomes),terminal_classes=dict(Counter(x['terminal_class']for x in outcomes)))
for a,b in zip(*[v['outcomes']for v in results.values()]):
 for k in['case','terminal_class','allocated_checker_budget','checker_calls','field_comparisons','utf8_positions','utf8_bytes_read']:assert a[k]==b[k]
 if a['execution']:
  for k in['raw_stdout_sha256','raw_stdout_bytes','raw_stderr_bytes','primitive_execution_counts']:assert a['execution'][k]==b['execution'][k],(a['case'],k)
p=T/'canonical-trajectories-v1.json.gz';p.write_bytes(gzip.compress((json.dumps(dict(schema='Theory412CanonicalTrajectoryIndex-v1',automatic_promotions=0,training_effective_sample_size=0,raw_records=len(traces),canonical_typed_states=len(suite['cases']),executed_families=3,records=traces),sort_keys=True,separators=(',',':'))+'\n').encode(),mtime=0))
ev=dict(schema='Theory412TrajectoryEvaluation-v1',status='PASS',automatic_promotions=0,frozen_suite=pin(D/'frozen-suite-v1.json'),canonical_trajectories=pin(p),raw_trajectory_records=len(traces),canonical_cases=len(suite['cases']),executed_mathematical_families=3,coarse_ancestry_groups=3,policy_results=results,actual_checker_calls=sum(x['actual_checker_calls']for x in results.values()),training_performed=False,learned_model_used=False,readiness_gate=False,reinforcement_learning=False,return_conditioning=False,ranking_gain_claimed=False,training_effective_sample_size=0,temporal_holdout=dict(result='Remove all current412 services: three bounded abstentions per policy, zero calls.',unseen_research_claim=False),whole_lineage_holdout=dict(result='Remove tested exact operational family: three bounded abstentions per policy, zero calls.',hidden_complete_ancestry_claim=False),leakage_audit=dict(no_fitting=True,no_target_or_output_features_in_selection=True,companions_one_family=True,independent_generalization_claim=False,details=suite['leakage']),equal_checker_budget_comparison='Exact per-case budgets, actual call counts, output hashes, complete literal-scan work, and within-family primitive counters agree for both symbolic policies. No learned improvement claimed.',primitive_budget_limitation='Recorder transition counts, quadrature evaluations, cup coefficient counts and conic factor counts remain heterogeneous; no cross-family unit-cost claim.',useful_partial_constructions='Three successful detached computations per policy keep their missing native continuation. Twins form one mathematical family.',bounded_no_path=dict(configuration=suite['configuration'],grammar=suite['grammar'],visible_slice='three detached candidate services with explicit masks',model=None,budget='one checker call or explicit zero',reopening='Restore action visibility, supply native/receiver adapter, or grant checker budget.'),readiness_failure='Only three operational families and three coarse ancestries; no trained model, independent samples or heldout gain. RL/return conditioning remain closed.')
ev.update(atlas=config['current_written_atlas'],grammar=config['current_written_grammar'],coordinates=config['current_written_coordinates'],canonical_mathematical_families=7,equal_budget_comparison=ev['equal_checker_budget_comparison']);ev['whole_lineage_holdout']['hidden_ancestry_complete_claim']=False;ev['bounded_no_path']['atlas']=ev['atlas'];dump(T/'evaluation-v1.json',ev);print('PASS',len(traces),'traces',ev['actual_checker_calls'],'calls',flush=True)
