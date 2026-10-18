"""Bounded disabled-scaffold controls; no campaign execution or actual baseline."""
from common_v1 import *
from campaign_config_v1 import *
import ast,importlib
s=Store();checks=[]
def check(name,value):need(value,name);checks.append(dict(case=name,passed=True))
for p in sorted((ROOT/OWN).glob('*.py')):
 ast.parse(p.read_text());check('syntax:'+p.name,True)
check('future counts and role inputs remain unknown',CALIBRATION_COMPLETE is False and EXPECTED['records']is None and EXPECTED_NEW_SERVICES is None and all(v is None for v in [FILES,DISCOVERIES,SOURCES,SOURCE_MANIFEST_ROLES,WORK_TITLES,WORK_GROUP_START,LANE_ADVISORIES]))
operations=[('prepare_root_inputs_v2','prepare',(0,)),('prepare_source_inputs_v1','prepare',(0,'unused')),('prepare_final_manifest_v2','prepare',(0,'unused','unused')),('assemble_continuity_v1','assemble',('unused',0)),('input_contract_v1','prepare',(0,)),('prepare_templates_v1','prepare',(0,)),('prepare_service_inputs_v3','prepare',(0,)),('publish_admitted_v1','stage',('unused',0)),('publish_admitted_v1','install',('unused','unused',True)),('close_segmented_v1','prepare',('unused',0)),('close_segmented_v1','install',('unused','unused',True))]
for module,method,args in operations:
 try:getattr(importlib.import_module(module),method)(*args)
 except ValueError as e:check('uncalibrated '+module+'.'+method+' refused','preparation scaffold'in str(e))
 else:raise ValueError('Uncalibrated operation accepted')
# A calibration flag alone cannot make the unadapted service schemas callable.
service=importlib.import_module('prepare_service_inputs_v3');original=service.require_calibrated
try:
 service.require_calibrated=lambda:None
 try:service.prepare(0)
 except ValueError as e:check('service adapter still refuses after calibration flag alone','must be adapted and independently reviewed'in str(e))
 else:raise ValueError('Unadapted service operation accepted')
finally:service.require_calibrated=original
opening='campaign-code/theory433/opening-engineering/';cfg=s.read(opening+'configuration-v1.json')
check('sixth and final authorized campaign',cfg['campaign']==433 and cfg['predecessor']==432 and cfg['successor']==434 and cfg['campaign_index']==6 and cfg['authorized_campaigns']==[428,429,430,431,432,433]and cfg['completed_campaigns']==[428,429,430,431,432])
for name in ['opening_v1.py','check_v2.py','targeted_controls_v1.py']:
 check('byte-identical432 generic '+name,(ROOT/opening/name).read_bytes()==(ROOT/'campaign-code/theory432/opening-engineering'/name).read_bytes());ast.parse((ROOT/opening/name).read_text())
