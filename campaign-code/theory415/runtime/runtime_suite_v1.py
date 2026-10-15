"""Prospectively frozen typed-state evaluation; no learned model or admission."""
from pathlib import Path
from hashlib import sha256
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
import json,gzip,subprocess,time,sys,copy,importlib.util
D=Path(__file__).resolve().parent;ROOT=D.parents[2]
def pin(p):
 p=Path(p);p=p if p.is_absolute()else ROOT/p;b=p.read_bytes();return dict(path=str(p.relative_to(ROOT)),bytes=len(b),sha256=sha256(b).hexdigest())
def read(p):return json.loads((ROOT/p).read_bytes())
def put(n,x):
 p=D/n;p.parent.mkdir(parents=True,exist_ok=True);b=(json.dumps(x,sort_keys=True,indent=2)+'\n').encode();p.write_bytes(gzip.compress(b,mtime=0)if p.suffix=='.gz'else b);return pin(p)
S=read(str((D/'candidate-service-contract-proposals-v1.json').relative_to(ROOT)))['services'];F={s['family']:s for s in S}
ANCESTRY={'principal':'geometry','catalog-principal':'geometry','classical-order':'probability','selected-entropy':'probability','branch-poles':'geometry','binary-multiplication':'arithmetic','gem-interval':'probability','recorder-principal':'geometry+arithmetic'}
def freeze():
 cases=[]
 for s in S:
  for kind,key in [('changed','runtime_changed'),('hostile','hostile'),('temporal','runtime_changed'),('whole-lineage','runtime_changed'),('zero-budget','runtime_changed')]+([('literal-partial','bounded_partial')]if'bounded_partial'in s else[]):
   visible=[q['id']for q in S if kind!='temporal'and not(kind=='whole-lineage'and ANCESTRY[q['family']]==ANCESTRY[s['family']])]
   cases.append(dict(id=s['family']+'-'+kind,family=s['family'],kind=kind,input=s[key],request_contract=dict(service=s['id'],input_schema=s['input_schema']),visible_actions=visible,checker_budget=0 if kind=='zero-budget'else 1))
 for name,kind in [('fresh-positive','changed'),('fresh-negative-seed','changed'),('global-one','literal-partial'),('local-recorder-stop','literal-partial'),('nonrelation-even-at-zero','hostile'),('global-zero','zero-budget'),('fresh-positive','temporal'),('fresh-positive','whole-lineage')]:
  cases.append(dict(id='native-'+name+'-'+kind,family='recorder-principal',kind=kind,native_case=name,visible_actions=[]if kind in['temporal','whole-lineage']else['literal-recorder-product415','recorded-principal-power415'],checker_budget=0 if kind=='zero-budget'else 1 if name=='global-one'else 2))
 return put('trajectory/frozen-suite-v1.json',dict(schema='Theory415FrozenTrajectorySuite-v1',before_execution=True,cases=cases,contracts=pin(D/'candidate-service-contract-proposals-v1.json'),native_cases=pin(D/'native/frozen-independent-cases-v1.json'),policies=['typed-forward-full-scan','typed-reverse-full-scan'],ancestry=ANCESTRY,automatic_promotions=0,conditioning='Requests explicitly name current local contracts; not blind research discovery.',leakage='Selectors see only request contract, visible signatures and remaining budget. Outcome labels and response bytes excluded. No training; companion and scalar variations one family.'))
def invoke(s,request,label):
 assert pin(request['path'])==request
 cmd=([str(ROOT/'campaign-code/theory361/run-python.sh'),'-B']if s['environment']=='sage'else['python3','-B'])+[s['implementation']['path'],'--input',request['path']]
 start=time.monotonic();p=subprocess.run(cmd,cwd=ROOT,capture_output=True,timeout=s['timeout_seconds']);out=json.loads(p.stdout)
 assert p.returncode==0 or(p.returncode==2 and out.get('status')=='GUARD_REJECTED'),(label,p.returncode,p.stdout[:200],p.stderr[:500])
 receipt=put('responses/'+label+'-v1.json.gz',dict(command=cmd,exit_code=p.returncode,stdout=out,stderr=p.stderr.decode(),wall_seconds=time.monotonic()-start))
 costs={k:out[k]for k in ['source_steps','recorder_steps','rule_counts','quadrature_calls','cutoff','precision_bits','bits_used','normalizer_interval']if k in out}
 return dict(receipt=receipt,exit_code=p.returncode,output_status=out.get('status'),output_sha256=sha256(p.stdout).hexdigest(),primitive_costs=costs)
