from pathlib import Path
from hashlib import sha256
import json,copy,subprocess
D=Path(__file__).resolve().parent;R=D.parents[2]
def pin(p):
 p=Path(p);p=p if p.is_absolute()else R/p;b=p.read_bytes();return dict(path=str(p.relative_to(R)),bytes=len(b),sha256=sha256(b).hexdigest())
def read(p):return json.loads((R/p).read_bytes())
def dump(n,x):
 p=D/n;p.parent.mkdir(parents=True,exist_ok=True);p.write_text(json.dumps(x,indent=2,sort_keys=True)+'\n');return pin(p)
# Freeze every explicitly declared local operand recursively. Never follow source URLs or hidden prose dependencies.
def closure(paths):
 done={};todo=list(paths)
 def refs(x):
  if type(x)is dict:
   if {'path','sha256','bytes'}<=x.keys()and type(x['path'])is str and (R/x['path']).is_file()and (R/x['path']).resolve().is_relative_to(R):
    actual=pin(x['path']);assert all(actual[k]==x[k]for k in ['bytes','sha256']),x['path'];yield actual['path']
   for v in x.values():yield from refs(v)
  elif type(x)is list:
   for v in x:yield from refs(v)
 while todo:
  p=todo.pop()
  if p in done:continue
  done[p]=pin(p)
  if p.endswith('.json'):todo.extend(refs(read(p)))
 return list(done.values())
cfg=read('theory413-search-current-v1.json');specs=[]
for fn in ['root/marking/service-candidates-v1.json','geometry/service-candidates-v1.json']:
 candidate='campaign-code/theory414/'+fn
 for s in read(candidate)['services']:
  family=s['family'];specs.append(dict(family=family,id=s['id'],name=s['name'],entrypoint=s['implementation']['path'],function=s['function'],environment=s['environment'],input_schema=s['input_schema'],output_schema=s['output_schema'],max_input_bytes=s['max_input_bytes'],max_scalar_text=128,timeout_seconds=s['timeout_seconds'],positive=s['positive_example']['path'],changed=s['changed_example']['path'],hostile=s['hostile_example']['path'],candidate=candidate,proof=s['dependencies'][0]['path'],extra_deps=[d['path']for d in s['dependencies']],guards=s.get('guards',[s.get('authority_boundary','Actual fixed receiver only')])) )
ana='campaign-code/theory414/analytic/service-candidates-v1.json'
for s,fam,out,lim,extra in zip(read(ana)['services'],['entropy','elliptic','normalizer'],['Theory414GEMEntropyOutput-v1','Theory414EplusPolynomialReductionOutput-v1','Theory414AdaptiveNormalizerOutput-v1'],[4096,8192,4096],[['campaign-code/theory413/analytic/primary-proofs-v1.md','campaign-code/theory365/review/math/frozen-reviewed-proofs-v1/tv-sampling-channel-proof-v1.md'],['campaign-code/theory413/analytic/primary-proofs-v1.md','campaign-code/theory412/analytic/primary-proofs-v1.md','campaign-code/theory411/analytic/elliptic-period-basis-proof-v1.md','campaign-code/theory412/analytic/eplus-betti-output-v1.json','campaign-code/theory411/analytic/elliptic-betti-output-v1.json','campaign-code/theory411/analytic/elliptic-gluing-output-v1.json'],['campaign-code/theory412/analytic/regularized_normalizer_v1.py','campaign-code/theory413/analytic/primary-proofs-v1.md']]):
 specs.append(dict(family=fam,id='t414-'+s['id'],name=s['id'],entrypoint=s['entrypoint']['path'],function='evaluate',environment='sage',input_schema=s['request_schema'],output_schema=out,max_input_bytes=lim,max_scalar_text=128,timeout_seconds=300,positive=s['valid_request']['path'],changed=s['changed_valid_request']['path'],hostile=s['hostile_request']['path'],candidate=ana,proof=s['proof']['path'],extra_deps=extra+['campaign-code/theory361/run-python.sh'],guards=[s['bounds'],'Original receiver and proof boundary retained; no native composition or generalized period/clock identification.']))
integ='campaign-code/theory414/integral-history/candidate-service-proposals-v1.json'
for s,fam in zip(read(integ)['services'],['multiplication','fairbit']):
 specs.append(dict(family=fam,id='t414-'+('multiplication-recorder'if fam=='multiplication'else'retained-coupling-sampler'),name=s['service_id'],entrypoint=s['entrypoint']['path'],function='execute',environment='python',input_schema=s['request_schema'],output_schema=s['response_schema'],max_input_bytes=s['bounds']['input_bytes'],max_scalar_text=65536 if fam=='fairbit'else 128,timeout_seconds=90,positive=s['positive_and_changed_requests'][0]['path'],changed=s['positive_and_changed_requests'][1]['path'],hostile=s['hostile_requests'][0]['path'],bounded_partial=s['bounded_partial_request']['path'],candidate=integ,proof=s['proof']['path'],extra_deps=[d['path']for d in s['dependencies']['pinned_data']],guards=[s['bounds'],'Finite checked prefix/budget has no implicit infinite random input, physical clock or native realization.']))
