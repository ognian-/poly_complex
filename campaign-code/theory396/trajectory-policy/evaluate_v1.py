"""Bounded read-only deterministic trajectory evaluation; no training or root admission."""
from pathlib import Path
from hashlib import sha256
from collections import Counter
import copy,gzip,json,math,re,sys,subprocess
R=Path(__file__).resolve().parents[3];D=Path(__file__).resolve().parent
sys.path.insert(0,str(R/'apoly'))
import checked_source_service as core
import checked_source_service_qualified as qualified

def pin(p):
 p=Path(p);b=p.read_bytes();return dict(path=str(p.relative_to(R)),bytes=len(b),sha256=sha256(b).hexdigest())
def save(n,x):
 p=D/n;p.parent.mkdir(parents=True,exist_ok=True);p.write_text(json.dumps(x,indent=2,sort_keys=True)+'\n');return pin(p)
def H(x):return sha256(core.canonical(x)).hexdigest()
def clone(x):return copy.deepcopy(x)
def tokens(s):return set(re.findall(r'[a-z]{2,}',s.lower()))

cp=R/'campaign-code/theory396/root/candidate-service-contracts-v3.json';contracts=json.loads(cp.read_text())['services'];by={x['arguments'][1]:x for x in contracts}
config=R/'theory395-search-current-v1.json';cfg=json.loads(config.read_text());old=json.loads((R/cfg['checked_source_services']['manifest']['path']).read_text())['services'];assert len(old)==192
assert not {r['id']for r in contracts}&{r['id']for r in old}
base={k:json.loads((R/r['positive_example']['path']).read_text())for k,r in by.items()}
family={'af':'actual-interleaved-PF-AF','zeta':'actual-interleaved-PF-AF','bar':'actual-concurrent-signed-bar'}
# Two symbolic baselines, declared before outcome execution. Eligibility is exact input schema.
policies=['typed-literal-overlap','semantic-idf']
action_features={r['id']:dict(name=r['name'],guards=r['guards'])for r in contracts}
feature_tokens={sid:tokens(' '.join([v['name'],*v['guards']]))for sid,v in action_features.items()}
df=Counter(t for ts in feature_tokens.values()for t in ts)
inputs=[pin(cp),pin(config),cfg['checked_source_services']['manifest'],pin(R/'atlas-deltas/theory395/atlas/manifest.json'),pin(R/'atlas-deltas/theory395/grammar-manifest.json'),pin(R/'apoly/checked_source_service.py'),pin(R/'apoly/checked_source_service_qualified.py')]
for r in contracts:
 for p in [r['implementation'],*r['dependencies'],*r['evidence']]:core.read_pin(p);inputs.append(p)
for p in inputs:
 if 'sha256'in p:core.read_pin(p)
cases=[]
def add(id,key,query,payload,expected='validated',residual=None,mask=None,temporal=False):
 cases.append(dict(id=id,family=family.get(key,key),query=query,supplied_input=payload,expected_for_audit_only=expected,residual_after_success=residual,mask_family=mask,temporal_prefix_only=temporal,checker_budget=1))
add('af-exact','af','compute actual labelled PF endpoint binary conditional expectations',clone(base['af']))
p=clone(base['af']);p['copy_order']=[0,3,2,1,4,5]
add('af-noncommuting','af','compute scale coupling commutator on a changed copy order',p)
add('af-original-geometric-goal','af','compute finite conditional expectations toward original geometric operator',clone(base['af']),'useful-partial',dict(type='missing-native-realization',required='original smooth/geometric core and physical state identification',closed=False))
p=clone(base['af']);p['state']='normalized-physical-state'
add('af-wrong-state','af','PF conditioning with asserted physical state',p,'invalid')
p=clone(base['zeta']);p['s']=dict(real='7/2',imag='3/2');p['absolute_bits']=64
add('zeta-exact','zeta','evaluate shifted AF Hilbert spectral zeta with rigorous enclosure',p)
p=clone(base['zeta']);p['s']=dict(real='-1/2',imag='3/7');p['absolute_bits']=64
add('zeta-continuation','zeta','meromorphic continuation of shifted AF zeta away from poles',p)
p=clone(base['zeta']);p['mode']='heat-mellin';p['s']=dict(real='7/2',imag='3/2')
add('zeta-original-heat-goal','zeta','Gamma Mellin spectral factor toward original physical heat trace',p,'useful-partial',dict(type='missing-state-generator-comparison',required='original physical generator and Hilbert trace identification',closed=False))
p=clone(base['zeta']);p['trace']='normalized-PF-state'
add('zeta-wrong-trace','zeta','evaluate same shifted zeta using normalized algebra trace',p,'invalid')
add('bar-exact','bar','signed bar coherence on actual two concurrent faces',clone(base['bar']))
p=clone(base['bar']);p['weights']=['2/11','3/11','6/11'];p['word']=[dict(degree=1,basis_index=3),dict(degree=0,basis_index=4)]
add('bar-changed','bar','signed bar transfer with changed retained positive state',p)
add('bar-physical-goal','bar','finite bar coherence toward physical single-recorder Floer descent',clone(base['bar']),'useful-partial',dict(type='missing-receiver-and-analytic-completion',required='primitive single-recorder 2-cell, physical state and Floer adapter',closed=False))
p=clone(base['bar']);p['sign_convention']='unsigned'
add('bar-wrong-sign','bar','bar transfer dropping the suspended signs',p,'invalid')
for id,schema,question in [('original-h1','OriginalCM15H1Map-v1','produce the original rational CM15 surface H1 map'),('full-w3','InitialW3NygaardComparison-v1','construct full initial Witt Nygaard comparison'),('physical-core','OriginalPhysicalGeometricCore-v1','construct the original physical RDIC geometric core')]:
 add(id,id,question,dict(schema=schema),'bounded-no-path')
