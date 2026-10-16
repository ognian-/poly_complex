"""Fresh root changed-instance checks of the new dispatcher, not native execution."""
from sage.all import QQ, matrix, ComplexBallField, RealBallField
from pathlib import Path
from hashlib import sha256
import importlib.util,json,subprocess
D=Path('campaign-code/theory424');P=D/'root/runtime-review';P.mkdir(exist_ok=True)
def pin(p):
 p=Path(p);b=p.read_bytes();return dict(path=str(p),bytes=len(b),sha256=sha256(b).hexdigest())
def save(n,j):
 p=P/n;b=(json.dumps(j,sort_keys=True,indent=2)+'\n').encode();assert not p.exists()or p.read_bytes()==b;p.write_bytes(b);return p
dispatcher=D/'runtime/published_candidates_v1.py';initial=pin(dispatcher);lock=pin(D/'runtime/dependency-lock-v1.json')
spec=importlib.util.spec_from_file_location('cubic_source',D/'geometry/cubic_inverse_v1.py');cubic=importlib.util.module_from_spec(spec);spec.loader.exec_module(cubic)
parameters=[2,-1,0,1,0,1,-2,3];U=matrix(QQ,[[1,1,0,0],[0,1,1,0],[0,0,1,1],[0,0,0,-1]])
N=U*cubic.forward(parameters)
cases={
'cubic-inverse':dict(receiver='original-four-quadrics',coefficient_basis=[list(map(str,row))for row in N]),
'c49-cycle':dict(schema='Theory424C49MarkedCycleRequest-v1',receiver='actual-C49-geometric-basis-v2',left=[[0,2],[1,1]],right=[[49,3],[50,-4]],deck=[1,2,2]),
'octic-period':dict(schema='Theory424OcticPeriodRequest-v1',receiver='actual-octic-positive-rho-tail-cycle',rho='2/5',k=2,cells=32,orientation=-1)}
rows=[]
def call(service,kind,raw):
 path=P/(service+'-'+kind+'-request-v1.json');assert not path.exists()or path.read_bytes()==raw;path.write_bytes(raw)
 proc=subprocess.run(['python3',str(dispatcher),service,str(path)],capture_output=True,text=True,timeout=100)
 result=json.loads(proc.stdout);out=save(service+'-'+kind+'-response-v1.json',result)
 rows.append(dict(service=service,case=kind,request=pin(path),response=pin(out),exit=proc.returncode,status=result['status']))
 return result
for service,inner in cases.items():
 envelope=dict(schema='Theory424CheckedServiceRequest-v1',service=service,parameters=inner)
 out=call(service,'changed',json.dumps(envelope).encode());assert out['status']=='CHECKED-INSTANCE';r=out['result']
 if service=='cubic-inverse':assert list(map(QQ,r['parameters']))==parameters and r['exact_forward_rowspace_verified']
 elif service=='c49-cycle':assert r['integral_intersection']==2 and r['left_lattice_content']==r['right_lattice_content']==1
 else:
  C=ComplexBallField(224);R=RealBallField(224);I=C.gen(0);a=R(QQ(3)/8);beta=a.gamma()*R(QQ(1)/2).gamma()/(a+R(QQ(1)/2)).gamma()/8
  exact=-2*((I*R.pi()*QQ(9)/8).exp()-(I*R.pi()*QQ(3)/8).exp())*beta
  for box,value in zip(r['period_box'],[exact.real(),exact.imag()]):
   assert QQ(box[0])<=QQ(value.upper()) and QQ(value.lower())<=QQ(box[1])
  assert QQ(r['branch_lower'])>0 and QQ(r['detail_energy_box'][0])>0 and not r['original24_marking']
 for kind in ['wrong-receiver','boolean','duplicate','nonfinite']:
  e=json.loads(json.dumps(envelope))
  if kind=='wrong-receiver':e['parameters']['receiver']='original-unprovided-marking'
  if kind=='boolean':
   if service=='c49-cycle':e['parameters']['left'][0][1]=True
   elif service=='octic-period':e['parameters']['k']=True
   else:e['parameters']['coefficient_basis'][0][0]=True
  raw=json.dumps(e).encode()
  if kind=='duplicate':raw=raw[:-1]+b',"service":"'+service.encode()+b'"}'
  if kind=='nonfinite':raw=raw[:-1]+b',"invalid":NaN}'
  answer=call(service,kind,raw);assert answer['status']=='guard-rejected' and answer['mathematical_obstruction'] is False
assert pin(dispatcher)==initial and pin(D/'runtime/dependency-lock-v1.json')==lock
receipt=dict(schema='Theory424RootIndependentRuntimeChecks-v1',status='PASS',root_adjudicated=True,automatic_promotions=0,dispatcher=initial,dependency_lock=lock,rows=rows,changed_checked_instances=3,hostile_rejections=12,independent_checks=['Known new cubic parameter tuple and GL4 basis','Independent integral bilinear pairing2 and primitive contents','Independent higher-precision Beta/Gamma period enclosure'],authority='Separately callable dispatcher checks. Actual maintained public frontend and service-registry admission remain separate.',native_composition=False,external_package_snapshot=False)
save('review-v1.json',receipt);print(json.dumps(dict(status='PASS',changed=3,hostiles=12)))