services=[];malformed=[]
for s in specs:
 deps=closure(list(dict.fromkeys([s['entrypoint'],s['proof'],*s['extra_deps']])))
 manifest={k:s[k]for k in ['family','entrypoint','function','input_schema','output_schema','max_input_bytes','max_scalar_text']};manifest['dependencies']=deps
 mp=dump(s['family']+'-dependencies-v1.json',manifest);wrapper=D/(s['family'].replace('-','_')+'_service_v1.py');wrapper.write_text('from strict_adapter_v1 import main\nif __name__ == "__main__":\n    raise SystemExit(main('+repr(mp['path'])+','+repr(mp['sha256'])+'))\n')
 row={k:s[k]for k in ['family','id','name','entrypoint','function','environment','input_schema','output_schema','max_input_bytes','timeout_seconds','guards']}
 row.update(implementation=pin(wrapper),dependency_manifest=mp,dependencies=[pin(D/'strict_adapter_v1.py'),mp]+deps,evidence=[pin(s['candidate']),pin(s['proof'])],arguments=['--input','{input}'],capability='checked-instance',native_source_port=False,native_composable=False,automatic_promotions=0,authority='Candidate detached checked instance pending independent review and root admission')
 row['guards']+=['Strict duplicate/nonfinite/depth/type/size guards; verified entrypoint bytes and all declared proof/data operands checked before and after execution. No atomic multi-file snapshot or ABA-history guarantee.','No automatic promotion. Native continuation remains a missing typed producer.']
 for k in ['positive','changed','hostile','bounded_partial']:
  if k in s:row[k]=pin(s[k])
 services.append(row);base=read(s['positive'])
 raws={'duplicate':json.dumps(base)[:-1]+',"schema":"'+s['input_schema']+'"}','nonfinite':'{"schema":"'+s['input_schema']+'","x":NaN}','extra':json.dumps(dict(base,unexpected=True)),'oversize':' '*s['max_input_bytes']+'{}','deep':'['*20+'0'+']'*20,'changed-sort':json.dumps(dict(base,schema='NativeSignedM7ConstructionAST-v1'))}
 for kind,raw in raws.items():
  p=D/'requests'/(s['family']+'-'+kind+'-v1.json');p.write_text(raw+'\n');malformed.append(dict(id=s['family']+'-'+kind,family=s['family'],input=pin(p)))
contracts=dump('candidate-service-contract-proposals-v1.json',dict(schema='Theory414CandidateServiceContractProposals-v1',services=services,root_adjudicated=False,automatic_promotions=0))
reg=copy.deepcopy(read(cfg['checked_source_services']['manifest']['path']));assert len(reg['services'])==255
reg['services']+=services;reg.update(root_adjudicated=False,candidate_registry=True,automatic_promotions=0,inherited_services=255,new_services=8,previous_registry=cfg['checked_source_services']['manifest'],root_admission_pending=True);dump('proposed-service-registry-v1.json',reg)
cases=[]
for s in services:
 for kind in ['positive','changed','hostile','partial','temporal','whole-lineage','zero-budget']:
  visible=[]if kind=='temporal'else[i for i,x in enumerate(services)if kind!='whole-lineage'or x['family']!=s['family']];budget=0 if kind in ['zero-budget','temporal','whole-lineage']else 1
  state=dict(source_interface=s['input_schema'],target_interface={'detached':s['output_schema'],'native_continuation':'missing-required'}if kind=='partial'else s['output_schema'],visible_contracts=visible,checker_budget=budget,retained_guards=s['guards'],residual_ast=dict(kind='native-continuation-missing'if kind=='partial'else'unchecked-request',text='Actual native continuation remains missing.'if kind=='partial'else'Literal detached request has not yet been run.'))
  cases.append(dict(id=s['family']+'-'+kind,family=s['family'],kind=kind,service_id=s['id'],input_schema=s['input_schema'],input=s['changed'if kind=='partial'else kind if kind in ['positive','changed','hostile']else'positive'],state_before=state))
for b in ['hodge','categorical-kahler','discrete-lie','condensed-perfectoid']:
 cases.append(dict(id='benchmark-'+b,family=b,kind='benchmark-sentinel',service_id=None,input_schema='OriginalNativeBenchmarkProducerMissing',input=None,state_before=dict(source_interface='OriginalNativeBenchmarkProducerMissing',target_interface='original-'+b+'-native-construction',visible_contracts=list(range(len(services))),checker_budget=0,retained_guards=['Original native benchmark producer missing from this service slice'],residual_ast=dict(kind='missing-original-producer',text='Eight detached services do not implement an original benchmark-native adapter.'))))
base=dict(schema='Theory414RuntimeBaseline-v1',automatic_promotions=0,frozen_commit=subprocess.check_output(['git','rev-parse','HEAD'],cwd=R,text=True).strip(),configuration=pin('theory413-search-current-v1.json'),manual=pin('theory413-search-manual-v1.md'),role=pin('campaign-code/theory414/root/opening/root-runtime-portfolio-v1.json'),atlas=cfg['current_written_atlas'],grammar=cfg['current_written_grammar'],coordinates=cfg['current_written_coordinates'],inherited_registry=cfg['checked_source_services']['manifest']);dump('baseline-pins-v1.json',base)
dump('frozen-suite-v1.json',dict(schema='Theory414FrozenRuntimeSuite-v1',before_execution=True,automatic_promotions=0,contracts=contracts,cases=cases,malformed_cases=malformed,policies=['typed-forward-full-scan','typed-reverse-full-scan'],configuration=base['configuration'],grammar=base['grammar'],state_semantics='Typed source,target,visibility,budget and residual frozen before policy execution.',leakage='Conditioned exact schema/ID selection; no fit or outcome features. Operational masks are bounded abstentions, not unseen research generalization.'))
print('Prepared',len(services),'services',len(cases),'states',len(malformed),'malformed',[len(s['dependencies'])for s in services])
