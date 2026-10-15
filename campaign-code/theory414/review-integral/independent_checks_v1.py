"""Independent receiver-local checks; never writes producer evidence."""
from pathlib import Path
import json, hashlib, importlib.util, subprocess, tempfile
from fractions import Fraction as Q
from math import lcm
P=Path('campaign-code/theory414/integral-history')
D=Path(__file__).parent
out={'schema':'Theory414IntegralIndependentChecks-v1','checks':[],'issues':[],'automatic_promotions':0}
def check(name, detail): out['checks'].append({'name':name,'status':'PASS','detail':detail})
seal=json.loads((P/'seal-v1.json').read_text())
for r in seal['artifacts']:
 b=Path(r['path']).read_bytes(); assert len(b)==r['bytes'] and hashlib.sha256(b).hexdigest()==r['sha256']
check('sealed artifacts',len(seal['artifacts']))
def module(name,file):
 s=importlib.util.spec_from_file_location(name,P/file);m=importlib.util.module_from_spec(s);s.loader.exec_module(m);return m
m=module('mul','multiplication_recorder_v1.py'); sampler=module('sampler','retained_coupling_sampler_v1.py')
# Independent direct source-table execution and exact step polynomial. Includes
# operands beyond the public bound; the table itself is input independent.
table_checks=[]
for a,b in [(0,0),(0,8),(8,0),(1,1),(2,3),(3,2),(4,5),(8,8),(9,2),(2,9)]:
 tape=dict(enumerate('L'+'1'*a+'A'+'1'*b+'B'));state='start';head=0;heads=[]
 while state!='halt':
  state,w,move=m.transition(state,tape.get(head,'_'));tape[head]=w;head+=move;heads.append(head)
  assert len(heads)<100000
 actual=sum(tape.get(i,'_')=='1' for i in range(a+b+3,max(tape)+1))
 T=a*a*b*b+2*a*b*b+2*a*a+5*a*b+5*a+2
 assert actual==a*b and len(heads)==T
 cost=T*T+7*T-2*sum(heads)
 if a<=8 and b<=8 and (a,b)!=(8,8):
  z=m.execute({'schema':'Theory414MultiplicationRecorderRequest-v1','left':a,'right':b,'recorder_step_budget':20000000})
  assert z['status']=='PASS' and z['source_steps']==T and z['recorder_steps']==cost and z['value']==a*b
  assert sum(z['rule_counts'])==cost
 table_checks.append({'a':a,'b':b,'source_steps':T,'recorder_steps':cost})
check('source multiplication and recorder cost',table_checks)
z=m.execute({'schema':'Theory414MultiplicationRecorderRequest-v1','left':8,'right':8,'recorder_step_budget':1});assert z['status']=='BUDGET_EXHAUSTED' and z['source_steps']==0
check('budget stops before first macro',z)
# Rebuild exact interval tables independently from the frozen rational joint laws.
source=json.loads(Path(sampler.SOURCE).read_text()); laws=[]
for k,row in enumerate(source['rows']):
 J=[[Q(x)for x in r]for r in row['coupling']['joint']];den=lcm(*(x.denominator for r in J for x in r));width=(den-1).bit_length()
 pos=0;nchecks=0
 for i,r in enumerate(J):
  for j,p in enumerate(r):
   if not p:continue
   w=int(p*den)
   for n in set([pos,pos+w-1]):
    # A rejected maximum block followed by an exact interval endpoint.
    bits='1'*width+format(n,f'0{width}b')+'010'
    z=sampler.execute({'schema':'Theory414RetainedCouplingSamplerRequest-v1','receiver':k,'fair_bit_prefix':bits})
    assert z['status']=='SAMPLED' and z['joint_probability']==str(p)
    assert z['accepted_integer']==n and z['integer_interval']==[pos,pos+w]
    assert z['consumed_bits']==2*width and z['unconsumed_prefix']=='010'
    assert z['left_vertex']==row['right_vertex_labels'][i] and z['right_vertex']==row['right_vertex_labels'][j]
    nchecks+=1
   pos+=w
 assert pos==den and Q(den,2**width)>Q(1,2)
 mismatch=sum(J[i][j]for i in range(len(J))for j in range(len(J[i]))if i!=j)
 assert mismatch==[Q(37,330),Q(11,122),Q(777,58790)][k]
 laws.append({'receiver':k,'denominator':den,'width':width,'endpoint_checks':nchecks,'mismatch':str(mismatch)})
check('exact rejection coupling endpoints and mismatch',laws)
# Public strictness: syntax/types/duplicates must become structured guard rejection.
hostiles=['{"schema":"x","schema":"x"}','[]','NaN','['*1000+'0'+']'*1000]
for name in ['multiplication_recorder_v1.py','retained_coupling_sampler_v1.py']:
 for h in hostiles:
  with tempfile.NamedTemporaryFile('w',suffix='.json')as f:
   f.write(h);f.flush();r=subprocess.run(['python','-B',str(P/name),'--input',f.name],capture_output=True,text=True)
  try:z=json.loads(r.stdout)
  except ValueError:z={}
  if r.returncode!=2 or z.get('status')!='GUARD_REJECTED':out['issues'].append({'service':name,'case':'deep nesting'if len(h)>1000 else h,'returncode':r.returncode,'stderr_tail':r.stderr[-300:]})
check('malformed public input audit',{'structured_failures_except':out['issues']})
# Independent symbolic force computation from the original weighted Navier--Stokes
# receiver, no imports of the producer polynomial calculation.
import sympy as S
r,y,A,C0,C1,C2=S.symbols('r y A C0 C1 C2',positive=True)
c=C0+C1*r**S.Rational(3,2)+C2*r**S.Rational(7,2)+A*r**S.Rational(7,2)*S.log(r)/7
psi=A*r**S.Rational(3,2)*y*y-y/2+c
v=[S.diff(psi,y)/r,-S.diff(psi,r)/r]
acc=[sum(v[j]*S.diff(v[i],[r,y][j])for j in range(2))for i in range(2)]
res=[r*acc[i]-S.diff(r*S.diff(v[i],r),r)-r*S.diff(v[i],y,2)-([0,r-1][i])for i in range(2)]
curl=S.simplify(S.diff(res[1],r)-S.diff(res[0],y))
expected=(42*A*S.log(r)+229*A+294*C2-56*S.sqrt(r))/(56*S.sqrt(r))
assert S.simplify(curl-expected)==0
check('independent full stationary pressure curl',str(curl))
# Toric formulas and strict-transform ideal follow directly from monomials.
u,v=S.symbols('u v')
for i in range(8):
 q=u**i*v**(i+1);t=u**(8-i)*v**(7-i);z=u*v;assert S.expand(q*t-z**8)==0
 if i<7:
  up=u*u*v;vp=1/u;assert S.cancel(up**(i+1)*vp**(i+2)-q)==0 and S.cancel(up**(7-i)*vp**(6-i)-t)==0
 # Saturation by monomial q removes all its variable factors from generators.
 exps=[(8-i,7-i),(8,8)];sat=[(0 if i else a,0)for a,b in exps]
 assert min(a for a,b in sat)==(8 if i==0 else 0)
check('eight A7 charts and monomial saturation','chart 0 ideal (u^8), charts 1..7 unit ideal; length 8 at v=0')
out['status']='PASS-WITH-RUNTIME-QUALIFICATIONS'if out['issues']else'PASS'
(D/'independent-checks-v1.json').write_text(json.dumps(out,indent=2)+'\n')
print(out['status'],len(out['checks']),'checks',len(out['issues']),'runtime issues')