def detached(case,policy):
 selected=[];comparisons=bytes_read=0
 order=S if policy=='typed-forward-full-scan'else list(reversed(S))
 for s in order:
  if s['id']not in case['visible_actions']:continue
  matches=[]
  for a,b in [(case['request_contract']['service'],s['id']),(case['request_contract']['input_schema'],s['input_schema'])]:
   matches.append(a==b);comparisons+=1;bytes_read+=len(a.encode())+len(b.encode())
  if all(matches):selected.append(s)
 assert len(selected)<=1
 result=None;terminal='bounded-no-path'
 if selected and case['checker_budget']:
  result=invoke(selected[0],case['input'],policy+'-'+case['id'])
  terminal='invalid'if result['exit_code']==2 else'useful-partial'if result['output_status']in['BUDGET_EXHAUSTED','NEEDS_MORE_BITS','UNCONSTRUCTED-RELATION']else'validated'
 expected='invalid'if case['kind']=='hostile'else'useful-partial'if case['kind']=='literal-partial'else'validated'if case['kind']=='changed'else'bounded-no-path'
 assert terminal==expected,(case['id'],terminal,expected,result)
 return dict(terminal_class=terminal,checker_calls=int(result is not None),execution=result,primitive_costs=result['primitive_costs']if result else{},selection_cost=dict(signature_comparisons=comparisons,utf8_bytes_read=bytes_read),useful_partial_count=int(terminal=='useful-partial'))
def native(case,policy):
 sys.path.insert(0,str(D));sys.path.insert(0,str(ROOT/'apoly'));import current_atlas_search_415 as r
 doc=read(str((D/'native/candidate-admission-v1.json').relative_to(ROOT)));r.validate_admission(doc,candidate=True);C=r.component(doc)
 frozen=read(str((D/'native/frozen-independent-cases-v1.json').relative_to(ROOT)));z=next(x for x in frozen['cases']if x['name']==case['native_case'])
 if not case['visible_actions']or not case['checker_budget']:return dict(terminal_class='bounded-no-path',checker_calls=0,execution=None,primitive_costs={},selection_cost=dict(signature_comparisons=len(case['visible_actions'])),useful_partial_count=0)
 # Both typed symbolic scans produce the same dependency order. Neither can
 # invoke the second rule before its actual intermediate exists.
 eng=C.engine(z['given']);r.verify_engine(eng,doc);goal=frozen['explicit_goal'];plan=eng.plan(goal,max_steps=2);counters=dict(recorder_invocations=0,principal_constructor_attempts=0)
 a,b=C.recorder.execute,C.principal.construct
 def rec(x):counters['recorder_invocations']+=1;return a(x)
 def principal(x):counters['principal_constructor_attempts']+=1;return b(x)
 C.recorder.execute=rec;C.principal.construct=principal
 try:out=eng.execute(plan,goal=goal,reviewer='Theory415-trajectory-review',evidence='runtime/trajectory/frozen-suite-v1.json',checker_budget=case['checker_budget'])
 finally:C.recorder.execute=a;C.principal.construct=b
 r.verify_engine(eng,doc)
 counters.update(source_steps=0,recorder_steps=0)
 for event in out['events']:
  v=event['result']['value'];operand=v.get('execution',v.get('partial',{}))
  for k in ['source_steps','recorder_steps']:counters[k]+=operand.get(k,0)
 terminal='validated'if out['status']=='constructed'else'useful-partial'if out['status']=='budget-stop'else'invalid'
 assert terminal==('validated'if case['kind']=='changed'else'useful-partial'if case['kind']=='literal-partial'else'invalid')
 result=put('responses/'+policy+'-'+case['id']+'-v1.json.gz',dict(plan=plan,result=out,primitive_costs=counters))
 return dict(terminal_class=terminal,checker_calls=out['checker_calls'],execution=result,primitive_costs=counters,selection_cost=dict(signature_comparisons=2),useful_partial_count=len(out['partial_constructions']),literal_incomplete_output=out['status']=='budget-stop')
