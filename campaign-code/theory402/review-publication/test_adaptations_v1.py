"""Bounded engineering tests. No publication, alias, goal or mathematical writes."""
from pathlib import Path
from hashlib import sha256
from collections import Counter,defaultdict
import ast,copy,gzip,json,runpy,sys
R=Path(__file__).resolve().parents[3];D='campaign-code/theory402/';O=Path(__file__).resolve().parent
sys.path.insert(0,str(R/D/'publication-prep'))
import publication_evidence_v1 as e
from campaign_context_v1 import load_capture

def read(p):
 b=(R/p).read_bytes();return json.loads(gzip.decompress(b)if p.endswith('.gz')else b)
def pin(p):
 b=(R/p).read_bytes();return dict(path=p,bytes=len(b),sha256=sha256(b).hexdigest())
def need(ok,message):
 if not ok:raise AssertionError(message)
rejections=[]
def reject(name,fn):
 try:fn()
 except (ValueError,KeyError,AssertionError,TypeError)as exc:
  rejections.append(dict(name=name,status='rejected',reason=str(exc)));return
 raise AssertionError('Hostile accepted: '+name)
proposal=read(D+'review-publication/publication-evidence-adoption-proposal-v1.json');adoption=dict(proposal,root_adjudicated=True)
localread=lambda p:copy.deepcopy(adoption)if p==e.ADOPTION else read(p)
need(e.load_adoption(localread,pin)==adoption,'Exact root-adoption fixture failed')
reject('advisory-is-not-root-adoption',lambda:e.load_adoption(lambda p:proposal if p==e.ADOPTION else read(p),pin))
for role in e.ROLES:
 bad=copy.deepcopy(adoption);bad['roles'][role]['sha256']='0'*64
 reject('role-pin-'+role,lambda bad=bad:e.load_adoption(lambda p:bad if p==e.ADOPTION else read(p),pin))
for field,value in [('automatic_promotions',False),('arithmetic_or_execution_changed',True),('new_mathematical_authority',True),('adjudicated_by','agent')]:
 bad={**adoption,field:value};reject('adoption-'+field,lambda bad=bad:e.load_adoption(lambda p:bad if p==e.ADOPTION else read(p),pin))
runtime=read(e.ROLES['runtime']);native=read(e.ROLES['native']);capture=load_capture()
bridge=e.service_contract_bridge(read,pin,adoption,runtime,adoption['roles']['root_contracts']);native_counts=e.native_bridge(read,pin,adoption,runtime,native,capture)
root=read(e.ROLES['root_contracts'])
for name,change in [('different-service-list',lambda x:x['services'][0].update(timeout_seconds=999)),('wrong-selection-input',lambda x:x['selection_input'].update(sha256='0'*64)),('unadjudicated-contract',lambda x:x.update(root_adjudicated=False)),('native-service',lambda x:x['services'][0].update(native_source_port=True))]:
 bad=copy.deepcopy(root);change(bad);reject(name,lambda bad=bad:e.service_contract_bridge(lambda p:bad if p==e.ROLES['root_contracts']else read(p),pin,adoption,runtime,adoption['roles']['root_contracts']))
registry=read(runtime['proposed_service_registry']['path']);bad=copy.deepcopy(registry);bad['services'][-1]['timeout_seconds']=999
reject('registry-suffix-not-reviewed',lambda:e.service_contract_bridge(lambda p:bad if p==runtime['proposed_service_registry']['path']else read(p),pin,adoption,runtime,adoption['roles']['root_contracts']))
view,qualified,trajectory_counts=e.trajectory_publication_view(read,pin,adoption)
need(trajectory_counts==dict(canonical_trajectory_states=14,symbolic_trajectory_traces=28,actual_policy_checker_calls=18,executed_mathematical_families=2,training_ESS=0,readiness_gate=False,useful_partials_by_policy={'typed-forward':1,'typed-reverse':1}),'Actual trajectory accounting differs')
raw=read(e.ROLES['evaluation']);need({k:v for k,v in view.items()if k not in ('comparison_limit','useful_partial_constructions')}==raw,'Derived view changed raw fields')
for field,value in [('automatic_promotions',False),('training_effective_sample_size',1),('training_performed',True),('readiness_gate',True),('reinforcement_learning',True),('return_conditioning',True),('ranking_gain_claimed',True),('canonical_metadata_complete',False),('canonical_cases',15),('raw_trajectory_records',24),('executed_mathematical_families',6),('actual_checker_calls',10)]:
 bad=copy.deepcopy(raw);bad[field]=value;reject('trajectory-'+field,lambda bad=bad:e.trajectory_v2_check(bad,read,pin))
