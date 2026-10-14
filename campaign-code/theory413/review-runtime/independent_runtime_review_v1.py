"""Fresh bounded reviewer probes; no publication mutation."""
from pathlib import Path
from hashlib import sha256
from fractions import Fraction as Q
from itertools import product
import json,gzip,subprocess,time,importlib.util
ROOT=Path(__file__).resolve().parents[3];D=Path(__file__).resolve().parent;P=ROOT/'campaign-code/theory413/runtime'
def pin(p):
 p=Path(p);p=p if p.is_absolute() else ROOT/p;b=p.read_bytes();return dict(path=str(p.relative_to(ROOT)),bytes=len(b),sha256=sha256(b).hexdigest())
def read(p):
 p=Path(p);p=p if p.is_absolute() else ROOT/p;b=p.read_bytes();return json.loads(gzip.decompress(b)if p.suffix=='.gz'else b)
def dump(p,x):
 p=Path(p);p.parent.mkdir(parents=True,exist_ok=True);p.write_text(json.dumps(x,indent=2,sort_keys=True)+'\n')
def need(ok,msg):
 if not ok:raise AssertionError(msg)
def check(ref):
 need(all(pin(ref['path'])[k]==ref[k]for k in ['path','bytes','sha256']),'bad pin '+ref['path'])
def module(path,name):
 s=importlib.util.spec_from_file_location(name,ROOT/path);m=importlib.util.module_from_spec(s);s.loader.exec_module(m);return m
contracts=read(P/'candidate-service-contract-proposals-v1.json')['services'];byfamily={r['family']:r for r in contracts}
records=read(D/'executions-live-v1.json')['records'] if (D/'executions-live-v1.json').exists() else []
def execute(name,family,req,expected=0,raw=None):
 for rec in records:
  if rec['case']==name:
   check(rec['request']);check(rec['stdout']);check(rec['stderr']);return read(rec['stdout']['path'])
 f=D/'inputs'/f'{name}-v1.json';dump(f,req)
 if raw is not None:f.write_text(raw)
 c=byfamily[family];cmd=([str(ROOT/'campaign-code/theory361/run-python.sh'),'-B']if c['environment']=='sage'else['python3','-B'])+[c['implementation']['path'],'--input',str(f.relative_to(ROOT))]
 t=time.monotonic();r=subprocess.run(cmd,cwd=ROOT,capture_output=True,timeout=310)
 out=D/'execution-output'/f'{name}-stdout.gz';out.parent.mkdir(exist_ok=True);out.write_bytes(gzip.compress(r.stdout,mtime=0));err=out.with_name(f'{name}-stderr.gz');err.write_bytes(gzip.compress(r.stderr,mtime=0))
 z=json.loads(r.stdout);need(r.returncode==expected,name+' exit '+str(r.returncode));need(z['automatic_promotions']==0,name+' authority')
 rec=dict(case=name,family=family,command=cmd,request=pin(f),stdout=pin(out),stderr=pin(err),elapsed_seconds=time.monotonic()-t,exit_code=r.returncode,expected_exit_code=expected,status=z['status'],passed=True);records.append(rec);dump(D/'executions-live-v1.json',dict(records=records));return z
