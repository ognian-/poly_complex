from support_v1 import *
import tempfile,shutil,copy
rows=read('candidate-service-contract-proposals-v1.json')['services'];families=read('frozen-runtime-suite-v1.json')['families'];checks=[]
for family,row in zip(families,rows):
 q=json.loads(core.read_pin(row['positive_example']))
 if family=='machine':q['partition'][0][0]=q['partition'][0][1]
 elif family=='tensor':q['source_marking']='rho18-geometric-positive-marking'
 else:q['receiver']='WrongReceiver'
 raw=core.canonical(q);inp=rawsave('service-inputs/'+family+'-wrong-receiver-audit.json',raw);out,code=core.execute(row,qualified.strict_input(raw));need(out['status']=='guard-rejected','wrong receiver '+family);checks.append(dict(family=family,case='wrong-receiver-or-partition',input=inp,result=out,passed=True))
oldroot=core.ROOT;mutations=[]
try:
 with tempfile.TemporaryDirectory(prefix='theory405-service-closure-copy-')as td:
  copied=Path(td)
  for family,row in zip(families,rows):
   closure={p['path']:p for p in[row['implementation'],*row['dependencies'],*row['evidence']]}
   for p in closure.values():
    dest=copied/p['path'];dest.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(R/p['path'],dest)
   core.ROOT=copied
   for p in closure.values():core.read_pin(p)
   for p in closure.values():
    dest=copied/p['path'];raw=dest.read_bytes();dest.write_bytes(raw+b' ')
    try:core.read_pin(p);raise AssertionError('mutation accepted')
    except ValueError as e:mutations.append(dict(family=family,path=p['path'],changed_dependency_rejected=True,reason=str(e)))
    finally:dest.write_bytes(raw)
   for p in closure.values():core.read_pin(p)
finally:core.ROOT=oldroot
s=loadmodule('campaign-code/theory405/review-runtime/runtime-frontier/snapshot_router_v1.py','routerextra');policy=read('runtime-frontier/router-policy-v1.json');allrows=read('runtime-frontier/current-qualified-rows-v1.json.gz');q=read('runtime-frontier/router-positive-v1.json');hostiles=[]
for receiver in ['Original84 marked Work2 physical cable','rho18 rank40 geometric marking','rho20 rank84 special fibre marking','Theory396 original Pham marking interpreted as geometric coordinates']:
 d=dict(q,receiver=receiver);out=s.route_request(allrows,policy,d);need(out['status']=='bounded-no-route','wrong marking accepted');hostiles.append(dict(receiver=receiver,result=out,passed=True))
save('additional-runtime-audit-v1.json',dict(schema='Theory405AdditionalRuntimeAudit-v1',status='PASS',automatic_promotions=0,wrong_receiver_cases=checks,copied_dependency_mutations=mutations,live_dependency_mutations=0,restorations_verified=True,rank_marking_route_hostiles=hostiles,scope='Each declared implementation/runtime/evidence file is changed only in a temporary copied closure, then the public pin verifier rejects it. This tests strict dependency binding, not adversarial process sandboxing or Python standard-library integrity.'))
print('PASS5wrongreceivers',len(mutations),'copied dependency cases,4rank/marking hostiles')
