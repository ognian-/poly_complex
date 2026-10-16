from pathlib import Path
import importlib.util,json,gzip,hashlib,sys,copy,subprocess,time
R=Path(__file__).resolve().parents[3];D=Path(__file__).resolve().parent;U=R/'campaign-code/theory425/runtime';sys.path.insert(0,str(R/'apoly'))
import checked_source_service as core

def read(p):return json.loads((p if isinstance(p,Path)else R/p).read_text())
def pin(p):
 p=Path(p);b=p.read_bytes();return dict(path=str(p.relative_to(R)),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
def dump(p,v):p.write_text(json.dumps(v,indent=2,sort_keys=True)+'\n')
def checked(p):
 b=(R/p['path']).read_bytes();assert len(b)==p['bytes'] and hashlib.sha256(b).hexdigest()==p['sha256'];return b
registry=read(U/'proposed-service-registry-v1.json');old=json.loads(checked(registry['previous_registry']))
assert len(old['services'])==311 and len(registry['services'])==314 and registry['services'][:311]==old['services']
assert registry['root_adjudicated'] is False and registry['root_admission_pending'] is True
rows=registry['services'][-3:];cards={r['family']:r for r in rows}
for r in rows:
 assert r['native_composable'] is False and r['native_source_port'] is False and r['automatic_promotions']==0
 for p in [r['implementation'],*r['dependencies'],*r['evidence'],r['positive'],r['changed']]:checked(p)
# Fresh requests, without editing or importing author test fixtures.
z6=[[0,1]for _ in range(6)]
old6=dict(schema='Theory425C49OldLoopRequest-v1',receiver='actual-C49-old-six-loop-span-in-geometric98',left=[[-1,2]]+[[1,2]]*5,right=z6[:3]+[[1,1],[0,1],[0,1]])
m=json.loads(gzip.decompress((R/'campaign-code/theory424/integral-history/signed22-h3-matrices-v1.json.gz').read_bytes()));z=[0]*1206
for i,j,a in m['d4']['entries']:
 if j in {3,29,91}:z[i]+={3:7,29:-11,91:13}[j]*a
signed=dict(schema='Theory425Signed22CycleRequest-v1',receiver='original-signed22-PBW-Moore-d3-kernel',cycle=z)
octic=dict(schema='Theory425OcticTransportRequest-v1',receiver='actual-octic-selected-x2-form-two-sheet-cycle',rho='7/8',base_rho='3/4',k=2)
cases=[('fresh-old6-halfminusA0','c49-old-loops',old6,True),('fresh-signed-columns','signed22-filler',signed,True),('fresh-octic-seven-eighths','octic-transport',octic,True)]
x=copy.deepcopy(old6);x['left']=[[1,3]]+z6[1:];cases.append(('old6-third-denominator','c49-old-loops',x,False))
x=copy.deepcopy(old6);x['left'][0]=[0,2];cases.append(('old6-zero-noncanonical','c49-old-loops',x,False))
x=copy.deepcopy(old6);x['receiver']='actual-C49-geometric-basis-v2';cases.append(('old6-coarse-routing-tag','c49-old-loops',x,False))
x=copy.deepcopy(signed);x['cycle'][next(j for i,j,a in m['d3']['entries']if a)]+=1;cases.append(('signed-noncycle','signed22-filler',x,False))
x=copy.deepcopy(signed);x['cycle'][1]=10**64;cases.append(('signed-bound','signed22-filler',x,False))
x=copy.deepcopy(octic);x['k']=3;cases.append(('octic-numerator3','octic-transport',x,False))
x=copy.deepcopy(octic);x['rho']='-7/8';cases.append(('octic-negative-branch','octic-transport',x,False))
x=copy.deepcopy(octic);x['base_rho']='14/16';cases.append(('octic-unreduced','octic-transport',x,False))
outputs=[]
for label,family,params,ok in cases:
 req=dict(schema='Theory425CheckedServiceRequest-v1',service=family,parameters=params);request=D/(label+'-request.json');dump(request,req);before=request.read_bytes()
 result,code=core.execute(cards[family],req);assert request.read_bytes()==before
 assert (result['status']=='checked')==ok and code==(0 if ok else 2),(label,result)
 if ok:
  assert result['output']['canonical_parameters']==params and result['output']['native_composable'] is False and result['automatic_promotions']==0
  child=result['output']['result']
  if family=='c49-old-loops':assert child['integral_intersection']==-1 and not child['left_in_original_six_lattice'] and child['elliptic_pushforwards']==[[3,9],[0,6]]
  if family=='signed22-filler':
   f=child['filler'];assert len(f)==768 and all(type(v)is int for v in f)
   b=[0]*1206
   for i,j,a in m['d4']['entries']:b[i]+=a*f[j]
   assert b==z
 output=D/(label+'-output.json');dump(output,result);outputs.append(dict(label=label,checked=ok,request=pin(request),output=pin(output),core_dispatcher=True,candidate_admission_bypassed_for_review_only=True))
 print(label,result['status'],flush=True)
# Strict input is provided by the actual qualified entry point.
import checked_source_service_qualified as qualified
strict=[]
for label,raw in [('duplicate','{"schema":1,"schema":2}'),('nan','{"x":NaN}'),('infinity','{"x":Infinity}')]:
 try:qualified.strict_input(raw);raise AssertionError(label)
 except ValueError:strict.append(label)
# Independently verify all author CLI receipts and pins without replaying all expensive calls.
author=read(U/'public-service-checks-v1.json');assert len(author['rows'])==26
for row in author['rows']:
 req=checked(row['request']);response=json.loads(checked(row['response']));assert(response['status']=='CHECKED-INSTANCE')==row['expected_checked_instance'];assert row['caller_bytes_unchanged']
assert sum(r['expected_checked_instance']for r in author['rows'])==9
# Prefix and declared references checked once before execution and again after.
for r in rows:
 for p in [r['implementation'],*r['dependencies'],*r['evidence']]:checked(p)
dump(D/'independent-service-checks-v1.json',dict(schema='Theory425IndependentRuntimeServiceChecks-v1',status='PASS',outputs=outputs,strict_entry_controls=strict,author_calls_verified=26,author_positive=9,author_hostile=17,prefix_exact_rows=311,candidate_rows=314,registry=pin(U/'proposed-service-registry-v1.json'),new_public_admission_tested=False,automatic_promotions=0))