for name in ['opening_v2.py','check_v3.py','targeted_controls_v2.py']:ast.parse((ROOT/opening/name).read_text());check('syntax:'+name,True)
old=(ROOT/opening/'opening_v1.py').read_text();expected=old.replace("SELF = OWN + 'opening_v1.py'","SELF = OWN + 'opening_v2.py'").replace("contract['successor_authorized_in_current_batch'] is True and\n            contract['successor_requires_new_authorization'] is False","contract['successor_authorized_in_current_batch'] is (CFG['successor'] in CFG['authorized_campaigns']) and\n            contract['successor_requires_new_authorization'] is (CFG['successor'] not in CFG['authorized_campaigns'])")
check('opening v2 is exactly self-pin and final membership fix',(ROOT/opening/'opening_v2.py').read_text()==expected)
for dep in cfg['dependencies']:s.observe(dep)
for dep in cfg['role_schedules'].values():s.observe(dep)
check('opening uses actual432 materializer and eventual closed scope',cfg['module_directory']=='campaign-code/theory432/publication-engineering'and cfg['source_scope']=='planning/after-theory432/scope-v1.json')
a=s.checked(cfg['preclosure_observation']['assembly']);q=s.checked(a['outputs']['complete-discovery-handoff']);byid={r['id']:r for r in q['questions']}
check('exact432 observed counts retained',a['counts']==cfg['preclosure_observation']['counts']and len(q['questions'])==1579 and sum(len(r['tests'])for r in q['questions'])==9757)
check('CM15 seven consumers inherited exactly once',sum(r['id']=='t430-original-doubled-carrier-CM15-direction'for r in q['questions'])==1 and byid['t430-original-doubled-carrier-CM15-direction']['tests']==[17,38,60,68,83,88,89])
check('all47 new432 questions retained',len(q['new_discovery_ids'])==47 and set(q['new_discovery_ids'])<=set(byid))
check('completed lifecycle retains three questions eight consumers',sum(r['question_closed']for r in q['questions'])==3 and sum(len(r['tests'])for r in q['questions']if r['question_closed'])==8)
inputs=s.checked(a['input_manifest']);completed=s.checked(inputs['current_completed_scoped_operands']);check('260 completed local operands',len(completed['rows'])==260==EXPECTED['completed_operands']==cfg['completed_scoped_operands'])
check('historical materializer schemas retained',all('Theory'+str(n)+'ReferencedSuccessorPortfolio-v1'in(ROOT/OWN/'materialize_successor_v1.py').read_text()for n in range(425,434)))
assembly_source=(ROOT/OWN/'assemble_continuity_v1.py').read_text();check('latest seal and self-pin fixes retained',"else'artifacts'if 'artifacts'in seal"in assembly_source and "implementation=pin(OWN+Path(__file__).name)"in assembly_source)
publisher=(ROOT/OWN/'publish_admitted_v1.py').read_text()
check('current publisher prefixes corrected',all("id='t433-"+prefix in publisher for prefix in ['rel-','route-','residual-','written-','coordinate-'])and 't432-'not in publisher and 't431-'not in publisher)
check('exact publisher predecessor addresses',"parentatlas='atlas-deltas/theory432/atlas/manifest.json'"in publisher and "pg='atlas-deltas/theory432/grammar-manifest.json'"in publisher and "pin('theory432-work-evidence-manifest-v1.json')"in publisher)
final=(ROOT/OWN/'prepare_final_manifest_v2.py').read_text();check('question override admission and exact-prefix support retained','question_admission_path=None'in final and 'newrows[:len(oldrows)]==oldrows'in final and "'current_completion_precedence'"in final)
prior=s.read(PREVIOUS_SERVICE_QUALIFICATIONS);template=s.read(OWN+'historical-service-qualification-template-v1.json');check('two inherited historical rows only',template['qualifications']==prior['qualifications']and len(prior['qualifications'])==2 and template['root_adjudicated']is False and template['adjudicated_by']is None)
boundary=s.read(OWN+'service-adapter-boundary-v1.json');s.observe(boundary['prior_implementation']);s.observe(boundary['exact_reference']);s.observe(boundary['prior_specs']);check('exact latest432 v3 reference preserved',(ROOT/boundary['prior_implementation']['path']).read_bytes()==(ROOT/boundary['exact_reference']['path']).read_bytes()and boundary['future_schema_adaptation_complete']is False and boundary['future_service_count']is None)
closure=importlib.import_module('close_segmented_v1');b=closure.final_batch_boundary()
check('434 remains unopened and unauthorized',b['successor_campaign']==434 and b['successor_requires_new_authorization']is True and b['successor_authorized_in_current_batch']is False and b['campaign_opened']is False and b['successor_opened']is False and b['campaign_goal_status']=='unopened-requires-new-authorization')
check('433 campaign completion does not complete enclosing goal',b['completed_campaign_scope']=='Theory433'and b['completed_campaign_scope_achieved']is True and b['goal_complete']is False and b['goal_scope_achieved']is False and b['enclosing_goal_still_active']is True and b['enclosing_goal_completion_requires_aggregate_review']is True and b['enclosing_goal_completion_requires_verified_clean_remote']is True and b['remaining_authorized_campaigns']==[]and b['completed_campaigns']==AUTHORIZED_BATCH)
original=closure.AUTHORIZED_BATCH
try:
 closure.AUTHORIZED_BATCH=[*original,434]
 try:closure.final_batch_boundary()
 except ValueError:check('hostile unauthorized batch extension rejected',True)
 else:raise ValueError('Unauthorized434 extension accepted')
finally:closure.AUTHORIZED_BATCH=original
check('no433 projection or opened scope created',not(ROOT/opening/'scope-v1.json').exists()and not(ROOT/opening/'projection-v1').exists())
s.finish();print(json.dumps(write_owned(OWN+'disabled-preparation-validation-v1.json',dict(schema='Theory433DisabledPreparationValidation-v1',status='PASS-DISABLED-PREPARATION-ONLY',checks=checks,counts=len(checks),inputs=list(s.pins.values()),baseline_preflight_performed=False,actual_closed432_verification_pending=True,projection_performed=False,mathematical_execution_performed=False,publication_performed=False,root_admission=False,automatic_promotions=0)),indent=2))
