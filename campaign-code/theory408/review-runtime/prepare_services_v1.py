from support_v1 import *
C='campaign-code/theory408/'
def norm(p):
 if isinstance(p,dict):
  if set(('path','bytes','sha256'))<=set(p):
   v=pin(p['path']);need(v['bytes']==p['bytes']and v['sha256']==p['sha256'],'pin changed');return v
  return {k:norm(v)for k,v in p.items()}
 if isinstance(p,list):return[norm(v)for v in p]
 return p
g=norm(read(R/(C+'review-geometry/reviewed-service-candidates-v1.json')))['services'];a=norm(read(R/(C+'review-analytic/reviewed-service-v1.json')));i=norm(read(R/(C+'review-integral/reviewed-gcd-service-v1.json')))
jump=dict(id=a['service_id'],name='Actual geometric M81 quantum jump restriction',implementation=a['entrypoint'],arguments=['--input','{input}'],environment='python',input_schema='Theory408MatrixJumpRequest-v1',output_schema='Theory408MatrixJumpResponse-v1',max_input_bytes=524288,timeout_seconds=30,dependencies=a['data_dependencies']+a['pre_import_code_dependencies'],evidence=[pin(C+'review-analytic/advisory-packet-v1.json'),a['proof'],a['validation']],guards=['Sorted sparse real rational81matrix within explicit finite bounds.','M81 inside B(L2(mu)), not inside commutative Linfinity. No smooth/originalforce/clock/native adapter.'],**{k+'_example':a[k]for k in('positive','changed','hostile')})
rec=dict(id=i['id'],name='Actual selected rational gcd on seven-rule tape',implementation=i['entrypoint'],arguments=['--input','{input}'],environment='python',input_schema=i['input_schema'],output_schema='Theory408RationalSevenRuleResponse-v1',max_input_bytes=16384,timeout_seconds=120,dependencies=[i['dependency_manifest'],*i['dependencies']],evidence=[pin(C+'review-integral/advisory-packet-v1.json'),i['review_controls'],i['review_evidence']],guards=[i['bounds'],'Only one selected output pair normalized; unbounded/allpair AST and physical force/clock remain.'])
for k in('positive','changed'):rec[k+'_example']=pin(C+'review-integral/gcd-review-'+k+'-input-v1.json')
rec['hostile_example']=pin(C+'review-integral/gcd-review-bool-count-input-v1.json')
rows=[rec,jump,g[0],g[1]]
for r in rows:
 r.update(capability='checked-instance',automatic_promotions=0,native_source_port=False,native_composable=False);r.setdefault('authority','Separately callable independently reviewed exact receiver; root admission pending');r['command']='python3 -B apoly/checked_source_service_qualified.py execute '+r['id']+' --input PATH.json'
 for p in[r['implementation'],*r['dependencies'],*r['evidence']]:core.read_pin(p)
save('candidate-service-contract-proposals-v1.json',dict(schema='Theory408CandidateServiceContractProposals-v1',automatic_promotions=0,root_adjudicated=False,root_admission_pending=True,services=rows))
cfg=read(R/CFG);old=json.loads(core.read_pin(cfg['checked_source_services']['manifest']));need(len(old['services'])==233,'233 inherited');save('proposed-service-registry-v1.json',dict(old,services=old['services']+rows));adm=json.loads(core.read_pin(cfg['checked_source_services']['admission']));dec=list(adm['decisions'])+[dict(id=r['id'],record_sha256=sha256(core.canonical(r)).hexdigest(),authority='DETACHED TEST FIXTURE ONLY')for r in rows];ad=save('fixture-admission-v1.json',dict(adm,decisions=dec,test_fixture_only=True,mathematical_admission=False));save('fixture-search-config-v1.json',dict(cfg,checked_source_services=dict(cfg['checked_source_services'],manifest=pin(D/'proposed-service-registry-v1.json'),admission=ad)))
save('frozen-runtime-suite-v1.json',dict(schema='Theory408FrozenRuntimeSuite-v1',before_execution=True,families=['recorder','jump','compact','special'],contracts=pin(D/'candidate-service-contract-proposals-v1.json'),copy_only_dependency_mutation=True,live_mutations=0,automatic_promotions=0))
save('input-pins-v1.json',dict(schema='Theory408RuntimeInputPins-v1',automatic_promotions=0,candidate_count=4,inherited_service_count=233,pins=[pin(CFG),pin(MANUAL),pin('apoly/checked_source_service.py'),pin('apoly/checked_source_service_qualified.py'),pin(__file__)]))
print('Prepared237-service detached fixture')
