"""Independent, bounded review probes; writes only this review directory."""
from pathlib import Path
from fractions import Fraction as Q
from hashlib import sha256
import json, subprocess, concurrent.futures, itertools, math
D=Path(__file__).resolve().parent
ROOT=D.parents[2]
A=ROOT/'campaign-code/theory429/analytic'
def write(name,x):
 p=D/name;p.write_text(json.dumps(x,indent=2)+'\n');return p
def pin(p):
 p=Path(p);b=p.read_bytes();return dict(path=str(p.relative_to(ROOT)),bytes=len(b),sha256=sha256(b).hexdigest())
seal=json.loads((A/'seal-v1.json').read_text())
checks=[]
for row in seal['files']:
 p=Path(row['path']);p=p if p.is_absolute() else ROOT/p
 b=p.read_bytes();checks.append(dict(path=str(p),ok=len(b)==row['bytes'] and sha256(b).hexdigest()==row['sha256']))
write('seal-check-v1.json',dict(status='PASS' if all(x['ok'] for x in checks) else 'FAIL',files=checks))
cases=[]
configs={
 'period':('period_linear_v1.py',dict(t='3/2',level=2)),
 'entropy':('entropy_form_v1.py',dict(epsilon='1/12',cutoff=3)),
 'af':('cable_memory_v1.py',dict(vertex=77,laplace_parameter='3/2')),
 'gamma':('gamma_score_v1.py',dict(alpha='1',selection_shape='1',x='1/1024')),
 'pd':('witt_detector_v1.py',dict(target_thickness=29,witt_length=5,coefficient_at_one=2)),
 'npt':('npt_global_v1.py',dict(coherence='1/8',corner_weight='3/5')),
 'bits':('elementary_bits_v2.py',dict(dyadic_numerator=2**32-1,dyadic_bits=32,precision=4,power='4'))}
for name,(code,change) in configs.items():
 version=2 if name=='bits' else 1
 x=json.loads((A/f'{name}-public-original-request-v{version}.json').read_text());x.update(change)
 cases.append((name,str(A/code),x,'PASS'))
 bad=dict(x);bad['receiver']='unprovided-cross-line-receiver';cases.append((name+'-wrong-receiver',str(A/code),bad,'REJECT'))
weights=['0']*512;weights[3]='2/3';weights[91]='-2/3'
action=dict(schema='Theory429OcticActionsRequest-v1',receiver='native-octic-plane512-primitive',weights=weights,kind='root-field-monodromy',word=['r-i','q-invert','r-i'],claim='evaluate-plane-class-action-and-cup')
actcode=str(ROOT/'campaign-code/theory429/root/octic_actions_service_v1.py')
cases.append(('root-action-changed',actcode,action,'PASS'))
bad=dict(action);bad['weights']=list(weights);bad['weights'][0]='1';cases.append(('root-action-degree-hostile',actcode,bad,'REFUSED'))
pipe=json.loads((ROOT/'campaign-code/theory429/trajectory/requests/construct-fiber.json').read_text());pipe.update(s='1/3',t='-2/5',word=['r-i','q-invert'],checker_budget=2)
pipeline=str(ROOT/'campaign-code/theory429/trajectory/plane_pipeline_v1.py')
cases.append(('pipeline-changed',pipeline,pipe,'PASS'))
bad=dict(pipe);bad['checker_budget']=True;cases.append(('pipeline-bool-budget',pipeline,bad,'REFUSED'))
bad=dict(pipe);bad['checker_budget']=1;cases.append(('pipeline-short-budget',pipeline,bad,'REFUSED'))
bad=dict(pipe);bad['marked64_coefficients']=list(bad['marked64_coefficients']);bad['marked64_coefficients'][0]='1/2';cases.append(('pipeline-outside-sector',pipeline,bad,'REFUSED'))
def call(case):
 name,code,x,expected=case;p=write(name+'-request-v1.json',x)
 is_sage=any(code.endswith(configs[k][0]) for k in ['period','entropy','af','gamma','npt'])
 cmd=(['bash','campaign-code/theory361/run-python.sh'] if is_sage else ['python3','-B'])+[code,str(p)]
 r=subprocess.run(cmd,cwd=ROOT,text=True,capture_output=True,timeout=180)
 out=D/(name+'-output-v1.json');out.write_text(r.stdout);err=D/(name+'-stderr-v1.txt');err.write_text(r.stderr)
 try:actual=json.loads(r.stdout)['status']
 except Exception:actual='MALFORMED'
 return dict(name=name,expected=expected,actual=actual,ok=actual==expected,returncode=r.returncode,command=cmd,request=pin(p),output=pin(out),stderr=pin(err))
with concurrent.futures.ThreadPoolExecutor(max_workers=4) as pool:receipts=list(pool.map(call,cases))
write('changed-service-probes-v1.json',dict(status='PASS' if all(x['ok'] for x in receipts) else 'FAIL',cases=receipts))
# Independently reconstruct the cup row from literal intersections, not tensor code.
out=json.loads((D/'root-action-changed-output-v1.json').read_text())
def lab(i):return i//64,(i//8)%8,i%8
v=list(map(Q,out['weights']));support=[i for i,x in enumerate(v) if x]
pairings=[]
for i in range(512):
 pairings.append(sum((v[j]*Q(1-(-7)**sum(a==b for a,b in zip(lab(i),lab(j))),8) for j in support),Q(0)))
assert pairings==list(map(Q,out['plane_pairings']))
norm=sum(a*b for a,b in zip(v,pairings));assert str(norm)==out['self_intersection']
# Check all path minima and positive r directly from stored literal endpoints.
paths=json.loads((A/'physical-output-v1.json').read_text())['paths'];mins=[]
for i,j in itertools.combinations(range(12),2):
 a=[Q(paths[i]['start'][k])-Q(paths[j]['start'][k]) for k in range(2)]
 b=[Q(paths[i]['velocity'][k])-Q(paths[j]['velocity'][k]) for k in range(2)]
 aa=sum(x*x for x in b);bb=2*sum(x*y for x,y in zip(a,b));cc=sum(x*x for x in a)
 t=max(Q(0),min(Q(1),-bb/(2*aa))) if aa else Q(0)
 mins.append(aa*t*t+bb*t+cc)
assert min(mins)>0 and all(Q(p['start'][0])>0 and Q(p['end'][0])>0 for p in paths)
assert Q(1,8)**2*(1+Q(1,8))/32==Q(9,16384)
assert [1+(8*(4-2)-sum(math.gcd(8,v) for v in vals))//2 for vals in [(1,5,-1,-5),(2,5,-1,-6)]]==[7,6]
write('exact-reconstruction-v1.json',dict(status='PASS',cup_direct_512_rows=True,cup_norm=str(norm),all66_noncollision_minima_positive=True,positive_radial_endpoints=True,minimum_separation_squared=str(min(mins)),period_bound_coefficient='9/16384',Euler_cover_genera=[7,6],genus6_to_genus5_degree_bound='floor(10/8)=1; degree one forces equal genus',Witt_source_reconstruction='At weight one, coefficient filtration first disappears at 3^v>=N. For N28..30 and length4 the quotient is Z/81; restriction modulo3 determines c, hence 27c survives. No log-map injectivity is used.'))
print(json.dumps(dict(service_cases=len(receipts),failures=[r['name'] for r in receipts if not r['ok']],seal_files=len(checks))))