for name,change in [('budget-underflow',lambda x:x['policy_results']['typed-forward']['outcomes'][0].update(checker_budget=0)),('false-partial-display',lambda x:x['policy_results']['typed-forward']['terminal_classes'].update(**{'useful-partial':2})),('unequal-policy-budget',lambda x:x['policy_results']['typed-forward']['outcomes'][0].update(checker_budget=2)),('benchmark-promoted',lambda x:x['policy_results']['typed-forward']['outcomes'][-1].update(terminal_class='validated')),('lineage-overclaim',lambda x:x['whole_lineage_holdout'].update(hidden_ancestry_complete_claim=True)),('training-leakage',lambda x:x['leakage_audit'].update(independent_generalization_claim=True))]:
 bad=copy.deepcopy(raw);change(bad);reject(name,lambda bad=bad:e.trajectory_v2_check(bad,read,pin))
mod=runpy.run_path(str(R/D/'publication-engineering/finish_campaign_v9.py'))
public=dict(automatic_promotions=0,**native_counts,local_Euler_supporting_engine_rules=25,local_Euler_supporting_engine_interfaces=33)
f=mod['runtime_with_native_counts'];merged=f(runtime,native,public,capture,adoption)
need(all(merged[k]==v for k,v in runtime.items())and merged is not runtime,'Count view mutated sealed runtime')
for k in native_counts:
 reject('public-count-'+k,lambda k=k:f(runtime,native,{**public,k:public[k]+1},capture,adoption))
reject('public-boolean-native-zero',lambda:f(runtime,native,{**public,'new_native_rules':False},capture,adoption))
reject('wrong-native-schema',lambda:f(runtime,{**native,'schema':'Unknown'},public,capture,adoption))
reject('conflicting-runtime-count',lambda:f({**runtime,'new_native_rules':1},native,public,capture,adoption))
# Actual historical identities, with advisory closure rows as a test-only partition.
scope=read(D+'execution-scope-v1.json');opening=read(scope['operative_binding_view']['path']);hist=read(scope['complete_inputs']['historical_contexts']['path']);group=defaultdict(list)
for i,r in enumerate(hist['contexts']):group[(r['commitment_id'],r['facet_id'])].append(i)
closures=read(D+'review-continuity/exact-plane-closure-candidates-v1.json')['rows'];ad=dict(completed_bindings=closures)
life=dict(completed_bindings=[dict(commitment_id=c,facet_id=f)for c,f in opening['completed_local_pairs']]+closures)
cov=dict(rows=[dict(commitment_id=c,facet_id=f,all_context_indices=group[c,f])for c,f in opening['operative_pairs']],active_contexts=5131,completed_input_contexts=176,root_adjudicated=True,root_adoption_required=True,automatic_promotions=0)
c=mod['derive_counts'](hist,cov,opening,ad,life)
need((c['successor_pending_bindings'],c['successor_pending_facets'],c['successor_active_contexts'],c['successor_completed_bindings'],c['successor_completed_contexts'])==(2256,549,5125,128,182),'Actual pending/completed context partition differs')
header=dict(active_contexts=5131,completed_input_contexts=176);q=dict(schema='Theory402CoverageCountSemanticsQualification-v2',status='PASS',root_adjudicated=True,adjudicated_by='root',automatic_promotions=0,all_rows_and_mathematical_claims_unchanged=True,root_adoption_status_qualified=True,coverage={'test_only':'fixture'},original_investigation_header=header,qualified_investigation_header=header,header_correction_required=False)
mapping={'historical_contexts':'historical_contexts','completed_contexts':'successor_completed_contexts','completed_local_bindings':'successor_completed_bindings','inherited_completed_contexts':'inherited_completed_contexts','newly_completed_binding_count':'new_completed_bindings','newly_completed_contexts':'new_completed_contexts','opening_investigation_bindings':'opening_investigated_bindings','opening_investigation_contexts':'opening_investigated_contexts','successor_pending_bindings':'successor_pending_bindings','successor_pending_contexts':'successor_active_contexts'};q.update({k:c[v]for k,v in mapping.items()})
v2=dict(cov);v2.update(root_adoption_required=False,original_coverage=q['coverage'],count_header_semantics='active_contexts and completed_input_contexts describe the opening investigation partition; successor counts are separate explicit fields. Row values are unchanged.',inherited_completed_contexts=176,newly_completed_contexts=6,opening_investigation_bindings=2259,opening_investigation_contexts=5131,completed_local_bindings=128,successor_completed_contexts=182,successor_pending_bindings=2256,successor_pending_contexts=5125)
g=mod['qualified_coverage_counts'];need(g(q,cov,v2,hist,opening,life,ad)==c,'Qualified count view failed')
reject('invented-header-bug',lambda:g({**q,'header_correction_required':True},cov,v2,hist,opening,life,ad))
reject('binding-context-conflation',lambda:g({**q,'completed_contexts':128},cov,{**v2,'successor_completed_contexts':128},hist,opening,life,ad))
reject('successor-as-opening-contexts',lambda:g({**q,'opening_investigation_contexts':5125},cov,v2,hist,opening,life,ad))
reject('qualified-adoption-still-required',lambda:g(q,cov,{**v2,'root_adoption_required':True},hist,opening,life,ad))
changed=copy.deepcopy(cov);changed['rows'][0]['all_context_indices']=[];reject('false-context-identities',lambda:g(q,changed,{**v2,'rows':changed['rows']},hist,opening,life,ad))
state=dict(campaign=402,successor_campaign=403,clean_tree=True,actual_clean_receipt_verified=True,complete_successor_verified=True,documentary_receipt_committed=True,baseline_is_ancestor=True,synthesis_is_ancestor=True,head='a'*40,upstream_head='a'*40,remote_head='a'*40,automatic_promotions=0)
need(mod['final_state_assertions'](state)['goal_complete']is False,'Closure would prematurely close four-campaign goal')
for k,v in state.items():
 if v is True:reject('final-'+k,lambda k=k:mod['final_state_assertions']({**state,k:False}))
