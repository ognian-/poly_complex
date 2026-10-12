from pathlib import Path
from hashlib import sha256
from fractions import Fraction as Q
from collections import Counter,defaultdict
import json,subprocess,time,os
D=Path(__file__).resolve().parent;ROOT=D.parents[2];P=D.parent/'integral-history'
def pin(p):
 p=Path(p);b=p.read_bytes();return {'path':str(p.relative_to(ROOT)),'sha256':sha256(b).hexdigest(),'bytes':len(b)}
def save(n,z):(D/n).write_text(json.dumps(z,indent=2)+'\n')
cases={
 'composition':dict(schema='SignedCompositionInput-v1',m=3,n=2,character=[-1,-1,1,-1]),
 'derived':dict(schema='ExteriorDerivedInput-v1',a=8,b=12,c=6,q=5),
 'product-law':dict(schema='InfiniteRecorderCylinderInput-v1',probability=[3,7],steps=17,event=[[-2,1]]),
 'sevenary-descent':dict(schema='SevenaryDescentInput-v1',power=3,axes=[0,2,3],vertex=[2,1,2,2],characters=[[-1,1,1,1],[1,-1,1,1],[1,1,-1,1],[1,1,1,-1],[-1,-1,1,1],[1,1,-1,-1],[-1,1,-1,1]]),
 'tag-inverse':dict(schema='ChangedTagInput-v1',state=173)}
contracts=json.load(open(P/'public-services-v1.json'))['services'];by={x['id'].replace('t386-',''):x for x in contracts};runs=[]
env=os.environ.copy();env['PYTHONDONTWRITEBYTECODE']='1'
for service,req in cases.items():
 for kind,z in [('fresh',req),('hostile-schema-type',dict(req,schema=42))]:
  inp=D/f'{service}-{kind}-input-v1.json';save(inp.name,z)
  for mode in ['raw','dispatcher']:
   cmd=([str(ROOT/'campaign-code/theory361/run-python.sh'),str(ROOT/by[service]['code']['path']),'--input',str(inp)] if mode=='raw' else ['python3',str(P/'services_v1.py'),'--service',service,'--input',str(inp)])
   r=subprocess.run(cmd,cwd=ROOT,capture_output=True,text=True,timeout=200,env=env);out=json.loads(r.stdout);save(f'{service}-{kind}-{mode}-output-v1.json',out)
   assert r.returncode==(0 if kind=='fresh'else 2)and out['status']==('checked'if kind=='fresh'else'guard-rejected')
   runs.append(dict(service=service,kind=kind,mode=mode,returncode=r.returncode,status=out['status'],input=pin(inp),output=pin(D/f'{service}-{kind}-{mode}-output-v1.json')))
  if kind=='fresh':
   raw=json.load(open(D/f'{service}-{kind}-raw-output-v1.json'));dis=json.load(open(D/f'{service}-{kind}-dispatcher-output-v1.json'));assert raw==dis
 print(service,'fresh and malformed raw/dispatcher checked',flush=True)
# Inspect all 70 sealed receipts, preserving their shared family identity.
prior=[]
for n in ['public-service-tests-v1.json','public-dispatcher-tests-v1.json']:
 for row in json.load(open(P/n))['tests']:
  out=json.load(open(row['output']));assert out['status']==row['status'];assert row['exit']==(0 if row['status']=='checked'else 2);prior.append({k:row[k]for k in ['service','case','mode','exit','status']})
