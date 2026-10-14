from pathlib import Path
from hashlib import sha256
from itertools import zip_longest
from collections import Counter
import datetime,json,gzip,subprocess,time,sys
D=Path(__file__).resolve().parent;ROOT=D.parents[2];T=D/'trajectory';T.mkdir(exist_ok=True);O=D/'outputs';O.mkdir(exist_ok=True);(T/'traces').mkdir(exist_ok=True)
def pin(p):
 p=Path(p);p=p if p.is_absolute()else ROOT/p;b=p.read_bytes();return dict(path=str(p.relative_to(ROOT)),bytes=len(b),sha256=sha256(b).hexdigest())
def read(p):return json.loads(Path(p).read_bytes())
def dump(p,obj):Path(p).write_text(json.dumps(obj,indent=2,sort_keys=True)+'\n')
def packed(p,raw):p.write_bytes(gzip.compress(raw,mtime=0));return pin(p)
def verify(ref):assert pin(ref['path'])==ref
suite=read(D/'frozen-suite-v2.json');verify(suite['contracts']);cs=read(ROOT/suite['contracts']['path'])['services'];fams=['chow','density','uniform'];services=dict(zip(fams,cs))
previous_evaluation=read(T/'evaluation-v1.json');previous_audit=read(D/'standalone-runtime-audit-v1.json')
def invoke(case,policy):
 if case['family']!='uniform':
  if policy=='standalone':old=next(x for x in previous_audit['cases']if x['case']==case['id']);return {k:v for k,v in old.items()if k not in ['case','input']}
  return next(x for x in previous_evaluation['policy_results'][policy]['outcomes']if x['case']==case['id'])['execution']
 c=services[case['family']];verify(case['input']);cmd=([str(ROOT/'campaign-code/theory361/run-python.sh')]if c['environment']=='sage'else['python3','-B'])+[c['implementation']['path'],'--input',case['input']['path']];start=time.monotonic();p=subprocess.run(cmd,cwd=ROOT,capture_output=True,timeout=c['timeout_seconds']);elapsed=time.monotonic()-start
 out=json.loads(p.stdout);status='checked'if p.returncode==0 else'guard-rejected'if p.returncode==2 and out.get('status')in['rejected','GUARD_REJECTED','guard-rejected']else'execution-failed'
 assert out.get('automatic_promotions')==0 and status!='execution-failed',(case['id'],p.returncode,out)
 primitive={}
 if 'recorder'in out:primitive={k:out['recorder'][k]for k in['original_steps','local_steps','all_seven_rule_counts']}
 if 'quadrature_calls'in out:primitive['quadrature_calls']=out['quadrature_calls']
 if 'equal_in_catalog_Chow'in out:primitive.update(input_coefficients=704,residual_coordinates=174,equal_in_catalog_Chow=out['equal_in_catalog_Chow'])
 if 'full134_class_identity'in out:primitive.update(input_coordinates=134,full134_class_identity=out['full134_class_identity'],signed_ideal_cycles=len(out['signed_ideal_cycles']))
 return dict(command=cmd,exit_code=p.returncode,status=status,stdout=packed(O/(policy+'-'+case['id']+'-stdout-v2.json.gz'),p.stdout),stderr=packed(O/(policy+'-'+case['id']+'-stderr-v2.txt.gz'),p.stderr),raw_stdout_bytes=len(p.stdout),raw_stderr_bytes=len(p.stderr),raw_stdout_sha256=sha256(p.stdout).hexdigest(),wall_seconds=elapsed,primitive_execution_counts=primitive)
# Standalone adapters handle malformed bytes even before public dispatcher parsing.
audit=[]
for case in suite['cases']:
 if case['kind'].startswith('malformed-'):
  r=invoke(case,'standalone');assert r['status']=='guard-rejected';audit.append(dict(case=case['id'],input=case['input'],**r))
