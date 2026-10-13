"""Two deterministic constructor orders with exact guards and equal checker budgets."""
from pathlib import Path
from hashlib import sha256
from fractions import Fraction as Q
from collections import Counter
import copy,json,sys,gzip
import runtime_review_v1 as common
R=common.R;D=common.D/'trajectory';core=common.core;qualified=common.qualified
pin=common.pin;H=common.H;clone=common.clone
def save(n,x):
 p=D/n;p.parent.mkdir(parents=True,exist_ok=True);p.write_text(json.dumps(x,indent=2,sort_keys=True)+'\n');return pin(p)
POLICIES=['expansion-first','spectrum-first']
FAMILIES={'zeta':'actual-interleaved-PF-AF','nativebar':'actual-concurrent-itinerary-bar','damping':'literal-time5-Thorin-damping'}
def load():
 cp=R/sys.argv[2];rows=json.loads(cp.read_text())['services'];by={r['arguments'][1]:r for r in rows};return cp,rows,by
def freeze():
 cp,rows,by=load();base={k:json.loads((R/r['positive_example']['path']).read_text())for k,r in by.items()};cases=[]
 def add(id,key,z,expected='validated',residual=None,forced=None,mask=False,temporal=False,budget=1):
  cases.append(dict(id=id,family=FAMILIES.get(key,key),service_key=key,source_interface=z['schema'],target_interface=by[key]['output_schema']if key in by else'OriginalCM15H1Map-v1',supplied_input=z,checker_budget=budget,expected_for_audit_only=expected,residual_after_success=residual,forced_producer=forced,whole_family_masked=mask,temporal_prefix_only=temporal))
 for name,re,im,mode in [('shared-zeta','7/2','-3/2','zeta'),('shared-boundary','5/2','2','zeta'),('shared-heat','3','1','heat-mellin'),('removable-zero','0','0','zeta'),('removable-minus-one','-1','0','zeta'),('removable-minus-eight','-8','0','zeta'),('continuation','-1/2','1/3','zeta')]:
  z=clone(base['zeta']);z.update(s=dict(real=re,imag=im),mode=mode);z.pop('producer');add(name,'zeta',z)
 z=clone(base['zeta']);z.pop('producer');add('hostile-direct-removable','zeta',z,'invalid',forced='direct-spectrum')
 for name,field,value in [('hostile-PF-trace','trace','normalized-PF-state'),('hostile-precision','absolute_bits',81),('hostile-real-pole','s',dict(real='2',imag='0'))]:
  z=clone(base['zeta']);z.pop('producer');z[field]=value;add(name,'zeta',z,'invalid',forced='meromorphic-expansion')
 add('nativebar-positive-degree','nativebar',clone(base['nativebar']))
 add('nativebar-outside-restriction','nativebar',json.loads((R/by['nativebar']['changed_example']['path']).read_text()))
 add('nativebar-physical-goal','nativebar',clone(base['nativebar']),'useful-partial',dict(type='missing-physical-occupation-and-Floer-adapter',required='A stationary physical law and analytic/categorical receiver; initialized selector law alone supplies neither.',closed=False))
 z=clone(base['nativebar']);z['state']='physical-stationary-occupation';add('nativebar-hostile-state','nativebar',z,'invalid')
 add('damping-same-copy','damping',clone(base['damping']))
 z=clone(base['damping']);z.update(claim='independent-two-leg',legs=['A','B']);add('damping-independent-product-goal','damping',z,'useful-partial',dict(type='missing-product-law-evidence',required='Distinct labels pass dependency syntax; a product law on the original receiver is separately required.',closed=False))
 z=clone(base['damping']);z['p']='7/3';add('damping-hostile-uniform-threshold','damping',z,'invalid')
 z=clone(base['damping']);z['claim']='independent-two-leg';add('damping-hostile-shared-label','damping',z,'invalid')
 z=clone(base['zeta']);z.pop('producer');z['s']=dict(real='3',imag='0');add('masked-whole-AF','zeta',z,'bounded-no-path',mask=True)
 add('temporal-prior-damping','damping',clone(base['damping']),'bounded-no-path',temporal=True)
 add('missing-original-H1','original-CM15-H1',dict(schema='OriginalCM15H1Request-v1'),'bounded-no-path')
 add('zero-checker-budget','zeta',clone(z),'bounded-no-path',budget=0)
 env=[pin(cp),pin(R/'theory396-search-current-v1.json'),pin(R/'theory396-search-manual-v1.md'),pin(R/'atlas-deltas/theory396/atlas/manifest.json'),pin(R/'atlas-deltas/theory396/grammar-manifest.json'),pin(R/'theory396-coordinate-delta.json'),pin(R/'apoly/checked_source_service.py'),pin(R/'apoly/checked_source_service_qualified.py'),pin(Path(__file__))]
 for row in rows:
  for p in [row['implementation'],*row['dependencies'],*row['evidence']]:core.read_pin(p);env.append(p)
 env=list({p['path']:p for p in env}.values())
 actions=[dict(id='meromorphic-expansion',source=by['zeta']['input_schema'],target=by['zeta']['output_schema'],family=FAMILIES['zeta'],contract=H(by['zeta']),guards='Compact [-1,4]x[-8,8] plus exact removable integers -8..0 in zeta mode; exact checker enforces remaining guards.'),dict(id='direct-spectrum',source=by['zeta']['input_schema'],target=by['zeta']['output_schema'],family=FAMILIES['zeta'],contract=H(by['zeta']),guards='5/2 <= Re(s) <= 4 and |Im(s)| <= 8; exact checker enforces trace, precision and mode.'),*[dict(id=k,source=by[k]['input_schema'],target=by[k]['output_schema'],family=FAMILIES[k],contract=H(by[k]),guards=by[k]['guards'])for k in ('nativebar','damping')]]
 save('frozen-suite-v1.json',dict(schema='Theory397TrajectoryFrozenSuite-v1',baseline_commit=json.loads((R/'theory397-baseline.json').read_text())['repository_commit'],contracts=pin(cp),environment=env,policies=POLICIES,actions=actions,cases=cases,canonical_case_kind='typed-construction-state',canonical_cases=len(cases),automatic_promotions=0,frozen_before_trajectory_execution=True,blind=False,role_coupling='This same fresh reviewer inspected candidate implementations and expected mathematics. Outcomes are excluded from action selection; this is a conditioned symbolic constructor comparison, not blind or first-origin discovery.',policy_definitions={'expansion-first':'Typed domain filtering, then expansion before direct spectrum; all other single constructors unchanged.','spectrum-first':'Typed domain filtering, then direct spectrum before expansion; all other single constructors unchanged.'},feature_boundary='Only literal source/target schema, rational argument, mode, forced attacker choice, availability and budget enter selection. IDs, source prose, paths, work numbers, outcome labels and claimed benchmark success do not rank constructors.'))
 print('FROZEN trajectory states',len(cases),flush=True)