for key in by:
 add('masked-'+key,key,'recover a masked whole lineage '+by[key]['name'],clone(base[key]),'bounded-no-path',mask=family[key])
 add('temporal-'+key,key,'query frozen predecessor for newly changed receiver '+by[key]['name'],clone(base[key]),'bounded-no-path',temporal=True)
assert len(cases)==21
suite=save('frozen-suite-v1.json',dict(schema='Theory396TrajectoryFrozenSuite-v1',baseline_commit=subprocess.check_output(['git','rev-parse','HEAD'],cwd=R,text=True).strip(),contracts=pin(cp),environment=inputs,policies=policies,actions=action_features,cases=cases,automatic_promotions=0,blind=False,role_coupling='Same fresh agent previously audited these candidate services; this is a subsequent bounded evaluator role, not an independent blind benchmark or unseen generalization test.'))
results={}
all_trajectories=[]
for policy in policies:
 traces=[]
 for case in cases:
  visible=[]if case['temporal_prefix_only']else [r for r in contracts if family[r['arguments'][1]]!=case['mask_family']]
  # Temporal schema absence is checked against all192 prior actions, not just a handpicked empty list.
  if case['temporal_prefix_only']:
   assert not [r for r in old if r.get('input_schema')==case['supplied_input']['schema']]
  eligible=[r for r in visible if r['input_schema']==case['supplied_input']['schema']]
  query=tokens(case['query'])
  def score(row):
   common=query&feature_tokens[row['id']]
   return len(common)if policy=='typed-literal-overlap'else sum(math.log(1+3/(1+df[t]))for t in common)
  rankings=sorted([dict(action=r['id'],score=score(r))for r in eligible],key=lambda z:(-z['score'],z['action']))
  state=dict(input_schema=case['supplied_input']['schema'],supplied_input_sha256=H(case['supplied_input']),visible_action_hashes=[H(r)for r in visible],target_residual=case['residual_after_success'],checker_budget=1)
  before=H(state);calls=0;invocation=None
  if not rankings:terminal='bounded-no-path';residual=dict(type='missing-visible-action',schema=case['supplied_input']['schema'],reopening='Supply an admitted exact receiver action or restore the masked/version-excluded whole family; this is bounded by the frozen three-contract view and budget1.')
  else:
   row=next(r for r in eligible if r['id']==rankings[0]['action']);calls=1
   output,code=core.execute(row,qualified.strict_input(core.canonical(case['supplied_input'])))
   invocation=save('invocations/'+policy+'-'+case['id']+'.json',dict(result=output,exit_code=code))
   if code==2:
    assert output['status']=='guard-rejected';terminal='invalid';residual=dict(type='exact-guard-rejected',reason=output['output']['reason'])
   else:
    assert code==0 and output['status']=='checked';terminal='useful-partial'if case['residual_after_success']else'validated';residual=case['residual_after_success']
  assert terminal==case['expected_for_audit_only'],(policy,case['id'],terminal)
  after=H(dict(state=state,terminal=terminal,residual=residual,invocation_sha256=invocation['sha256']if invocation else None))
  trajectory=dict(schema='AtlasTrajectoryEvaluation-v1',campaign='Theory396',id=policy+'-'+case['id'],origin_class='conditioned-symbolic-policy-evaluation',family=case['family'],frozen_suite=suite,source_interface=case['supplied_input']['schema'],target_interface='bounded-checked-instance-with-retained-residual',visible_slice_hash=H(state['visible_action_hashes']),canonical_AST=dict(operation='checked-instance'if rankings else'bounded-abstention',action=rankings[0]['action']if rankings else None,input=case['supplied_input']),dependency_order=['typed-eligibility','symbolic-ranking','exact-checker','root-adjudication-pending'],state_hashes=[before,after],question=case['query'],rankings=rankings,checker_budget=1,checker_calls=calls,invocation=invocation,residual_AST=residual,terminal_class=terminal,authority_before='candidate-input',authority_after='computational-evaluation-only',manual_adjudication='pending root; never a promotion',automatic_promotions=0,blind=False,model=None,training_eligible=False)
  ref=save('trajectories/'+policy+'-'+case['id']+'.json',trajectory);all_trajectories.append(trajectory)
  traces.append(dict(case=case['id'],family=case['family'],terminal_class=terminal,checker_calls=calls,eligible_actions=len(eligible),first_useful_checker_call=1 if terminal in ['validated','useful-partial']else None,trace=ref))
 results[policy]=dict(allocated_checker_budget=len(cases),actual_checker_calls=sum(x['checker_calls']for x in traces),terminal_counts=dict(Counter(x['terminal_class']for x in traces)),outcomes=traces)
 print(policy,results[policy]['terminal_counts'],flush=True)
