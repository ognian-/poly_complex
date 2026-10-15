"""Fresh deterministic typed-action baselines; no training or atlas mutation."""
from pathlib import Path
import sys,json,gzip,copy
ROOT=Path(__file__).resolve().parents[3]
sys.path.insert(0,str(ROOT/'campaign-code/theory416/runtime'))
from common_v1 import *
from detached_audit_v1 import invoke
import native_suite_v2 as native
from collections import Counter

T=Path(__file__).resolve().parent
SERVICES=read(D/'candidate-service-contract-proposals-v2.json')['services']
F={s['family']:s for s in SERVICES}
ANCESTRY={'recorder-resume':'arithmetic','principal114':'geometry','genus-one-pencil':'geometry','quantum-haar':'analysis','shape-mellin':'analysis','native-continuation':'geometry+arithmetic'}

def save(name,value):return put('../trajectory/'+name,value)

def freeze():
    cases=[]
    for s in SERVICES:
        for kind,key in [('changed','runtime_changed'),('hostile','hostile'),('temporal','runtime_changed'),('whole-lineage','runtime_changed'),('zero-budget','runtime_changed')]:
            visible=[q['id']for q in SERVICES if kind!='temporal' and not(kind=='whole-lineage' and ANCESTRY[q['family']]==ANCESTRY[s['family']])]
            cases.append(dict(id=s['family']+'-'+kind,family=s['family'],kind=kind,input=s[key],source_schema=s['input_schema'],target_schema=s['output_schema'],
                visible_actions=visible,checker_budget=0 if kind=='zero-budget'else 1))
    for family,path in [('recorder-resume','requests/recorder-resume-partial-v1.json'),('principal114','requests/principal114-unconstructed-v1.json')]:
        s=F[family];cases.append(dict(id=family+'-partial',family=family,kind='partial',input=pin(D/path),source_schema=s['input_schema'],target_schema=s['output_schema'],visible_actions=[q['id']for q in SERVICES],checker_budget=1))
    for name,kind,budget in [('sealed-continuation','changed',2),('negative-cofactor-seed','changed',2),('callback-one','partial',1),('local-one','partial',2),
        ('history-tamper','hostile',2),('zero-product-nonrelation','hostile',2),('callback-zero','zero-budget',0),('sealed-continuation','temporal',2),('sealed-continuation','whole-lineage',2)]:
        cases.append(dict(id='native-'+name+'-'+kind,family='native-continuation',kind=kind,native_case=name,
            source_schema=['ReachableRecorderCheckpoint416','PrincipalRelation114Seed416'],target_schema='PrincipalPower114_416',
            visible_actions=[]if kind in ['temporal','whole-lineage']else native.C.RULE_NAMES,checker_budget=budget))
    save('frozen-suite-v1.json',dict(schema='Theory416FrozenTrajectorySuite-v1',before_execution=True,cases=cases,
        contracts=pin(D/'candidate-service-contract-proposals-v2.json'),native_cases=pin(D/'native/frozen-cases-v2.json'),
        question=pin(D/'question-proposal-freeze-v1.json'),policies=['typed-forward-full-scan','typed-reverse-full-scan'],ancestry=ANCESTRY,
        feature_whitelist=['source_schema','target_schema','visible_signature','remaining_checker_budget'],
        excluded_features=['case ID','family ID','outcome','kind','benchmark verdict','work ID','response bytes','source paper identity'],
        chronology='Conditioned prospective requests after producer implementations; frozen before these policy executions. No blind discovery or learned generalization claimed.',automatic_promotions=0))

def detached(case,policy):
    order=SERVICES if policy=='typed-forward-full-scan'else list(reversed(SERVICES))
    selected=[];comparisons=0
    for s in order:
        if s['id'] not in case['visible_actions']:continue
        # Full scan makes actual signature comparisons equal across baselines.
        matches=[case['source_schema']==s['input_schema'],case['target_schema']==s['output_schema']];comparisons+=2
        if all(matches):selected.append(s)
    assert len(selected)<=1
    if not selected or not case['checker_budget']:
        return dict(terminal_class='bounded-no-path',checker_calls=0,primitive_costs={},signature_comparisons=comparisons,execution=None,action_steps=[])
    out=invoke(selected[0],case['input'],'trajectory-'+policy+'-'+case['id'])
    status=out['status'];terminal='invalid'if out['exit_code']==2 else'useful-partial'if status in ['BUDGET_EXHAUSTED','UNCONSTRUCTED-RELATION']else'validated'
    return dict(terminal_class=terminal,checker_calls=1,primitive_costs=out['primitive_costs'],signature_comparisons=comparisons,execution=out,
        action_steps=[dict(action='invoke-checked-instance',contract=selected[0]['id'],input=case['input'],output_status=status,guard_result='rejected'if terminal=='invalid'else'retained',response=out['response'])])

