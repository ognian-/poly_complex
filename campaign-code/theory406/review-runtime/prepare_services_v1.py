"""Assemble an isolated strict dispatcher fixture; no public registry changes."""
from support_v1 import *
from candidate_cli_v1 import SPECS
import copy
C='campaign-code/theory406/'
descriptors={'recorder':C+'integral-history/recorder-service-candidate-v1.json','af':C+'analytic/service-candidate-v1.json','anti':C+'root/marking/service-candidate-v1.json','hermitian':C+'geometry/service-candidate-v1.json'}
reviews={'recorder':C+'review-integral/advisory-packet-v1.json','af':C+'review-analytic/advisory-packet-v1.json','anti':C+'review-marking/advisory-packet-v1.json','hermitian':C+'review-geometry/advisory-packet-v1.json'}
ids={'recorder':'t406-original-seven-rule-count-recorder','af':'t406-actual-AF-cyclic-expectation-repair','anti':'t406-original-anti8-signed-divisor-constructor','hermitian':'t406-hermitian-triple-v1'}
names={'recorder':'Original seven-rule recorder lowering of Work2 integer count/filter','af':'Actual three-stage AF cyclic expectation repair','anti':'Original Pham anti8 signed divisor projection','hermitian':'Actual Hermitian deck-triple geometric two-torsion criterion'}
guards={
 'recorder':['Exact81 integer counts0..10^6, positive mass, exact partition and history1..8.','General finite source376 seven-rule recorder is compiled on this receiver; host rational normalization, numeric radix geometry, physical clock and force remain.'],
 'af':['Literal theory403-simple-af, stored transitions1..3, exact integer target rotation[0,1,2].','Stored finite expectation square repair, not all-level symbolic induction, arbitrary labels or native composition.'],
 'anti':read(R/descriptors['anti'])['guards'],
 'hermitian':['Fixed J7/F729, Mhalf deck maps and three distinct integer shifts0..6.','Rank6 certifies an odd-degree isogeny; rank5 retains a valid matrix with no odd-degree certificate and does not exclude an even-degree isogeny.','No exact degree, fullHom, F3 descent, original state adapter or native realization.']}
fixtures={
 'recorder':{k:C+'integral-history/recorder-'+k+'-input-v1.json'for k in('positive','changed')},
 'af':{k:C+'review-analytic/service-'+k+'-request-v1.json'for k in('positive','changed')},
 'anti':{k:C+'root/marking/anti-divisor-'+k+'-input-v1.json'for k in('positive','changed','hostile','partial')},
 'hermitian':{'positive':C+'geometry/service-positive-input-v1.json','changed':C+'geometry/service-changed-input-v1.json','partial':C+'geometry/service-hostile-rank-input-v1.json'}}
rows=[]
for family,spec in SPECS.items():
 inp,out,limit,impl,function,dependencies=spec
 descriptor=read(R/descriptors[family]);review=read(R/reviews[family]);need(review['status']in('PASS-CURRENT-KERNELS-WITH-INHERITED-NUMERICAL-ERRATUM','positive-with-explicit-qualifications','PASS-WITH-EXPLICIT-INHERITED-NUMERICAL-ERRATUM-AND-SUCCESSOR-TARGET-GUARD','SEALED-POSITIVE-SCOPED-REVIEW-WITH-INTERFACE-CORRECTIONS'),'Fresh explicit positive review required '+family)
 evidence=[pin(reviews[family]),pin(descriptors[family])]
 for p in dependencies:need(pin(p)['sha256']==dependencies[p],'Changed public adapter dependency '+p)
 f={}
 for kind,path in fixtures[family].items():
  q=read(R/path)
  if family in('af','hermitian'):q=dict(q,schema=inp)
  f[kind]=save('service-inputs/'+family+'-'+kind+'.json',q)
 if 'hostile'not in f:
  q=read(R/f['positive']['path'])
  if family=='recorder':q['counts'][0]=True
  else:q['receiver']='wrong-receiver'
  f['hostile']=save('service-inputs/'+family+'-hostile.json',q)
 row=dict(id=ids[family],name=names[family],capability='checked-instance',automatic_promotions=0,native_source_port=False,native_composable=False,implementation=pin(D/'candidate_cli_v1.py'),arguments=['--family',family,'--input','{input}'],environment='python',input_schema=inp,output_schema=out,max_input_bytes=limit,timeout_seconds=120 if family=='recorder'else 30,dependencies=[pin(p)for p in dependencies],evidence=evidence,guards=guards[family]+['Written mathematics, exact runtime checks and native composition have distinct authority; automatic promotions zero.'],authority='Prospective separately callable checked instance; independent mathematical review consumed and root admission pending.',command='python3 -B apoly/checked_source_service_qualified.py execute '+ids[family]+' --input PATH.json',**{k+'_example':v for k,v in f.items()})
 rows.append(row)
save('candidate-service-contract-proposals-v1.json',dict(schema='Theory406CandidateServiceContractProposals-v1',automatic_promotions=0,root_adjudicated=False,root_admission_pending=True,mathematics_changed=False,services=rows))
cfg=read(R/CFG);old=json.loads(core.read_pin(cfg['checked_source_services']['manifest']));need(len(old['services'])==225,'Inherited225')
registry=dict(old,services=old['services']+rows)
save('proposed-service-registry-v1.json',registry)
admission=json.loads(core.read_pin(cfg['checked_source_services']['admission']));decisions=list(admission['decisions'])
decisions.extend(dict(id=r['id'],record_sha256=sha256(core.canonical(r)).hexdigest(),authority='ISOLATED TEST FIXTURE; no mathematical admission')for r in rows)
a=save('fixture-admission-v1.json',dict(admission,decisions=decisions,test_fixture_only=True,mathematical_admission=False))
save('fixture-search-config-v1.json',dict(cfg,checked_source_services=dict(cfg['checked_source_services'],manifest=pin(D/'proposed-service-registry-v1.json'),admission=a)))
save('frozen-runtime-suite-v1.json',dict(schema='Theory406FrozenRuntimeSuite-v1',before_execution=True,contracts=pin(D/'candidate-service-contract-proposals-v1.json'),producer_descriptors=[pin(p)for p in descriptors.values()],positive_reviews=[pin(p)for p in reviews.values()],families=list(SPECS),cases=['positive','changed','partial-if-present','hostile','wrong-schema','unknown-key','missing-key','duplicate','nonfinite','bool','float','overflow','non-dict','truncated','deep','oversize','wrong-receiver'],copy_only_dependency_mutation=True,live_mutations=0,automatic_promotions=0))
save('input-pins-v1.json',dict(schema='Theory406RuntimeInputPins-v1',automatic_promotions=0,candidate_count=len(rows),inherited_service_count=225,pins=[pin(CFG),pin(MANUAL),pin('apoly/checked_source_service.py'),pin('apoly/checked_source_service_qualified.py'),pin(D/'candidate_cli_v1.py'),*[pin(p)for p in descriptors.values()],*[pin(p)for p in reviews.values()]]))
print('PREPARED four strict contracts and229-service isolated fixture')
