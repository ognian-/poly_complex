"""Bounded typed branching evaluation, transparent symbolic baselines only."""
import sys,json,copy,subprocess,hashlib
from pathlib import Path
RUNTIME=Path(__file__).resolve().parent.parent/'runtime';sys.path.insert(0,str(RUNTIME))
from common420_v1 import ROOT,pin,read
from typed_actions_v1 import validate
T=Path(__file__).parent
def write(name,obj):
 p=T/name;p.parent.mkdir(parents=True,exist_ok=True);p.write_text(json.dumps(obj,indent=2,sort_keys=True)+'\n');return pin(p)
def digest(obj):return hashlib.sha256(json.dumps(obj,sort_keys=True,separators=(',',':')).encode()).hexdigest()
def call(family,request,label):
 p=write('requests/'+label+'.json',request)
 script=RUNTIME/(family.replace('-','_')+'_service_v1.py')if family!='gamma-handoff'else T/'gamma_handoff_v1.py'
 cmd=['bash','campaign-code/theory361/run-python.sh',str(script)]+(['--input']if family!='gamma-handoff'else[])+[p['path']]
 z=subprocess.run(cmd,cwd=ROOT,text=True,capture_output=True,timeout=300)
 try:out=json.loads(z.stdout)
 except ValueError:raise RuntimeError(z.stderr+z.stdout)
 ref=write('responses/'+label+'.json',out);return out,dict(request=p,response=ref,returncode=z.returncode,command=cmd)
def step(state,action,out,receipt):
 after=dict(type=action['output_type'],payload_hash=digest({k:v for k,v in out.items()if k not in ['runtime_snapshot']}),residual=state['residual'],native_realization_debt=True)
 return after,dict(before=digest(state),action=action,after=digest(after),checker=receipt,result=out.get('status'),authority_before='candidate',authority_after='computational-candidate',automatic_promotions=0)
