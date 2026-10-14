from support_v1 import *
from fractions import Fraction as Q
CP='campaign-code/theory402/root/candidate-service-contracts-v1.json'
SID='t402-work2-retained-conditional-law'
def freeze():
 original=json.loads(core.read_pin(pin(CP)));r=copy.deepcopy(original['services'][0]);r['dependencies']=[r['implementation'],*r['dependencies']];r['implementation']=pin(D/'typed_filter_cli_v1.py');r['authority']='Advisory strict typed checked-instance contract; root admission pending.'
 save('candidate-service-contract-proposals-v1.json',dict(schema='Theory402CandidateServiceContractProposals-v1',services=[r],root_adjudicated=False,root_admission_pending=True,automatic_promotions=0,mathematics_changed=False))
 cfg=json.loads(core.read_pin(pin(CFG)));old=json.loads(core.read_pin(cfg['checked_source_services']['manifest']));need(len(old['services'])==212,'Inherited count')
 reg=dict(old,services=[*old['services'],r],inherited_services=212,new_services=1,root_admission_pending=True,root_adjudicated=False,current_admission_status='CANDIDATE-RUNTIME-REVIEW-ONLY')
 save('proposed-service-registry-v1.json',reg)
 # Isolated dispatcher policy fixture only. These schema literals exercise the existing gate;
 # they are not a root decision and never become a live configuration.
 admission=dict(schema='CheckedSourceServiceAdmission-v1',adjudicated_by='root',status='ADMITTED-CHECKED-INSTANCES',automatic_promotions=0,TEST_FIXTURE_ONLY=True,not_authoritative=True,decisions=[dict(id=x['id'],record_sha256=sha256(core.canonical(x)).hexdigest())for x in reg['services']])
 ap=save('fixtures/dispatcher-admission-test-only-v1.json',admission);rp=save('fixtures/dispatcher-registry-test-only-v1.json',dict(reg,TEST_FIXTURE_ONLY=True))
 cfg=copy.deepcopy(cfg);cfg['checked_source_services']=dict(cfg['checked_source_services'],manifest=rp,admission=ap,services=213);cfg['TEST_FIXTURE_ONLY']=True
 save('fixtures/dispatcher-config-test-only-v1.json',cfg)
 cases=[dict(kind=k,input=r[k+'_example'],expected='guard-rejected'if k=='hostile'else'checked')for k in ('positive','changed','hostile')]
 q=json.loads(core.read_pin(r['positive_example']));mut={
 'wrong-schema':dict(q,schema='wrong'),'extra-field':dict(q,extra=0),'missing-field':{k:v for k,v in q.items()if k!='history'},
 'boolean-label':dict(q,history=[True]),'negative-label':dict(q,history=[-1]),'float-label':dict(q,history=[0.0]),
 'empty-history':dict(q,history=[]),'long-history':dict(q,history=[0]*65),'unknown-label':dict(q,history=[81]),
 'boolean-index':dict(q,partition=[[True]+list(range(1,81))]),'overlap':dict(q,partition=[list(range(81)),[0]]),
 'missing-coordinate':dict(q,partition=[list(range(80))]),'negative-probability':dict(q,initial=['-1','2']+[0]*79),
 'boolean-probability':dict(q,initial=[True]+[0]*80),'unscaled-law':dict(q,initial=[1]*81),
 'float-probability':dict(q,initial=[1.0]+[0]*80),'rational-exponent':dict(q,initial=['1e0']+[0]*80),
 'rational-oversize':dict(q,initial=['1'*49]+[0]*80),'zero-probability':dict(q,partition=[[0],list(range(1,81))],initial=[1]+[0]*80,history=[1]),
 'one-block':dict(q,partition=[list(range(81))],initial=[1]+[0]*80,history=[0]*64),
 'permuted-blocks':dict(q,partition=list(reversed(q['partition'])),history=[len(q['partition'])-1-k for k in q['history']])}
 for k,z in mut.items():cases.append(dict(kind=k,input=save('inputs/'+k+'.json',z),expected='checked'if k in('one-block','permuted-blocks')else'rejected'if k=='wrong-schema'else'guard-rejected'))
 raws={'duplicate':('{"schema":"wrong",'+json.dumps(q)[1:]).encode(),'nonfinite':b'{"x":NaN}','truncated':b'{','invalid-utf8':b'\xff','deep-array':b'['*1000+b'0'+b']'*1000,'oversize':b' '*16385,'non-dict':b'[]'}
 for k,b in raws.items():cases.append(dict(kind='raw-'+k,input=rawsave('inputs/raw-'+k+'.json',b),expected='rejected'))
 refs=[pin(CP),pin(CFG),pin(MANUAL),pin(__file__),pin(D/'typed_filter_cli_v1.py'),pin('apoly/checked_source_service.py'),pin('apoly/checked_source_service_qualified.py'),*r['dependencies'],*r['evidence']]
 save('frozen-cases-v1.json',dict(schema='Theory402ProspectiveRuntimeCases-v1',cases=cases,pins=refs,root_contract=pin(CP),implementation=r['implementation'],automatic_promotions=0,before_execution=True))
 print('FROZEN',len(cases))
