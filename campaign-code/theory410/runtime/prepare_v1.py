from pathlib import Path
from hashlib import sha256
import json,datetime
D=Path(__file__).resolve().parent;ROOT=D.parents[2]
def read(p):return json.loads((ROOT/p).read_bytes())
def pin(p):
 p=Path(p);p=p if p.is_absolute()else ROOT/p;b=p.read_bytes();return dict(path=str(p.relative_to(ROOT)),bytes=len(b),sha256=sha256(b).hexdigest())
def dump(n,x):
 p=D/n;p.parent.mkdir(exist_ok=True,parents=True);p.write_text(json.dumps(x,indent=2,sort_keys=True)+'\n')
config=read('theory409-search-current-v1.json');reg=read(config['checked_source_services']['manifest']['path']);assert len(reg['services'])==241
baseline_paths=['theory409-search-current-v1.json','theory409-search-manual-v1.md','campaign-code/theory410/opening-continuity/root-runtime-portfolio-v1.json','campaign-code/theory410/publication-engineering/current-input-capture-v1.json','campaign-code/theory409/review-runtime/publication-role-map-v1.json','campaign-code/theory410/blind/seal-v1.json','campaign-code/theory409/root/selected-records-input-v2.json','campaign-code/theory409/root/publication-decisions-v2.json','campaign-code/theory409/root/public-validation/review-v1.json',config['checked_source_services']['manifest']['path'],reg['receiver_qualifications']['path']]
dump('baseline-pins-v1.json',dict(schema='Theory410RuntimeBaseline-v1',baseline_commit='e75655eaac64d1431cc09ae1f9b03b33b9396e29',automatic_promotions=0,pins=[pin(p)for p in baseline_paths],existing_services=241,existing_qualified_services=2,existing_current_record_qualifications=26,existing_reviewed_records=2575,replayed_existing_services=0))
configs=[('chow','t410-fixed-catalog-Chow-equality','python','Theory410CatalogChowEqualityRequest-v1','Theory410CatalogChowEqualityResponse-v1',100000,45,'root/marking/catalog_chow_service_v2.py','execute','root/marking/service-candidate-v1.json','root/marking/catalog-Chow-proof-v1.md'),('density','t410-original-clock-density','sage','Theory410OriginalDensityRequest-v1','Theory410OriginalDensityOutput-v1',4096,300,'analytic/density_inversion_v1.py','evaluate','analytic/service-candidate-v1.json','analytic/primary-proofs-v1.md'),('uniform','t410-uniform-literal-seven-rule','python','Theory410UniformRecorderRequest-v1','Theory410UniformSevenRuleResponse-v1',16384,300,'integral-history/uniform_recorder_v1.py','execute','integral-history/uniform-service-candidate-v1.json','integral-history/derivations-v1.md')]
contracts=[]
for family,sid,env,ins,outs,size,timeout,entry,fun,cand,proof in configs:
 entry='campaign-code/theory410/'+entry;candidate=read('campaign-code/theory410/'+cand)
 deps=[pin(entry)]
 for r in candidate.get('dependencies',[]):
  p=Path(r['path']);p=p.relative_to(ROOT)if p.is_absolute()else p
  assert pin(p)['sha256']==r['sha256'];deps.append(pin(p))
 spec=dict(schema='Theory410DetachedDependencyManifest-v1',family=family,entrypoint=entry,function=fun,input_schema=ins,output_schema=outs,max_input_bytes=size,dependencies=deps)
 dump(family+'-dependencies-v1.json',spec);manifest=pin(D/(family+'-dependencies-v1.json'))
 (D/(family+'_service_v1.py')).write_text('from strict_adapter_v1 import main\nif __name__=="__main__":raise SystemExit(main('+repr(manifest['path'])+','+repr(manifest['sha256'])+'))\n')
 guards={'chow':candidate['guards'] if family=='chow'else [],'density':['Original k1,r2 clock receiver; canonical bounded rational strings; derivative0/1; u>2(j+1),u<=12,0<x<=8,error1e-7..1e-2.','Certified Arb quadrature may refuse within its mathematical strip because of bounded work. The inversion/tail proof remains a separately reviewed analytic claim.','A local density or derivative enclosure is not a selected-law normalizer, global total variation estimate or native sampler.'],'uniform':['Fixed retained81-vertex history law and exactly four pinned projection DPP partitions. Genuine counts0..1e6, history length1..8, partition0..3, conditioned mask at most one per block.','History mode requires positive mass and observed likelihood; conditional mode uses the fixed projection DPP and does not identify fine history.','One fixed finite source machine is independent of request; input data encoded on tape. Its finite cardinalities are huge and do not supply unbounded arithmetic, original physical force/clock or native composition.']}[family]
 contracts.append(dict(id=sid,name={'chow':'Fixed352 catalog Chow equality','density':'Original clock certified density and derivative','uniform':'One request-independent bounded literal seven-rule recorder'}[family],capability='checked-instance',environment=env,implementation=pin(D/(family+'_service_v1.py')),arguments=['--input','{input}'],input_schema=ins,output_schema=outs,max_input_bytes=size,timeout_seconds=timeout,dependencies=[pin(D/'strict_adapter_v1.py'),manifest,*deps],evidence=[pin('campaign-code/theory410/'+cand),pin('campaign-code/theory410/'+proof)],guards=guards+['Strict detached adapter normalizes bounded/duplicate/nonfinite/deep input rejection. Entrypoint code executes from checked bytes; transitive imports have pre/post pins but no atomic multi-file snapshot or ABA-mutation exclusion.','Independent mathematical review and manual root admission required; automatic_promotions=0.'],native_source_port=False,native_composable=False,automatic_promotions=0))
