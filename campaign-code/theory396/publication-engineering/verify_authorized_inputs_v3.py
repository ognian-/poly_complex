#!/usr/bin/env python3
"""Hostile serialization controls confined to disposable local fixtures."""
from pathlib import Path
import copy,gzip,importlib.util,json,tempfile
HERE=Path(__file__).resolve().parent
spec=importlib.util.spec_from_file_location('serialize396',HERE/'assemble_authorized_inputs_v3.py')
m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
H=m.H;C=m.C;D=m.D
checks=[]
def run(name, fn, reject=False):
 try:fn()
 except (ValueError,KeyError,FileNotFoundError) as error:
  if not reject:raise
  checks.append(dict(name=name,status='PASS',result='REJECTED',detail=str(error)));return
 if reject:raise AssertionError('Hostile accepted: '+name)
 checks.append(dict(name=name,status='PASS',result='ACCEPTED'))
with tempfile.TemporaryDirectory(prefix='theory396-serialization-test-')as tmp:
 root=Path(tmp)
 def put(path,value):
  p=root/path;p.parent.mkdir(parents=True,exist_ok=True);data=m.encode(value)
  p.write_bytes(gzip.compress(data,mtime=0)if path.endswith('.gz')else data);return path
 def text(path,value):
  p=root/path;p.parent.mkdir(parents=True,exist_ok=True);p.write_text(value);return path
 p=m.Plan(root=root,selection_path=H+'selected-records-input-v2.json',continuity_inputs=C+'advisory-packet-v1.json')
 selected=[dict(id='r'+str(i),ordinal=i,record_kind='scoped-result',root_adjudicated=True,automatic_promotions=0,full_parent_closed=False,native_ports=0,semantic_executable=False,remaining_operand='open '+str(i),next_exact_test='test '+str(i),evidence=[])for i in range(1,75)]
 put(p.selected_path,dict(root_adjudicated=True,automatic_promotions=0,records=selected))
 text(H+'mathematical-adjudication-v1.md','Fixture root mathematical decision.\n');text(H+'continuity-authority-v1.md','Fixture root continuity decision.\n')
 proof=text(D+'fixture-evidence.txt','Frozen dummy evidence; no mathematical promotion.\n')
 put('campaign-code/theory395/root/qualifications-v1.json',dict(root_adjudicated=True,adjudicated_by='root',automatic_promotions=0))
 put('campaign-code/theory395/root/publication-contract-v1.json',dict(reviewed_record_qualifications=p.pin('campaign-code/theory395/root/qualifications-v1.json')))
 put('campaign-code/theory395/root/local-debt-lifecycle-v1.json',dict(completed_bindings=list(range(94))))
 oldsrc=dict(source_actions=[dict(id='literal'+str(i))for i in range(46)],additional_source_followups=[dict(id='supp'+str(i))for i in range(20)])
 put('campaign-code/theory395/root/source-followups-v1.json',oldsrc)
 put('campaign-code/theory395/root/successor-test-portfolio-v1.json',dict(source_followups=p.pin('campaign-code/theory395/root/source-followups-v1.json')))
 newsrc=copy.deepcopy(oldsrc);newsrc['additional_source_followups'] += [dict(id='new'+str(i))for i in range(3)]
 oldservices=[dict(id='service'+str(i),automatic_promotions=0,native_source_port=False,implementation=p.pin(proof),dependencies=[],evidence=[])for i in range(192)]
 newservices=copy.deepcopy(oldservices)+[dict(id='newservice'+str(i),automatic_promotions=0,native_source_port=False,implementation=p.pin(proof),dependencies=[],evidence=[])for i in range(3)]
 put('atlas-deltas/theory395/checked-source-services-v1.json',dict(services=oldservices))
 registry=D+'runtime-review/proposed-service-registry-v1.json';put(registry,dict(services=newservices))
 put(H+'candidate-service-contracts-v3.json',dict(candidates=[]))
 runtime=dict(schema='Theory396CandidateRuntimeAdmissionReview-v1',status='PASS',automatic_promotions=0,public_admission_performed=False,registry_mutated=False,admitted_native_ports=0,inherited_service_count=192,proposed_service_count=195,proposed_service_registry=p.pin(registry),reviewed_contracts=p.pin(H+'candidate-service-contracts-v3.json'))
 runtimepath=D+'runtime-review/advisory-packet-v1.json';put(runtimepath,runtime)
 groups=[dict(number=42135+i,title='Fixture group '+str(i),record_ids=[])for i in range(13)]
 for i,row in enumerate(selected):groups[i%13]['record_ids'].append(row['id'])
 decision=dict(root_adjudicated=True,automatic_promotions=0,new_checked_services=3,first_work_number=42135,runtime_review=p.pin(runtimepath),work_groups=groups,families={r['id']:r['id']for r in selected},coordinates=[['c'+r['id'],r['id'],dict(value=r['ordinal'])]for r in selected],reviews=[p.pin(proof)],lane_advisories=[p.pin(proof)],effort_rows=[dict(total=4,protected=1,evidence=p.pin(proof))],source_context=dict(literal_source_actions=46,inherited_supplemental_prefix=20,additional_source_followups=23),halo=dict(clients=['classical-hodge','categorical-kahler','discrete-lie','condensed-perfectoid'],hard_gates=15,hard_gates_closed=0),source_growth_records={'new0':1,'new1':2,'new2':3},source_growth_reason='Fixture explicit current discoveries.')
 decision['continuity_authority']=p.pin(H+'continuity-authority-v1.md')
 decision['checked_service_publication_metadata']=dict(inherited_services=192,new_services=3,previous_registry=p.pin('atlas-deltas/theory395/checked-source-services-v1.json'),root_admission_pending=False,runtime_review_only=False,root_adjudicated=True,current_admission_status='ADMITTED-CHECKED-INSTANCES')
 decision['checked_service_authorities']={r['id']:m.CURRENT_SERVICE_AUTHORITY for r in newservices[192:]}
 put(p.decisions_path,decision)
 roles={
 'validation':('validation',dict(status='PASS-ADVISORY',whole_binding_closures=0)),
 'complete_binding_supplement':('complete-binding-supplement',dict(current_selected=p.pin(p.selected_path),rows=[dict(broader_parent_closed=False,facet_closed=False,automatic_promotions=0)for _ in range(2290)])),
 'residual_decisions':('residual-decisions-advisory',dict(residual_targets={r['id']:dict(full_parent_closed=False,new_pending_records=[])for r in selected})),
 'residual_handoff':('residual-handoff-advisory',dict()),
 'local_debt_lifecycle':('local-debt-lifecycle-advisory',dict(new_completed_scoped_clauses=list(range(74)),completed_bindings=list(range(94)))),
 'successor_test_portfolio':('successor-test-portfolio',dict(tests=[dict(ordinal=r['ordinal'],id='next'+r['id'])for r in selected])),
 'current_parent_passes':('parent-substantive-passes',dict()),
 'source_followups':('source-followups',newsrc),
 'source_action_addenda':('source-action-addenda',dict()),
 'successor_preservation':('successor-preservation',dict()),
 }
 for key,(stem,value)in roles.items():put(C+stem+'-v1'+('.json.gz'if key=='complete_binding_supplement'else'.json'),value)
 portpath=C+'successor-test-portfolio-v1.json';port=p.read(portpath);port['source_followups']=p.pin(C+'source-followups-v1.json');put(portpath,port)
 packet=dict(schema='Theory396ContinuityFinalAdvisory-v1',status='PASS-ADVISORY',automatic_promotions=0,new_whole_binding_closures=0,root_selected=p.pin(p.selected_path))
 for key,(stem,value)in roles.items():packet[key]=p.pin(C+stem+'-v1'+('.json.gz'if key=='complete_binding_supplement'else'.json'))
 put(p.continuity_inputs,packet)
 def plan():return m.Plan(root=root,selection_path=p.selected_path,continuity_inputs=p.continuity_inputs,decisions_path=p.decisions_path)
 def all_stages(q=None):
  q=plan()if q is None else q
  m.prepare_inputs(q);m.prepare_continuity(q);m.prepare_services(q);return q
 run('positive-complete-plan-74-records-13-works-195-services-23-supplements',all_stages)
 q=all_stages();run('no-apply-without-root-flag',lambda:q.apply(False),True)
 for name,path in [('relative-escape','../outside'),('absolute','/tmp/outside'),('noncanonical','campaign-code//theory396/root/x')]:run('unsafe-path-'+name,lambda path=path:p.path(path),True)
 (root/'symlink').symlink_to(root/D,target_is_directory=True);run('symlink-parent',lambda:p.path('symlink/fixture-evidence.txt'),True)
 run('historical-write-prohibited',lambda:p.write('campaign-code/theory395/root/x.json',{}),True)
 run('nested-root-write-prohibited',lambda:p.write(H+'nested/x.json',{}),True)
 badpin=p.pin(proof);badpin['sha256']='0'*64;run('changed-exact-pin',lambda:p.check(badpin),True)
 badpin=p.pin(proof);badpin['bytes']=True;run('boolean-byte-count',lambda:p.check(badpin),True)
 run('zero-selection-revision',lambda:m.Plan(root=root,selection_path=H+'selected-records-input-v0.json'),True)
 run('positive-selection-revision-one',lambda:m.Plan(root=root,selection_path=H+'selected-records-input-v1.json'))
 run('wrong-selected-role-path',lambda:m.Plan(root=root,selection_path=H+'record-assembly-input-v2.json'),True)
 def altered(path,change,fn):
  old=p.read(path);changed=copy.deepcopy(old);change(changed);put(path,changed)
  try:return fn()
  finally:put(path,old)
 run('root-authority-missing',lambda:altered(p.decisions_path,lambda j:j.update(root_adjudicated=False),lambda:m.prepare_inputs(plan())),True)
 run('boolean-promotion-counter',lambda:altered(p.decisions_path,lambda j:j.update(automatic_promotions=False),lambda:m.prepare_inputs(plan())),True)
 run('wrong-service-count-decision',lambda:altered(p.decisions_path,lambda j:j.update(new_checked_services=2),lambda:m.prepare_inputs(plan())),True)
 run('wrong-first-work',lambda:altered(p.decisions_path,lambda j:j.update(first_work_number=42134),lambda:m.prepare_inputs(plan())),True)
 run('missing-scoped-record',lambda:altered(p.selected_path,lambda j:j['records'].pop(),lambda:m.prepare_inputs(plan())),True)
 run('duplicate-scoped-record',lambda:altered(p.selected_path,lambda j:j['records'].__setitem__(1,copy.deepcopy(j['records'][0])),lambda:m.prepare_inputs(plan())),True)
 run('whole-parent-promotion',lambda:altered(p.selected_path,lambda j:j['records'][0].update(full_parent_closed=True),lambda:m.prepare_inputs(plan())),True)
 run('insufficient-protected-effort',lambda:altered(p.decisions_path,lambda j:j['effort_rows'][0].update(protected=0),lambda:m.prepare_inputs(plan())),True)
 run('stale-continuity-selection-pin',lambda:altered(p.continuity_inputs,lambda j:j['root_selected'].update(sha256='0'*64),lambda:m.prepare_continuity(plan())),True)
 run('wrong-continuity-role-path',lambda:altered(p.continuity_inputs,lambda j:j.__setitem__('validation',j['current_parent_passes']),lambda:m.prepare_continuity(plan())),True)
 run('stale-runtime-pin',lambda:altered(runtimepath,lambda j:j.update(status='FAIL'),lambda:m.prepare_checked_services(plan())),True)
 def bad_runtime(change):
  return altered(runtimepath,change,lambda:altered(p.decisions_path,lambda j:j.update(runtime_review=p.pin(runtimepath)),lambda:m.prepare_checked_services(plan())))
 run('runtime-unpassed',lambda:bad_runtime(lambda j:j.update(status='FAIL')),True)
 run('runtime-authority-promotion',lambda:bad_runtime(lambda j:j.update(public_admission_performed=True)),True)
 def bad_registry(change):
  return altered(registry,change,lambda:bad_runtime(lambda j:j.update(proposed_service_registry=p.pin(registry))))
 run('service-prefix-change',lambda:bad_registry(lambda j:j['services'][0].update(id='changed-old-service')),True)
 run('duplicate-current-service',lambda:bad_registry(lambda j:j['services'][-1].update(id=j['services'][-2]['id'])),True)
 run('native-port-promotion',lambda:bad_registry(lambda j:j['services'][-1].update(native_source_port=True)),True)
 # Source growth is checked against the root-staged portfolio, including its exact source pin.
 def source_change(change):
  def attempt():
   q=all_stages();q.outputs.pop(H+'source-growth-admission-v1.json');change_doc=q.read(C+'source-followups-v1.json');change(change_doc)
   q.outputs[C+'source-followups-v1.json']=m.encode(change_doc)
   port=q.read(H+'successor-test-portfolio-v1.json');port['source_followups']=q.pin(C+'source-followups-v1.json');q.outputs[H+'successor-test-portfolio-v1.json']=m.encode(port)
   m.prepare_source_growth(q)
  return attempt()
 run('literal-source-prefix-change',lambda:source_change(lambda j:j['source_actions'][0].update(id='changed-literal')),True)
 run('supplement-prefix-change',lambda:source_change(lambda j:j['additional_source_followups'][0].update(id='changed-old-supplement')),True)
 run('supplement-count-change',lambda:source_change(lambda j:j['additional_source_followups'].pop()),True)
 run('unknown-source-growth-id',lambda:source_change(lambda j:j['additional_source_followups'][-1].update(id='unadjudicated-new-source')),True)
 for name,change in [
  ('stale-service-metadata-count',lambda j:j['checked_service_publication_metadata'].update(new_services=2)),
  ('pending-current-service-metadata',lambda j:j['checked_service_publication_metadata'].update(root_admission_pending=True)),
  ('wrong-current-service-predecessor',lambda j:j['checked_service_publication_metadata']['previous_registry'].update(sha256='0'*64)),
  ('missing-current-service-authority',lambda j:j['checked_service_authorities'].pop(next(iter(j['checked_service_authorities'])))),
  ('overstated-current-service-authority',lambda j:j['checked_service_authorities'].update(newservice0='Proves the whole parent')),
 ]:run(name,lambda change=change:altered(p.decisions_path,change,lambda:m.prepare_checked_services(plan())),True)
 for name,change in [
  ('wrong-continuity-authority-role',lambda j:j['continuity_authority'].update(path=H+'mathematical-adjudication-v1.md')),
  ('zero-continuity-authority-version',lambda j:j['continuity_authority'].update(path=H+'continuity-authority-v0.md')),
  ('stale-continuity-authority-pin',lambda j:j['continuity_authority'].update(sha256='0'*64)),
 ]:run(name,lambda change=change:altered(p.decisions_path,change,lambda:m.prepare_continuity(plan())),True)
 q=all_stages();run('authorized-append-only-install-in-disposable-fixture',lambda:q.apply(True));run('idempotent-fixture-install',lambda:q.apply(True))
 run('conflicting-immutable-output',lambda:q.write(H+'coordinate-specs-v1.json',dict(changed=True)),True)
 report=dict(schema='Theory396AuthorizedSerializationControls-v3',status='PASS',automatic_promotions=0,controls=checks,control_count=len(checks),repo_publication_mutations=0,fixtures='TemporaryDirectory; removed after completion. Synthetic data validates serialization/guards and makes no mathematical claim.')
 out=HERE/'serialization-controls-v3.json';data=m.encode(report)
 if out.exists()and out.read_bytes()!=data:raise ValueError('Existing frozen controls differ')
 out.write_bytes(data)
 print(json.dumps(dict(status='PASS',controls=len(checks),repository_publication_mutations=0)))