assert len(prior)==70
# Independent finite product-law mass and literal rule reconstruction for every primary/fresh terminal cylinder.
table={('p',0):('q',1,0),('p',1):('p',0,1),('q',0):('h',1,-1),('q',1):('p',1,0)}
checked=0
for path in [P/'product-law-positive-raw-output-v1.json',P/'product-law-changed-raw-output-v1.json',D/'product-law-fresh-raw-output-v1.json']:
 law=json.load(open(path));p=Q(law['initial_probability_of_work1']);event=dict(law['initial_event']);total=Q(0);initials=[]
 for cylinder in law['terminal_cylinders']:
  bits={int(k):v for k,v in cylinder['initial'].items()};mass=Q(1)
  for bit in bits.values():mass*=p if bit else 1-p
  assert mass==Q(cylinder['mass'])and all(bits[k]==v for k,v in event.items());total+=mass;initials.append(bits)
  head=0;control='S:p';work={};history={2:'P'};marks={};records=[]
  for t in range(law['steps']):
   if control=='S:h':break
   bit=work.get(head,bits.get(head));assert bit in (0,1);h=history.get(head,'E');mark=marks.get(head,0);typ,label=control.split(':',1);read=[str(bit),h,mark]
   if typ=='S':
    assert h!='P'and mark==0;newstate,wbit,d=table[label,bit];nextcontrol='A:'+label+'|'+str(bit);wh,wm=h,0;rule=1
   elif typ=='A':assert h!='P'and mark==0;nextcontrol='R:'+label;wbit,wh,wm,d,rule=bit,h,1,1,2
   elif typ=='R'and h!='P':assert mark==0;nextcontrol=control;wbit,wh,wm,d,rule=bit,h,mark,1,3
   elif typ=='R':
    assert mark==0;q,a=label.split('|');nextcontrol='F:'+table[q,int(a)][0];wbit,wh,wm,d,rule=bit,label,0,1,4
   elif typ=='F':assert h=='E'and mark==0;nextcontrol='L:'+label;wbit,wh,wm,d,rule=bit,'P',0,-1,5
   elif typ=='L'and mark==0:assert h!='P';nextcontrol=control;wbit,wh,wm,d,rule=bit,h,0,-1,6
   else:assert typ=='L'and mark==1 and h!='P';nextcontrol='S:'+label;wbit,wh,wm,d,rule=bit,h,0,0,7
   records.append(dict(control=control,head=head,read=read,rule=rule));work[head]=wbit;history[head]=wh;marks[head]=wm;head+=d;control=nextcontrol
  assert records==cylinder['records']and head==cylinder['head']and control==cylinder['control']
  for name,value in [('work',work),('history',history),('marks',marks)]:assert {int(k):v for k,v in cylinder[name].items()}==value
  checked+=1
 for i,a in enumerate(initials):
  for b in initials[:i]:assert any(a[k]!=b[k]for k in a.keys()&b.keys())
 assert total==Q(law['event_mass'])
save('service-review-v1.json',dict(status='checked',historical_receipts_reviewed=70,new_raw_and_dispatcher_checks=20,runs=runs,original_receipts=prior,independently_reconstructed_terminal_cylinders=checked,all_cylinders_pairwise_disjoint=True,all_probability_masses_exact=True,automatic_promotions=0,native_ports=0))
# Portable contracts separate environment observations from reproducible repository source.
reviewed=[]
for c in contracts:
 z=dict(c);portable={};environment=[];fixture=[]
 for dep in c['runtime_dependency_closure']:
  f=ROOT/dep['path']
  if f.suffix=='.pyc':
   environment.append(dep);f=f.parent.parent/(f.name.split('.')[0]+'.py')
  if 'input-v1.json' in f.name:fixture.append(dep);continue
  portable[str(f)]=pin(f)
 z['runtime_environment_observations']=environment;z['fixture_dependencies']=fixture;z['runtime_dependency_closure']=list(portable.values());z['source_dependency_closure']=list(portable.values());z['environment_observations_portable']=False;z['independent_review_evidence']=pin(D/'service-review-v1.json');z['root_adjudicated']=False
 z['checked_scope_qualification']={'t386-composition':'Full addressed finite cubical powers for declared character grading; no arbitrary pi1 map or native CP interface. Raw timeout alarm is not caught as exit3; public timeout/resource semantics are separately qualified.','t386-derived':'Degree-one free resolution and actual mod2 Tor map only; not the full exterior/PBW dg comparison.','t386-product-law':'Exact finite cylinders of an initialized infinite Bernoulli law; no stationary law, original81 normal state or intrinsic physical noise.','t386-sevenary-descent':'Sevenary universal recursion and declared seven character quotient. Lower operations require merged target characters. No integral contraction downstairs.','t386-tag-inverse':'One literal encoded integer4..255, full176-node DAG and its retained two-field history inverse; not source376 or arbitrary EML inversion.'}[c['id']]
 reviewed.append(z)
save('public-services-reviewed-v1.json',dict(schema='Theory386IntegralReviewedServiceContracts-v1',services=reviewed,automatic_promotions=0,no_native_ports=True,correction='Replace machine-specific .pyc hashes in portable dependency closure by their repository source .py hashes; preserve old runtime observations separately.',raw_timeout_qualification='composition installs SIGALRM but does not catch TimeoutError. On that exceptional raw path it may exit1; primary dispatcher may classify absent/malformed subprocess output as guard-rejected. Accepted mathematical instances and the dispatcher outer190-second timeout were separately tested/reviewed; no actual timeout observed.',root_adjudication_pending=True))