reject('unpublished-head',lambda:mod['final_state_assertions']({**state,'remote_head':'b'*40}))
# Structural conservation: only explicit schema/role/header adaptations replace old guards.
def guards(p):
 return Counter(ast.unparse(n)for n in ast.walk(ast.parse((R/p).read_text()))if isinstance(n,ast.Call)and isinstance(n.func,ast.Name)and n.func.id in {'need','zero'})
guard_audits=[]
for before,after,allowed in [('publication-engineering/assemble_authorized_inputs_v1.py','publication-engineering/assemble_authorized_inputs_v2.py',2),('publication-engineering/finish_campaign_v8.py','publication-engineering/finish_campaign_v9.py',4)]:
 old,new=guards(D+before),guards(D+after);removed=list((old-new).elements());need(len(removed)==allowed,'Unexpected removed guard count')
 guard_audits.append(dict(before=pin(D+before),after=pin(D+after),original_guard_occurrences=sum(old.values()),exact_guard_occurrences_preserved=sum((old&new).values()),explicit_replaced_guards=removed,added_guards=list((new-old).elements()),replacement_authority=pin(D+'publication-prep/publication_evidence_v1.py')))
runner=runpy.run_path(str(R/D/'review-publication/check_public_v1.py'));need(len(runner['manual_commands']((R/'theory401-search-manual-v1.md').read_text()))>0,'Literal parser failed')
reject('public-execution-without-activation',lambda:runner['execute'](False))
reject('unreviewed-shell-pipeline',lambda:runner['manual_commands']('```bash\npython3 a.py | cat\n```'))
need(mod['PLANNED']=={}and mod['APPLY']is False,'Tests wrote closure outputs')
result=dict(schema='Theory402PublicationEngineeringReview-v1',status='PASS-ADVISORY',automatic_promotions=0,authoritative_writes=0,public_invocations=0,mathematical_claims_changed=False,root_adoption_fixture_only=True,actual_sealed_service_contract_bridge=bridge,actual_native_counts=native_counts,actual_trajectory_accounting=trajectory_counts,actual_historical_identity_partition_fixture=c,guard_conservation=guard_audits,hostile_count=len(rejections),hostile_rejections=rejections,implementation=pin(str(Path(__file__).resolve().relative_to(R))),full_publication_plan_requires_current_root_decisions=True)
(O/'engineering-validation-v1.json').write_text(json.dumps(result,sort_keys=True,indent=2)+'\n');print(json.dumps({k:result[k]for k in ('status','hostile_count','actual_trajectory_accounting','actual_historical_identity_partition_fixture')},indent=2))
