"""Fresh wrapper CLI controls; no replacement of mathematical lane review."""
from pathlib import Path
from hashlib import sha256
import json,copy,subprocess,concurrent.futures,time,datetime
R=Path(__file__).resolve().parents[3];D=Path(__file__).resolve().parent
Q=D/'unified-requests-v2';O=D/'unified-responses-v2';Q.mkdir(exist_ok=True);O.mkdir(exist_ok=True)
specs=json.loads((D/'dependency-lock-v2.json').read_text())['services'];jobs=[]
def pin(p):
 p=Path(p);p=p if p.is_absolute()else R/p;b=p.read_bytes();return dict(path=str(p.relative_to(R)),bytes=len(b),sha256=sha256(b).hexdigest())
def bool_mutate(z):
 if type(z)is dict:
  for k,v in z.items():
   if type(v)is int:z[k]=True;return True
   if isinstance(v,(dict,list))and bool_mutate(v):return True
 elif type(z)is list:
  for i,v in enumerate(z):
   if type(v)is int:z[i]=True;return True
   if isinstance(v,(dict,list))and bool_mutate(v):return True
 return False
def add(key,label,q,accept,raw=None,expected_status=None):
 name=key+'-'+label;p=Q/(name+'.json');p.write_text(raw if raw is not None else json.dumps(q,indent=2)+'\n');jobs.append(dict(key=key,name=name,input=p,accept=accept,expected_status=expected_status))
for key,s in specs.items():
 positive=json.loads((R/s['positive']['path']).read_text());changed=json.loads((R/s['changed']['path']).read_text())
 want='CHECKED-CONDITIONAL-CANDIDATE'if key=='c49-conditional-composition'else'CHECKED-INSTANCE'
 add(key,'positive',positive,True,expected_status=want);add(key,'changed',changed,True,expected_status=want)
 q=copy.deepcopy(positive)
 if not bool_mutate(q):q['coefficients'][0]=True
 add(key,'boolean',q,False)
 q=copy.deepcopy(positive);q['unexpected_field']=1;add(key,'extra',q,False)
 q=copy.deepcopy(positive);q['receiver']='unsupported-original-receiver';add(key,'wrong-receiver',q,False)
 raw=json.dumps(positive);add(key,'duplicate',None,False,raw='{"schema":"duplicate",'+raw[1:])
 add(key,'nonfinite',None,False,raw=raw[:-1]+',"runtime_nonfinite":NaN}')
for label in ['positive','changed']:
 p=R/'campaign-code/theory427/root/service-requests'/('c49_expanded_observer-'+label+'-inverse-request-v1.json')
 add('expanded-c49-observer',label+'-inverse',json.loads(p.read_text()),True,expected_status='CHECKED-CONDITIONAL-CANDIDATE')
s=specs['gamma-prefix-cost'];q=json.loads((R/s['positive']['path']).read_text());q['bits']='00';add('gamma-prefix-cost','refine',q,True,expected_status='budget-stop-prefix-refinement-required')
s=specs['c49-conditional-composition'];q=json.loads((R/s['positive']['path']).read_text());q['terminal_claim']='existence-certified';add('c49-conditional-composition','false-existence',q,False)
q=json.loads((R/s['positive']['path']).read_text());q['nodes'][0]['depends_on']=['invert'];add('c49-conditional-composition','cycle',q,False)
def run(job):
 st=time.monotonic();cmd=['python3','-B',str(D/'checked_candidates_v2.py'),job['key'],str(job['input'])];p=subprocess.run(cmd,cwd=R,capture_output=True,text=True,timeout=230)
 out=O/(job['name']+'.json');out.write_text(p.stdout);err=O/(job['name']+'.stderr');err.write_text(p.stderr)
 value=json.loads(p.stdout);ok=(p.returncode==0 if job['accept']else p.returncode==2 and value.get('status')=='guard-rejected')
 if job['expected_status']:ok=ok and value.get('status')==job['expected_status']
 if value.get('conditional'):ok=ok and value.get('existence_certified')is False
 if job['name'].endswith('-refine'):ok=ok and value.get('useful_partial')is True and value['result']['accepted']is None
 row=dict(name=job['name'],service=job['key'],expected_accept=job['accept'],expected_status=job['expected_status'],status=value.get('status'),returncode=p.returncode,passed=ok,seconds=round(time.monotonic()-st,3),input=pin(job['input']),output=pin(out),stderr=pin(err),child_output_preserved='result'in value,automatic_promotions=0)
 if not ok:raise AssertionError(row)
 return row
with concurrent.futures.ThreadPoolExecutor(max_workers=2)as pool:rows=list(pool.map(run,jobs))
out=dict(schema='Theory427UnifiedServiceChecks-v2',time=datetime.datetime.now(datetime.timezone.utc).isoformat(),services=len(specs),invocations=len(rows),passed=sum(r['passed']for r in rows),rows=rows,wrapper=pin(D/'checked_candidates_v2.py'),dependencies=pin(D/'dependency-lock-v2.json'),scope='Fresh direct unified-wrapper CLI; actual root-admitted public dispatcher remains a separate publication check.',automatic_promotions=0)
(D/'candidate-service-checks-v2.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps({k:v for k,v in out.items()if k!='rows'}))