for p in inputs:core.read_pin(p)
assert results[policies[0]]['actual_checker_calls']==results[policies[1]]['actual_checker_calls']==12
# Canonical trajectories quotient policy companions and no-op action-order/serialization differences.
canonical={}
for t in all_trajectories:
 key=H(dict(family=t['family'],source=t['source_interface'],initial_state_hash=t['state_hashes'][0],AST=t['canonical_AST'],residual=t['residual_AST'],terminal=t['terminal_class']))
 canonical.setdefault(key,[]).append(t['id'])
export=dict(schema='Theory396CanonicalEvaluationTrajectories-v1',schema_version=1,rows=[dict(canonical_key=k,companion_rows=v,trajectory=next(t for t in all_trajectories if t['id']==v[0]))for k,v in canonical.items()],training_eligible=False,automatic_promotions=0)
raw=json.dumps(export,sort_keys=True,separators=(',',':')).encode();p=D/'canonical-trajectories-v1.json.gz';p.write_bytes(gzip.compress(raw,mtime=0))
evaluation=dict(schema='Theory396TrajectoryEvaluation-v1',status='PASS-EVALUATION-ONLY',frozen_suite=suite,canonical_trajectories=pin(p),policies=results,raw_episode_rows=len(all_trajectories),canonical_episode_rows=len(canonical),executed_action_contracts=3,executed_mathematical_families=2,training_ESS=0,automatic_promotions=0,learned_inference=False,ranking_gain_claimed=False,readiness_gate=False,
 temporal_holdout=dict(prior_services=192,new_contracts_absent=3,each_new_schema_absent=True,genuine_unseen_generalization=False,meaning='Versioned action-availability test; researcher already knew396 outcomes.'),whole_lineage_holdout=dict(removed_families=['actual-interleaved-PF-AF','actual-concurrent-signed-bar'],AF_removes_both_expectation_and_zeta=True,result='all corresponding cases abstain',genuine_unseen_generalization=False),
 comparison_limit='Every exact request schema has at most one eligible action. Scores are computed, but this tests typed dispatch and guards, not learned ranking or long-route construction superiority.',
 leakage_audit=dict(blind=False,role_coupling_disclosed=True,no_fitting=True,ids_paths_work_numbers_excluded_from_ranking_features=True,labels_excluded_from_ranking_features=True,feature_fields=['name','guards'],whole_AF_family_grouped=True,policy_companions_quotiented=True,query_design_knows_research=True),
 no_path_bounds=dict(model='none',budget=1,atlas=pin(R/'atlas-deltas/theory395/atlas/manifest.json'),grammar=pin(R/'atlas-deltas/theory395/grammar-manifest.json'),visible_slice=suite,reopening='An original H1, full W3 or physical core producer requires an exact new typed contract and receiver-local adjudication; restoring masks or extending temporal view reopens missing-action outcomes.'))
save('evaluation-v1.json',evaluation)
print('PASS',len(canonical),'canonical trajectories')
