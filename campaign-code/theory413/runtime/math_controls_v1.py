from pathlib import Path
from hashlib import sha256
from fractions import Fraction as Q
from math import gcd
import json,subprocess,importlib.util,gzip
D=Path(__file__).resolve().parent;R=D.parents[2]
def pin(p):
 p=Path(p);p=p if p.is_absolute()else R/p;b=p.read_bytes();return dict(path=str(p.relative_to(R)),bytes=len(b),sha256=sha256(b).hexdigest())
def dump(n,x):
 p=D/n;p.parent.mkdir(parents=True,exist_ok=True);p.write_text(json.dumps(x,indent=2,sort_keys=True)+'\n');return pin(p)
services={s['family']:s for s in json.loads((D/'candidate-service-contract-proposals-v1.json').read_text())['services']}
requests=[('linear-zero', 'linear',dict(schema='Theory413LinearRecorderRequest-v1',coefficients=[0,0],operands=['101'*19,'11'])),('linear-maxcarry','linear',dict(schema='Theory413LinearRecorderRequest-v1',coefficients=[15]*8,operands=['1'*257]*8)),('coupling-two-state','coupling',dict(schema='Theory413FiniteCouplingRequest-v1',p=['1/7','6/7'],q=['4/9','5/9'])),('coupling-disjoint','coupling',dict(schema='Theory413FiniteCouplingRequest-v1',p=['1/2','1/2','0'],q=['0','0','1'])),('monodromy-prime','monodromy',dict(schema='Theory413ARootMonodromyRequest-v1',receiver='complex-XY-equals-z^r-minus-s^m',r=7,winding=3))]
plan=dump('math-controls-frozen-v1.json',dict(schema='Theory413MathControlPlan-v1',automatic_promotions=0,before_execution=True,cases=[dict(case=n,family=f,request=z)for n,f,z in requests],authority='Separately implemented direct calculations by the runtime author, not an independent reviewer.'))
rows=[]
for name,f,z in requests:
 req=dump('requests/'+name+'-v1.json',z);s=services[f];cmd=['python3','-B',s['implementation']['path'],'--input',req['path']];p=subprocess.run(cmd,cwd=R,capture_output=True,timeout=45);assert p.returncode==0,(name,p.stderr,p.stdout);out=json.loads(p.stdout);op=dump('responses/'+name+'-v1.json',out)
 if f=='linear':
  n=max(map(len,z['operands']));total=sum(c*int(a,2)for c,a in zip(z['coefficients'],z['operands']));k=max(1,(total>>n).bit_length());N=n+k
  # Derive from right-moving head/frontier gaps; final halting step is stationary.
  counts=[N,N,1,N,N,N+1,N]
  assert out['value']==bin(total)[2:] and out['source_steps']==N and out['rule_counts']==counts and out['recorder_steps']==sum(counts)==6*N+2
  math=dict(width=n,carry_tail=k,total_bits=total.bit_length(),source_steps=N,derived_seven_rule_counts=counts,derived_literal_cost=6*N+2,wrong_cost_6N_rejected=(out['recorder_steps']!=6*N))
 elif f=='coupling':
  a=list(map(Q,z['p']));b=list(map(Q,z['q']));J=[[Q(v)for v in row]for row in out['joint']];diag=sum(J[i][i]for i in range(len(a)));upper=sum(min(x,y)for x,y in zip(a,b))
  assert all(v>=0 for row in J for v in row)and [sum(row)for row in J]==a and [sum(J[i][j]for i in range(len(a)))for j in range(len(a))]==b and diag==upper
  math=dict(exact_diagonal=str(diag),universal_diagonal_upper_bound=str(upper),bound_attained=True,random_primitive=False)
  if len(a)==2:
   lo=max(Q(0),a[0]+b[0]-1);hi=min(a[0],b[0]);maximum=1-a[0]-b[0]+2*hi;assert maximum==diag
   math.update(independent_transport_interval=list(map(str,[lo,hi])),linear_objective='1-p0-q0+2*J00',maximum_at_right_endpoint=str(maximum))
 else:
  # Rebuild the action by literal permutation of r coordinates, then project the root basis.
  r,m=z['r'],z['winding'];n=r-1;permutation=[(j+m)%r for j in range(r)];C=[]
  for i in range(n):C.append([int(permutation[j]==i)-int(permutation[-1]==i)for j in range(n)])
  assert C==out['monodromy_matrix'];I=[[int(i==j)for j in range(n)]for i in range(n)];M=I
  def mul(A,B):return[[sum(A[i][k]*B[k][j]for k in range(n))for j in range(n)]for i in range(n)]
  order=None
  for k in range(1,r+1):
   M=mul(M,C)
   if M==I:order=k;break
  assert order==r//gcd(r,m)==out['monodromy_order']
  # Newton identities reconstruct determinant coefficients from power traces.
  e=[1];power=I;traces=[]
  for k in range(1,n+1):
   power=mul(power,C);traces.append(sum(power[i][i]for i in range(n)));v=sum((-1)**(j-1)*e[k-j]*traces[j-1]for j in range(1,k+1));assert v%k==0;e.append(v//k)
  coeff=[(-1)**(n-j)*e[n-j]for j in range(n+1)];assert coeff==out['characteristic_polynomial_ascending']
  math=dict(permutation=permutation,least_positive_order=order,power_traces=traces,Newton_characteristic_coefficients=coeff)
 rows.append(dict(case=name,family=f,request=req,response=op,command=cmd,exit_code=p.returncode,direct_reconstruction=math));print(name,'PASS',flush=True)
dump('direct-math-controls-v1.json',dict(schema='Theory413RuntimeDirectMathControls-v1',status='PASS',automatic_promotions=0,frozen_plan=plan,rows=rows,independent_reviewer=False,authority='Alternative finite computations by runtime author; independent campaign review remains required.'))
