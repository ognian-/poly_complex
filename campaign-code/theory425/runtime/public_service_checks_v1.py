"""Actual CLI calls and caller-input checks; no mathematical promotion."""
from common_v1 import *
import subprocess,copy,importlib.util,sys
P=D/'published_candidates_v1.py';sp=importlib.util.spec_from_file_location('wrapper',P);w=importlib.util.module_from_spec(sp);sp.loader.exec_module(w)
requests=D/'public-requests';outputs=D/'public-responses';requests.mkdir(exist_ok=True);outputs.mkdir(exist_ok=True)
zero=[[0,1]for _ in range(6)]
old=dict(schema='Theory425C49OldLoopRequest-v1',receiver='actual-C49-old-six-loop-span-in-geometric98',left=[[1,2]]*6,right=[[1,1]]+zero[1:])
mat=read('campaign-code/theory424/integral-history/signed22-h3-matrices-v1.json.gz')
z=[0]*1206
for i,j,a in mat['d4']['entries']:
 if j==7:z[i]+=2*a
 if j==31:z[i]-=3*a
signed=dict(schema='Theory425Signed22CycleRequest-v1',receiver='original-signed22-PBW-Moore-d3-kernel',cycle=z)
octic=dict(schema='Theory425OcticTransportRequest-v1',receiver='actual-octic-selected-x2-form-two-sheet-cycle',rho='1',base_rho='1/2',k=1)
cases=[]
def add(name,s,p,ok,raw=None):cases.append((name,s,p,ok,raw))
add('old6-saturated','c49-old-loops',old,True)
x=copy.deepcopy(old);x['left']=[[1,1],[-1,1]]+zero[2:];x['right']=zero[:3]+[[1,1],[-1,1],[0,1]];add('old6-prym','c49-old-loops',x,True)
x=copy.deepcopy(old);x['left']=[[1,2]]*3+zero[3:];add('old6-prospective-refusal','c49-old-loops',x,False)
x=copy.deepcopy(old);x['left']=[[1,2]]+zero[1:];add('old6-half-single','c49-old-loops',x,False)
x=copy.deepcopy(old);x['left'][0]=[True,2];add('old6-bool','c49-old-loops',x,False)
x=copy.deepcopy(old);x['receiver']='original84';add('old6-wrong-receiver','c49-old-loops',x,False)
x=copy.deepcopy(old);x['left'][0]=[2,4];add('old6-noncanonical','c49-old-loops',x,False)
add('signed-prospective','signed22-filler',signed,True)
x=copy.deepcopy(signed);x['cycle']=[-5*a for a in z];add('signed-changed','signed22-filler',x,True)
x=copy.deepcopy(signed);badj=next(j for i,j,a in mat['d3']['entries']if a);x['cycle'][badj]+=1;add('signed-noncycle','signed22-filler',x,False)
x=copy.deepcopy(signed);x['cycle'][0]=False;add('signed-bool','signed22-filler',x,False)
x=copy.deepcopy(signed);x['receiver']='unsigned22';add('signed-unsigned','signed22-filler',x,False)
for k in range(3):
 x=copy.deepcopy(octic);x['k']=k;add('octic-prospective-k'+str(k),'octic-transport',x,True)
x=copy.deepcopy(octic);x['base_rho']='1';add('octic-identity','octic-transport',x,True)
x=copy.deepcopy(octic);x['rho']='2';x['base_rho']='1/8';add('octic-high-rho','octic-transport',x,True)
for name,value in [('singular','0'),('outside','3'),('noncanonical','2/2'),('denominator','129/257')]:
 x=copy.deepcopy(octic);x['rho']=value;add('octic-'+name,'octic-transport',x,False)
x=copy.deepcopy(octic);x['k']=True;add('octic-bool','octic-transport',x,False)
x=copy.deepcopy(octic);x['branch']='negative';add('octic-branch-claim','octic-transport',x,False)
raw=json.dumps(dict(schema=w.SCHEMA,service='c49-old-loops',parameters=old));raw=raw.replace('"parameters":','"parameters": {}, "parameters":',1);add('duplicate-field','c49-old-loops',old,False,raw)
add('nonfinite','c49-old-loops',old,False,'{"schema":NaN}')
add('oversized','c49-old-loops',old,False,' '*100001)
rows=[]
for name,service,parameters,ok,raw in cases:
 request=requests/(name+'.json');request.write_text(raw if raw is not None else json.dumps(dict(schema=w.SCHEMA,service=service,parameters=parameters)))
 original=request.read_bytes();proc=subprocess.run([sys.executable,'-B',str(P),service,str(request)],cwd=ROOT,text=True,capture_output=True,timeout=120)
 value=json.loads(proc.stdout);assert request.read_bytes()==original
 assert(value['status']=='CHECKED-INSTANCE')is ok,(name,proc.returncode,value)
 assert proc.returncode==(0 if ok else 2)
 if ok:assert value['canonical_parameters']==parameters and value['automatic_promotions']==0 and value['native_composable']is False
 out=outputs/(name+'.json');put(out,value);rows.append(dict(name=name,expected_checked_instance=ok,request=pin(request),response=pin(out),returncode=proc.returncode,caller_bytes_unchanged=True));print(name,value['status'],flush=True)
# Independent literal boundary recheck for a changed CLI result.
f=read(outputs/'signed-changed.json')['result']['filler'];boundary=[0]*1206
for i,j,a in mat['d4']['entries']:boundary[i]+=a*f[j]
assert boundary==[-5*a for a in z]
# Malformed declared dependencies fail without any mutation of pinned artifacts.
controls=[]
pin0=copy.deepcopy(next(iter(w.specs().values()))['dependencies'][0])
for label,change in [('hash',dict(sha256='0'*64)),('bytes',dict(bytes=pin0['bytes']+1)),('absolute',dict(path='/etc/passwd')),('escape',dict(path='../escape'))]:
 bad={**pin0,**change}
 try:w.check_pin(bad);raise AssertionError('accepted '+label)
 except (ValueError,OSError):controls.append(label)
put('public-service-checks-v1.json',dict(schema='Theory425PublicServiceChecks-v1',status='PASS',rows=rows,changed_signed_boundary_rechecked=True,dependency_guard_controls=controls,service_code=pin(P),dependency_lock=pin(D/'dependency-lock-v1.json'),scope='Candidate CLI surfaces only; separate mathematical review and root admission required.',automatic_promotions=0))