if __name__=='__main__':
 seal=read(P/'seal-v1.json')
 for r in seal['files']:check(r)
 baseline=read(P/'baseline-pins-v1.json');print('baseline',baseline.keys(),flush=True)
 old=read('theory412-search-current-v1.json');regref=read(P/'review-v1.json')['proposed_service_registry'];reg=read(regref['path'])
 # Registry source is pinned directly in the baseline packet.
 oldpath=baseline['inherited_registry']['path'] if 'inherited_registry'in baseline else None
 if oldpath is None:
  def find(v):
   if type(v)is dict:
    if 'path'in v and 'registry'in v['path']:return v['path']
    for a in v.values():
     q=find(a)
     if q:return q
   if type(v)is list:
    for a in v:
     q=find(a)
     if q:return q
  oldpath=find(baseline)
 need(oldpath is not None,'inherited registry location');oldreg=read(oldpath);need(len(oldreg['services'])==251 and reg['services'][:251]==oldreg['services'],'251 unchanged prefix');need(reg['services'][251:]==contracts,'four exact appended contracts')
 # New requests not used in primary admission suite.
 linear=dict(schema='Theory413LinearRecorderRequest-v1',coefficients=[0,15,7],operands=['0000','101011','111001'])
 z=execute('linear-mixed-leading-zero','linear',linear);value=sum(c*int(a,2)for c,a in zip(linear['coefficients'],linear['operands']));n=max(map(len,linear['operands']));N=n+max(1,(value>>n).bit_length());need(int(z['value'],2)==value and z['source_steps']==N and z['recorder_steps']==6*N+2,'linear exact sum/cost')
 z=execute('linear-all-zero','linear',dict(linear,coefficients=[0,0,0]));need(z['value']=='0'and z['recorder_steps']==6*(n+1)+2,'zero coefficients')
 execute('linear-boolean','linear',dict(linear,coefficients=[0,True,7]),2)
 execute('linear-nonbinary','linear',dict(linear,operands=['0','102','1']),2)
 coupling=dict(schema='Theory413FiniteCouplingRequest-v1',p=['1/5','3/10','1/2'],q=['2/5','1/10','1/2'])
 z=execute('coupling-partial-overlap','coupling',coupling);J=[[Q(x)for x in row]for row in z['joint']];p,q=[[Q(x)for x in coupling[k]]for k in ['p','q']];need([sum(row)for row in J]==p and [sum(J[i][j]for i in range(3))for j in range(3)]==q,'coupling marginals');need(sum(J[i][i]for i in range(3))==sum(min(a,b)for a,b in zip(p,q))==Q(4,5),'coupling upper bound attained')
 z=execute('coupling-equal-law','coupling',dict(coupling,q=coupling['p']));need(z['law_equality']and z['total_variation']=='0','zero TV branch')
 execute('coupling-negative','coupling',dict(coupling,p=['-1/5','7/10','1/2']),2)
 execute('coupling-duplicate','coupling',coupling,2,raw='{"schema":"Theory413FiniteCouplingRequest-v1","p":["1"],"q":["1"],"q":["1"]}')
 mono=dict(schema='Theory413ARootMonodromyRequest-v1',receiver='complex-XY-equals-z^r-minus-s^m',r=10,winding=4)
 z=execute('monodromy-composite','monodromy',mono)
 C=z['monodromy_matrix'];G=z['root_Gram'];n=9;I=[[int(i==j)for j in range(n)]for i in range(n)]
 def mul(A,B):return [[sum(a*b for a,b in zip(row,col))for col in zip(*B)]for row in A]
 powers=[I]
 for k in range(1,10):powers.append(mul(powers[-1],C))
 need(powers[5]==I and all(powers[i]!=I for i in range(1,5)),'monodromy exact order')
 traces=[sum(M[i][i]for i in range(n))for M in powers];co=[Q(1)]
 for k in range(1,10):co.append(-sum(co[k-j]*traces[j]for j in range(1,k+1))/k)
 need(list(reversed(co))==z['characteristic_polynomial_ascending']and z['invariant_rank']==1,'monodromy independent power-trace characteristic')
 need(mul(mul(list(map(list,zip(*C))),G),C)==G,'monodromy pairing')
 z=execute('monodromy-full-winding','monodromy',dict(mono,winding=10));need(z['monodromy_matrix']==I and z['invariant_rank']==9,'identity winding')
 execute('monodromy-wrong-domain','monodromy',dict(mono,receiver='characteristic-two-XY-equals-z^r-minus-s^m'),2)
 execute('monodromy-float-rank','monodromy',dict(mono,r=10.0),2)
 # Bounded public normalizer and a separate closed identity, in a new parameter.
 normal=dict(schema='Theory413HigherNormalizerRequest-v1',receiver='original-k1-r2-clock',u='1/48',a='1',absolute_error='1/1000',order=2)
 z=execute('normalizer-new-a1','normalizer',normal)
 execute('normalizer-below-domain','normalizer',dict(normal,u='1/65'),2)
 execute('normalizer-boolean-order','normalizer',dict(normal,order=True),2)
 dump(D/'normalizer-identity-input-v1.json',dict(request=normal,response=z,response_receipt=records[-3]))
 # Many finite words check implementation against integer arithmetic; not a proof of unbounded-length claim.
 lin=module('campaign-code/theory413/integral-history/linear_recorder_v1.py','lin');count=0
 for co in ([0,0],[1,1],[3,5],[15,15]):
  for n in range(1,5):
   for a,b in product(range(2**n),repeat=2):
    req=dict(schema=linear['schema'],coefficients=co,operands=[format(a,f'0{n}b'),format(b,f'0{n}b')]);v=lin.execute(req);s=co[0]*a+co[1]*b;N=n+max(1,(s>>n).bit_length());need(int(v['value'],2)==s and v['source_steps']==N and v['rule_counts']==[N,N,1,N,N,N+1,N],'independent linear finite case');count+=1
 dump(D/'independent-runtime-reconstruction-v1.json',dict(schema='Theory413IndependentRuntimeReconstruction-v1',status='PASS',automatic_promotions=0,root_adjudicated=False,primary_seal=pin(P/'seal-v1.json'),checked_sealed_files=len(seal['files']),inherited_registry=pin(oldpath),unchanged_services=251,proposed_services=255,contracts=pin(P/'candidate-service-contract-proposals-v1.json'),fresh_service_commands=len(records),executions=records,independent_finite_linear_cases=count,mathematical_checks=['Integer linear sum and literal inverse-rule cost','Three-state coupling marginal constraints and universal diagonal bound','Independent power-trace characteristic polynomial, exact finite order and pairing; invariant rank from two disjoint permutation orbits'],normalizer_closed_identity_pending=True,read_consistency='Verified bytes for entrypoint; pre/post transitive pins, no atomic snapshot/ABA guarantee.'))
 print(json.dumps(dict(status='PASS',commands=len(records),finite_linear_cases=count)),flush=True)
