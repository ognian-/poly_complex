from common419_v1 import *
import sys,copy,gzip,hashlib,time
sys.path.insert(0,str(ROOT/'apoly'))
import checked_source_service as core

def freeze():
 services=read(D/'candidate-service-contract-proposals-v1.json')['services'];cases=[]
 for s in services:
  cases.append(dict(id=s['family']+'-literal',family=s['family'],lineage=s['family'],mode='current',request=read(s['changed']['path']),goal='literal-bounded-output',checker_budget=2))
 for f in ['ns-one-long','cm11-kummer-boundary']:
  s=next(x for x in services if x['family']==f);cases.append(dict(id=f+'-broader-geometric-goal',family=f,lineage=f,mode='current',request=read(s['changed']['path']),goal='original-marked-Hodge-or-open-localization-class',checker_budget=2))
 s=next(x for x in services if x['family']=='quota-recorder');q=read(s['positive']['path']);q['budget']=100
 cases.append(dict(id='quota-reachable-continuation',family='quota-recorder',lineage='quota-recorder',mode='current',request=q,goal='exact-finite-checkpoint-continuation',checker_budget=2))
 for s in services:
  q=read(s['positive']['path']);q['receiver']='different-geometric-receiver';cases.append(dict(id=s['family']+'-hostile-receiver',family=s['family'],lineage=s['family'],mode='current',request=q,goal='literal-bounded-output',checker_budget=2))
 for s in services:
  cases.append(dict(id=s['family']+'-temporal-holdout',family=s['family'],lineage=s['family'],mode='temporal418',request=read(s['changed']['path']),goal='literal-bounded-output',checker_budget=2))
 for f in ['ns-one-long','original-cech-fv']:
  s=next(x for x in services if x['family']==f);cases.append(dict(id=f+'-whole-lineage-holdout',family=f,lineage=f,mode='lineage-held-out',request=read(s['changed']['path']),goal='literal-bounded-output',checker_budget=2))
 cases.append(dict(id='missing-original-marking-cast',family='unprovided-marking',lineage='original-Hodge-marking',mode='current',request=dict(schema='ActualOrderedHodgeMarking134Request',receiver='original-K3-product134'),goal='original-marked-Hodge-or-open-localization-class',checker_budget=2))
 put('trajectory/prospective-protocol-v1.json',dict(schema='Theory419TrajectoryProspectiveProtocol-v1',cases=cases,services=pin(D/'candidate-service-contract-proposals-v1.json'),configuration=pin(D/'search-current-snapshot-v1.json'),policies=['schema-first','lexical-contract-order'],ranking_rule='Both symbolic baselines filter exact input schema and use deterministic order among visible contracts. The current six schemas are disjoint, so this is a guarded execution comparison with no informative ranking choice.',training=False,reinforcement_learning=False,learned_proposal=False,checker_budget_per_case=2,primitive_budget='Identical literal producer requests and per-producer finite work bounds for both policies. No common numerical/algebraic/machine primitive unit is asserted.',evaluation_conditioning='Manually constructed after observing producers; temporal and lineage holdouts hide service contracts from execution, not independent unseen human-designed mathematics.',automatic_promotions=0));print('Frozen',len(cases),'cases')

