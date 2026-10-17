"""Bounded disabled-scaffold validation; no baseline preflight or historical replay."""
from common_v1 import *
from campaign_config_v1 import *
import ast,importlib
s=Store();checks=[]
def check(name,value):need(value,name);checks.append(dict(case=name,passed=True))
for p in sorted((ROOT/OWN).glob('*.py')):ast.parse(p.read_text());check('syntax:'+p.name,True)
check('future record/service counts unset',CALIBRATION_COMPLETE is False and EXPECTED['records']is None and EXPECTED_NEW_SERVICES is None and FILES is None and LANE_ADVISORIES is None)
for module,method,args in [('prepare_root_inputs_v2','prepare',(0,)),('prepare_source_inputs_v1','prepare',(0,'unused')),('prepare_final_manifest_v1','prepare',(0,'unused','unused')),('assemble_continuity_v1','assemble',('unused',0)),('input_contract_v1','prepare',(0,)),('prepare_templates_v1','prepare',(0,)),('prepare_service_inputs_v1','prepare',(0,)),('publish_admitted_v1','stage',('unused',0)),('publish_admitted_v1','install',('unused','unused',True)),('close_segmented_v1','prepare',('unused',0)),('close_segmented_v1','install',('unused','unused',True))]:
 try:getattr(importlib.import_module(module),method)(*args)
 except ValueError as e:check('uncalibrated '+module+'.'+method+' refused','preparation scaffold'in str(e))
 else:raise ValueError('Uncalibrated operation accepted')
opening='campaign-code/theory432/opening-engineering/';cfg=s.read(opening+'configuration-v1.json')
check('authorized fifth campaign and sixth successor',cfg['campaign']==432 and cfg['predecessor']==431 and cfg['successor']==433 and cfg['campaign_index']==5 and cfg['authorized_campaigns']==[428,429,430,431,432,433]and cfg['completed_campaigns']==[428,429,430,431])
for name in ['opening_v1.py','check_v2.py']:
 check('byte-identical generic opening '+name,(ROOT/opening/name).read_bytes()==(ROOT/'campaign-code/theory431/opening-engineering'/name).read_bytes());ast.parse((ROOT/opening/name).read_text())
for dep in cfg['dependencies']:s.observe(dep)
check('opening uses actual431 materializer',cfg['module_directory']=='campaign-code/theory431/publication-engineering')
a=s.checked(cfg['preclosure_observation']['assembly']);q=s.checked(a['outputs']['complete-discovery-handoff']);byid={r['id']:r for r in q['questions']}
check('exact current preclosure counts',a['counts']==cfg['preclosure_observation']['counts']and len(q['questions'])==1532 and sum(len(r['tests'])for r in q['questions'])==9336)
check('CM15 seven consumers inherited exactly once',sum(r['id']=='t430-original-doubled-carrier-CM15-direction'for r in q['questions'])==1 and byid['t430-original-doubled-carrier-CM15-direction']['tests']==[17,38,60,68,83,88,89])
check('all48 new431 questions retained',len(q['new_discovery_ids'])==48 and set(q['new_discovery_ids'])<=set(byid))
check('completed questions stay three with eight consumers',sum(r['question_closed']for r in q['questions'])==3 and sum(len(r['tests'])for r in q['questions']if r['question_closed'])==8)
inputs=s.checked(a['input_manifest']);completed=s.checked(inputs['current_completed_scoped_operands']);check('223 actual completed operands',len(completed['rows'])==223==EXPECTED['completed_operands'])
check('historical materializer schemas retained',all('Theory'+str(n)+'ReferencedSuccessorPortfolio-v1'in(ROOT/OWN/'materialize_successor_v1.py').read_text()for n in range(425,433)))
assembly_source=(ROOT/OWN/'assemble_continuity_v1.py').read_text();check('latest seal and self-pin fixes retained',"else'artifacts'if 'artifacts'in seal"in assembly_source and "implementation=pin(OWN+Path(__file__).name)"in assembly_source)
prior=s.read(PREVIOUS_SERVICE_QUALIFICATIONS);template=s.read(OWN+'historical-service-qualification-template-v1.json');check('two inherited historical rows only',template['qualifications']==prior['qualifications']and len(prior['qualifications'])==2 and template['root_adjudicated']is False and template['adjudicated_by']is None)
boundary=s.read(OWN+'service-adapter-boundary-v1.json');s.observe(boundary['prior_implementation']);s.observe(boundary['prior_loader_validation']);check('actual431v3 service baseline preserved',boundary['prior_implementation']['path'].endswith('theory431/publication-engineering/prepare_service_inputs_v3.py')and boundary['future_schema_adaptation_complete']is False)
check('no432 projection or opened scope created',not(ROOT/opening/'scope-v1.json').exists()and not(ROOT/opening/'projection-v1').exists())
s.finish();print(json.dumps(write_owned(OWN+'disabled-preparation-validation-v1.json',dict(schema='Theory432DisabledPreparationValidation-v1',status='PASS-DISABLED-PREPARATION-ONLY',checks=checks,counts=len(checks),inputs=list(s.pins.values()),baseline_preflight_performed=False,actual_closed431_verification_pending=True,projection_performed=False,mathematical_execution_performed=False,publication_performed=False,root_admission=False,automatic_promotions=0)),indent=2))