def composed(case,policy):
    if not case['visible_actions']or not case['checker_budget']:
        return dict(terminal_class='bounded-no-path',checker_calls=0,primitive_costs={},signature_comparisons=len(case['visible_actions']),execution=None,action_steps=[])
    spec=next(x for x in read(D/'native/frozen-cases-v2.json')['cases']if x['name']==case['native_case'])
    out=native.execute(spec['given'],case['checker_budget'],spec['max_steps'])
    terminal='validated'if out['result']['status']=='constructed'else'useful-partial'if out['result']['status']=='budget-stop'else'invalid'
    artifact=save('traces/'+policy+'-'+case['id']+'-execution-v1.json.gz',out)
    return dict(terminal_class=terminal,checker_calls=out['result']['checker_calls'],primitive_costs=out['primitive_costs'],signature_comparisons=2,
        execution=dict(response=artifact,output_digest=sha256(json.dumps(out,sort_keys=True).encode()).hexdigest()),action_steps=out['result']['events'],
        useful_partial_constructions=out['result']['partial_constructions'])

def run():
    suite=read(T/'frozen-suite-v1.json');checked(suite['contracts']);checked(suite['native_cases'])
    cfg=read(D/'search-current-snapshot-v1.json');freezeq=read(D/'question-proposal-freeze-v1.json')
    results={};traces=[]
    for policy in suite['policies']:
        rows=[]
        for c in suite['cases']:
            out=composed(c,policy)if c['family']=='native-continuation'else detached(c,policy)
            expected='invalid'if c['kind']=='hostile'else'useful-partial'if c['kind']=='partial'else'validated'if c['kind']=='changed'else'bounded-no-path'
            assert out['terminal_class']==expected,(c['id'],out['terminal_class'],expected)
            state={k:v for k,v in c.items()if k not in ['kind','id','family','native_case']}
            after=dict(remaining_checker_budget=c['checker_budget']-out['checker_calls'],terminal_class=out['terminal_class'],
                residuals=['Generic AST parser/interpreter and arbitrary program dispatcher','Atomic transitive snapshot and ABA history','Full174 relation function constructors, family extension and original312','Infinite random input or physical clock'],
                reopening='Supply exact missing typed producer, restore pinned visible family, or explicitly increase local/global budget.')
            trace=dict(schema='AtlasTrajectory-v1',trajectory_id=policy+'-'+c['id'],campaign='Theory416',frozen_commit=freezeq['baseline_commit'],
                family=c['family'],ancestry=ANCESTRY[c['family']],origin_class='conditioned-prospective-runtime',source_interface=c['source_schema'],target_interface=c['target_schema'],
                state_before=state,state_before_sha256=sha256(json.dumps(state,sort_keys=True).encode()).hexdigest(),
                state_after=after,state_after_sha256=sha256(json.dumps(after,sort_keys=True).encode()).hexdigest(),
                initially_visible_atlas_slice=c['visible_actions'],atlas=cfg['current_written_atlas'],grammar=cfg['current_written_grammar'],coordinates=cfg['current_written_coordinates'],
                benchmark=pin('campaign-code/theory416/root/blind-adjudication-v1.json'),environment=pin(__file__),configuration=pin(D/'search-current-snapshot-v1.json'),
                construction_ast=native.goal()['alternatives'][0]if c['family']=='native-continuation'else dict(operation='checked-instance',source=c['source_schema'],target=c['target_schema']),
                dependency_partial_order=['strict-decode','input-guard-and-pins','typed-action','exact-local-check','retain-residual','manual-root-adjudication'],
                authority_before='candidate',authority_after='runtime-checked-instance',manual_decision='Root mathematical adjudication pending',
                blindness=False,retrieval=False,learned_model=None,policy=policy,decoding_budget=c['checker_budget'],automatic_promotions=0,**out)
            p=save('traces/'+policy+'-'+c['id']+'-v1.json.gz',trace)
            traces.append(dict(case=c['id'],policy=policy,family=c['family'],ancestry=ANCESTRY[c['family']],trace=p))
            rows.append(dict(case=c['id'],**out))
        results[policy]=rows
        print(policy,Counter(x['terminal_class']for x in rows),flush=True)
    for a,b in zip(*results.values()):
        for key in ['case','terminal_class','checker_calls','primitive_costs','signature_comparisons']:
            assert a[key]==b[key],(a['case'],key)
        if a['execution'] is not None:assert a['execution']['output_digest']==b['execution']['output_digest'],a['case']
    canonical=[]
    for c in suite['cases']:
        refs=[t['trace']for t in traces if t['case']==c['id']]
        canonical.append(dict(canonical_id=c['id'],family=c['family'],ancestry=ANCESTRY[c['family']],policy_companions=refs,
            quotient='Policy order and result/guard/evidence companions are one construction family; scalar variations do not add independent training samples.'))
    index=save('canonical-trajectories-v1.json.gz',dict(schema='Theory416CanonicalTrajectoryIndex-v1',records=canonical,raw_records=len(traces),
        canonical_records=len(canonical),action_steps=sum(len(x['action_steps'])for rows in results.values()for x in rows),
        training_effective_sample_size=0,operational_families=6,coarse_ancestry_groups=3,independent_sample_claim=False,automatic_promotions=0))
    metrics={p:dict(cases=len(rows),terminal_classes=dict(Counter(x['terminal_class']for x in rows)),checker_calls=sum(x['checker_calls']for x in rows),
        selected_hostiles_rejected=sum(x['terminal_class']=='invalid'for x in rows),useful_partials=sum(x['terminal_class']=='useful-partial'for x in rows),
        complete_route_recovery='All available explicitly typed changed routes; no learned score or masked-route inference.',rows=rows)for p,rows in results.items()}
    ev=save('evaluation-v1.json',dict(schema='Theory416TrajectoryEvaluation-v1',status='PASS',canonical_trajectories=index,raw_trajectory_records=len(traces),canonical_cases=len(canonical),policy_results=metrics,
        temporal_holdout='All new416 actions absent from pinned415 visible action slice: actual abstention. Earlier producer output not used as a hidden416 action.',
        whole_lineage_holdout='Whole current arithmetic, geometry, or analysis ancestry masked, including both parents of native continuation. This is a current operational ancestry split, not a claim of complete historic lineage coverage.',
        hostile_abstention='Malformed receiver/history requests invoke a guard and reject; masked actions abstain before checker invocation. These are reported distinctly.',
        equal_budget_comparison='Both full scans consume equal per-case symbolic checker budgets and equal measured primitive costs. Unrelated primitive units are not summed into a false universal cost.',
        leakage_audit=dict(feature_whitelist=suite['feature_whitelist'],excluded=suite['excluded_features'],future_outputs_in_features=False,companion_family_quotient=True,training_performed=False),
        learned_model_used=False,training_effective_sample_size=0,readiness_gate=False,reinforcement_learning=False,return_conditioning=False,ranking_gain_claimed=False,
        readiness_failure='No fitted policy, zero training ESS, no held-out learned gain or calibration; readiness remains closed.',
        automatic_promotions=0,policy_outputs_mutate_atlas=False))
    save('model-card-v1.json',dict(schema='Theory416TrajectoryModelCard-v1',status='PASS',evaluation=ev,raw_records=len(traces),canonical_records=len(canonical),
        operational_families=6,coarse_ancestry_groups=3,independent_positive_sample_count=0,training_effective_sample_size=0,weights_created=False,
        training_performed=False,learned_model_used=False,readiness_gate=False,reinforcement_learning=False,return_conditioning=False,ranking_gain_claimed=False,
        family_dependence='Principal114 and genus-one pencil share geometric data. Native continuation depends on recorder and principal114; neither companion receipts nor powers are independent families.',automatic_promotions=0))
    print('PASS',len(traces),'raw trajectories;',len(canonical),'canonical cases')

if __name__=='__main__':
    if sys.argv[1:]==['freeze']:freeze()
    elif sys.argv[1:]==['run']:run()
    else:raise SystemExit('freeze or run')