def evaluate():
 protocol=read(D/'trajectory/prospective-protocol-v1.json');services=read(D/'candidate-service-contract-proposals-v1.json')['services'];traces=[];metrics={}
 for policy in protocol['policies']:
  counts={};used=0;partials=0
  for case in protocol['cases']:
   req=copy.deepcopy(case['request']);visible=services if case['mode']=='current'else []if case['mode']=='temporal418'else [s for s in services if s['family']!=case['family']]
   ordered=sorted(visible,key=lambda s:(s['input_schema'],s['id'])if policy=='schema-first'else(s['id'],))
   proposals=[s for s in ordered if s['input_schema']==req['schema']];steps=[];terminal='bounded-no-path';remaining=case['goal']
   for step in range(case['checker_budget']):
    if not proposals:break
    s=proposals[0];response,code=core.execute(s,req);used+=1
    rec=put('trajectory/responses/'+policy+'-'+case['id']+'-'+str(step)+'-v1.json',response)
    steps.append(dict(action=s['id'],service_contract_sha256=hashlib.sha256(core.canonical(s)).hexdigest(),request=req,response=rec,checker_calls=1,deterministic_guard_result=response['status']))
    if response['status']=='guard-rejected':terminal='hostile-abstention';break
    if response['status']not in['checked','checked-partial']:raise AssertionError(response)
    output=response['output']
    if case['id']=='quota-reachable-continuation' and step==0:
     assert response['status']=='checked-partial';req=dict(req,budget=100000,checkpoint=output['checkpoint']);continue
    if case['goal']=='original-marked-Hodge-or-open-localization-class':terminal='useful-partial';partials+=1
    else:terminal='literal-target-checked';remaining=None
    break
   counts[terminal]=counts.get(terminal,0)+1
   traces.append(dict(schema='AtlasTrajectory-v1',campaign='Theory419',policy=policy,case_id=case['id'],family_id=case['lineage'],visible_mode=case['mode'],initial_state=case['request'],goal=case['goal'],typed_proposals=[s['id']for s in proposals],steps=steps,terminal=terminal,remaining=remaining,bounded_by=dict(configuration=protocol['configuration'],contract_manifest=protocol['services'],mode=case['mode'],checker_budget=case['checker_budget']),reopening='Supply the exact missing receiver map or admit a reviewed action into the frozen visible contract set.',automatic_promotions=0))
  metrics[policy]=dict(terminal_classes=counts,actual_checker_calls=used,useful_partials=partials)
  print(policy,metrics[policy],flush=True)
 a,b=metrics.values();assert a==b
 raw=(json.dumps(dict(schema='Theory419CanonicalTrajectories-v1',trajectories=traces,automatic_promotions=0),sort_keys=True,indent=2)+'\n').encode();p=D/'trajectory/canonical-trajectories-v1.json.gz';p.write_bytes(gzip.compress(raw,mtime=0))
 evaluation=dict(schema='Theory419TrajectoryEvaluation-v1',status='PASS',protocol=pin(D/'trajectory/prospective-protocol-v1.json'),canonical=pin(p),policy_results=metrics,raw_traces=len(traces),distinct_operational_cases=len(protocol['cases']),coarse_executable_families=6,training_effective_sample_size=0,effective_sample_size=0,independent_new_mathematical_families_claimed=0,temporal_holdout=dict(training_through=418,new419_contracts_hidden=6,bounded_no_path_per_policy=6),whole_lineage_holdout=dict(lineages=['ns-one-long','original-cech-fv'],bounded_no_path_per_policy=2),hostile_abstention_per_policy=6,unknown_marking_abstention_per_policy=1,leakage_audit=dict(training_rows=0,producer_conditioned_manual_cases=True,companion_receipts_collapsed=True,shared_previous_campaign_lineages=True,independent_generalization_claim=False),readiness_gate=dict(supervised_ranking=False,RL=False,reason='No independent training examples and no nontrivial admitted action-ranking choice after exact schema filtering.'),equal_checker_budget=2,equal_producer_parameter_budgets=True,cross_family_primitive_equivalence=False,learned_gain_claim=False,automatic_promotions=0)
 put('trajectory/evaluation-v1.json',evaluation);put('trajectory/model-card-v1.json',dict(schema='Theory419TrajectoryModelCard-v1',model='none; two deterministic symbolic baselines',training=False,weights=None,readiness=evaluation['readiness_gate'],authority='Proposal/execution evaluation only; no promotion or atlas mutation.',automatic_promotions=0))
if __name__=='__main__':freeze()if len(sys.argv)>1 and sys.argv[1]=='freeze'else evaluate()