def independently_reconstruct(z):
 L=json.loads((R/'campaign-code/theory398/root/marked-flux-metric-v1.json').read_bytes())['boundary_capacitance'];L=[[Q(x)for x in row]for row in L];h=1/(2*max(L[i][i]for i in range(81)));P=[[Q(int(i==j))-h*L[i][j]for j in range(81)]for i in range(81)]
 # Unnormalized forward vector accumulates the whole history; normalize only at end.
 v=list(map(Q,z['initial']))
 for t,k in enumerate(z['history']):
  if t:v=[sum(P[i][j]*v[j]for j in range(81))for i in range(81)]
  block=set(z['partition'][k]);v=[x if i in block else Q(0)for i,x in enumerate(v)]
 mass=sum(v);v=[x/mass for x in v];nxt=[sum(P[i][j]*v[j]for j in range(81))for i in range(81)]
 return dict(history_probability=str(mass),posterior=list(map(str,v)),next_coarse_law=[str(sum(nxt[i]for i in g))for g in z['partition']])
def run():
 f=read('frozen-cases-v1.json');[core.read_pin(p)for p in f['pins']];r=read('candidate-service-contract-proposals-v1.json')['services'][0];rows=[]
 # Preserve the concrete original adapter failure before using the proposal.
 old=json.loads(core.read_pin(pin(CP)))['services'][0];o,c=core.execute(old,json.loads(core.read_pin(old['hostile_example'])));need(o['status']=='execution-failed','Original mismatch changed');save('original-status-mismatch-v1.json',dict(result=o,exit_code=c,reason='GUARD-REJECTED is not a recognized dispatcher status; fixed solely by adapter.'))
 for case in f['cases']:
  direct=runcli([sys.executable,'-B',r['implementation']['path'],'--input',case['input']['path']]);public=runcli([sys.executable,'-B','apoly/checked_source_service_qualified.py','--config',str((D/'fixtures/dispatcher-config-test-only-v1.json').relative_to(R)),'execute',SID,'--input',case['input']['path']])
  status=public['stdout']['status']if public['stdout']else json.loads(public['stderr'])['status'];need(status==case['expected'],case['kind']+str(public));need(not direct['stderr'],'Direct stderr')
  need(direct['exit_code']==(0 if status=='checked'else 2),'Direct code '+case['kind']);need(direct['stdout']['status']==('checked'if status=='checked'else'guard-rejected'),'Direct status')
  if status=='checked':
   rec=independently_reconstruct(json.loads(core.read_pin(case['input'])));need(all(public['stdout']['output'][k]==v for k,v in rec.items()),'Independent conditional law');need(public['stdout']['output']==direct['stdout'],'Direct-dispatch mismatch')
  ref=save('outputs/'+case['kind']+'.json',dict(case=case,direct=direct,qualified_dispatch=public,independent_conditional_reconstruction=status=='checked'));rows.append(dict(case=case,receipt=ref,status=status));print(case['kind'],status,flush=True)
 controls=[]
 for p in [r['implementation'],*r['dependencies']]:
  for key,value in [('sha256','0'*64),('bytes',p['bytes']+1),('path','../outside')]:
   try:core.read_pin(dict(p,**{key:value}))
   except(ValueError,OSError)as e:controls.append(dict(pin=p,changed_field=key,rejection=str(e)))
   else:raise ValueError('Altered pin admitted')
 missing=runcli([sys.executable,'-B',r['implementation']['path'],'--input',str(D/'inputs/absent.json')]);need(missing['exit_code']==1 and missing['stdout']['status']=='execution-failed','Missing file distinguished');save('operational-failure-v1.json',missing)
 live=runcli([sys.executable,'-B','apoly/checked_source_service_qualified.py','--config',CFG,'execute',SID,'--input',r['positive_example']['path']]);need(live['exit_code']==2 and 'Unknown exact checked-service identity'in live['stderr'],'Unadmitted public control');save('unadmitted-public-control-v1.json',live)
 [core.read_pin(p)for p in f['pins']]
 save('runtime-results-v1.json',dict(schema='Theory402RuntimeResults-v1',status='PASS',cases=rows,case_status_counts=dict(Counter(x['status']for x in rows)),altered_dependency_controls=controls,actual_dispatch=True,public_admission_performed=False,registry_mutated=False,automatic_promotions=0))
 save('review-v1.json',dict(schema='Theory402CandidateRuntimeAdmissionReview-v1',status='PASS',automatic_promotions=0,public_admission_performed=False,registry_mutated=False,admitted_native_ports=0,reviewed_root_contract=pin(CP),reviewed_contracts=pin(D/'candidate-service-contract-proposals-v1.json'),proposed_service_registry=pin(D/'proposed-service-registry-v1.json'),inherited_service_count=212,proposed_service_count=213,new_services=1,total_services=213,frozen_configuration=pin(CFG),frozen_manual=pin(MANUAL),runtime_results=pin(D/'runtime-results-v1.json'),root_adoption_required=True,guards=r['guards'],mathematical_admission_boundary='Exact finite conditional law on fixed original Work2 L; root mathematical admission separate. No native composition.',test_fixture_authority='Isolated policy fixture uses required schema literals to exercise the real dispatcher; no admission has been authored for live use.'))
 print('PASS runtime',len(rows),flush=True)
if __name__=='__main__':{'freeze':freeze,'run':run}[sys.argv[1]]()