dump(D/'standalone-runtime-audit-v2.json',dict(schema='Theory410StandaloneRuntimeAudit-v1',automatic_promotions=0,status='PASS',cases=audit,controls=len(audit)))
print('PASS standalone controls',len(audit),flush=True)
rows=[];policyresults={};executed=set();suitecases=[c for c in suite['cases']if not c['kind'].startswith('malformed-')]
for policy in suite['policies']:
 outcomes=[]
 for case in suitecases:
  vis=list(range(3))
  if case['kind']=='temporal':vis=[]
  if case['kind']=='whole-lineage':vis=[i for i in vis if fams[i]!=case['family']]
  order=vis if policy=='typed-forward-full-scan'else list(reversed(vis))
  request_schema=services[case['family']]['input_schema']if case['family']in services else 'native-benchmark-receiver'
  fields=[case['service_id']or'no-detached-service',request_schema];matches=[];comps=positions=reads=0
  for i in order:
   equal=True
   for a,b in zip(fields,[cs[i]['id'],cs[i]['input_schema']]):
    aa=a.encode();bb=b.encode();same=True
    for x,y in zip_longest(aa,bb,fillvalue=-1):same=bool(same & (x==y))
    equal=bool(equal & same);comps+=1;positions+=max(len(aa),len(bb));reads+=len(aa)+len(bb)
   if equal:matches.append(i)
  assert len(matches)<=1
  budget=0 if case['kind']in['zero-budget','benchmark','temporal','whole-lineage'] else 1
  terminal='bounded-no-path';calls=0;receipt=None;residual='No exact visible producer in frozen candidate slice; restore visibility or supply checked native receiver.'
  if matches and budget:
   receipt=invoke(case,policy);calls=1;executed.add(case['family']);terminal='invalid'if receipt['status']=='guard-rejected'else'useful-partial'if case['kind']=='partial'else'validated'
   residual='Guard rejected the supplied producer; change input only within the literal schema.'if terminal=='invalid'else'Checked supplied instance only. Native composition, family/marking transfer and unsupplied physical receiver remain.'
  elif case['kind']=='zero-budget':residual='Typed detached route retained but execution budget is zero; allocate one checker call to probe it.'
  assert terminal==('invalid'if case['kind']=='hostile'else'useful-partial'if case['kind']=='partial'else'bounded-no-path'if case['kind']in['zero-budget','benchmark','temporal','whole-lineage']else'validated'),case['id']
  state=dict(visible_contracts=vis,source_interface=request_schema,target_interface='native-target-with-missing-tail'if case['kind']=='partial'else request_schema,checker_budget=budget,guards=['exact supplied family','strict typed schema','literal field/domain/marking','automatic_promotions=0'],residual_ast={'kind':'missing-native-or-receiver-adapter','text':residual})
  statehash=sha256(json.dumps(state,sort_keys=True).encode()).hexdigest();path=T/'traces'/(policy+'-'+case['id']+'-v2.json')
  trace=dict(schema='AtlasTrajectory-v1',automatic_promotions=0,trajectory_id=policy+'-'+case['id'],case=case['id'],campaign='Theory410',frozen_commit=read(D/'baseline-pins-v1.json')['baseline_commit'],origin_class='conditioned-prospective-runtime',family=case['family'],atlas=suite['configuration'],grammar=suite['grammar'],coordinate_guard='Only supplied exact receiver, no transferred marking',benchmark='four standing clients / fifteen retained open native gates',environment={'service_contracts':suite['contracts'],'model':'none'},source_interface=request_schema,target_interface=state['target_interface'],construction_ast={'operation':'invoke-detached-checker','service':case['service_id'],'native_tail':'unavailable'if case['kind']=='partial'else'not-requested'},dependency_partial_order=['strict-input','literal-match','bounded-checker','manual-adjudication-pending'],state_before=state,state_before_sha256=statehash,actions=[{'kind':'full-scan','policy':policy,'field_comparisons':comps,'utf8_positions':positions,'utf8_bytes_read':reads}],checker_calls=calls,checker_receipt=receipt,terminal_class=terminal,state_after=dict(state,terminal_class=terminal),authority_before='candidate',authority_after='runtime-checked-instance-only'if calls and terminal!='invalid'else'candidate',manual_mathematical_promotion=False,blindness=False,retrieval=False,model=None,decoding_budget=budget,manual_decision='root admission pending',reopening=residual)
  dump(path,trace);ref=pin(path);rows.append(dict(case=case['id'],policy=policy,family=case['family'],trace=ref));outcomes.append(dict(case=case['id'],case_class='benchmark-sentinel'if case['kind']=='benchmark'else case['kind'],checker_budget=budget,checker_calls=calls,terminal_class=terminal,trace=ref,field_comparisons=comps,utf8_positions=positions,utf8_bytes_read=reads,execution=receipt))
  print(policy,case['id'],terminal,flush=True)
 policyresults[policy]=dict(outcomes=outcomes,actual_checker_calls=sum(o['checker_calls']for o in outcomes),allocated_checker_budget=sum(o['checker_budget']for o in outcomes),terminal_classes={k:sum(o['terminal_class']==k for o in outcomes)for k in['validated','useful-partial','invalid','bounded-no-path']})
