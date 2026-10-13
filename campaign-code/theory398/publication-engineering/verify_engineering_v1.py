#!/usr/bin/env python3
"""Bounded engineering controls; fixture mutations never touch mathematical inputs."""
from pathlib import Path
from types import SimpleNamespace
import copy,gzip,importlib.util,json,subprocess,tempfile
HERE=Path(__file__).resolve().parent

def module(name,file):
 spec=importlib.util.spec_from_file_location(name,HERE/file);m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m);return m
m=module('serializer398','assemble_authorized_inputs_v1.py');v=module('closure398','closure_receipt_views_v1.py')
H,C,D=m.H,m.C,m.D
checks=[]
def run(name,fn,reject=False):
 try:fn()
 except (ValueError,KeyError,FileNotFoundError)as exc:
  if not reject:raise
  checks.append(dict(name=name,status='PASS',result='REJECTED',reason=str(exc)));return
 if reject:raise AssertionError('Hostile accepted: '+name)
 checks.append(dict(name=name,status='PASS',result='ACCEPTED'))

with tempfile.TemporaryDirectory(prefix='theory398-engineering-')as tmp:
 root=Path(tmp)
 def put(path,value):
  p=root/path;p.parent.mkdir(parents=True,exist_ok=True);raw=m.encode(value);p.write_bytes(gzip.compress(raw,mtime=0)if path.endswith('.gz')else raw);return path
 def text(path,value):
  p=root/path;p.parent.mkdir(parents=True,exist_ok=True);p.write_text(value);return path
 p=m.Plan(root=root,continuity_inputs=C+'advisory-packet-v2.json')
 proof=text(D+'fixture.txt','No mathematical evidence: hostile engineering fixture only.\n')
 mat=text(H+'mathematical-adjudication-v2.md','Fixture root decision.\n');authority=text(H+'continuity-authority-v3.md','Fixture root decision.\n')
 selected=[dict(id='r'+str(i),ordinal=i,record_kind='scoped-result',root_adjudicated=True,automatic_promotions=0,full_parent_closed=False,native_ports=0,semantic_executable=False,remaining_operand='pending',next_exact_test='fixture',evidence=[p.pin(proof)])for i in range(1,4)]
 put(p.selected_path,dict(root_adjudicated=True,automatic_promotions=0,records=selected))
 oldrows=[dict(id='s'+str(i),automatic_promotions=0,native_source_port=False,implementation=p.pin(proof),dependencies=[],evidence=[])for i in range(5)]
 newrows=copy.deepcopy(oldrows)+[dict(oldrows[0],id='new'+str(i),authority='candidate')for i in range(2)]
 oldreg=put('fixture/old-registry.json',dict(services=oldrows));reg=put(D+'review-runtime/proposed-service-registry-v2.json',dict(services=newrows))
 contract=put(H+'candidate-service-contracts-v4.json',dict(candidates=[]))
 reviewpath=D+'review-runtime/review-v1.json'
 review=dict(schema='Theory398CandidateRuntimeAdmissionReview-v1',status='PASS',automatic_promotions=0,public_admission_performed=False,registry_mutated=False,admitted_native_ports=0,inherited_service_count=5,proposed_service_count=7,proposed_service_registry=p.pin(reg),reviewed_contracts=p.pin(contract))
 put(reviewpath,review)
 oldsrc=dict(source_actions=[dict(id='literal')],additional_source_followups=[dict(id='old')]);src=put('fixture/old-sources.json',oldsrc)
 oldport=put('fixture/old-portfolio.json',dict(source_followups=p.pin(src)))
 oldlife=put('fixture/old-life.json',dict(completed_bindings=[dict(commitment_id='old-c',facet_id='old-f')]))
 pub=put('fixture/old-publication.json',dict(cumulative_pending=7))
 quals=put('fixture/qualifications.json',dict(automatic_promotions=0))
 opening=put(D+'opening-operative-fixture.json',dict(operative_pairs=[['c1','f1'],['c2','f2']]))
 put(D+'execution-scope-v1.json',dict(operative_binding_view=p.pin(opening)))
 capture=dict(first_work_number=12,previous_checked_service_count=5,checked_service_prefix=p.pin(oldreg),previous_publication=p.pin(pub),counts=dict(parents=2,facets=2,bindings=2,contexts=3,completed_inputs=1,source_actions=1,additional_source_followups=1),predecessor_root_inputs=dict(local_debt_lifecycle=p.pin(oldlife),successor_portfolio=p.pin(oldport)))
 cp=put('fixture/capture.json',capture);capture_ref=p.pin(cp)
 def plan():
  q=m.Plan(root=root,continuity_inputs=p.continuity_inputs)
  q.__dict__.update(capture=copy.deepcopy(capture),capture_ref=capture_ref,previous_contract=dict(reviewed_record_qualifications=p.pin(quals)),hard_gates=2)
  return q
 decision=dict(schema='Theory398PublicationDecisions-v1',root_adjudicated=True,automatic_promotions=0,predecessor_capture=capture_ref,record_count=3,new_checked_services=2,successor_test_count=3,first_work_number=12,new_native_rules=0,new_native_interfaces=0,new_whole_binding_closures=0,new_exact_local_discharges=0,mathematical_adjudication=p.pin(mat),continuity_authority=p.pin(authority),runtime_review=p.pin(reviewpath),candidate_service_contracts=p.pin(contract),work_groups=[dict(number=12,title='fixture one',record_ids=['r1','r2']),dict(number=13,title='fixture two',record_ids=['r3'])],families={'r1':'r1','r2':'r1','r3':'r3'},coordinates=[['coord','r1',dict(value=1)]],reviews=[p.pin(proof)],lane_advisories=[p.pin(proof)],effort_rows=[dict(total=4,protected=1,evidence=p.pin(proof))],source_context=dict(literal_source_actions=1,inherited_supplemental_prefix=1,additional_source_followups=2),halo=dict(clients=['classical-hodge','categorical-kahler','discrete-lie','condensed-perfectoid'],hard_gates=2,hard_gates_closed=0),local_binding_completion_reason='Root fixture residual remains pending.',source_growth_records={'new-source':1},source_growth_reason='Fixture explicit growth.',checked_service_publication_metadata=dict(inherited_services=5,new_services=2,previous_registry=p.pin(oldreg),root_admission_pending=False,runtime_review_only=False,root_adjudicated=True,current_admission_status='ADMITTED-CHECKED-INSTANCES'),checked_service_authorities={r['id']:m.CURRENT_SERVICE_AUTHORITY for r in newrows[5:]})
 put(p.decisions_path,decision)
 newsrc=copy.deepcopy(oldsrc);newsrc['additional_source_followups'].append(dict(id='new-source'))
 roles={
 'validation':('validation',dict(status='PASS-ADVISORY',whole_binding_closures=0)),
 'complete_binding_supplement':('complete-binding-supplement',dict(current_selected=p.pin(p.selected_path),rows=[dict(commitment_id='c'+str(i),facet_id='f'+str(i),broader_parent_closed=False,facet_closed=False,automatic_promotions=0)for i in range(1,3)])),
 'residual_decisions':('residual-decisions-advisory',dict(residual_targets={r['id']:dict(full_parent_closed=False,new_pending_records=[])for r in selected})),
 'residual_handoff':('residual-handoff-advisory',dict()),
 'local_debt_lifecycle':('local-debt-lifecycle-advisory',dict(new_completed_scoped_clauses=list(range(3)),completed_bindings=[dict(commitment_id='old-c',facet_id='old-f')])),
 'successor_test_portfolio':('successor-test-portfolio',dict(tests=[dict(ordinal=r['ordinal'],id='next'+r['id'])for r in selected])),
 'current_parent_passes':('parent-substantive-passes',dict()),
 'source_followups':('source-followups',newsrc),
 'source_action_addenda':('source-action-addenda',dict()),
 'successor_preservation':('successor-preservation',dict())}
 for key,(stem,value)in roles.items():put(C+stem+'-v2'+('.json.gz'if key=='complete_binding_supplement'else'.json'),value)
 portpath=C+'successor-test-portfolio-v2.json';port=p.read(portpath);port['source_followups']=p.pin(C+'source-followups-v2.json');put(portpath,port)
 packet=dict(schema='Theory398ContinuityFinalAdvisory-v2',status='PASS-ADVISORY',automatic_promotions=0,new_whole_binding_closures=0,root_selected=p.pin(p.selected_path))
 for key,(stem,value)in roles.items():packet[key]=p.pin(C+stem+'-v2'+('.json.gz'if key=='complete_binding_supplement'else'.json'))
 put(p.continuity_inputs,packet)
 def all_stages():
  q=plan();m.prepare_inputs(q);m.prepare_continuity(q);m.prepare_services(q);return q
 def altered(path,change,fn):
  old=p.read(path);new=copy.deepcopy(old);change(new);put(path,new)
  try:return fn()
  finally:put(path,old)
 run('dynamic-3-records-2-works-5-plus-2-services',all_stages)
 q=all_stages();run('root-required-for-apply',lambda:q.apply(False),True)
 run('compact-coverage-preserves-parsed-value',lambda:m.need(json.loads(q.outputs[H+'complete-receiver-coverage-v1.json'])==q.read(H+'complete-receiver-coverage-v1.json'),'codec disagreement'))
 for name,change in [('wrong-record-count',lambda j:j.update(record_count=4)),('boolean-record-count',lambda j:j.update(record_count=True)),('stale-capture',lambda j:j['predecessor_capture'].update(sha256='0'*64)),('wrong-first-work',lambda j:j.update(first_work_number=11)),('missing-root-authority',lambda j:j.update(root_adjudicated=False)),('boolean-promotion',lambda j:j.update(automatic_promotions=False)),('native-promotion',lambda j:j.update(new_native_rules=1)),('whole-binding-promotion',lambda j:j.update(new_whole_binding_closures=1)),('thin-effort',lambda j:j['effort_rows'][0].update(protected=0))]:
  run(name,lambda change=change:altered(p.decisions_path,change,lambda:m.prepare_inputs(plan())),True)
 run('whole-parent-record-promotion',lambda:altered(p.selected_path,lambda j:j['records'][0].update(full_parent_closed=True),lambda:m.prepare_inputs(plan())),True)
 run('stale-runtime-pin',lambda:altered(reviewpath,lambda j:j.update(status='FAIL'),lambda:m.prepare_checked_services(plan())),True)
 def service_change(change):
  return altered(reg,change,lambda:altered(reviewpath,lambda j:j.update(proposed_service_registry=p.pin(reg)),lambda:altered(p.decisions_path,lambda j:j.update(runtime_review=p.pin(reviewpath)),lambda:m.prepare_checked_services(plan()))))
 run('inherited-service-prefix-mutation',lambda:service_change(lambda j:j['services'][0].update(authority='changed')),True)
 run('candidate-service-native-promotion',lambda:service_change(lambda j:j['services'][-1].update(native_source_port=True)),True)
 run('root-service-authority-inflation',lambda:altered(p.decisions_path,lambda j:j['checked_service_authorities'].update(new0='native theorem'),lambda:m.prepare_checked_services(plan())),True)
 run('stale-continuity-selection',lambda:altered(p.continuity_inputs,lambda j:j['root_selected'].update(sha256='0'*64),lambda:m.prepare_continuity(plan())),True)
 def coverage_change(change):
  path=C+'complete-binding-supplement-v2.json.gz'
  return altered(path,change,lambda:altered(p.continuity_inputs,lambda j:j.update(complete_binding_supplement=p.pin(path)),lambda:m.prepare_continuity(plan())))
 run('complete-coverage-duplicate-pair',lambda:coverage_change(lambda j:j['rows'].__setitem__(1,copy.deepcopy(j['rows'][0]))),True)
 run('complete-coverage-unregistered-pair',lambda:coverage_change(lambda j:j['rows'][1].update(facet_id='unregistered')),True)
 run('zero-version-continuity-role',lambda:altered(p.continuity_inputs,lambda j:j['validation'].update(path=C+'validation-v0.json'),lambda:m.prepare_continuity(plan())),True)
 run('historical-output-rejected',lambda:q.write('campaign-code/theory397/root/x.json',{}),True)
 run('path-escape-rejected',lambda:q.path('../outside'),True)
 bad=p.pin(proof);bad['bytes']=True;run('boolean-pin-size-rejected',lambda:q.check(bad),True)
 def cap_boundary():
  raw,_=m.bounded_json({'a':1},True);m.bounded_json({'a':1},True,cap=len(raw))
 run('strict-prewrite-cap-equality-rejected',cap_boundary,True)
 run('non-json-roundtrip-rejected',lambda:m.bounded_json({'a':(1,2)},True),True)
 run('fixture-immutable-apply',lambda:q.apply(True))
 run('immutable-replacement-rejected',lambda:plan().write(H+'publication-contract-v1.json',{}),True)

