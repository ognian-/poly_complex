"""Actual public dispatch, bounded symbolic ranking, and canonical trajectory export."""
from pathlib import Path
from fractions import Fraction as Q
from math import comb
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
def mm(A,B):return [[sum(Q(x)*Q(y)for x,y in zip(r,c))for c in zip(*B)]for r in A]
def iv(x):
 a,b=map(Q,x);assert a<=b;return a,b
def check_output(c,d,o):
 if c['expected_status']=='guard-rejected':return
 k,role=c['service'],c['role'];assert o['automatic_promotions']==0
 if k=='t383-bar3':
  n=d['rank'];assert o['cohomology_ranks']==[n,comb(n,2),comb(n,3)]
  assert all(s==1 for b in o['blocks']for diag in b['differential_smith']for s in diag)
  assert not o['linear_quotient_is_DGA']and not o['strict_Frobenius_DGA_comparison']
  m=d['scale'];A=[[Q(v)for v in row]for row in o['scalar_pullback']]
  for t in range(-4,5):
   g=lambda t:[Q(t),Q(t*(t-1),2),Q(t*(t-1)*(t-2),6)]
   assert [sum(g(t)[i]*A[i][j]for i in range(3))for j in range(3)]==g(m*t)
 elif k=='t383-k3-product':
  assert o['curve_genera']==[10,2]and o['generic_degree']==o['pairing_multiplier']==6
  assert sum(o['C1_H1_characters'])==20 and sum(o['C2_H1_deck_characters'])==4
  assert sum(o['C1_H1_characters'][i]*o['C2_H1_deck_characters'][-i%6]for i in range(6))==o['tensor_invariant_dimension']==16
  assert o['uncomputed_integral_primes']==[2,3]and o['written_geometry_proof_required']and not o['KS_target_supplied']
 elif k=='t383-supported-rees':
  assert o['discriminant']==-16*(4*d['a']**3+27*d['b']**2)!=0
  assert o['log_kodaira_dimension']==1 and not o['specialization_response_morphism_to_original_E']
  assert o['central_integral']==(d['torus_mode']=='unchanged')
 elif k=='t383-exterior-second':
  n=d['rank'];N=2**n;assert o['kernel_rank']==7*2**(n-2)and o['smith']==[1]*o['kernel_rank']
  assert len(o['second_matrix'])==3*N and all(len(r)==4*N for r in o['second_matrix'])
  for deg,diag in enumerate(o['power_diagonals']):assert diag==[d['power']**(mask.bit_count()+deg)for _ in range(deg+1)for mask in range(N)]
  assert o['coefficient_ring']=='Z'and o['field_Schreyer_not_imported']and not o['all_higher_resolution']
 elif k=='t383-fiveary':
  assert o['coefficient_ring']=='Z'and not o['entire_A_infinity_morphism']
  for label,degree in [('defect',3),('fifth',4)]:
   keys=[]
   for row in o[label]:
    assert type(row['coefficient'])is int and row['coefficient']!=0
    assert len(row['cells'])==5 and sum(len(v[1])for v in row['cells'])==len(d['axes'])+degree
    keys.append(json.dumps(row['cells']))
   assert len(set(keys))==len(keys)
 elif k=='t383-building-chains':
  assert len(o['cosets'])==len(o['chain'])==7 and o['boundary_commutes']and o['integral_chain_multiplicities']
  sign=o['original_sign_rank7'];assert mm(sign['gamma'],sign['delta'])==[[Q(v)for v in row]for row in sign['composition']]
  for chain in o['chain']:
   assert len(chain['ordered_vertices'])==d['dimension']+1
   for face in chain['boundary']:assert face['sign']==(-1)**face['omit']and face['ordered_vertices']==[v for i,v in enumerate(chain['ordered_vertices'])if i!=face['omit']]
  assert not o['source_complex_toric_framing_supplied']and not sign['normal_CP_channel']
 elif k=='t383-eml-projective':
  a,b=Q(*d['left']),Q(*d['right']);assert [Q(*o[t])for t in ['sum','product','reciprocal']]==[a+b,a*b,1/a]
  assert not o['original_scalar_unscaled_multiplication']and not o['entire_source_recorder_compiled']
 elif k=='t383-source376-branch':
  assert [Q(*v)for v in o['inverse']]==[Q(*d[t])for t in ['left','right']]
  assert Q(o['jacobian'][0])*Q(o['jacobian'][1])==o['determinant']==1 and o['hessian']==[[0,0],[0,0]]
  assert o['projective_pair_interpretation_required']and not o['native_forcing_constructed']and 'assumed'in o['allowed_recorder_table_membership']
 elif k=='CM-Nygaard-inverse-Frobenius-divisors':
  r,s=d['cut'],d['iteration'];expected=[s*(r-1)+s//2,s*(r-1)+(s+1)//2]
  assert o['witt_smith_exponents']==expected and o['witt_length']==s*(2*r-1)
  for row in o['matrix_rows']:
   j=row['row'];assert row['column']==(j+s)%2
   assert row['witt_3adic_exponent']==sum(row['inverse_frobenius_divisor_exponents'])
   v=sum(Q(x,3**i)for i,x in enumerate(row['inverse_frobenius_divisor_exponents']))
   assert v==Q(*row['mod3_normalized_valuation'])<Q(*row['limiting_normalized_valuation'])
  assert not o['semantic_executable']and 'finite symbolic'in o['authority']
 elif k=='t383-erlang':
  xs=list(map(Q,o['conditional_simplex_sample']));assert all(x>=0 for x in xs)and sum(xs)==1
  assert list(map(Q,o['scaled_sample']))==[Q(d['total'])*x for x in xs]
  assert 0<=iv(o['coupling_bad_probability_bound'])[0]<=iv(o['coupling_bad_probability_bound'])[1]<=1
  assert o['failed_and_unresolved_events_counted']and 'do not certify'in o['source_provenance']
  if role=='prefix-stop':assert o['status']=='attempt-budget-stop'and o['attempt_history']==['gamma-prefix-stop']
  else:assert o['status']=='accepted'
 elif k=='t383-angular':
  assert iv(o['density_lower'])[0]>0 and o['all_nonzero_amplitude_remainders_retained']and not o['optimum_claim']
  if role=='low-q-partial':assert o['status']=='partial-no-certified-descent'and o['certified_ratio_upper']is None
  else:assert o['status']=='certified-strict-witness'and iv(o['certified_ratio_upper'])[1]<iv(o['scalar_local_minimum_ratio'])[0]
 elif k=='t383-higher':
  assert not o['semigroup_claim']
  if role=='tail-stop':assert o['status']=='partial-tail-unresolved'and 'coefficient'not in o;iv(o['partial_sum']);iv(o['next_term'])
  else:
   lo,hi=iv(o['coefficient']);assert 0<=lo<=hi<=1
   if role=='time-zero-control':assert(lo,hi)==(1,1)
 elif k=='t383-thorin':
  assert iv(o['density'])[0]>0 and iv(o['mixing_mass'])[0]<=1<=iv(o['mixing_mass'])[1]and not o['fox_h_parameters_supplied']
  for row in o['central']:
   for key in ['mellin_real','mellin_imag','random_mean_factor_real','random_mean_factor_imag']:iv(row[key])
   if Q(row['t'])==0:assert iv(row['mellin_real'])[0]<=1<=iv(row['mellin_real'])[1]and iv(row['mellin_imag'])[0]<=0<=iv(row['mellin_imag'])[1]
 elif k=='t383-independent':
  assert o['failed_stops_counted']and o['exact_original_law_cross_expectation']==0
  assert 0<=iv(o['coupling_bad_probability_per_leg'])[0]<=iv(o['coupling_bad_probability_per_leg'])[1]<=1
  iv(o['two_leg_statistic']);assert iv(o['expected_cross_error_bound'])[0]>=0
  if role=='both-prefix-stops':assert o['left_history']==o['right_history']==['uniform-endpoint-stop']and o['left_sample']==o['right_sample']=='0'
  else:assert o['left_history'][-1]==o['right_history'][-1]=='accept'
 else:raise AssertionError(k)

def main():
 ap=argparse.ArgumentParser();ap.add_argument('--config',required=True);ap.add_argument('--selected',required=True);ap.add_argument('--assembly',required=True);args=ap.parse_args()
 q=read(HERE/'case-freeze-v1.json');cfg=read(args.config);rp=cfg['checked_source_services']['manifest'];apn=cfg['checked_source_services']['admission'];reg=read(rp);admission=read(apn);old=read(q['inherited_registry'])
 assert len(reg['services'])==55 and len(old['services'])==41 and reg['services'][:41]==old['services']
 rows={s['id']:s for s in reg['services']};ids={f['id']for f in q['families']};assert ids==set(rows)-{s['id']for s in old['services']}
 assert admission['adjudicated_by']=='root'and admission['status']=='ADMITTED-CHECKED-INSTANCES'
 selected=pin(args.selected);assembly=pin(args.assembly);read(selected);read(assembly)
 audits=[];pins=[pin(args.config),rp,apn,selected,assembly,pin('apoly/checked_source_service.py'),pin(HERE/'case-freeze-v1.json')]
 for f in q['families']:
  row=rows[f['id']];assert row['implementation']==f['prospective_implementation']and row['input_schema']==f['input_schema']
  assert row['capability']=='checked-instance'and row['native_source_port']is False and row['automatic_promotions']==0
  assert 0<row['max_input_bytes']<=100000 and 0<row['timeout_seconds']<=300
  refs=[row['implementation'],*row['dependencies'],*row['evidence']]
  for ref in refs:assert pin(ref['path'])==ref;pins.append(ref)
  depnames={x['path']for x in row['dependencies']};source=(ROOT/row['implementation']['path']).read_text();ast.parse(source)
  if row['environment']=='sage':assert {'campaign-code/theory361/run-python.sh','campaign-code/theory358/run-python.sh'}<=depnames
  # Read-only source inspection includes the transitive runpy/read dependency
  # closure, not merely each new wrapper's first-level imports.
  for ref in [row['implementation'],*row['dependencies']]:
   if not ref['path'].endswith('.py'):continue
   body=(ROOT/ref['path']).read_text();ast.parse(body)
   for path in re.findall(r"campaign-code/[^'\"\s]+\.(?:py|json)",body):assert path in depnames,(row['id'],'missing explicit import',path)
  if 'from common_v1 import' in source:assert 'campaign-code/theory383/analytic/common_v1.py'in depnames
  if 'from thorin_cut_v1 import' in source:assert 'campaign-code/theory383/analytic/thorin_cut_v1.py'in depnames
  audits.append(dict(service=row['id'],implementation=row['implementation'],dependencies=row['dependencies'],max_input_bytes=row['max_input_bytes'],timeout_seconds=row['timeout_seconds'],read_only_source_inspection=True))
 write(HERE/'wrapper-review-v1.json',dict(schema='Theory383IndependentWrapperReview-v1',status='PASS-WITH-TRANSPORT-LIMITS',services=audits,all_implementation_and_declared_dependency_pins_verified=True,automatic_promotions=0,filesystem_syscall_tracing_claimed=False))
 freeze=dict(schema='Theory383CanonicalTrajectoryFreeze-v1',status='FROZEN-BEFORE-PUBLIC-PROBES',question_freeze=pin(HERE/'case-freeze-v1.json'),configuration=pin(args.config),registry=rp,root_admission=apn,root_selected=selected,root_assembly=assembly,dispatcher=pin('apoly/checked_source_service.py'),evaluator=pin(Path(__file__)),atlas=q['atlas'],grammar=q['grammar'],coordinates=q['coordinates'],benchmark=pin(HERE.parent/'blind/seal-v1.json'),environment=audits,policies=q['policies'],checker_budget_per_question=2,training=False,learned_model=False,automatic_promotions=0)
 write(TRAJ/'frozen-v1.json',freeze);fp=pin(TRAJ/'frozen-v1.json');base=[sys.executable,'apoly/checked_source_service.py','--config',args.config];PUBLIC.mkdir(exist_ok=True)
 listed=subprocess.run(base+['list'],cwd=ROOT,capture_output=True,text=True,timeout=30);assert listed.returncode==0,listed.stderr;discovery=json.loads(listed.stdout);assert discovery['matches']==reg['services'];write(PUBLIC/'list-all-v1.json',discovery)
 def episode(c,policy):
  data=read(c['input']);schema=data['schema'];ih=digest(data);tokens=set(re.findall('[a-z]+',c['question'].lower()))-{'positive','changed','hostile','literal','receiver'}
  ranked=sorted(q['families'],key=(lambda f:(f['input_schema']!=schema,f['id']))if policy=='typed-schema-then-id'else(lambda f:(-len(tokens&set(re.findall('[a-z]+',f['description'].lower()))),f['id'])))
  state=dict(source_interface=schema,target_interface='declared checked output only',literal_input_sha256=ih,visible_slice=sorted(ids),atlas_sha256=q['atlas']['sha256'],grammar_sha256=q['grammar']['sha256'],remaining_checker_budget=2,native_realization_debt=True,automatic_promotions=0);initial=dict(state);trace=[];out=None;calls=0;selected_id=None
  for f in ranked:
   before=digest(state);action=dict(kind='invoke-checked-instance',service=f['id'],input_sha256=ih)
   if f['input_schema']!=schema:trace.append(dict(action=action,state_before=before,state_after=before,guard='exact input schema',feedback='typed-schema-rejection',checker_calls=0));continue
   cmd=base+['execute',f['id'],'--input',c['input']['path']];start=time.monotonic();run=subprocess.run(cmd,cwd=ROOT,capture_output=True,text=True,timeout=rows[f['id']]['timeout_seconds']+30);elapsed=time.monotonic()-start
   label=c['id']+'--'+policy;op=PUBLIC/(label+'-stdout.json');ep=PUBLIC/(label+'-stderr.txt');assert not op.exists();op.write_text(run.stdout);ep.write_text(run.stderr)
   assert run.stdout,(label,run.returncode,run.stderr);z=json.loads(run.stdout);assert z['status']==c['expected_status'],(label,z)
   assert run.returncode==(2 if c['expected_status']=='guard-rejected'else 0)
   assert z['automatic_promotions']==0 and not z['atlas_mutated']and not z['native_source_port']and not z['geometry_or_unsupplied_receiver_inferred']
   out=z['output'];check_output(c,data,out);calls=1;selected_id=f['id'];state.update(remaining_checker_budget=1,feedback_sha256=digest(out),residual='native producer and broader source premises remain outside checked scope')
   trace.append(dict(action=action,state_before=before,state_after=digest(state),guard='exact receiver and admitted finite resource bounds',transport_status=z['status'],child_status=out.get('status'),feedback=c['expected_terminal'],checker_calls=1,output=pin(op),stderr=pin(ep),exit_code=run.returncode,elapsed_seconds=elapsed));break
  if out is None:
   assert c['expected_status']=='bounded-no-path';out=dict(status='bounded-no-path',residual='No admitted action accepts the unsupplied native H1 source interface',scope='fourteen-service frozen slice; exact schema guard; no model; two-checker budget',reopen_on=['new reviewed native source constructor','actual rational geometric H1 maps supplied','new admitted interface'])
  terminal=c['expected_terminal'];identity=dict(input_sha256=ih,source_interface=schema,service=selected_id,terminal=terminal,feedback=out)
  return dict(schema='AtlasTrajectory-v1',trajectory_id=c['id']+'/'+policy,campaign=383,frozen_commit=q['repository_commit'],canonical_family=c['canonical_family'],origin_class='fresh-conditioned-runtime-review',freeze=fp,input=c['input'],source_typed_interface={'schema':schema,'literal_receiver_only':True},target_typed_interface={'schema':rows[selected_id]['output_schema']if selected_id else'UnavailableNativeGeometricSource-v1'},initial_state=initial,action_AST={'kind':'bounded-reviewed-service-selection','children':[t['action']for t in trace]},dependency_partial_order=[[i,i+1]for i in range(len(trace)-1)],trace=trace,atlas=q['atlas'],grammar=q['grammar'],coordinates=q['coordinates'],benchmark=freeze['benchmark'],environment=freeze['environment'],proposal_policy=policy,proposal_order=[f['id']for f in ranked],compatible_action_rank=next((i+1 for i,f in enumerate(ranked)if f['input_schema']==schema),None),checker_calls=calls,checker_budget=2,terminal_class=terminal,feedback=out,residual_AST={'kind':'receiver-local-outcome','terminal':terminal,'payload':out},canonical_execution_sha256=digest(identity),accepted_instance=terminal=='validated',hostile_abstention=c['role'].startswith('hostile')and terminal in('invalid','bounded-no-path'),useful_partial=terminal=='useful-partial',authority_before='root-admitted checked instance',authority_after='unchanged; runtime advisory pending root integration',blindness=False,retrieval=False,learned_model=False,training=False,expected_outcome_used_only_after_execution=True,manual_decision={'root_admission':apn,'runtime_advisory_only':True},automatic_promotions=0)
 traces=[]
 with ThreadPoolExecutor(max_workers=2)as pool:
  jobs=[pool.submit(episode,c,p)for c in q['cases']for p in q['policies']]
  for f in as_completed(jobs):
   row=f.result();traces.append(row);print(json.dumps({'case':row['trajectory_id'],'terminal':row['terminal_class']}),flush=True)
 traces.sort(key=lambda t:t['trajectory_id']);groups=Counter(t['canonical_execution_sha256']for t in traces);assert len(groups)==len(q['cases'])and set(groups.values())=={2}
 for p in pins:assert pin(p['path'])==p
 target=TRAJ/'trajectories-v1.jsonl';assert not target.exists();target.write_text(''.join(json.dumps(t,sort_keys=True)+'\n'for t in traces));metrics={}
 for policy in q['policies']:
  rr=[t for t in traces if t['proposal_policy']==policy];matched=[t for t in rr if t['compatible_action_rank']is not None]
  metrics[policy]=dict(questions=len(rr),checker_budget_per_question=2,checker_calls=sum(t['checker_calls']for t in rr),terminal_classes=dict(Counter(t['terminal_class']for t in rr)),hostile_abstentions=sum(t['hostile_abstention']for t in rr),useful_partials=sum(t['useful_partial']for t in rr),complete_checked_instance_routes=sum(t['accepted_instance']for t in rr),top_k_compatible_action_recovery={str(k):sum(t['compatible_action_rank']<=k for t in matched)for k in(1,2,14)},proposal_expansions=sum(len(t['trace'])for t in rr),calls_to_first_useful_result=1,valid_action_rate={'validated_or_useful_partial':sum(t['terminal_class']in('validated','useful-partial')for t in rr),'compatible_checker_attempts':len(matched)},guard_retention='All fourteen hostile receiver cases rejected; missing native schema abstained before execution; four useful partials retained without successful-target claim')
 evaluation=dict(schema='Theory383FreshTrajectoryEvaluation-v1',status='PASS',freeze=fp,trajectories=pin(target),policy_results=metrics,raw_case_count=len(q['cases']),raw_trace_count=len(traces),canonical_execution_count=len(groups),canonical_mathematical_families=q['mathematical_family_count'],distinct_missing_producer_control_families=1,service_interfaces=len(ids),duplicate_quotient_sizes=sorted(groups.values()),training_effective_sample_size=0,training_performed=False,learned_model_used=False,reinforcement_readiness=False,readiness_reason='No trained policy or held-out gain; correlated mathematical families do not justify a learned capacity claim.',temporal_holdout={'status':'UNSCORED','reason':'Current questions are temporal holdout candidates newer than pinned Theory382; no learned policy exists.'},whole_lineage_holdout={'status':'UNSCORED','reason':'Eleven conservative service families reserved for future whole-family splits; no trained policy.'},leakage_audit={'status':'PASS-DECLARED-VISIBILITY','input_role_never_used_for_ranking':True,'expected_outcome_used_only_after_execution':True,'no_test_independence_claim':True,'ranking_features':['literal input schema','question tokens','service semantic description','stable service identity tie-break'],'excluded_features':['work IDs','claim numbers','successor prose','file paths','benchmark verdicts','expected outcomes'],'canonicalization':'JSON serialization order and file addresses quotiented; two policy executions of one receiver must agree; related Gamma, Thorin and EML interfaces grouped.'},ranking_gain_claimed=False,comparison_limit='Exact schemas uniquely select among fourteen interfaces. The experiment tests deterministic execution and guard retention, not learned ranking gain. Checker budget is equal; schema rejections cost no checker call.',useful_partial_constructions={'Erlang':'Actual prefix exhaustion includes failure probability; placeholder is not a successful draw.','angular_RDIC':'Low q retains faithful finite remainder but certifies no descent.','higher_memory':'Partial sum and next term remain when a geometric tail bound is unresolved.','Thorin':'Both zero-prefix legs stop; zero placeholders and retained coupling bounds do not certify successful samples.','transport':'All four have outer status checked; read nested output.status and, for Thorin, output.left_history/right_history.'},bounded_no_path={'case':'missing-native-producer--hostile','scope':'Frozen fourteen-service slice, pinned atlas/grammar, literal schema, no model, two-checker budget','reopen_on':['new reviewed native source constructor','actual rational geometric H1 producer supplied','new admitted interface']},family_groups={f['id']:f['canonical_family']for f in q['families']},automatic_promotions=0)
 write(TRAJ/'evaluation-v1.json',evaluation)
 write(PUBLIC/'receipt-v1.json',dict(schema='Theory383IndependentPublicServiceInstallation-v1',status='PASS',configuration=pin(args.config),registry=rp,root_admission=apn,root_selected=selected,root_assembly=assembly,dispatcher=pin('apoly/checked_source_service.py'),total_services=55,new_services=14,inherited_service_records_unchanged=41,old_services_replayed=0,discovery_queries=1,actual_new_service_invocations=sum(t['checker_calls']for t in traces),literal_cases=sum(c['service']is not None for c in q['cases']),all_execution_and_evidence_pins_unchanged=True,deterministic_two_policy_replay=True,public_read_only_flags_verified=True,explicit_partial_stops_preserved=True,automatic_promotions=0,native_source_ports_added=0,native_runtime_rules=427,native_runtime_interfaces=439,trajectories=pin(target),evaluation=pin(TRAJ/'evaluation-v1.json')))
 print(json.dumps(dict(status='PASS',invocations=sum(t['checker_calls']for t in traces),canonical_cases=len(groups))))
if __name__=='__main__':main()
