"""Build strict detached candidate contracts from seven current producer packets."""
from pathlib import Path
from hashlib import sha256
import json,copy
D=Path(__file__).resolve().parent;ROOT=D.parents[2]
def pin(p):
    p=Path(p);p=p if p.is_absolute() else ROOT/p;b=p.read_bytes()
    return dict(path=str(p.relative_to(ROOT)),bytes=len(b),sha256=sha256(b).hexdigest())
def read(p):return json.loads((ROOT/p).read_bytes())
def put(name,x):
    p=D/name;p.parent.mkdir(parents=True,exist_ok=True);p.write_text(json.dumps(x,sort_keys=True,indent=2)+'\n');return pin(p)
def closure(paths):
    done={};todo=list(paths)
    def refs(x):
        if type(x)is dict:
            if {'path','bytes','sha256'}<=x.keys() and type(x['path'])is str:
                p=ROOT/x['path']
                if p.is_file() and p.resolve().is_relative_to(ROOT):
                    actual=pin(p);assert all(actual[k]==x[k] for k in ['bytes','sha256']),x['path'];yield actual['path']
            for v in x.values():yield from refs(v)
        elif type(x)is list:
            for v in x:yield from refs(v)
    while todo:
        p=todo.pop()
        if p in done:continue
        done[p]=pin(p)
        if p.endswith('.json'):todo.extend(refs(read(p)))
    return [done[k] for k in sorted(done)]
specs=[]
root='campaign-code/theory415/root/marking/service-candidates-v1.json'
for s in read(root)['services']:
    specs.append(dict(family=s['family'],id=s['id'],name=s['name'],entrypoint=s['implementation']['path'],function=s['function'],environment=s['environment'],input_schema=s['input_schema'],output_schema=s['output_schema'],max_input_bytes=s['max_input_bytes'],max_scalar_text=128,timeout_seconds=s['timeout_seconds'],positive=s['positive_example']['path'],changed=s['changed_example']['path'],hostile=s['hostile_example']['path'],candidate=root,proof=s['dependencies'][1]['path'],extra_deps=[p['path'] for p in s['dependencies']],guards=s['guards']))
ana='campaign-code/theory415/analytic/service-candidates-v1.json'
for s,family,fun,out,limit,deps in zip(read(ana)['services'],['classical-order','selected-entropy','branch-poles'],['bounds','evaluate','evaluate'],['Theory415ClassicalOrderIntervalOutput-v1','Theory415SelectedGEMEntropyOutput-v1','Theory415EplusBranchPoleOutput-v1'],[4096,4096,8192],[['campaign-code/theory412/analytic/allscale_coupling_v1.py','campaign-code/theory414/analytic/primary-proofs-v1.md'],['campaign-code/theory414/analytic/gem_entropy_modulus_v1.py','campaign-code/theory414/analytic/primary-proofs-v1.md','campaign-code/theory365/review/math/frozen-reviewed-proofs-v1/tv-sampling-channel-proof-v1.md'],['campaign-code/theory414/analytic/primary-proofs-v1.md','campaign-code/theory411/analytic/elliptic-period-basis-proof-v1.md','campaign-code/theory411/analytic/elliptic-gluing-output-v1.json']]):
    specs.append(dict(family=family,id='t415-'+s['id'],name=s['id'],entrypoint=s['entrypoint']['path'],function=fun,environment='sage',input_schema=s['request_schema'],output_schema=out,max_input_bytes=limit,max_scalar_text=128,timeout_seconds=120,positive=s['valid_request']['path'],changed=s['changed_valid_request']['path'],hostile=s['hostile_request']['path'],candidate=ana,proof=s['proof']['path'],extra_deps=deps+['campaign-code/theory361/run-python.sh'],guards=[s['bounds'],'Exact local classical/continuous/geometric receiver; no undeclared quantum, marking or native comparison.']))
integ='campaign-code/theory415/integral-history/candidate-service-proposals-v1.json'
for s,family in zip(read(integ)['services'],['binary-multiplication','gem-interval']):
    # GEM's first hostile is duplicate JSON; choose its separate unknown-field
    # guard so backend JSON normalization cannot erase the intended hostile.
    hostile=s['hostile_requests'][0 if family=='binary-multiplication' else 1]['path']
    specs.append(dict(family=family,id=s['service_id'].replace('theory415-','t415-'),name=s['service_id'],entrypoint=s['entrypoint']['path'],function='execute',environment='python',input_schema=s['request_schema'],output_schema=s['response_schema'],max_input_bytes=s['bounds']['input_bytes'],max_scalar_text=128,timeout_seconds=90,positive=s['positive_and_changed_requests'][1 if family=='binary-multiplication' else 0]['path'],changed=s['positive_and_changed_requests'][-1]['path'],hostile=hostile,bounded_partial=s['bounded_partial_request']['path'],candidate=integ,proof=s['proof']['path'],extra_deps=[p['path'] for p in s['dependencies']['pinned_data']],guards=[s['bounds'],s['partial_semantics'],'Finite raw prefix has no implicit random distribution or physical clock.']))
