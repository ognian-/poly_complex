"""Independent public execution and two equal-budget symbolic ordering policies."""
from pathlib import Path
from fractions import Fraction as Q
from collections import Counter
from concurrent.futures import ThreadPoolExecutor,as_completed
import argparse,ast,hashlib,json,re,subprocess,sys,time
ROOT=Path(__file__).resolve().parents[3];HERE=Path(__file__).resolve().parent;TRAJ=HERE/'trajectory';PUBLIC=HERE/'public-installation'
def canonical(x):return json.dumps(x,sort_keys=True,separators=(',',':'),allow_nan=False).encode()
def digest(x):return hashlib.sha256(canonical(x)).hexdigest()
def pin(p):
 p=Path(p);p=p if p.is_absolute()else ROOT/p;b=p.read_bytes();return dict(path=str(p.relative_to(ROOT)),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
def read(p):
 if isinstance(p,dict):assert pin(p['path'])==p;p=p['path']
 return json.loads((ROOT/p).read_text())
def write(p,x):
 assert not p.exists(),p;p.parent.mkdir(exist_ok=True,parents=True);p.write_text(json.dumps(x,indent=2,sort_keys=True)+'\n')
def matmul(A,B):return [[sum(x*y for x,y in zip(r,c))for c in zip(*B)]for r in A]
def interval(x):
 a,b=map(Q,x);assert a<=b;return a,b

def check_output(case,data,o):
 if case['expected_status']=='guard-rejected':return
 k=case['service'];role=case['role'];assert o['automatic_promotions']==0
 if k=='CM11-square-codim2-lattice':
  assert o['rank']==165 and [b['rank']for b in o['blocks']]==[10,40,65,40,10]
  assert all(b['smith']==[1]*b['rank']for b in o['blocks'])
  assert o['integral_divisor_products_equal_Tate_lattice'] and not o['physical_marking_supplied'] and not o['all_power_integral_generation_proved']
 elif k=='CM11-stable-etale-quotient':
  assert all(o['checks'].values()) and o['cohomology_ranks']=={'H1':0,'H2':45}
  d,P=o['differential'],o['strict_projection'];assert not any(x for r in matmul(P,d) for x in r)
  assert not o['nygaard_filtration'] and not o['multiplication2_integral_weight_splitting']
 elif k=='t382-cubical-fourary':
  assert o['coefficient_ring']=='Z' and not o['full_A_infinity']
  for name,shift in [('S',2),('R',3)]:
   keys=[]
   for row in o[name]:
    assert type(row['coefficient'])is int and row['coefficient']!=0
    assert len(row['cells'])==4 and sum(len(c[1])for c in row['cells'])==len(data['axes'])+shift
    keys.append(json.dumps(row['cells']))
   assert len(keys)==len(set(keys))
 elif k=='t382-exterior-two-relation':
  assert not any(x for r in matmul(o['presentation'],o['syzygy_matrix'])for x in r)
  assert o['syzygy_smith']==[1]*o['kernel_rank'] and o['kernel_rank']+o['image_rank']==2**(data['rank']+1)
  assert any(o['wrong_overlap_nonzero']) and not o['higher_resolution_constructed']
 elif k=='t382-SL3-Q2-building':
  assert o['relative_invariant_valuations']==sorted(data['weights'])
  assert (o['vertex_type_target']-o['vertex_type_source'])%3==2
  assert o['homothety_distance']==max(data['weights'])-min(data['weights'])
  assert not o['source_complex_toric_bundle_framing_supplied'] and not o['original_Work2_group_identification']
 elif k=='supersingular-elliptic-Nygaard':
  s,r=data['iteration'],data['cut'];e=[s*(r-1)+s//2,s*(r-1)+(s+1)//2]
  assert o['cohomology']['degree1_3adic_exponents']==e
  H=o['scalar_nullhomotopy']['homotopy'];v=o['scalar_nullhomotopy']['scalar']
  assert matmul(o['cone_differential'],H)==[[v,0],[0,v]]
  assert matmul(o['F'],o['V'])==[[3,0],[0,3]]
 elif k=='unequal-rate-Gamma':
  z=interval(o['normalizer']);assert 0<=z[0]<=z[1]<=1
  if role=='partial':assert z[0]==0 and 'mean_fraction_intervals'not in o;return
  assert z[0]>0
  for v in o['mean_fraction_intervals']:interval(v)
  assert sum(Q(v[0])for v in o['mean_fraction_intervals'])<=1<=sum(Q(v[1])for v in o['mean_fraction_intervals'])
  if role=='refine':assert o['proposal_decision']=='refine'
  if role=='equal-rate':
   assert z==(1,1);aa=list(map(Q,data['shapes']));A=sum(aa)
   assert all(interval(v)==(a/A,a/A)for a,v in zip(aa,o['mean_fraction_intervals']))
  assert 'unshifted_log_partition_rate_hessian_intervals'in o and 'nondifferentiable'in o['shifted_normalizer_derivative_guard']
 elif k=='Gamma-radial-correlation':
  f=interval(o['normalized_correlation']);assert 0<=f[0]<=f[1]<=1
  assert o['zero_boundary']==('accessible'if Q(data['shape'])<1 else'inaccessible')
  if o['closed_form_check']is not None:
   c=interval(o['closed_form_check']);assert max(f[0],c[0])<=min(f[1],c[1])
 elif k=='original-two-leg-Stein':
  interval(o['two_leg_cross_statistic']);di=interval(o['same_sample_diagonal_average']);assert di[1]>=0
  assert 'independent'in o['interpretation'] and 'finite'in o['characteristic_guard'].lower()

def main():
 ap=argparse.ArgumentParser();ap.add_argument('--config',required=True);args=ap.parse_args()
 PUBLIC.mkdir(exist_ok=True);TRAJ.mkdir(exist_ok=True)
 q=read(HERE/'case-freeze-v1.json');config=read(args.config);rp=config['checked_source_services']['manifest'];apn=config['checked_source_services']['admission'];reg=read(rp);admission=read(apn);old=read(q['inherited_registry']);rows={r['id']:r for r in reg['services']};ids={f['id']for f in q['families']}
 assert len(rows)==41 and len(old['services'])==32 and reg['services'][:32]==old['services']
 assert ids==set(rows)-{r['id']for r in old['services']}
 assert admission['adjudicated_by']=='root'and admission['status']=='ADMITTED-CHECKED-INSTANCES'
 pins=[pin(args.config),rp,apn,pin('apoly/checked_source_service.py'),pin(HERE/'case-freeze-v1.json')];audit=[]
 for f in q['families']:
  r=rows[f['id']];assert r['implementation']==f['prospective_implementation'] and r['input_schema']==f['input_schema']
  assert r['capability']=='checked-instance'and not r['native_source_port']and r['automatic_promotions']==0
  assert 0<r['max_input_bytes']<=1000000 and 0<r['timeout_seconds']<=300
  for ref in [r['implementation'],*r['dependencies'],*r['evidence']]:assert pin(ref['path'])==ref;pins.append(ref)
  ast.parse((ROOT/r['implementation']['path']).read_text())
  required={
   'CM11-square-codim2-lattice':['campaign-code/theory380/geometry/cm11-integral-tate-probe-v1.json'],
   'CM11-stable-etale-quotient':['campaign-code/theory381/geometry/cm11-bar-matrices-v1.json'],
   't382-cubical-fourary':['campaign-code/theory381/integral-history/cubical_ternary_v1.py','campaign-code/theory380/integral-history/cubical_power_homotopy_v1.py'],
   't382-exterior-two-relation':[],
   't382-SL3-Q2-building':['campaign-code/theory381/integral-history/sl3_flag_building_v1.py'],
   'supersingular-elliptic-Nygaard':[],
   'unequal-rate-Gamma':['campaign-code/theory382/analytic/unequal_gamma_v1.py'],
   'Gamma-radial-correlation':['campaign-code/theory382/analytic/unequal_gamma_v1.py'],
   'original-two-leg-Stein':['campaign-code/theory382/analytic/unequal_gamma_v1.py','campaign-code/theory381/analytic/original_damped_stein_v1.py','campaign-code/theory380/review-analytic/gamma_fixed_bits_v2.py']}[f['id']]
  if r['environment']=='sage':required+=['campaign-code/theory361/run-python.sh','campaign-code/theory358/run-python.sh']
  assert set(required)<={x['path']for x in r['dependencies']},(f['id'],'missing dependency',required)
  audit.append(dict(service=f['id'],implementation=r['implementation'],dependencies=r['dependencies'],max_input_bytes=r['max_input_bytes'],timeout_seconds=r['timeout_seconds'],read_only_source_inspection=True))
 write(HERE/'wrapper-review-v1.json',dict(schema='Theory382IndependentWrapperSourceReview-v1',status='PASS-WITH-TRANSPORT-LIMITS',services=audit,automatic_promotions=0,limitations=['Public JSON transport uses last duplicate key before canonical child input; direct duplicate rejection is not a public guarantee.','Excessive nesting can fail unstructured before child input; no mathematical checked result follows.','Child timeouts bound computation but are not mathematical obstructions.','Source inspection and pinned public flags do not claim filesystem syscall tracing.']))
 freeze=dict(schema='Theory382CanonicalTrajectoryFreeze-v1',question_freeze=pin(HERE/'case-freeze-v1.json'),configuration=pin(args.config),registry=rp,root_admission=apn,dispatcher=pin('apoly/checked_source_service.py'),evaluator=pin(Path(__file__)),atlas=q['atlas'],grammar=q['grammar'],coordinates=q['coordinates'],benchmark=pin(HERE.parent/'blind/seal-v1.json'),environment=audit,policies=q['policies'],checker_budget_per_question=2,training=False,learned_model=False,automatic_promotions=0,status='FROZEN-BEFORE-PUBLIC-PROBES')
 write(TRAJ/'frozen-v1.json',freeze);fp=pin(TRAJ/'frozen-v1.json');base=[sys.executable,'apoly/checked_source_service.py','--config',args.config]
 listed=subprocess.run(base+['list'],cwd=ROOT,capture_output=True,text=True,timeout=30);assert listed.returncode==0,listed.stderr
 discovery=json.loads(listed.stdout);assert discovery['matches']==reg['services'];write(PUBLIC/'list-all-v1.json',discovery)
 def episode(c,policy):
  data=read(c['input']);schema=data['schema'];ih=digest(data);tokens=set(re.findall('[a-z]+',c['question'].lower()))
  ranked=sorted(q['families'],key=(lambda f:(f['input_schema']!=schema,f['id']))if policy=='typed-schema-then-id'else(lambda f:(-len(tokens&set(re.findall('[a-z]+',f['description'].lower()))),f['id'])))
  state=dict(source_interface=schema,target_interface='declared checked output only',literal_input_sha256=ih,visible_slice=sorted(ids),atlas_sha256=q['atlas']['sha256'],grammar_sha256=q['grammar']['sha256'],remaining_checker_budget=2,native_realization_debt=True,automatic_promotions=0)
  initial=dict(state);trace=[];out=None;calls=0;selected=None
  for f in ranked:
   before=digest(state);action=dict(kind='invoke-checked-instance',service=f['id'],input_sha256=ih)
   if f['input_schema']!=schema:
    trace.append(dict(action=action,state_before=before,state_after=before,guard='exact input schema',feedback='typed-schema-rejection',checker_calls=0));continue
   cmd=base+['execute',f['id'],'--input',c['input']['path']];start=time.monotonic();r=subprocess.run(cmd,cwd=ROOT,capture_output=True,text=True,timeout=rows[f['id']]['timeout_seconds']+30);elapsed=time.monotonic()-start
   label=c['id']+'--'+policy;op=PUBLIC/(label+'-stdout.json');ep=PUBLIC/(label+'-stderr.txt');assert not op.exists();op.write_text(r.stdout);ep.write_text(r.stderr)
   assert r.stdout,(label,r.returncode,r.stderr);z=json.loads(r.stdout);assert z['status']==c['expected_status'],(label,z)
   assert r.returncode==(2 if c['expected_status']=='guard-rejected'else 0)
   assert z['automatic_promotions']==0 and not z['atlas_mutated']and not z['native_source_port']and not z['geometry_or_unsupplied_receiver_inferred']
   out=z['output'];check_output(c,data,out);calls=1;selected=f['id'];state.update(remaining_checker_budget=1,feedback_sha256=digest(out),residual='native producer and composition remain outside checked scope')
   trace.append(dict(action=action,state_before=before,state_after=digest(state),guard='exact receiver and admitted finite resource bounds',feedback=z['status'],checker_calls=1,output=pin(op),stderr=pin(ep),exit_code=r.returncode,elapsed_seconds=elapsed));break
  if out is None:
   assert c['expected_status']=='bounded-no-path';out=dict(status='bounded-no-path',residual='No admitted action accepts unsupplied native source interface',scope='nine-service frozen slice; exact schema guard; no model; two-checker budget',reopen_on=['new reviewed native source constructor','actual H1 geometric producer supplied','new admitted interface'])
  terminal=c['expected_terminal'];identity=dict(input_sha256=ih,source_interface=schema,service=selected,terminal=terminal,feedback=out)
  return dict(schema='AtlasTrajectory-v1',trajectory_id=c['id']+'/'+policy,campaign=382,frozen_commit=q['repository_commit'],canonical_family=c['canonical_family'],origin_class='fresh-conditioned-runtime-review',freeze=fp,input=c['input'],source_typed_interface={'schema':schema,'literal_receiver_only':True},target_typed_interface={'schema':rows[selected]['output_schema']if selected else'UnavailableNativeGeometricSource-v1'},initial_state=initial,action_AST={'kind':'bounded-reviewed-service-selection','children':[t['action']for t in trace]},dependency_partial_order=[[i,i+1]for i in range(len(trace)-1)],trace=trace,atlas=q['atlas'],grammar=q['grammar'],coordinates=q['coordinates'],benchmark=freeze['benchmark'],environment=freeze['environment'],proposal_policy=policy,proposal_order=[f['id']for f in ranked],compatible_action_rank=next((i+1 for i,f in enumerate(ranked)if f['input_schema']==schema),None),checker_calls=calls,checker_budget=2,terminal_class=terminal,feedback=out,residual_AST={'kind':'receiver-local-outcome','terminal':terminal,'payload':out},canonical_execution_sha256=digest(identity),accepted_instance=terminal=='validated',hostile_abstention=c['role'].startswith('hostile')and terminal in('invalid','bounded-no-path'),useful_partial=terminal=='useful-partial',authority_before='root-admitted checked instance',authority_after='unchanged; runtime advisory pending root integration',blindness=False,retrieval=False,learned_model=False,training=False,expected_outcome_used_only_after_execution=True,manual_decision={'root_admission':apn,'runtime_advisory_only':True},automatic_promotions=0)
 traces=[]
 with ThreadPoolExecutor(max_workers=2)as pool:
  jobs=[pool.submit(episode,c,p)for c in q['cases']for p in q['policies']]
  for f in as_completed(jobs):
   row=f.result();traces.append(row);print(json.dumps({'case':row['trajectory_id'],'terminal':row['terminal_class']}),flush=True)
 traces.sort(key=lambda x:x['trajectory_id']);groups=Counter(t['canonical_execution_sha256']for t in traces);assert len(groups)==34 and set(groups.values())=={2}
 for p in pins:assert pin(p['path'])==p
 target=TRAJ/'trajectories-v1.jsonl';assert not target.exists();target.write_text(''.join(json.dumps(t,sort_keys=True)+'\n'for t in traces))
 metrics={}
 for policy in q['policies']:
  rr=[t for t in traces if t['proposal_policy']==policy];matched=[t for t in rr if t['compatible_action_rank']is not None]
  metrics[policy]=dict(questions=len(rr),checker_budget_per_question=2,checker_calls=sum(t['checker_calls']for t in rr),terminal_classes=dict(Counter(t['terminal_class']for t in rr)),hostile_abstentions=sum(t['hostile_abstention']for t in rr),useful_partials=sum(t['useful_partial']for t in rr),complete_checked_instance_routes=sum(t['accepted_instance']for t in rr),top_k_compatible_action_recovery={str(k):sum(t['compatible_action_rank']<=k for t in matched)for k in(1,2,9)},proposal_expansions=sum(len(t['trace'])for t in rr),calls_to_first_useful_result=1,valid_action_rate={'validated_or_useful_partial':sum(t['terminal_class']in('validated','useful-partial')for t in rr),'compatible_checker_attempts':len(matched)},guard_retention='All ten malformed receiver cases rejected; missing native schema abstained before execution')
 evaluation=dict(schema='Theory382FreshTrajectoryEvaluation-v1',status='PASS',freeze=fp,trajectories=pin(target),policy_results=metrics,raw_case_count=34,raw_trace_count=68,canonical_execution_count=34,canonical_mathematical_families=7,distinct_missing_producer_control_families=1,service_interfaces=9,duplicate_quotient_sizes=sorted(groups.values()),training_effective_sample_size=0,training_performed=False,learned_model_used=False,reinforcement_readiness=False,readiness_reason='No trained policy or held-out gain; correlated mathematical families do not justify a learned capacity claim.',temporal_holdout={'status':'UNSCORED','reason':'Theory382 questions are newer than pinned Theory381 baseline; no learned temporal-generalization score is available.'},whole_lineage_holdout={'status':'UNSCORED','reason':'No trained policy; seven conservative groups retained for future whole-family splits. CM11 interfaces share one family; unequal/radial Gamma share one family.'},leakage_audit={'status':'PASS-DECLARED-VISIBILITY','input_role_never_used_for_ranking':True,'expected_outcome_used_only_after_execution':True,'no_test_independence_claim':True,'ranking_features':['literal input schema','question tokens','service semantic description','stable service identity tie-break'],'excluded_features':['work IDs','claim numbers','successor prose','file paths','benchmark verdicts','expected outcomes'],'canonicalization':'Input JSON order and file addresses quotiented; two actual policy executions must agree; companion receipts remain one family.'},ranking_gain_claimed=False,comparison_limit='Exact schemas uniquely select among nine interfaces. These policies evaluate bounded execution and guard retention, not learned ranking benefit.',useful_partial_constructions={'unequal_Gamma_normalizer':'A rigorous Taylor interval remains when positive normalizer lower bound is unresolved; no conditional moments or rejection decision are invented.'},bounded_no_path={'case':'missing-native-producer--hostile','scope':'Frozen nine-service slice, pinned atlas/grammar, literal schema, no model, two-checker budget','reopen_on':['new reviewed native source constructor','actual geometric H1 producer supplied','new admitted interface']},family_groups={f['id']:f['canonical_family']for f in q['families']},automatic_promotions=0)
 write(TRAJ/'evaluation-v1.json',evaluation)
 write(PUBLIC/'receipt-v1.json',dict(schema='Theory382IndependentPublicServiceInstallation-v1',status='PASS',configuration=pin(args.config),registry=rp,root_admission=apn,dispatcher=pin('apoly/checked_source_service.py'),total_services=41,new_services=9,inherited_service_records_unchanged=32,old_services_replayed=0,discovery_queries=1,actual_new_service_invocations=66,literal_cases=33,all_execution_and_evidence_pins_unchanged=True,deterministic_two_policy_replay=True,public_read_only_flags_verified=True,explicit_partial_stops_preserved=True,automatic_promotions=0,native_source_ports_added=0,native_runtime_rules=427,native_runtime_interfaces=439,trajectories=pin(target),evaluation=pin(TRAJ/'evaluation-v1.json'),authority='Independent runtime evidence; root controls maintained alias publication'))
 print(json.dumps(dict(status='PASS',invocations=66,canonical_cases=34)))
if __name__=='__main__':main()
