"""Independent backwards finite Roos solver and direct transport guard checks."""
from pathlib import Path
from fractions import Fraction
import importlib.util,json,subprocess,sys,copy,tempfile,hashlib
D=Path(__file__).resolve().parent
P=D.parent/'root/prismatic/cm_roos_certificate_v1.py'
spec=importlib.util.spec_from_file_location('subject',P);subject=importlib.util.module_from_spec(spec);spec.loader.exec_module(subject)
base=json.loads((P.parent/'positive-input-v1.json').read_text())
cases=[]
for r in range(1,33):
 for n in range(1,17):
  d=copy.deepcopy(base);d.update(r=r,precision=n,epsilon_valuation=[1,10**6],forcing=[[s-7,s*s-9,3*s+1,-s**3]for s in range(2*n+3)])
  got=subject.certificate(d);mod=3**n
  # Solve a longer, arbitrarily changed tail backwards, using a matrix rather than primary powers.
  M=((0,0,3**r,0),(0,0,0,-3**r),(-3**(r-1),0,0,0),(0,3**(r-1),0,0))
  tail=d['forcing']+[[11*s+5,-7,s*s+4,6]for s in range(2*n)]
  x=[0]*4;xs=[]
  for y in reversed(tail):
   x=[(y[j]+sum(M[j][k]*x[k]for k in range(4)))%mod for j in range(4)];xs.append(x)
  xs.reverse()
  assert got['solved_prefix']==xs[:got['verified_roos_equations']]
  for row in got['valuation_rows']:
   j=row['row'];s=row['depth'];beta=sum((Fraction(r-((h+j)%2),3**h)for h in range(s)),Fraction(0))
   assert beta==Fraction(row['beta']) and Fraction(row['alpha'])-beta==Fraction(row['tail'])
   assert 0<Fraction(row['tail'])<Fraction(1,10**6)
  cases.append([r,n,got['verified_roos_equations']])

def call(name,raw,want):
 p=subprocess.run([sys.executable,str(P)],input=raw,capture_output=True,timeout=30)
 result=json.loads(p.stdout)
 assert p.returncode==want,(name,p.returncode,p.stdout,p.stderr)
 assert result['status']==('checked-finite-certificate'if want==0 else'guard-rejected')
 return dict(name=name,input_bytes=len(raw),input_sha256=hashlib.sha256(raw).hexdigest(),exit_code=p.returncode,result=result)
calls=[]
calls.append(call('valid',json.dumps(base).encode(),0))
for field,value in [('r',True),('r',0),('r',33),('precision',17),('prime',True),('prime',5),('frobenius','forward'),('epsilon_valuation',[0,1]),('epsilon_valuation',[1,0]),('forcing',[[0,0,0,False]]*20),('forcing',base['forcing'][:2])]:
 d=copy.deepcopy(base);d[field]=value;calls.append(call(field+'='+repr(value)[:50],json.dumps(d).encode(),2))
d=copy.deepcopy(base);d['extra']='x';calls.append(call('extra-field',json.dumps(d).encode(),2))
d=copy.deepcopy(base);del d['schema'];calls.append(call('missing-field',json.dumps(d).encode(),2))
calls.append(call('duplicate-key',b'{"schema":"x","schema":"y"}',2))
calls.append(call('nonfinite',json.dumps(base).replace('"r": 1','"r": NaN').encode(),2))
calls.append(call('oversize',b' '*100001,2))
calls.append(call('malformed',b'{',2))
calls.append(call('wrong-root',b'[]',2))
# Direct file interface separately exercised.
with tempfile.NamedTemporaryFile(suffix='.json')as f:
 f.write(json.dumps(base).encode());f.flush()
 p=subprocess.run([sys.executable,str(P),'--input',f.name],capture_output=True,timeout=30)
 assert p.returncode==0 and json.loads(p.stdout)['status']=='checked-finite-certificate'
 calls.append(dict(name='valid-file-interface',exit_code=p.returncode,result=json.loads(p.stdout)))
out=dict(schema='Theory384IndependentRoosReview-v1',status='PASS',automatic_promotions=0,
 implementation=dict(path=str(P.relative_to(Path.cwd())),bytes=P.stat().st_size,sha256=hashlib.sha256(P.read_bytes()).hexdigest()),
 independent_backward_solver_cases=len(cases),parameter_cases=cases,direct_calls=calls,
 scope='Finite specialized Roos equations modulo3^n and actual direct parser guards only; no proof of infinite module or solid realization.')
(D/'independent-service-v1.json').write_text(json.dumps(out,indent=2,sort_keys=True)+'\n')
print(json.dumps(dict(status='PASS',parameter_cases=len(cases),direct_calls=len(calls))))
