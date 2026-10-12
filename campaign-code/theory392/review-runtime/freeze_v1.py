from common_v1 import *
import subprocess,datetime,copy
cfg=read('search-current.json');reg=read('campaign-code/theory392/root/proposed-service-registry-v2.json')
freeze(T/'search-current-frozen-v1.json',cfg)
freeze(T/'search-manual-frozen-v1.json',dict(source=pin('search-manual.md'),text=(R/'search-manual.md').read_text()))
paths=['AGENTS.md','atlas-trajectory-synthesis-protocol.md','mechanism-discovery-protocol.md','apoly/checked_source_service.py','apoly/checked_source_service_qualified.py','apoly/current_atlas_search_389.py','apoly/theory389_interval_native.py','apoly/policy_bound_search.py','campaign-code/theory392/analytic/stein_routes_v1.py','campaign-code/theory392/analytic/trajectory-question-frozen-v1.json','campaign-code/theory392/analytic/stein-routes-output-v1.json','campaign-code/theory392/analytic/primary-proofs-v1.md','campaign-code/theory391/review-runtime/trajectory/canonical-family-groups-v1.json','campaign-code/theory391/review-runtime/trajectory/evaluation-v1.json']
paths += [cfg[k]['path']for k in ['current_written_atlas','current_written_grammar','current_written_coordinates']]
base=freeze(T/'baseline-v1.json',dict(schema='Theory392RuntimeTrajectoryBaseline-v1',campaign=392,frozen_commit=subprocess.check_output(['git','rev-parse','HEAD'],cwd=R,text=True).strip(),created_utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),pins=[pin(p)for p in paths],frozen_config=pin(T/'search-current-frozen-v1.json'),candidate_registry_at_question_freeze=pin('campaign-code/theory392/root/proposed-service-registry-v2.json'),automatic_promotions=0,first_origin_claim=False,blind=False))
servicecases=[]
def add(sid,cid,d,expected='checked'):servicecases.append(dict(service=sid,id=cid,input=d,expected=expected,checker_budget=1))
for row in reg['services'][182:]:
 d=read(row['changed_example']['path'])
 if 'periodic' in row['id']:
  d.update(axes=[1,3],origin=[1,2,0,1]);edit=[('bad-origin',dict(d,origin=[1,2,0,3])),('axis-bool',dict(d,axes=[True,3])),('extra',dict(d,physical_generator=True))]
 elif 'tower' in row['id']:
  d.update(depth=2,initial=['4/13','9/13'],transition=[['5/12','7/12'],['8/15','7/15']]);edit=[('zero-state',dict(d,initial=['0','1'])),('depth-bool',dict(d,depth=True)),('float',dict(d,initial=[0.5,0.5]))]
 elif 'pb-checker' in row['id']:
  d.update(depth=3);bad=copy.deepcopy(d);bad['initial'][0][0]='1e-1';edit=[('exponent',bad),('depth-bool',dict(d,depth=True)),('event-cast',dict(d,event_label='original-physical-event'))]
 else:
  d.update(branching=[4,2,3,4]);edit=[('cycle-changed',dict(d,cycle_length=6)),('branch-bool',dict(d,branching=[True,2,3,4])),('extra',dict(d,native_source_port=True))]
 add(row['id'],'changed',d)
 for n,x in edit:add(row['id'],n,x,'guard-rejected')
freeze('prospective-services-v1.json',dict(schema='Theory392ProspectiveRuntimeCases-v1',baseline=base,question='Do changed bounded receiver inputs execute through actual transport, reject hostile and malformed inputs, and retain authority without candidate admission?',frozen_before_probe=True,cases=servicecases,automatic_promotions=0))
cases=[]
def trajectory(cid,d,terminal='validated',budget=2,sort='IndependentGammaSumRequest392',family='independent-two-atom-Gamma-sum'):
 cases.append(dict(id=cid,family=family,input_sort=sort,literal_input=d,expected_terminal=terminal,checker_budget=budget))
a=dict(shapes=['7/13','11/17'],scales=['5/8','13/9'],streams=['freshA','freshB'],independent=True,physical_cast=False,derivative_sign=-1)
trajectory('new-unequal-scales',a)
b=dict(a,shapes=['5/19','17/23'],scales=['7/10','7/10']);trajectory('new-coalesced-scales',b)
trajectory('new-budget-one-portfolio',a,'useful-partial',1)
for cid,edit in [('negative-shape',dict(shapes=['-7/13','11/17'])),('zero-scale',dict(scales=['0','13/9'])),('shared-stream',dict(streams=['freshA','freshA'])),('physical-cast',dict(physical_cast=True)),('derivative-sign',dict(derivative_sign=1))]:trajectory(cid,dict(a,**edit),'invalid')
trajectory('original-H1-producer-missing',dict(required='four actual same-surface rational H1 maps'),'bounded-no-path',2,'OriginalCM15H1MapsRequest-v1','original-H1')
trajectory('original-physical-law-missing',dict(required='actual physical path density and shared dependence maps'),'bounded-no-path',2,'OriginalPhysicalItineraryLawRequest-v1','original-physical-law')
e=dict(schema='Theory388EulerRequest-v1',a='13/37',b='19/43',n=72,bits=144,budget=2400)
for cid,data,budget,terminal in [('new-euler-positive',e,3,'validated'),('new-euler-budget2',e,2,'useful-partial'),('new-euler-zero',dict(e,a='0'),3,'invalid')]:trajectory(cid,[dict(id='source',type='EulerRequest388',value=data)],terminal,budget,'EulerRequest388','Euler-enclosure')
freeze(T/'prospective-cases-v1.json',dict(schema='Theory392ProspectiveTrajectoryCases-v1',baseline=base,question='With a fixed exact checker-call budget, can two competing integral-shift and polynomial-differential Stein constructions be retained on a fresh independent Gamma sum while hostile guards, named partials, and missing producers remain honest?',frozen_before_execution=True,policies=['fixed-integral-first','fixed-polynomial-first','symbolic-low-operator-order'],cases=cases,primary_route_output_used_as_labels=False,policy_scoring_features=['mechanism identity','syntactic differential order'],case_ids_and_outcomes_excluded_from_scoring=True,all_trajectory_families_excluded_from_fitting=True,trained_model=False,RL_readiness=False,automatic_promotions=0))
print(json.dumps(dict(status='FROZEN',service_cases=len(servicecases),trajectory_cases=len(cases),prospective_cases=pin(T/'prospective-cases-v1.json'))))
