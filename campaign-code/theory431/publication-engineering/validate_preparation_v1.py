"""Small preparation controls. No campaign projection, staging or child replay."""
from common_v1 import *
from campaign_config_v1 import *
from historical_qualifications_v1 import validate_historical_qualifications
import ast,importlib
s=Store();checks=[]
def check(name,value):need(value,name);checks.append(dict(case=name,passed=True))
for p in sorted((ROOT/OWN).glob('*.py')):ast.parse(p.read_text());check('syntax:'+p.name,True)
check('calibration disabled',CALIBRATION_COMPLETE is False and EXPECTED['records']is None and EXPECTED_NEW_SERVICES is None and FILES is None)
for module,method,args in [('prepare_root_inputs_v2','prepare',(0,)),('prepare_source_inputs_v1','prepare',(0,'unused')),('prepare_final_manifest_v1','prepare',(0,'unused','unused')),('assemble_continuity_v1','assemble',('unused',0)),('input_contract_v1','prepare',(0,)),('prepare_templates_v1','prepare',(0,)),('publish_admitted_v1','stage',('unused',0)),('publish_admitted_v1','install',('unused','unused',True)),('close_segmented_v1','prepare',('unused',0)),('close_segmented_v1','install',('unused','unused',True))]:
 try:getattr(importlib.import_module(module),method)(*args)
 except ValueError as e:check('uncalibrated '+module+'.'+method+' refused','preparation scaffold'in str(e))
 else:raise ValueError('Uncalibrated operation accepted: '+module+'.'+method)
b=s.read(BASELINE_CONFIGURATION);reg=s.checked(b['checked_source_services']['manifest']);q=s.read(PREVIOUS_SERVICE_QUALIFICATIONS);good=validate_historical_qualifications(s,q,reg['services'],admitted=True);check('actual430 historical corrections valid',good['inherited_historical_corrections']==2)
template=s.read(OWN+'historical-service-qualification-template-v1.json');validate_historical_qualifications(s,template,reg['services'],admitted=False);check('template inherits exact corrections without new authority',template['root_adjudicated']is False)
for label,doc in [('ordinary service guard in historical table',dict(q,qualifications=q['qualifications']+[dict(service_id=reg['services'][-1]['id'],guard='ordinary-new-service-scope')])),('dropped historical correction',dict(q,qualifications=q['qualifications'][1:])),('unadmitted historical table',template)]:
 try:validate_historical_qualifications(s,doc,reg['services'],admitted=True)
 except ValueError:check(label+' refused',True)
 else:raise ValueError('Invalid historical correction table accepted')
check('386 inherited services',len(reg['services'])==386)
check('retained context dispatcher',b['checked_source_services']['entrypoint']=='apoly/checked_source_service_context_429.py'and b['checked_source_services']['admitted_context_in_execute']is True)
for p in [b['checked_source_services']['dispatcher'],*b['checked_source_services']['context_frontend_dependencies'],b['current_source_context_manifest'],b['local_debt_lifecycle']]:s.observe(p)
a=s.read('campaign-code/theory430/publication-engineering/assembled-v3/assembly-report.json');q=s.checked(a['outputs']['complete-discovery-handoff']);byid={r['id']:r for r in q['questions']};check('CM15 already inherited once',sum(r['id']=='t430-original-doubled-carrier-CM15-direction'for r in q['questions'])==1 and byid['t430-original-doubled-carrier-CM15-direction']['tests']==[17,38,60,68,83,88,89]);check('three completed questions retain eight consumers',sum(r['question_closed']for r in q['questions'])==3 and sum(len(r['tests'])for r in q['questions']if r['question_closed'])==8)
check('all47 current questions retained',len(q['new_discovery_ids'])==47 and set(q['new_discovery_ids'])<=set(byid))
s.finish();print(json.dumps(write_owned(OWN+'preparation-validation-v1.json',dict(schema='Theory431PublicationPreparationValidation-v1',status='PASS-PREPARATION-ONLY',checks=len(checks),rows=checks,inputs=list(s.pins.values()),calibration_complete=False,new_record_count=None,new_service_count=None,projection_performed=False,publication_performed=False,child_services_replayed=False,mathematical_admission=False,automatic_promotions=0)),indent=2))
