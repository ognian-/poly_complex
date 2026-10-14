"""Fresh independent calls and arithmetic checks, confined to review-runtime."""
from pathlib import Path
from hashlib import sha256
from fractions import Fraction
import copy,gzip,json,subprocess,sys,time,itertools
D=Path(__file__).resolve().parent;ROOT=D.parents[2];P=ROOT/'campaign-code/theory412/runtime'
def read(p):
 p=Path(p);p=p if p.is_absolute()else ROOT/p;b=p.read_bytes();return json.loads(gzip.decompress(b)if p.suffix=='.gz'else b)
def pin(p):
 p=Path(p);p=p if p.is_absolute()else ROOT/p;b=p.read_bytes();return dict(path=str(p.relative_to(ROOT)),bytes=len(b),sha256=sha256(b).hexdigest())
def dump(p,x):
 p.parent.mkdir(parents=True,exist_ok=True);p.write_text(json.dumps(x,indent=2,sort_keys=True)+'\n')
def need(x,m):
 if not x:raise AssertionError(m)
receipts=[]
def invoke(label,s,req,expected=0,wrapper=None):
 cmd=([str(ROOT/'campaign-code/theory361/run-python.sh'),'-B']if s['environment']=='sage'else[sys.executable,'-B'])+[wrapper or s['implementation']['path'],'--input',str(req.relative_to(ROOT))]
 start=time.monotonic();r=subprocess.run(cmd,cwd=ROOT,capture_output=True,timeout=s['timeout_seconds']);out=json.loads(r.stdout)
 need(r.returncode==expected,(label,r.returncode,out));need(type(out.get('automatic_promotions'))is int and out['automatic_promotions']==0,label+' authority')
 if expected==2:need(out['status']=='GUARD_REJECTED',label+' guard')
 else:need(out.get('schema')==s['output_schema']and out.get('native_composable')is False,label+' schema/native')
 files={}
 for k,b in [('stdout',r.stdout),('stderr',r.stderr)]:
  p=D/'execution-output'/(label+'-'+k+'.gz');p.parent.mkdir(parents=True,exist_ok=True);p.write_bytes(gzip.compress(b,mtime=0));files[k]=pin(p)
 receipts.append(dict(label=label,family=s['family'],command=cmd,input=pin(req),expected_exit_code=expected,exit_code=r.returncode,status=out['status'],elapsed_seconds=time.monotonic()-start,passed=True,**files));print(label,r.returncode,out['status'],flush=True);return out
def request(label,z):
 p=D/'requests'/(label+'.json');dump(p,z);return p
def factor_check(z,o,data):
 need(o['relation']is True,'relation');es=[0]*len(data['function_divisors'])
 for f in o['function']['factors']:es[f['index']]=f['exponent']
 need([sum(es[i]*data['function_divisors'][i][j]for i in range(len(es)))for j in range(36)]==z['divisor_coefficients'],'factor divisor')
 need(sum(a*b for a,b in zip(es,data['homogeneous_weights']))==0,'homogeneous factor weight')
def arithmetic(left,right):
 # No producer import. Independent school addition and explicit recorder phases.
 n=max(len(left),len(right));a=list(map(int,left.zfill(n)[::-1]));b=list(map(int,right.zfill(n)[::-1]));carry=0;bits=[];counts=[0]*7;head=0;front=2
 for j in range(n+1):
  if j<n:total=a[j]+b[j]+carry;bits.append(total&1);carry=total>>1;nexthead=head+1
  else:bits.append(carry);nexthead=head
  counts[0]+=1;counts[1]+=1;scan=nexthead+1
  while scan<front:counts[2]+=1;scan+=1
  counts[3]+=1;counts[4]+=1;scan=front
  while scan>nexthead:counts[5]+=1;scan-=1
  counts[6]+=1;head=nexthead;front+=1
 return ''.join(map(str,bits[::-1])).lstrip('0')or'0',counts
def adder_check(z,o):
 n=max(len(z['left']),len(z['right']));s,c=arithmetic(z['left'],z['right'])
 need(s==o['sum']and int(s,2)==int(z['left'],2)+int(z['right'],2),'exact sum');need(c==o['rule_counts']==[n+1,n+1,1,n+1,n+1,n+2,n+1],'seven phases');need(o['source_steps']==n+1 and o['recorder_steps']==sum(c)==6*n+8,'exact cost');need(o['all_literal_inverse_rows_checked']is True and o['physical_clock_identified']is False,'inverse/clock')