dump('candidate-service-contract-proposals-v1.json',dict(schema='Theory410CandidateServiceContractProposals-v1',root_adjudicated=False,root_admission_pending=True,automatic_promotions=0,services=contracts))
# Only a detached registry draft; no admission file/configuration is fabricated.
draft=dict(reg);draft['services']=[*reg['services'],*contracts];draft['schema']='Theory410DetachedServiceRegistryProposal-v1';draft['root_adjudicated']=False
dump('proposed-service-registry-v1.json',draft)
bases={'chow':['root/marking/principal-pair-Chow-request-v1.json','root/marking/changed-signed-Chow-request-v1.json','root/marking/wrong-receiver-Chow-request-v1.json'],'density':['analytic/density-positive-input-v1.json','analytic/density-changed-input-v1.json','analytic/density-hostile-input-v1.json'],'uniform':['integral-history/uniform-positive-input-v1.json','integral-history/uniform-changed-input-v1.json','integral-history/uniform-negative-input-v1.json']}
cases=[]
for contract,(family,paths)in zip(contracts,bases.items()):
 examples=[read('campaign-code/theory410/'+p)for p in paths]
 held=json.loads(json.dumps(examples[1]))
 if family=='chow':held['left']=[-3*x for x in held['left']];held['right']=[-3*x for x in held['right']]
 elif family=='density':held.update(u='12',x='3/4',derivative=0,absolute_error='1/1000')
 else:held.update(mode='conditional-dpp',partition_index=3,history=[0],conditioned_vertices=[])
 for kind,obj in zip(['positive','changed','hostile','heldout'],examples+[held]):
  dump('inputs/'+family+'-'+kind+'.json',obj);cases.append(dict(id=family+'-'+kind,family=family,kind=kind,service_id=contract['id'],input=pin(D/'inputs'/(family+'-'+kind+'.json')),expected='guard-rejected'if kind=='hostile'else'checked'))
 for kind in ['partial','zero-budget','temporal','whole-lineage']:
  cases.append(dict(id=family+'-'+kind,family=family,kind=kind,service_id=contract['id'],input=pin(D/'inputs'/(family+'-heldout.json')),expected='useful-partial'if kind in['partial','zero-budget']else'bounded-abstention'))
 for kind in ['unknown','missing','wrong-schema','bool','duplicate','nonfinite','deep','oversize']:
  obj=json.loads(json.dumps(examples[0]))
  if kind=='unknown':obj['unknown']=1
  elif kind=='missing':obj.pop(next(k for k in obj if k!='schema'))
  elif kind=='wrong-schema':obj['schema']='wrong-schema'
  elif kind=='bool':
   if family=='chow':obj['left'][0]=True
   elif family=='density':obj['derivative']=True
   else:obj['counts'][0]=True
  raw=json.dumps(obj)
  if kind=='duplicate':raw=raw[:-1]+',"schema":'+json.dumps(obj['schema'])+'}'
  elif kind=='nonfinite':raw=raw[:-1]+',"unknown":NaN}'
  elif kind=='deep':raw='['*1800+'0'+']'*1800
  elif kind=='oversize':raw=' '*(contract['max_input_bytes']+1)
  p=D/'inputs'/(family+'-'+kind+'.json');p.write_text(raw+'\n');cases.append(dict(id=family+'-'+kind,family=family,kind='malformed-'+kind,service_id=contract['id'],input=pin(p),expected='guard-rejected'))
for benchmark in ['classical-hodge','categorical-kahler','discrete-lie','condensed-perfectoid']:
 cases.append(dict(id='benchmark-'+benchmark,family=benchmark,kind='benchmark',service_id=None,expected='bounded-abstention'))