outcomes=[dict(case='a',checker_budget=1,checker_calls=1,terminal_class='validated'),dict(case='b',checker_budget=0,checker_calls=0,terminal_class='bounded-no-path')]
policy=dict(outcomes=outcomes,actual_checker_calls=1,allocated_checker_budget=1,terminal_classes={'validated':1,'useful-partial':0,'invalid':0,'bounded-no-path':1})
t=dict(schema='Theory398TrajectoryEvaluation-v1',status='PASS',automatic_promotions=0,training_performed=False,learned_model_used=False,readiness_gate=False,reinforcement_learning=False,return_conditioning=False,ranking_gain_claimed=False,training_effective_sample_size=0,canonical_case_kind='typed-construction-state',canonical_cases=2,raw_trajectory_records=4,canonical_mathematical_families=2,executed_mathematical_families=1,policy_results={'first':copy.deepcopy(policy),'second':copy.deepcopy(policy)},leakage_audit=dict(companion_receipts_grouped=True,first_origin_claim=False),temporal_holdout={},whole_lineage_holdout={},bounded_no_path={},comparison_limit='Fixture only')
run('trajectory-state-call-distinction',lambda:m.need(v.current_trajectory_check(t)['canonical_trajectory_states']==2 and v.current_trajectory_check(t)['actual_policy_checker_calls']==2,'State/call view differs'))
for name,change in [('training-gate',lambda x:x.update(training_performed=True)),('state-count',lambda x:x.update(canonical_cases=3)),('trace-count',lambda x:x.update(raw_trajectory_records=3)),('unequal-budgets',lambda x:x['policy_results']['second']['outcomes'][0].update(checker_budget=2)),('terminal-arithmetic',lambda x:x['policy_results']['first']['terminal_classes'].update(validated=2)),('boolean-checker-count',lambda x:x['policy_results']['first']['outcomes'][0].update(checker_calls=True))]:
 def hostile(change=change):
  x=copy.deepcopy(t);change(x);v.current_trajectory_check(x)
 run(name,hostile,True)