if __name__=='__main__':
 services=read(P/'candidate-service-contract-proposals-v2.json')['services'];by={s['family']:s for s in services};deps={r['path']:r for s in services for r in [s['implementation'],*s['dependencies']]}
 for r in deps.values():need(pin(r['path'])==r,'initial dependency '+r['path'])
 data=read('campaign-code/theory412/root/marking/norm-branch-principal-data-v1.json');controls=[]
 for s in services:
  f=s['family'];z=read(s['positive']['path'])
  for k in ['positive','changed','hostile']:
   o=invoke(f+'-'+k,s,ROOT/s[k]['path'],2 if k=='hostile'else 0)
   if k!='hostile'and f=='principal':factor_check(read(s[k]['path']),o,data)
   if k!='hostile'and f=='adder':adder_check(read(s[k]['path']),o)
  p=D/'requests'/(f+'-duplicate.json');p.parent.mkdir(parents=True,exist_ok=True);p.write_text('{"schema":'+json.dumps(s['input_schema'])+','+json.dumps(z)[1:]);invoke(f+'-duplicate',s,p,2)
  zbad=copy.deepcopy(z);zbad['unrequested']=0;invoke(f+'-extra',s,request(f+'-extra',zbad),2)
  # Changed proof/data digest on a copied manifest, never mutate a primary file.
  m=read(s['dependency_manifest']['path']);old=copy.deepcopy(m['dependencies'][-1]);m['dependencies'][-1]['sha256']='f'*64
  mp=D/'guards'/(f+'-changed-dependency.json');dump(mp,m);wp=D/'guards'/(f+'-changed-dependency.py');wp.write_text("import sys\nsys.path.insert(0,'campaign-code/theory412/runtime')\nfrom strict_adapter_v1 import main\nraise SystemExit(main("+repr(str(mp.relative_to(ROOT)))+","+repr(pin(mp)['sha256'])+"))\n")
  o=invoke(f+'-changed-dependency',s,ROOT/s['positive']['path'],2,str(wp.relative_to(ROOT)));need(o['reason']=='changed dependency '+old['path'],'digest reason');controls.append(dict(original=old,changed_manifest=pin(mp),wrapper=pin(wp)))
 # Changed independent relations use multiple distant rows across the 36-catalog.
 s=by['principal'];z=read(s['positive']['path']);z['divisor_coefficients']=[11*a-7*b+3*c for a,b,c in zip(data['relation_basis'][1],data['relation_basis'][13],data['relation_basis'][21])]
 o=invoke('principal-new-combination',s,request('principal-new-combination',z));factor_check(z,o,data)
 z['divisor_coefficients']=[1]+[0]*35;o=invoke('principal-new-nonrelation',s,request('principal-new-nonrelation',z));need(o['status']=='CHECKED-NONRELATION'and o['function']is None,'valid negative')
 z['divisor_coefficients']=[True]+[0]*35;invoke('principal-new-boolean',s,request('principal-new-boolean',z),2)
 s=by['adder'];cost_rows=[]
 for name,l,r in [('no-carry-leading','0'*63+'1','10'),('alternating-carry','10'*63+'1','01'*61+'11'),('max-no-carry','0'*4096,'1'),('max-all-carry','1'*4096,'1'*4096)]:
  z=dict(schema=s['input_schema'],left=l,right=r);o=invoke('adder-'+name,s,request('adder-'+name,z));adder_check(z,o);cost_rows.append(dict(case=name,n=max(len(l),len(r)),source_steps=o['source_steps'],recorder_steps=o['recorder_steps'],rule_counts=o['rule_counts']))
 z=dict(schema=s['input_schema'],left='0'*4097,right='1');invoke('adder-over-budget',s,request('adder-over-budget',z),2)
 independent=0
 for n in range(1,7):
  for a,b in itertools.product(range(2**n),repeat=2):
   l=bin(a)[2:].zfill(n);r=bin(b)[2:].zfill(n);o,c=arithmetic(l,r);need(int(o,2)==a+b and c==[n+1,n+1,1,n+1,n+1,n+2,n+1],'independent induction examples');need(sum(c)!=6*n+6,'stationary final hostile');independent+=1
 s=by['normalizer'];z=read(s['positive']['path']);z.update(u='3/4',a='1',absolute_error='1/1000');o=invoke('normalizer-new-a1',s,request('normalizer-new-a1',z));dump(D/'normalizer-a1-output-v1.json',o)
 for name,change in [('below-u',{'u':'1/5'}),('noncanonical',{'u':'2/4'}),('zero-shape',{'a':'0'}),('too-precise',{'absolute_error':'1/100000000'})]:
  zz=dict(z,**change);invoke('normalizer-'+name,s,request('normalizer-'+name,zz),2)
 for r in deps.values():need(pin(r['path'])==r,'final dependency '+r['path'])
 dump(D/'independent-runtime-reconstruction-v1.json',dict(schema='Theory412IndependentRuntimeReconstruction-v1',status='PASS',automatic_promotions=0,root_adjudicated=False,public_admission_performed=False,actual_independent_invocations=len(receipts),services=3,exact_input_contracts=pin(P/'candidate-service-contract-proposals-v2.json'),receipts=receipts,changed_dependency_controls=controls,independent_school_additions=independent,adder_cost_cases=cost_rows,adder_formula='n+1 source steps; 6n+8 literal steps; [n+1,n+1,1,n+1,n+1,n+2,n+1] rules for n=max input lengths including zeros.',repository_dependency_pins_unchanged=list(deps.values()),request_parsed_from_bounded_bytes=True,entrypoint_executed_from_verified_bytes=True,transitive_dependencies_verified_pre_post=True,atomic_snapshot_claim=False,ABA_exclusion_claim=False,limits=['Changed copied digests test refusal, not concurrent histories.','External interpreter/library environments are not frozen by repository dependencies.','Exact adder transition complexity is not Python runtime or physical clock.','Principal recipe check confirms the fixed 36-divisor/22-relation data; geometric divisor proof is independently reviewed in the geometry lane.','Normalizer a=1 analytic closed comparison is a separate reviewer certificate; generic bounded quadrature may refuse.']))
 print('PASS',len(receipts),'actual calls',independent,'independent sums',flush=True)
