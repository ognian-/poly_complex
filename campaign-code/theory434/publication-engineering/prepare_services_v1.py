"""Five pure434 contract drafts. Root adoption and installed execution are separate."""
from common_v1 import *
PREFIX=OWN+'service-inputs-v1/'
SPECS=[
 ('hurwitz','t434-C49-pure-Hurwitz-path-checked-v1','hurwitz','python','Theory434CheckedPureHurwitzPath-v1',1000000,60,{'receiver':'actual-C49-ordered-inertia-type-3-3-2-6'},['PASS','PARTIAL','NO-PATH-WITHIN-BOUND'],
 ['Ordered inertia type(3,3,2,6), integral abstract oriented G-lattice only; start/target integers0..5 and max_moves0..6.','Goal original98-marking or Hodge-comparison returns a partial path with explicit missing original basedtuple/chainmap or deRham/period producer. Bounded no-path is not global nonexistence.']),
 ('cable','t434-cable-exact-P1-resolvent-checked-v1','analytic','sage','Theory434PureAnalyticCheckedOutput-v1',32768,240,{'receiver':'actual324-cable-exact-potential-P1'},['PASS'],
 ['Actual324-edge independent-endpoint signed-incidence Robin form; exact potential; canonical rational shift in(0,16], integer level0..16.','L2 resolvent error bound only; weighted Carleman observation/load, time-domain memory rate and original PF/Work2 intertwiner remain.']),
 ('observer','t434-Gamma-selected-PF81-observer-checked-v1','analytic','sage','Theory434PureAnalyticCheckedOutput-v1',32768,240,{'receiver':'actual-Gamma-shape-selected1-to-originalPF81'},['PASS'],
 ['Actual Gamma shape alpha uses exp(-2 alpha psi), alpha in(1,8], epsilon in(0,1/4], canonical rational strings. Finite source Fisher requires alpha>1.','Explicit positive selected-shape1 observer on actual81 reference weights; original80 observables, PF dynamics, geometric period and physical iid clock remain.']),
 ('gamma','t434-Gamma-finite-arithmetic-step-checked-v1','integral','sage','Theory434IntegralResponse-v1',32768,240,{'service':'actual-Gamma-exp-step'},['PASS'],
 ['Actual finite Gamma exp-step operation index is a bounded exact integer in the frozen operation list. Primitive additions/multiplications execute finite one-head tables.','Tape loading, rational register dispatch and source cycle padding are host operations. Primitive step sum is a component cost; no full interpreter, source-perfect schedule, gcd/division or physical iid clock follows.']),
 ('smith','t434-conditional98-polynomial-Smith-checked-v1','integral','sage','Theory434IntegralResponse-v1',32768,240,{'service':'conditional98-polynomial-Smith'},['PASS'],
 ['Integral conditional98 central-involution model only; sign exact integer±1 and power exact integer1..8. Computes Smith form of(I+sign Z)^power.','Actual original ribbon marking is not identified. Cup form Q and inverse intersection form J obey J=-Q inverse; original basedtuple, ribbon chain comparison and Hodge realization remain.'])]
def prepare():
 s=Store();validation=pin(D+'root/public-service-validation-v1.json');receipt=s.checked(validation);need(receipt['status']=='PASS'and len(receipt['rows'])==40,'Exact40-call root validation required')
 specifications={};contracts=[];scopes=[]
 for label,ident,module,env,out_schema,cap,timeout,request_guards,statuses,guards in SPECS:
  child=pin(D+'root/'+('integral_service_v1.py'if module=='integral'else module+'_service_v1.py'))
  depmanifest=pin(D+'root/'+module+'-service-inputs-v1.json');deps=[depmanifest,*s.checked(depmanifest)['dependencies']]
  if env=='sage':deps += [pin('campaign-code/theory361/run-python.sh'),pin('campaign-code/theory358/run-python.sh')]
  positive=pin(D+'root/service-validation/'+label+'-positive-request.json');changed=pin(D+'root/service-validation/'+label+'-changed-request.json')
  req=s.checked(positive);chg=s.checked(changed);need(req!=chg,'Changed operand required')
  evidence=[validation,positive,changed]+[r['output']for r in receipt['rows']if r['service']==label]
  for p in [child,*deps,*evidence]:s.observe(p)
  specifications[ident]=dict(child=child,environment=env,dependencies=deps,max_input_bytes=cap,timeout_seconds=timeout,request_schema=req.get('schema'),child_output_schema=out_schema,request_guards=request_guards,arguments=['{input}'],success_status='PASS',allowed_success_statuses=statuses)
  contracts.append(dict(id=ident,name='Theory434 '+label+' pure checked instance',capability='checked-instance',input_schema=req.get('schema'),input_schema_field='literal'if'schema'in req else'absent',input_contract_name=req.get('schema','Theory434PureHurwitzRequestFields-v1'),output_schema='Theory434CheckedServiceResponse-v1',positive=positive,changed=changed,environment='python',evidence=evidence,guards=guards+['Strict JSON/dependencies checked before and after execution; no atomic snapshot or restored A-B-A mutation guarantee.'],max_input_bytes=cap,timeout_seconds=timeout+20,native_source_port=False,native_composable=False,root_adjudicated=False,automatic_promotions=0))
  scopes.append(dict(service_id=ident,actual_receiver=request_guards.get('receiver',request_guards.get('service')),guards=guards,original_receiver_inferred=False,native_source_port=False,automatic_promotions=0))
 spec=write_owned(PREFIX+'service-specifications.json',dict(schema='Theory434ServiceSpecifications-v1',services=specifications,automatic_promotions=0))
 template=(ROOT/OWN/'checked_service_wrapper_template_v1.py').read_text();wrapper=write_owned(PREFIX+'checked_services_v1.py',template.replace('__SPEC_DIGEST__',spec['sha256']).encode(),True)
 for row in contracts:
  child=specifications[row['id']];row.update(implementation=wrapper,arguments=[row['id'],'{input}'],dependencies=[spec,child['child'],*child['dependencies']])
 contracts_pin=write_owned(PREFIX+'candidate-service-contracts.json',dict(schema='Theory434CandidateServiceContracts-v1',services=contracts,root_adjudicated=False,root_adoption_required=True,automatic_promotions=0))
 prior=s.read('campaign-code/theory433/root/checked-service-receiver-qualifications-v1.json');quals=copy.deepcopy(prior);quals.update(root_adjudicated=False,adjudicated_by='advisory-publication-engineering',root_adoption_required=True)
 qpin=write_owned(PREFIX+'candidate-service-receiver-qualifications.json',quals)
 scopes_pin=write_owned(PREFIX+'new-service-receiver-scopes.json',dict(schema='Theory434NewServiceReceiverScopes-v1',contracts=contracts_pin,qualifications=scopes,historical_correction_table=qpin,ordinary_new_guards_live_in_contracts=True,automatic_promotions=0))
 s.finish();return write_owned(PREFIX+'preparation-report.json',dict(schema='Theory434PureServicePreparation-v1',contracts=contracts_pin,historical_receiver_qualifications=qpin,new_receiver_scopes=scopes_pin,wrapper=wrapper,specifications=spec,inputs=list(s.pins.values()),new_services=5,expected_total_services=427,root_admission_and_installed_execution_required=True,automatic_promotions=0))
if __name__=='__main__':print(json.dumps(prepare(),indent=2))