def inventory_case(returns,expected):
 calls=[];statuses=iter(returns)
 def fake_run(args,**kwargs):return SimpleNamespace(returncode=next(statuses))
 def fake_output(args,**kwargs):calls.append(args);return b'file\0'
 v.changed_paths(root,'baseline',run=fake_run,check_output=fake_output)
 m.need([('--cached'in cmd)for cmd in calls]==expected,'Wrong inventory branch')
run('inventory-fresh-clean-index-shortcut',lambda:inventory_case([0,0],[True]))
run('inventory-unstaged-original-command',lambda:inventory_case([1],[False]))
run('inventory-worktree-race-falls-back',lambda:inventory_case([0,1],[True,False]))
run('inventory-inspection-error-rejected',lambda:inventory_case([128],[]),True)
with tempfile.TemporaryDirectory(prefix='theory398-inventory-')as tmp:
 repo=Path(tmp)
 def git(*args):return subprocess.check_output(['git',*args],cwd=repo,stderr=subprocess.PIPE)
 git('init','-q');git('config','user.name','Fixture');git('config','user.email','fixture@example.invalid')
 (repo/'a').write_text('one\n');git('add','a');git('commit','-qm','fixture baseline');base=git('rev-parse','HEAD').decode().strip()
 def exact_inventory():
  expected=git('diff','--no-renames','--name-only','-z',base)
  m.need(v.changed_paths(repo,base)==expected,'Optimized inventory differs from original git command')
 (repo/'a').write_text('two\n');git('add','a')
 run('actual-git-staged-inventory-equality',exact_inventory)
 (repo/'a').write_text('one\n')
 run('actual-git-unstaged-restoration-cancels-staged-diff',exact_inventory)
 (repo/'a').write_text('two\n');git('add','a');git('mv','a','b')
 run('actual-git-staged-rename-inventory-equality',exact_inventory)
 (repo/'untracked').write_text('untracked enumerated separately by closure\n')
 run('actual-git-untracked-does-not-change-diff-semantics',exact_inventory)
actual=m.Plan();run('actual-capture-pins-and-current-role-map',lambda:m.need(actual.capture['previous_checked_service_count']==len(actual.read(actual.capture['checked_service_prefix']['path'])['services']),'Capture mismatch'))
def complete_projection_codec():
 ref=actual.capture['successor_coverage_projection'];actual.check(ref)
 value=actual.read(ref['path']);raw,codec=m.bounded_json(value,compact=True)
 m.need(len(value['rows'])==2288 and codec['parsed_value_equality'] and len(raw)<m.CAP,'Full projection codec differs')
run('actual-2288-row-projection-lossless-under100MB',complete_projection_codec)
print(json.dumps(dict(schema='Theory398PublicationEngineeringControls-v1',status='PASS',automatic_promotions=0,authoritative_repository_writes=0,controls=checks),sort_keys=True,indent=2))