def run():
 suite=read(str((D/'trajectory/frozen-suite-v1.json').relative_to(ROOT)));assert pin(suite['contracts']['path'])==suite['contracts'];mal=read(str((D/'detached-suite-v1.json').relative_to(ROOT)))['malformed_cases']
 def bad(c):
  z=invoke(F[c['family']],c['input'],'malformed-'+c['id']);assert z['exit_code']==2;return dict(case=c['id'],**z)
 with ThreadPoolExecutor(max_workers=4)as pool:audit=list(pool.map(bad,mal))
 put('standalone-runtime-audit-v1.json',dict(schema='Theory415StandaloneRuntimeAudit-v1',status='PASS',controls=len(audit),cases=audit,automatic_promotions=0))
 cfg=read(str((D/'search-current-snapshot-v1.json').relative_to(ROOT)));traces=[];outcomes={}
 for policy in suite['policies']:
  rows=[]
  for c in suite['cases']:
   result=native(c,policy)if c['family']=='recorder-principal'else detached(c,policy)
   before={k:v for k,v in c.items()if k not in['kind','native_case','id']};after=dict(remaining_checker_budget=c['checker_budget']-result['checker_calls'],terminal=result['terminal_class'],retained_residual='General AST, reusable continuation, wider geometric marking, actual infinite random input and atomic multi-file history remain outside these local contracts.')
   tr=dict(schema='AtlasTrajectory-v1',trajectory_id=policy+'-'+c['id'],campaign='Theory415',case=c['id'],policy=policy,family=c['family'],ancestry=ANCESTRY[c['family']],origin_class='conditioned-prospective-runtime',frozen_commit=read(str((D/'baseline-pins-v1.json').relative_to(ROOT)))['commit'],configuration=pin(D/'search-current-snapshot-v1.json'),atlas=cfg['current_written_atlas'],grammar=cfg['current_written_grammar'],coordinates=cfg['current_written_coordinates'],frozen_question=pin(D/'trajectory/frozen-suite-v1.json'),state_before=before,state_before_sha256=sha256(json.dumps(before,sort_keys=True).encode()).hexdigest(),state_after=after,state_after_sha256=sha256(json.dumps(after,sort_keys=True).encode()).hexdigest(),construction_ast={'operation':'compose','rules':c['visible_actions']}if c['family']=='recorder-principal'else{'operation':'invoke-detached-checker','contract':c['request_contract']},dependency_partial_order=['strict-input','typed-plan','object-bound-execution','manual-mathematics-adjudication'],source_interface=c.get('request_contract',{'raw_types':['BinaryProductRequest415','PrincipalRelation60Seed415']}),target_interface='PrincipalPower60_415'if c['family']=='recorder-principal'else F[c['family']]['output_schema'],initially_visible_atlas_slice=c['visible_actions'],decoding_budget=c['checker_budget'],automatic_promotions=0,learned_model=None,authority_before='candidate',authority_after='runtime-checked-instance-only',manual_decision='pending root',manual_mathematical_promotion=False,environment=dict(executor=pin(Path(__file__)),contracts=suite['contracts'],strict_adapter=pin(D/'strict_adapter_v1.py'),model=None),retained_guards=['No candidate public admission; exact source and receiver bounds; inner partial status survives outer checked response.'],**result)
   ref=put('trajectory/traces/'+policy+'-'+c['id']+'-v1.json',tr);traces.append(dict(case=c['id'],policy=policy,family=c['family'],trace=ref));rows.append(dict(case=c['id'],**result));print(policy,c['id'],result['terminal_class'],flush=True)
  outcomes[policy]=rows
 for a,b in zip(*outcomes.values()):
  for k in ['case','terminal_class','checker_calls','primitive_costs','selection_cost','useful_partial_count']:assert a[k]==b[k],(a['case'],k)
  if isinstance(a['execution'],dict)and'output_sha256'in a['execution']:assert a['execution']['output_sha256']==b['execution']['output_sha256']
 index=put('trajectory/canonical-trajectories-v1.json.gz',dict(schema='Theory415CanonicalTrajectoryIndex-v1',records=traces,raw_records=len(traces),canonical_typed_states=len(suite['cases']),training_effective_sample_size=0,companion_receipts_grouped=True,automatic_promotions=0))
 put('trajectory/evaluation-v1.json',dict(schema='Theory415TrajectoryEvaluation-v1',status='PASS',automatic_promotions=0,canonical_trajectories=index,raw_trajectory_records=len(traces),canonical_cases=len(suite['cases']),executed_mathematical_families=8,coarse_ancestry_groups=3,policy_results=outcomes,actual_checker_calls=sum(r['checker_calls']for rows in outcomes.values()for r in rows),training_performed=False,learned_model_used=False,training_effective_sample_size=0,readiness_gate=False,reinforcement_learning=False,return_conditioning=False,ranking_gain_claimed=False,temporal_holdout='All current415 actions masked; bounded abstention, not unseen research evidence.',whole_lineage_holdout='All current operational siblings sharing geometry/probability/arithmetic ancestry masked; native masks both geometry and arithmetic. Not a complete historical research lineage split.',leakage_audit=suite['leakage'],equal_budget_comparison='Both symbolic scans use identical per-state callback budgets, output digests and literal primitive counts. Callback costs are not comparable to recorder steps or across unrelated mathematical families.',useful_partials='Global one-call execution retains actual recorded product; local recorder budget retains incomplete work and no forged product. Finite GEM precision retains actual interval or request for more bits.',readiness_failure='No fitted model, trainingESS0, no independent held-out ranking gain; RL closed.',atlas=cfg['current_written_atlas'],grammar=cfg['current_written_grammar'],coordinates=cfg['current_written_coordinates'],bounded_no_path=dict(visible_slice='Frozen7detached plus actual2rule component with explicit masks',model=None,budget='0,1or2 exact callbacks',reopening='Restore missing visible contract, supply real typed producer, or raise explicit local/global budget.')))
if __name__=='__main__':
 if sys.argv[1:] == ['freeze']:freeze()
 elif sys.argv[1:] == ['run']:run()
 else:raise SystemExit('freeze or run')