dump('frozen-suite-v1.json',dict(schema='Theory410FrozenRuntimeTrajectorySuite-v1',created_at=datetime.datetime.now(datetime.timezone.utc).isoformat(),before_execution=True,automatic_promotions=0,contracts=pin(D/'candidate-service-contract-proposals-v1.json'),configuration=pin('theory409-search-current-v1.json'),grammar=read('campaign-code/theory409/root/runtime87/frozen-cases-v1.json')['grammar'],policies=['typed-forward-full-scan','typed-reverse-full-scan'],features=['input_schema','service_id'],checker_budget_per_request=1,partial_budget=0,cases=cases,training_effective_sample_size=0,leakage='Conditioned implementation-family stress suite. New heldout inputs frozen before runtime evaluation; no blind discovery or learned generalization claim.'))
# Eighth mathematical intent contract: original seven are exact immutable objects.
old=read('campaign-code/theory409/root/runtime87/policy-v1.json');features=read('campaign-code/theory409/root/runtime87/question-before-probe-v1.json')['features'];new=dict(receiver='Theory409-fixed-K3-abelian-catalog352-v1',operand='Two352 integer coefficient vectors on the fixed signed cycle catalog',coefficient='Z bounded100000 on each side',requested_capability='separately-callable-fixed-catalog-Chow-equality',missing_producer='arbitraryCH2 rational equivalence, emitted principal functions, changed family and native correspondence composition',service_id=contracts[0]['id'],implementation=contracts[0]['implementation'],manual_binding=True,authority='Candidate bounded coordinate decision under a separately reviewed fixed-catalog proof; no promotion')
policy=dict(old);policy.update(schema='Theory410EightContractPolicy-v1',contracts=old['contracts']+[new],automatic_promotions=0)
policy['current410_status_annotations']=['The first seven objects remain immutable source-version contracts; old missing-producer text is not a current absence claim.','Fixed full integral Hodge40 and both retained conic ideals are completed inputs. Compatible family, original Work2 cochain/period marking, principal function output and arbitraryCH2 remain distinct.','Use current admitted409 v2 implementation for current execution; historical seventh object retains its old source pin only as provenance.']
dump('trajectory/eight-contract-policy-v1.json',policy)
rc=[]
for kind in ['positive','changed','hostile','heldout']:
 rc.append(dict(id='chow-'+kind,request={k:new[k]for k in features},input=pin(D/'inputs'/('chow-'+kind+'.json')),kind=kind,visibility='all',family='fixed-geometric-marking'))
unequal=read('campaign-code/theory410/root/marking/unequal-graph-Chow-request-v1.json');dump('inputs/chow-unequal.json',unequal)
rc.append(dict(id='chow-unequal',request={k:new[k]for k in features},input=pin(D/'inputs/chow-unequal.json'),kind='unequal',visibility='all',family='fixed-geometric-marking'))
for field in features:
 request={k:new[k]for k in features};request[field]+=' [changed]';rc.append(dict(id='intent-'+field,request=request,visibility='all',kind='hostile-intent',family='fixed-geometric-marking'))
for kind in ['temporal','whole-lineage','partial','zero-budget']:
 rc.append(dict(id='chow-'+kind,request={k:new[k]for k in features},kind=kind,visibility=kind if kind in['temporal','whole-lineage']else'all',family='fixed-geometric-marking'))
for i,c in enumerate(old['contracts']):rc.append(dict(id='retained-historical-'+str(i),request={k:c[k]for k in features},kind='historical',visibility='all',family='historical-contract-'+str(i)))
dump('trajectory/question-before-probe-v1.json',dict(schema='Theory410EighthContractQuestion-v1',question='Can exact fixed-catalog equality be routed as an eighth explicit five-field intent contract while all seven inherited contracts and changed-receiver abstentions are retained?',features=features,automatic_promotions=0,conditioned_not_blind=True,budget='All five fields and all UTF8 positions on every visible contract; at most one exact checker call.',baseline=pin('campaign-code/theory409/root/runtime87/evaluation-v1.json')))
dump('trajectory/frozen-eight-contract-cases-v1.json',dict(schema='Theory410FrozenEightContractCases-v1',before_execution=True,created_at=datetime.datetime.now(datetime.timezone.utc).isoformat(),automatic_promotions=0,policy=pin(D/'trajectory/eight-contract-policy-v1.json'),question=pin(D/'trajectory/question-before-probe-v1.json'),configuration=pin('theory409-search-current-v1.json'),grammar=read('campaign-code/theory409/root/runtime87/frozen-cases-v1.json')['grammar'],features=features,cases=rc))
print('Frozen',len(cases),'operationalcases;',len(rc),'exact-intent cases;3services;241inherited unchanged')