assert len(specs)==7
services=[];malformed=[]
for s in specs:
    dependencies=closure(list(dict.fromkeys([s['entrypoint'],s['proof'],*s['extra_deps']])))
    manifest={k:s[k] for k in ['family','entrypoint','function','input_schema','output_schema','max_input_bytes','max_scalar_text']};manifest['dependencies']=dependencies
    m=put(s['family']+'-dependencies-v1.json',manifest)
    wrapper=D/(s['family'].replace('-','_')+'_service_v1.py')
    wrapper.write_text('from strict_adapter_v1 import main\nif __name__ == "__main__":\n    raise SystemExit(main('+repr(m['path'])+','+repr(m['sha256'])+'))\n')
    row={k:s[k] for k in ['family','id','name','entrypoint','function','environment','input_schema','output_schema','max_input_bytes','timeout_seconds','guards']}
    row.update(implementation=pin(wrapper),dependency_manifest=m,dependencies=[pin(D/'strict_adapter_v1.py'),m]+dependencies,evidence=[pin(s['candidate']),pin(s['proof'])],arguments=['--input','{input}'],capability='checked-instance',native_source_port=False,native_composable=False,automatic_promotions=0,authority='Detached checked instance candidate, pending fresh independent runtime review and root admission')
    for kind in ['positive','changed','hostile','bounded_partial']:
        if kind in s:row[kind]=pin(s[kind])
    # New changed valid inputs for runtime evaluation, not producer examples.
    z=read(s['changed'])
    if s['family'] in ['principal','catalog-principal']:z['divisor_coefficients']=[-2*c for c in z['divisor_coefficients']]
    elif s['family']=='classical-order':z['time']='7/8'
    elif s['family']=='selected-entropy':z.update(u='2',a='1',n=240)
    elif s['family']=='branch-poles':z.update(numerator=['2','-4','0','0','0','1'],pole_order=1)
    elif s['family']=='binary-multiplication':z.update(left=19,right=23,recorder_step_budget=20000000)
    else:z['precision_bits']=max(1,z['precision_bits']-1)
    row['runtime_changed']=put('requests/'+s['family']+'-fresh-changed-v1.json',z)
    services.append(row);z=read(s['positive'])
    raws={'duplicate':json.dumps(z)[:-1]+',"schema":"'+s['input_schema']+'"}','nonfinite':'{"schema":"'+s['input_schema']+'","x":NaN}','extra':json.dumps(dict(z,unannounced=True)),'oversize':' '*s['max_input_bytes']+'{}','deep':'['*20+'0'+']'*20,'wrong-schema':json.dumps(dict(z,schema='UnverifiedNativeOutput415'))}
    for kind,raw in raws.items():
        p=D/'requests'/(s['family']+'-'+kind+'-v1.json');p.write_text(raw+'\n');malformed.append(dict(id=s['family']+'-'+kind,family=s['family'],input=pin(p)))
contracts=put('candidate-service-contract-proposals-v1.json',dict(schema='Theory415CandidateServiceContractProposals-v1',services=services,automatic_promotions=0,root_adjudicated=False))
cfg=read(str((D/'search-current-snapshot-v1.json').relative_to(ROOT)));old=read(cfg['checked_source_services']['manifest']['path'])
assert len(old['services'])==263
reg=copy.deepcopy(old);reg['services']+=services
reg.update(root_adjudicated=False,candidate_registry=True,automatic_promotions=0,inherited_services=263,new_services=7,previous_registry=cfg['checked_source_services']['manifest'],root_admission_pending=True)
put('proposed-service-registry-v1.json',reg)
put('detached-suite-v1.json',dict(schema='Theory415DetachedRuntimeSuite-v1',before_execution=True,contracts=contracts,malformed_cases=malformed,automatic_promotions=0))
print('Prepared7 detached services,42 malformed controls,263-row exact prefix')