def main():
 frozen=read(ROOT/'campaign-code/theory420/analytic/fair-recorder-gamma-output-v1.json');bits=frozen['actual_source_bits'];episodes=[]
 protocol=dict(schema='Theory420TrajectoryProspective-v1',baselines=['shortest-direct','checkpoint-first'],checker_budget_per_episode=4,recorder_microstep_budget_per_episode=1000000,checkpoint_validation_source_step_budget_per_episode=12000,learned_component_enabled=False,temporal_partition='development<=419; evaluation420',whole_lineage_holdouts={'Gamma-probabilistic':['recorder-Gamma','selected-laplace'],'quantum-entropy':['conditional-entropy'],'original-Cech':['adaptive-cech-fv']},features=['typed receiver','available actions','exact residual','remaining checker budget'],excluded_features=['claim IDs','work numbers','file names','benchmark verdicts'],automatic_promotions=0)
 write('prospective-protocol-v1.json',protocol)
 plans={'shortest-direct':[{'op':'record-to-halt','input':-1},{'op':'Gamma-handoff','input':0}], 'checkpoint-first':[{'op':'pause','input':-1},{'op':'resume','input':0},{'op':'Gamma-handoff','input':1}]}
 parser_rows=[]
 for name,plan in plans.items():parser_rows.append(dict(name=name,plan=plan,types=validate(plan,'LiteralFairTapePrefix'),accepted=True))
 badplans={'cycle':[{'op':'resume','input':0}],'bool-index':[{'op':'pause','input':True}],'unknown':[{'op':'native-marked-Hodge-cast','input':-1}],'extra-field':[{'op':'pause','input':-1,'pretend_native':True}],'wrong-receiver':[{'op':'Gamma-handoff','input':-1}]}
 for name,plan in badplans.items():
  try:validate(plan,'LiteralFairTapePrefix')
  except ValueError as e:parser_rows.append(dict(name=name,accepted=False,reason=str(e)))
  else:raise AssertionError('malformed plan accepted')
 write('parser-tests-v1.json',dict(status='PASS',rows=parser_rows,generic_native_AST=False,automatic_promotions=0))
 for policy in protocol['baselines']:
  state=dict(type='LiteralFairTapePrefix',payload_hash=digest(bits),residual=['external iid law','infinite tail/cost','physical clock'],native_realization_debt=True);steps=[];microsteps=0;validation_steps=0
  req=dict(schema='Theory420FairRecorderRequest-v1',receiver='actual-fixed-triangular-TM-seven-rule-recorder',bits=bits,budget=1000000,checkpoint=None)
  if policy=='checkpoint-first':
   out,receipt=call('fair-recorder',dict(req,budget=100),'fair-'+policy+'-pause');assert out['status']=='budget-stop-reachable-checkpoint'
   state,s=step(state,dict(name='record-bounded-prefix',output_type='ReachableRecorderCheckpoint',alternatives=['record-to-halt']),out,receipt);steps.append(s);req['checkpoint']=out['checkpoint'];microsteps+=out['actual_recorder_steps'];validation_steps+=out['validation_source_steps'];req['budget']-=microsteps
  out,receipt=call('fair-recorder',req,'fair-'+policy+'-finish');assert out['status']=='PASS'
  microsteps+=out['actual_recorder_steps'];validation_steps+=out['validation_source_steps'];assert microsteps<=1000000 and validation_steps<=12000
  state,s=step(state,dict(name='resume'if req['checkpoint']else'record-to-halt',output_type='ActualIndexedBitStreams',alternatives=['pause-and-resume']if req['checkpoint']is None else[]),out,receipt);steps.append(s)
  hand=dict(schema='Theory420RecorderGammaHandoffRequest-v1',receiver='original-Gamma-GEM-one-term-with-external-iid-premise',bits=bits,events=out['events'],iid_premise='external-single-infinite-fair-tape')
  gout,receipt=call('gamma-handoff',hand,'fair-'+policy+'-Gamma');assert gout['infinite_selection_decision']=='ACCEPT'
  state,s=step(state,dict(name='indexed-prefix-to-Gamma-GEM',output_type='ConditionalOneSidedInfiniteAcceptance',alternatives=['retain-finite-prefix']),gout,receipt);steps.append(s)
  episodes.append(dict(family='recorder-Gamma',policy=policy,steps=steps,checker_calls=len(steps),recorder_microsteps=microsteps,checkpoint_validation_source_steps=validation_steps,terminal='useful-partial',complete_route=True,final_payload=digest(gout),retained_residual=state['residual']))
  forged=copy.deepcopy(hand);forged['events'][1]['source_index']=0;bad,rec=call('gamma-handoff',forged,'fair-'+policy+'-hostile-indices');assert bad['status']=='GUARD_REJECTED'
  episodes.append(dict(family='recorder-Gamma',policy=policy,steps=[dict(action='reject-aliased-source-indices',checker=rec,result=bad['status'])],checker_calls=1,terminal='invalid',hostile_abstention=True))
 # Actual changed receivers in three independent lineages; no illegal Hodge conversion exists.
 for family in ['conditional-entropy','selected-laplace','adaptive-cech-fv']:
  for policy in protocol['baselines']:
   req=read(RUNTIME/('requests/'+family+'-changed-v1.json'));out,rec=call(family,req,family+'-'+policy);assert out['status']=='PASS'
   target={'conditional-entropy':'GlobalNPTOptimum','selected-laplace':'UnselectedK2ObserverCoordinates','adaptive-cech-fv':'OriginalMarkedHodgeClass'}[family]
   residual={'conditional-entropy':'No stationary/global NPT minimizer producer.','selected-laplace':'Missing same-law selected-to-unselected parameter map.','adaptive-cech-fv':'Missing original marked cycle/de Rham transport and integral comparison.'}[family]
   try:validate([dict(op='cast-to-'+target,input=-1)],out['schema'])
   except ValueError as rejection:reject_reason=str(rejection)
   else:raise AssertionError('illegal target conversion accepted')
   episodes.append(dict(family=family,policy=policy,steps=[dict(action='evaluate-changed-original-receiver',checker=rec,result='PASS'),dict(action='request-target-conversion',target=target,result='TYPE_GUARD_REJECTED',reason=reject_reason,checker_calls=0,missing_producer=residual)],checker_calls=1,terminal='useful-partial',complete_route=False,hostile_abstention=True,retained_residual=[residual],authority_after='computational-candidate'))
 # One family, direct/resume companions; two baselines are not extra mathematical samples.
 assert episodes[0]['final_payload']==episodes[2]['final_payload']
 canonical={}
 for e in episodes:
  key=(e['family'],e['terminal'],'hostile'if e.get('hostile_abstention')and e['terminal']=='invalid'else'local')
  canonical.setdefault(key,[]).append(e)
 canonical_rows=[dict(family=k[0],terminal=k[1],route_kind=k[2],companions=len(v),alternative_trajectories=v)for k,v in sorted(canonical.items())]
 config=read(ROOT/'theory419-search-current-v1.json')
 write('canonical-trajectories-v1.json',dict(schema='AtlasTrajectoryDataset-Theory420-v1',baseline_commit='191b700b93f7664efd79846b702bb1d4b70f29a7',campaign=420,configuration=pin(ROOT/'theory419-search-current-v1.json'),environment=pin(T/'evaluate_v1.py'),source_pins=[pin(T/'gamma_handoff_v1.py'),pin(ROOT/'campaign-code/theory417/analytic/gamma_gem_prefix_v2.py'),pin(ROOT/'campaign-code/theory420/analytic/fair-recorder-gamma-output-v1.json')],initial_visible_slice='Four frozen candidate contracts; no atlas mutation interface',construction_AST='LiteralPrefix -> [record | pause;resume] -> IndexedStreams -> conditional Gamma acceptance; other typed receivers remain separate',dependency_order=['recorder','indexed-prefix','Gamma'],canonical=canonical_rows,blind=False,retrieval=False,model=None,manual_adjudication='pending-root',automatic_promotions=0))
 metrics=[]
 for policy in protocol['baselines']:
  es=[e for e in episodes if e['policy']==policy];metrics.append(dict(policy=policy,episodes=len(es),budget_each=4,total_checker_calls=sum(e['checker_calls']for e in es),useful_partial=sum(e['terminal']=='useful-partial'for e in es),complete_conditional_route=sum(e.get('complete_route',False)for e in es),hostile_abstentions=sum(e.get('hostile_abstention',False)for e in es),wrong_promotions=0,first_useful_fair_calls=1,guard_retention='all recorded coefficient/receiver/iid/native guards retained',top_k_recovery='not a learned ranking experiment'))
 write('evaluation-v1.json',dict(schema='Theory420TrajectoryEvaluation-v1',status='PASS',genuinely_branching_fair_execution=True,equal_budget_per_episode=4,equal_primitive_budget_vector={'recorder_microsteps':1000000,'checkpoint_validation_source_steps':12000},recorder_work=[{k:e[k]for k in ['policy','recorder_microsteps','checkpoint_validation_source_steps']}for e in episodes if e.get('complete_route')],metrics=metrics,direct_equals_resumed=True,raw_episodes=len(episodes),canonical_records=len(canonical_rows),independent_families=4,independent_lineages=3,effective_sample_size_equal_family_weight=4,conservative_lineage_effective_sample_size=3,training_effective_sample_size=0,temporal_holdout='All420 outcomes excluded from development<=419; deterministic policies have no learned parameters.',whole_lineage_holdouts=protocol['whole_lineage_holdouts'],holdout_limit='Partitioned baseline evaluation without learned parameters or holdout tuning; no learned generalization claim.',leakage_audit='Policies use explicit typed state only. IDs, paths and outcomes are provenance, not features. Direct/resume and per-policy companions quotient to one family; the Gamma recorder handoff and selected Laplace stay together for whole-lineage splits.',readiness='CLOSED: four families in three lineages and no supervised improvement; return conditioning and RL disabled.',automatic_promotions=0))
 write('model-card-v1.json',dict(schema='Theory420PolicyModelCard-v1',learned_component_enabled=False,training_examples=0,weights=None,independent_families=4,effective_sample_size=4,capacity='two handwritten deterministic symbolic policies',positive_result='Actual branching checkpoint execution and source-index Gamma handoff',limits='No general AST compiler, learned gain, infinite real sampler, or marked Hodge cast',automatic_promotions=0))
 print('PASS typed branching direct/resume Gamma; four family baseline evaluation')
if __name__=='__main__':main()