def run():
 cp,rows,by=load();suite=json.loads((D/'frozen-suite-v1.json').read_text());assert suite['contracts']==pin(cp)
 for p in suite['environment']:core.read_pin(p)
 inherited,_,_,_=qualified.load(R/'theory396-search-current-v1.json');assert len(inherited)==195
 all_traces=[];results={};observed={}
 for policy in POLICIES:
  outcomes=[]
  for case in suite['cases']:
   key=case['service_key'];z=clone(case['supplied_input']);available=[]
   if case['temporal_prefix_only']:
    assert not [r for r in inherited if r['input_schema']==z['schema']]
   elif not case['whole_family_masked']and key in by:
    if key!='zeta':available=[key]
    elif case['forced_producer']:available=[case['forced_producer']]
    else:
     re,im=Q(z['s']['real']),Q(z['s']['imag']);removable=im==0 and re.denominator==1 and -8<=re<=0 and z['mode']=='zeta'
     if abs(im)<=8 and (-1<=re<=4 or removable):available.append('meromorphic-expansion')
     if abs(im)<=8 and Q(5,2)<=re<=4:available.append('direct-spectrum')
   order=['meromorphic-expansion','direct-spectrum']if policy=='expansion-first'else['direct-spectrum','meromorphic-expansion']
   ranked=sorted(available,key=lambda x:order.index(x)if x in order else 0)
   state=dict(source_interface=case['source_interface'],target_interface=case['target_interface'],input_sha256=H(z),visible_actions=available,visible_slice=H(suite['actions']),coefficients='exact rational or rigorous complex-ball enclosure',domain_guards='retained in exact service contract',residual=case['residual_after_success'],checker_budget=case['checker_budget'])
   calls=0;invocation=None;selected=None
   if not ranked or case['checker_budget']==0:
    terminal='bounded-no-path';residual=dict(type='budget-zero'if case['checker_budget']==0 else'missing-visible-constructor',reopening='Increase the zero budget, restore the masked or temporally excluded family, or supply a reviewed typed original-receiver producer. No universal impossibility is claimed.')
   else:
    selected=ranked[0]
    if key=='zeta':z['producer']=selected
    output,code=core.execute(by[key],qualified.strict_input(core.canonical(z)));calls=1
    invocation=save('invocations/'+policy+'-'+case['id']+'.json',dict(result=output,exit_code=code,actual_subprocess_calls=1))
    if code==2:
     assert output['status']=='guard-rejected';terminal='invalid';residual=dict(type='exact-guard-rejection',reason=output['output']['reason'])
    else:
     assert code==0 and output['status']=='checked';terminal='useful-partial'if case['residual_after_success']else'validated';residual=case['residual_after_success'];observed[policy,case['id']]=output['output']
   assert terminal==case['expected_for_audit_only'],(policy,case['id'],terminal)
   trace=dict(schema='AtlasTrajectoryEvaluation-v1',campaign='Theory397',id=policy+'-'+case['id'],origin_class='conditioned-symbolic-constructor-evaluation',family=case['family'],frozen_suite=pin(D/'frozen-suite-v1.json'),source_interface=case['source_interface'],target_interface=case['target_interface'],initial_visible_state=state,canonical_AST=dict(operation='checked-instance'if selected else'bounded-abstention',selected_action=selected,input=z),dependency_partial_order=['typed-domain-eligibility','symbolic-producer-order','exact-local-checker','manual-root-adjudication-pending'],state_hashes=[H(state),H(dict(state=state,terminal=terminal,residual=residual,selected=selected,invocation=invocation))],ranked_producers=ranked,checker_budget=case['checker_budget'],checker_calls=calls,invocation=invocation,terminal_class=terminal,residual_AST=residual,authority_before='candidate',authority_after='computational-evaluation-only',automatic_promotions=0,training_eligible=False,learned_model_used=False,blind=False)
   ref=save('traces/'+trace['id']+'.json',trace);all_traces.append(trace)
   outcomes.append(dict(case=case['id'],family=case['family'],checker_budget=case['checker_budget'],checker_calls=calls,terminal_class=terminal,selected_action=selected,eligible_actions=len(ranked),first_useful_checker_call=1 if terminal in ('validated','useful-partial')else None,trace=ref))
  results[policy]=dict(outcomes=outcomes,actual_checker_calls=sum(x['checker_calls']for x in outcomes),allocated_checker_budget=sum(x['checker_budget']for x in outcomes),terminal_classes={t:sum(x['terminal_class']==t for x in outcomes)for t in ('validated','useful-partial','invalid','bounded-no-path')})
  print(policy,results[policy]['terminal_classes'],flush=True)
 for a,b in zip(results[POLICIES[0]]['outcomes'],results[POLICIES[1]]['outcomes']):assert (a['case'],a['checker_budget'],a['checker_calls'])==(b['case'],b['checker_budget'],b['checker_calls'])
 comparisons=[]
 for name in ('shared-zeta','shared-boundary','shared-heat'):
  left=observed[POLICIES[0],name];right=observed[POLICIES[1],name];assert left['producer']!=right['producer']
  for k in ('real_interval','imag_interval'):
   a,b=map(Q,left[k]);c,d=map(Q,right[k]);assert max(a,c)<=min(b,d)
  comparisons.append(dict(case=name,distinct_constructor_choices=True,same_output_sort=left['schema'],rational_interval_intersections_nonempty=True))
 groups=[]
 for c in suite['cases']:
  companions=[t for t in all_traces if t['id'].endswith('-'+c['id'])]
  assert len(companions)==2
  groups.append(dict(state_id=c['id'],state_hash=H(companions[0]['initial_visible_state']),family=c['family'],companion_trajectories=[t['id']for t in companions],distinct_paths_retained=len({H(t['canonical_AST'])for t in companions}),training_eligible=False))
 p=D/'canonical-trajectories-v1.json.gz';p.write_bytes(gzip.compress(core.canonical(dict(schema='Theory397CanonicalTrajectories-v1',states=groups,trajectories=all_traces,automatic_promotions=0,training_eligible=False)),mtime=0))
 for p0 in suite['environment']:core.read_pin(p0)
 executed={t['family']for t in all_traces if t['checker_calls']};families={c['family']for c in suite['cases']}
 counts=dict(local_Euler_supporting_engine_rules=25,local_Euler_supporting_engine_interfaces=33,inherited_Source_rules=427,inherited_Source_interfaces=439,current_entrypoint_rule_union=430,current_entrypoint_interface_union=440,new_native_rules=0,new_native_interfaces=0)
 save('evaluation-v1.json',dict(schema='Theory397TrajectoryEvaluation-v1',status='PASS',automatic_promotions=0,training_effective_sample_size=0,training_performed=False,learned_model_used=False,readiness_gate=False,reinforcement_learning=False,return_conditioning=False,ranking_gain_claimed=False,canonical_case_kind='typed-construction-state',canonical_cases=len(suite['cases']),raw_trajectory_records=len(all_traces),canonical_mathematical_families=len(families),executed_mathematical_families=len(executed),actual_checker_calls=sum(t['checker_calls']for t in all_traces),frozen_suite=pin(D/'frozen-suite-v1.json'),canonical_trajectories=pin(p),environment_implementation=pin(Path(__file__)),policy_results=results,same_output_producer_comparisons=comparisons,temporal_holdout=dict(prior_services=195,excluded_current_damping_schema=True,semantics='Versioned action availability, not an unseen mathematical lineage.',generalization_claim=False),whole_lineage_holdout=dict(removed='actual-interleaved-PF-AF',both_zeta_producers_removed=True,semantics='Whole current AF action family masked; all absent constructors cause bounded abstention.',generalization_claim=False),bounded_no_path=dict(frozen_atlas=pin(R/'atlas-deltas/theory396/atlas/manifest.json'),frozen_grammar=pin(R/'atlas-deltas/theory396/grammar-manifest.json'),visible_actions=pin(D/'frozen-suite-v1.json'),model='none',checker_budget_per_case='0 or 1, explicitly pinned',claim='Only this finite current-action slice, temporal/masked availability and budget are exhausted. Original H1 has no compatible schema in this candidate slice; all195 inherited contracts were checked only for the explicit temporal schema, not for arbitrary multistep reachability.',reopening='New compatible producer, restored visibility, or increased zero budget.'),comparison_limit='Unlike the predecessor single-action schemas, three states offer two genuinely different algorithms of the same output sort. The two symbolic orders choose different producers and obtain overlapping enclosures using one actual checker invocation each. There is no performance or ranking superiority claim; three families and researcher-known examples do not establish learned generalization.',leakage_audit=dict(companion_receipts_grouped=True,first_origin_claim=False,blind=False,role_coupling_disclosed=True,query_design_knows_research=True,no_fitting=True,outcome_labels_excluded_from_selection=True,paths_ids_work_numbers_excluded_from_selection=True,feature_fields=['schema','argument','mode','explicit forced hostile action','availability','budget'],companion_receipts_not_independent_training=True),**counts))
 print('PASS',len(suite['cases']),'states',len(all_traces),'traces',sum(t['checker_calls']for t in all_traces),'calls',len(executed),'executed families',flush=True)
if __name__=='__main__':{'freeze':freeze,'run':run}[sys.argv[1]]()
