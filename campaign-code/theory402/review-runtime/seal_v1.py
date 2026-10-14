from support_v1 import *
results=read('runtime-results-v1.json');need(results['status']=='PASS','Runtime incomplete')
old=json.loads(core.read_pin(json.loads(core.read_pin(pin(CFG)))['checked_source_services']['manifest']))['services'];proposed=read('proposed-service-registry-v1.json')['services'];need(proposed[:212]==old and len(proposed)==213,'Inherited prefix changed')
need(read('runtime-literal-coverage-v1.json')['bindings']==20,'Coverage')
need(read('trajectory/evaluation-v2.json')['actual_checker_calls']==18,'Trajectory calls')
need(read('native-api-review-v2.json')['actual_native_checker_calls']==5,'Native calls')
refs={};files=[]
def walk(z):
 if type(z)is dict:
  if {'path','bytes','sha256'}<=z.keys()and type(z['path'])is str and type(z['bytes'])is int:refs[(z['path'],z['sha256'],z['bytes'])]={k:z[k]for k in('path','bytes','sha256')}
  for v in z.values():walk(v)
 elif type(z)is list:
  for v in z:walk(v)
for p in sorted(D.rglob('*')):
 if not p.is_file()or p.name in('seal-runtime-v1.json','advisory-v1.json'):continue
 need(p.stat().st_size<100000000,'Git individual file cap')
 files.append(pin(p))
 if p.suffix=='.json'and not p.name.startswith('raw-'):walk(json.loads(p.read_bytes()))
 elif p.name.endswith('.json.gz'):walk(json.loads(gzip.decompress(p.read_bytes())))
for ref in refs.values():
 p=R/ref['path'];need(p.is_file(),'Missing pin '+str(p));b=p.read_bytes();need(len(b)==ref['bytes']and sha256(b).hexdigest()==ref['sha256'],'Changed pin '+str(p))
review=save('independent-review-v1.json',dict(schema='Theory402IndependentRuntimeReview-v1',status='PASS',automatic_promotions=0,root_adjudicated=False,root_adoption_required=True,registry_inherited_prefix_preserved=212,new_candidate_services=1,service_review=pin(D/'review-v1.json'),native_api_review=pin(D/'native-api-review-v2.json'),trajectory_evaluation=pin(D/'trajectory/evaluation-v2.json'),relevance_evaluation=pin(D/'relevance/evaluation-v1.json'),literal_coverage=pin(D/'runtime-literal-coverage-v1.json'),independent_mathematical_reconstruction='Four conditional-law outputs independently reconstructed by accumulating unnormalized history vectors, with normalization only at the end.',strict_adapter_scope='Parser and status translation only; original probability algorithm unchanged.',no_public_mutation=True,no_training=True,source_execution_credit=0,exact_dependency_pins_verified=len(refs),limitations=['Current query labels are known relevant and not exhaustive.','M7 changed inputs remain one carrier; Work2 explicit lineage mask does not certify hidden ancestry.','Native and separately callable service authority classes remain distinct.']))
files.append(review)
seal=save('seal-runtime-v1.json',dict(schema='Theory402RuntimeSeal-v1',status='SEALED-ADVISORY',files=files,files_count=len(files),total_bytes=sum(x['bytes']for x in files),max_file_bytes=max(x['bytes']for x in files),independent_review=review,all_exact_references_verified=len(refs),automatic_promotions=0,root_adoption_required=True))
save('advisory-v1.json',dict(schema='Theory402RuntimeAdvisory-v1',status='SEALED-ADVISORY',seal=seal,review=pin(D/'review-v1.json'),independent_review=review,contracts=pin(D/'candidate-service-contract-proposals-v1.json'),proposed_registry=pin(D/'proposed-service-registry-v1.json'),native_api_review=pin(D/'native-api-review-v2.json'),trajectory_evaluation=pin(D/'trajectory/evaluation-v2.json'),trajectory_publication_qualification=pin(D/'trajectory/publication-qualification-v2.json'),trajectory_model_card=pin(D/'trajectory/model-card-v2.json'),relevance=pin(D/'relevance/evaluation-v1.json'),literal_coverage=pin(D/'runtime-literal-coverage-v1.json'),effort=pin(D/'effort-v1.json'),manual_suggestions=pin(D/'manual-suggestions-v1.md'),automatic_promotions=0,root_adoption_required=True,public_admission_performed=False,new_discovery='Naive prefix-based historical family diversity suppresses a newer relevant Artin-Schreier result; current-field weighting retrieves all10 known relevant records in this frozen portfolio.'))
print('SEALED',len(files),'files',len(refs),'exact reference pins',sum(x['bytes']for x in files),'bytes')