# Same mathematical calls and finite primitive counters, not merely declared equal budgets.
equal=[]
for a,b in zip(*[p['outcomes']for p in policyresults.values()]):
 for key in['case','checker_budget','checker_calls','terminal_class','field_comparisons','utf8_positions','utf8_bytes_read']:assert a[key]==b[key],(a['case'],key)
 if a['execution']:
  for key in['raw_stdout_sha256','raw_stdout_bytes','raw_stderr_bytes','primitive_execution_counts']:assert a['execution'][key]==b['execution'][key],(a['case'],key)
 equal.append(a['case'])
index=dict(schema='Theory410CanonicalTrajectoryIndex-v1',automatic_promotions=0,companion_receipts_grouped=True,training_effective_sample_size=0,raw_records=len(rows),canonical_typed_states=len(suitecases),executed_families=len(executed),records=rows)
idx=T/'canonical-trajectories-v2.json.gz';packed(idx,(json.dumps(index,sort_keys=True,separators=(',',':'))+'\n').encode())
eval=dict(schema='Theory410TrajectoryEvaluation-v1',status='PASS',automatic_promotions=0,frozen_suite=pin(D/'frozen-suite-v2.json'),training_performed=False,learned_model_used=False,readiness_gate=False,reinforcement_learning=False,return_conditioning=False,ranking_gain_claimed=False,training_effective_sample_size=0,canonical_metadata_complete=True,canonical_trajectories=pin(idx),raw_trajectory_records=len(rows),canonical_cases=len(suitecases),canonical_mathematical_families=len(set(r['family']for r in rows)),executed_mathematical_families=len(executed),policy_results=policyresults,actual_checker_calls=sum(p['actual_checker_calls']for p in policyresults.values()),leakage_audit=dict(companions_one_family=True,no_fitting=True,no_target_or_output_features_in_selection=True,independent_generalization_claim=False,details=suite['leakage']),temporal_holdout=dict(unseen_research_claim=False,result='Remove all410 checked actions; bounded abstention without calls.'),whole_lineage_holdout=dict(hidden_ancestry_complete_claim=False,result='Remove the exact tested action family; bounded abstention without calls. Common recorder ancestry remains, so no complete hidden ancestry claim.'),bounded_no_path=dict(atlas=suite['configuration'],grammar=suite['grammar'],visible_slice='three detached candidate families, explicit masks',model='none',budget='one actual checker except zero-budget/holdout/benchmark',reopening='Restore exact checked action, supply actual native receiver/marking, or increase explicitly exhausted budget.'),equal_budget_comparison='Both policies use the same per-case budget, actual checker count, strict inputs, output hashes, literal-field comparisons, UTF8 positions/reads and within-family measured primitive counts. All equalities checked.',primitive_budget_limitation='Chow fixed352/40/134 coefficient counts, density quadrature callback evaluations, recorder exact source/local transitions. These heterogeneous counters are reported separately, not converted into one cross-family cost. Wall times are observations and need not match.',useful_partial_constructions='Three successful detached computations retain a named missing native continuation each; policy twins count once.',readiness_failure='No training, no fitted model, three executed operational families; old Mellin ancestry and the uniform recorder modes are grouped, not independent examples; no learned holdout advantage or independent-generalization evidence.')
eval['selective_reexecution']={'previous_evaluation':pin(T/'evaluation-v1.json'),'new_actual_policy_checker_calls':10,'preserved_previous_policy_checker_calls':20,'changed_family':'uniform','original_trace_arithmetic_unchanged_expected':True};dump(T/'evaluation-v2.json',eval);print('PASS trajectory',len(rows),'traces',eval['actual_checker_calls'],'checker calls',flush=True)
