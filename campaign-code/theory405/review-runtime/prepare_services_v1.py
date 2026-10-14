from support_v1 import *
C='campaign-code/theory405/'
entries=[('cir',C+'analytic/service-candidate-v1.json'),('hermitian',C+'geometry/service-candidate-v2.json'),('machine',C+'review-integral/machine-service-candidate-v2.json'),('decomposition',C+'root/marking/service-candidate-v2.json'),('tensor',C+'root/marking/tensor-service-candidate-v2.json')]
rows=[]
for family,path in entries:
 c=json.loads((R/path).read_bytes())
 if family=='machine':
  sid=c['id'];impl=c['code'];deps=c['complete_project_runtime_dependency_closure'][1:];fixtures={k:c['fixtures'][k]for k in ['positive','changed']};fixtures['hostile']=c['fixtures']['hostile_boolean'];evidence=[c['review_receipt']];inp=c['input_schema'];out=c['output_schema'];name='Original Work2 binary count-filter source machine';guards=c['execution_boundary']+[c['authority']]
 else:
  sid=c['service_id'];impl=c['entrypoint'];deps=c.get('dependencies',[]);fixtures={k:c[k]for k in ['positive','changed','hostile']};evidence=c['proof']if isinstance(c['proof'],list)else[c['proof']];inp=c['request_schema'];out=c.get('response_schema','Theory405HermitianHalfResponse-v1');name=c['name'];guards=c['guards']if isinstance(c['guards'],list)else[c['guards']]
 if family=='cir':
  deps=[c['entrypoint'],pin(C+'analytic/cir_joint_v1.py')];impl=pin(D/'candidate_cli_v1.py')
 if family=='hermitian':deps=[c['entrypoint'],pin(C+'geometry/Hermitian-torsion-output-v1.json')];impl=pin(D/'candidate_cli_v1.py')
 # Every pin exposed to the public contract is repository-relative.
 impl=pin(impl['path']);deps=[pin(x['path'])for x in deps];evidence=[pin(x['path'])for x in evidence]
 newfixtures={}
 for kind,ref in fixtures.items():
  data=json.loads(Path(ref['path']).read_bytes()if Path(ref['path']).is_absolute()else(R/ref['path']).read_bytes())
  if family=='cir':data['schema']=inp
  newfixtures[kind]=save('service-inputs/'+family+'-'+kind+'.json',data)
 row=dict(id=sid,name=name,capability='checked-instance',automatic_promotions=0,native_source_port=False,native_composable=False,implementation=impl,arguments=['--family',family,'--input','{input}']if family in ('cir','hermitian')else['--input','{input}'],environment='sage'if family=='cir'else'python',input_schema=inp,output_schema=out,max_input_bytes=32768 if family=='tensor'else 16384 if family in('machine','decomposition')else 4096,timeout_seconds=120 if family in('machine','cir')else 30,dependencies=deps,evidence=evidence,guards=guards,authority='Prospective checked-instance contract; root mathematical adoption and live admission pending.',command='python3 -B apoly/checked_source_service_qualified.py execute '+sid+' --input PATH.json',**{k+'_example':v for k,v in newfixtures.items()})
 rows.append(row)
save('candidate-service-contract-proposals-v1.json',dict(schema='Theory405CandidateServiceContractProposals-v1',automatic_promotions=0,root_adjudicated=False,root_admission_pending=True,mathematics_changed=False,services=rows))
cfg=json.loads((R/CFG).read_bytes());old=json.loads(core.read_pin(cfg['checked_source_services']['manifest']));oldservices=old['services'];need(len(oldservices)==220,'Inherited220')
registry=dict(old,services=oldservices+rows)
save('proposed-service-registry-v1.json',registry)
# Isolated dispatcher fixture, never a public admission.
admission=json.loads(core.read_pin(cfg['checked_source_services']['admission']));byid={x['id']:x for x in admission['decisions']}
for row in rows:byid[row['id']]=dict(id=row['id'],record_sha256=sha256(core.canonical(row)).hexdigest(),authority='ISOLATED TEST FIXTURE ONLY')
admission=dict(admission,decisions=list(byid.values()),test_fixture_only=True,mathematical_admission=False)
a=save('fixture-admission-v1.json',admission);m=pin(D/'proposed-service-registry-v1.json');newcfg=dict(cfg,checked_source_services=dict(cfg['checked_source_services'],manifest=m,admission=a));save('fixture-search-config-v1.json',newcfg)
save('frozen-runtime-suite-v1.json',dict(schema='Theory405FrozenRuntimeSuite-v1',before_execution=True,contracts=pin(D/'candidate-service-contract-proposals-v1.json'),producer_descriptors=[pin(x[1])for x in entries],families=[x[0]for x in entries],cases=['positive','changed','hostile','wrong-schema','unknown-key','duplicate','nonfinite','bool','float','overflow','non-dict','truncated','deep','oversize'],copy_only_dependency_mutation=True,live_mutations=0,automatic_promotions=0))
print('PREPARED FIVE contracts,225 prospective total')
