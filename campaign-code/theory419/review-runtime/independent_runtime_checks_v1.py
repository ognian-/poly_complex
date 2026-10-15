from pathlib import Path
import sys,json,copy,hashlib,gzip,subprocess,collections,time,tempfile
ROOT=Path(__file__).resolve().parents[3];D=Path(__file__).resolve().parent;R=ROOT/'campaign-code/theory419/runtime'
sys.path[:0]=[str(ROOT/'apoly'),str(R)]
import checked_source_service as core
import snapshot_adapter_v1 as adapter

def pin(p):
 p=Path(p);b=p.read_bytes();return dict(path=str(p.relative_to(ROOT)),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
def put(n,x):
 p=D/n;p.parent.mkdir(parents=True,exist_ok=True);p.write_text(json.dumps(x,indent=2,sort_keys=True)+'\n');return pin(p)
def checked(r):
 p=Path(r['path']);p=p if p.is_absolute() else ROOT/p;b=p.read_bytes();assert len(b)==r['bytes'] and hashlib.sha256(b).hexdigest()==r['sha256'],r['path'];return b
role=json.loads((R/'publication-role-map-v1.json').read_text());services=json.loads((R/'candidate-service-contract-proposals-v1.json').read_text())['services']
pins=[]
def walk(x):
 if isinstance(x,dict):
  if {'path','bytes','sha256'}<=set(x):checked(x);pins.append(x)
  for z in x.values():walk(z)
 elif isinstance(x,list):
  for z in x:walk(z)
walk(role);walk(services)
rows=[];outputs={}
for s in services:
 f=s['family'];q=json.loads(checked(s['changed']));h=copy.deepcopy(q)
 if f=='general-complex-mellin':q.update(a='5/4',offset_real='3/4',offset_imag='-1/4',u='7');h['a']=True
 elif f=='signed-cycle-fill':q['cycle']=[3*x for x in q['cycle']];h['cycle'][0]=True
 elif f=='quota-recorder':q.update(bits=[1,0,1],quota=[2,1],budget=100000,checkpoint=None);h['quota'][0]=True
 elif f=='original-cech-fv':q.update(genus=2,precision=2);h['precision']=True
 elif f=='cm11-kummer-boundary':q.update(modulus=8,orientation=-1);h['orientation']=True
 elif f=='ns-one-long':q.update(order=5,plus_phase=1,r_sign=-1);h['r_sign']=True
 for label,req,expected in [('independent-changed',q,'checked'),('hostile-type',h,'guard-rejected'),('hostile-receiver',dict(q,receiver='unprovided-receiver'),'guard-rejected')]:
  request=put('requests/'+f+'-'+label+'-v1.json',req);start=time.monotonic();out,code=core.execute(s,req);assert out['status']==expected,(f,label,out)
  response=put('responses/'+f+'-'+label+'-v1.json',out);rows.append(dict(family=f,label=label,request=request,response=response,status=out['status'],exit_code=code,elapsed_wall_seconds=round(time.monotonic()-start,3),passed=True))
  if label=='independent-changed':outputs[f]=out['output']
 print(f,'PASS',flush=True)
# Raw duplicate JSON control reaches the actual wrapper rather than canonicalizing via core.
s=services[0];raw=(D/'requests/duplicate-raw-v1.json');q=json.loads(checked(s['positive']));raw.write_text(json.dumps(q)[:-1]+',"a":"2"}')
cmd=['bash','campaign-code/theory361/run-python.sh',s['implementation']['path'],'--input',str(raw)]
r=subprocess.run(cmd,cwd=ROOT,text=True,capture_output=True,timeout=60);o=json.loads(r.stdout);assert r.returncode==2 and o['status']=='GUARD_REJECTED' and 'duplicate' in o['reason'];put('responses/duplicate-raw-v1.json',o)
# Independent exact finite output conditions, not an analytic/geometric theorem audit.
z=outputs['original-cech-fv'];n=len(z['F']);mod=z['modulus'];F=z['F'];V=z['V'];g=z['genus'];J=[[int(j==i+g)-int(i==j+g)for j in range(n)]for i in range(n)]
def mm(A,B):return [[sum(a*b for a,b in zip(row,col))%mod for col in zip(*B)]for row in A]
def trans(A):return list(map(list,zip(*A)))
assert mm(F,V)==mm(V,F)==[[3*int(i==j)%mod for j in range(n)]for i in range(n)]
assert mm(mm(trans(F),J),F)==[[3*x%mod for x in row]for row in J]
assert outputs['signed-cycle-fill']['exact_boundary_equals_cycle'] is True
z=outputs['ns-one-long'];assert z['r_sign']==-1 and z['phases']==[0,1] and all(v=='infinity' or v>=5 for v in z['residual_orders'].values()) and not z['constant_field']['complex_embedding_selected']
assert all(v['native_composable'] is False and v['automatic_promotions']==0 for v in outputs.values())
# Byte-copy semantics on reviewer-owned fixture only; no runtime/math/mirror mutation.
fixture=D/'fixture';fixture.mkdir(exist_ok=True);src=fixture/'producer.py';rel=str(src.relative_to(ROOT))
source='from pathlib import Path\ndef make(req):\n return dict(schema="FixtureOutput-v1", status="PASS", label="A", automatic_promotions=0)\n';src.write_text(source)
spec=dict(family='review-fixture',dependencies=[dict(pin(src),snapshot_path='producer.py')],entrypoint='producer.py',function='make',input_schema='FixtureRequest-v1',fields=['schema','receiver'],receiver='fixture-only',call_style='dict',producer_schema='FixtureOutput-v1',accepted_statuses=['PASS'])
req=dict(schema='FixtureRequest-v1',receiver='fixture-only');fixture_results={}
with tempfile.TemporaryDirectory(dir=fixture) as tmp:
 repo,selected=adapter.snapshot(spec,tmp);src.write_text(source.replace('label="A"','label="B"'));out=adapter.invoke(spec,req,repo);assert out['label']=='A';fixture_results['copied_A_executes_after_original_B']=True
 try:adapter.checked(spec['dependencies'][0])
 except ValueError:fixture_results['persistent_postcopy_B_rejected']=True
 else:raise AssertionError('persistent B accepted')
 src.write_text(source);adapter.checked(spec['dependencies'][0]);fixture_results['restored_A_accepted_no_permanent_ABA_history']=True
for mode in ['escape','collision']:
 bad=copy.deepcopy(spec)
 if mode=='escape':bad['dependencies'][0]['snapshot_path']='../../escape.py'
 else:bad['dependencies'].append(copy.deepcopy(bad['dependencies'][0]))
 with tempfile.TemporaryDirectory(dir=fixture) as tmp:
  try:adapter.snapshot(bad,tmp)
  except ValueError:fixture_results[mode+'_rejected']=True
  else:raise AssertionError(mode+' accepted')
# Check actual run pre/post guard with a mutating producer in reviewer-owned files.
mut=fixture/'mutating.py';mrel=str(mut.relative_to(ROOT));mcode='from pathlib import Path\ndef make(req):\n p=Path('+repr(str(mut))+')\n a=p.read_bytes()\n p.write_bytes(a+b"# B\\n")\n if req["restore"]: p.write_bytes(a)\n return dict(schema="FixtureOutput-v1", status="PASS", automatic_promotions=0)\n';mut.write_text(mcode)
ms=copy.deepcopy(spec);ms.update(dependencies=[dict(pin(mut),snapshot_path='mutating.py')],entrypoint='mutating.py',fields=['schema','receiver','restore'],max_input_bytes=4096,max_output_bytes=4096)
mp=fixture/'manifest.json';mp.write_text(json.dumps(ms));ip=fixture/'input.json';msha=hashlib.sha256(mp.read_bytes()).hexdigest()
try:
 ip.write_text(json.dumps(dict(req,restore=False)))
 try:adapter.run(str(mp.relative_to(ROOT)),msha,str(ip))
 except ValueError as e:assert 'dependency pin changed' in str(e);fixture_results['run_actual_post_guard_rejects_persistent_mutation']=True
 else:raise AssertionError('run accepted persistent mutation')
finally:mut.write_text(mcode)
ip.write_text(json.dumps(dict(req,restore=True)));adapter.run(str(mp.relative_to(ROOT)),msha,str(ip));fixture_results['run_actual_restored_A_accepted']=True
mp.write_text(json.dumps(dict(ms,receiver='changed')))
try:adapter.run(str(mp.relative_to(ROOT)),msha,str(ip))
except ValueError as e:assert 'manifest changed' in str(e);fixture_results['run_manifest_change_rejected']=True
else:raise AssertionError('changed manifest accepted')
mp.write_text(json.dumps(ms))
# Recompute trajectory counts and exact response-pin linkage from canonical evidence.
protocol=json.loads((R/'trajectory/prospective-protocol-v1.json').read_text());ev=json.loads((R/'trajectory/evaluation-v1.json').read_text());ts=json.loads(gzip.decompress(checked(ev['canonical'])))['trajectories'];walk(ev);walk(protocol)
assert len(protocol['cases'])==24 and len(ts)==48
cases={c['id']:c for c in protocol['cases']};policies={};calls=0
for t in ts:
 c=cases[t['case_id']];assert t['initial_state']==c['request'] and len(t['steps'])<=c['checker_budget'] and t['automatic_promotions']==0
 assert t['bounded_by']['configuration']==protocol['configuration'] and t['bounded_by']['contract_manifest']==protocol['services']
 stats=policies.setdefault(t['policy'],dict(terminals=collections.Counter(),calls=0,cases=set()));stats['cases'].add(t['case_id']);stats['terminals'][t['terminal']]+=1
 for step in t['steps']:
  out=json.loads(checked(step['response']));assert out['supplied_input_sha256']==hashlib.sha256(core.canonical(step['request'])).hexdigest();assert out['service']==step['action'];assert step['checker_calls']==1;calls+=1;stats['calls']+=1
  contract=next(s for s in services if s['id']==step['action']);assert hashlib.sha256(core.canonical(contract)).hexdigest()==step['service_contract_sha256']
 if c['mode']!='current':assert not t['steps'] and t['terminal']=='bounded-no-path'
for p,s in policies.items():
 assert len(s['cases'])==24 and s['calls']==16 and dict(s['terminals'])==ev['policy_results'][p]['terminal_classes']
assert calls==32 and ev['effective_sample_size']==ev['training_effective_sample_size']==0 and not ev['learned_gain_claim']
config=json.loads((R/'search-current-snapshot-v1.json').read_text());old=json.loads(checked(config['checked_source_services']['manifest']));proposed=json.loads((R/'proposed-service-registry-v1.json').read_text());assert len(old['services'])==283 and len(proposed['services'])==289 and proposed['services'][:283]==old['services'] and proposed['services'][283:]==services
native=json.loads((R/'native-api-review-v1.json').read_text());assert native['rules']==[] and native['interfaces']==[] and native['current_entrypoint_rule_union']==436 and native['current_entrypoint_interface_union']==443
result=dict(schema='Theory419IndependentRuntimeChecks-v1',status='PASS',automatic_promotions=0,role_map=pin(R/'publication-role-map-v1.json'),contract_manifest=pin(R/'candidate-service-contract-proposals-v1.json'),pin_checks=len(pins),service_cases=rows,raw_duplicate_guard=True,exact_output_checks=['Frobenius cup adjunction and FV=VF=3 modulo9','signed filler advertised exact boundary result; independent mathematical matrix proof belongs to math review','negative NS sign and all seven formal residual orders >=5'],dependency_fixture=fixture_results,dependency_scope=dict(selected_bytes_only=True,atomic_repository_snapshot=False,external_package_hermeticity=False,permanent_ABA_detection=False),trajectory=dict(cases=24,traces=48,actual_checker_calls=32,checker_budget_per_case=2,training_effective_sample_size=0,holdout_scope='Contract visibility only; producer-conditioned cases, no independent generalization',policies={p:dict(terminals=dict(s['terminals']),calls=s['calls'])for p,s in policies.items()}),registry=dict(inherited_prefix=283,new_candidates=6,total_proposed=289,root_admission_performed=False),native=dict(rules=436,interfaces=443,new_ports=0,actual_frontends=['apoly/current_atlas_search_417.py','apoly/policy_bound_search_417.py']),original_math_files_mutated=False,mirror_read_only=True)
put('independent-runtime-checks-v1.json',result);print('PASS independent runtime',len(rows),'service cases',calls,'trajectory calls',flush=True)
