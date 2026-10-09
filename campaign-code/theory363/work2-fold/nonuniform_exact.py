"""Exact full-input sink-mismatch receiver. Barycentric LP proposes support only."""
import sys,json
from pathlib import Path
from fractions import Fraction as Q
import numpy as np
from scipy.optimize import linprog
from sage.all import matrix,vector,QQ
sys.path.insert(0,str(Path.cwd()/'apoly'))
sys.path.insert(0,str(Path.cwd()/'campaign-code/theory361/work2-frontier'))
import theory348_integral as n
import theory349_integral as p
import theory359_work2 as w
import theory360_group_higher as inherited
OUT=Path(__file__).resolve().parent
B0,B1,L,R=inherited.stars();B2=w.star(2)
def enc(v):return [[int(i),str(x)] for i,x in sorted(v.items()) if x]
def dec(v):return {int(i):Q(x) for i,x in v if Q(x)}
def add(*args):return n.add(*args)
def phase(a,b):return add(({i:B0[i]*v for i,v in a.items()},1),({j:-B1[j]*v for j,v in b.items()},1))
def coefficients(a,b):return [a.get(i,Q(0)) for i in L]+[b.get(j,Q(0)) for j in R]
def atoms():
 rows=[]
 old=json.load(open('campaign-code/theory361/work2-frontier/mixed-pair-certificates.json'))
 for k,r in enumerate(old):
  i,j=map(int,r['name'].split('-')[-2:]);rows.append(dict(name='inherited-'+r['name'],a={i:Q(1)},b={j:Q(1)},g=dec(r['g']),h=dec(r['h']),radius=Q(r['exact_upper']),source='admitted predecessor input'))
 for r in json.load(open(OUT/'mismatch-cut-vertices-v1.json')):
  assert r['formula_upper_verified'];rows.append(dict(name=r['name'],a=dec(r['a']),b=dec(r['b']),g=dec(r['g']),h=dec(r['h']),radius=Q(1,8),source='new exact cutvertex'))
 return rows
ATOMS=atoms()
def construct(a,b,f,h0,J0):
 if set(a)!=set(L) or set(b)!=set(R) or any(type(v) not in (int,Q) or v<0 for v in list(a.values())+list(b.values())):raise ValueError('literal all14 nonnegative exact amplitudes')
 T=sum(a.values(),Q(0));D=a[0]-b[8]
 if T<=0 or sum(b.values(),Q(0))!=T or T+abs(D)>Q(1,2):raise ValueError('balanced positive total and centered14cut guard')
 base=phase(a,b)
 n.chain_guard(3,f,integral=False);n.chain_guard(2,h0,integral=False);n.chain_guard(3,J0,integral=True)
 if f!=add((base,1),(p.arithmetic_delta(2,h0),1),(J0,1)):raise ValueError('actual complete f,h0,J0 identity')
 cone='middle' if abs(D)<=3*T/4 else 'positive' if D>0 else 'negative'
 pool=[]
 for r in ATOMS:
  d=r['a'].get(0,Q(0))-r['b'].get(8,Q(0))
  if (cone=='middle' and abs(d)<=Q(3,4)) or (cone=='positive' and d>=Q(3,4)) or (cone=='negative' and d<=Q(-3,4)):pool.append(r)
 M=matrix(QQ,[coefficients(r['a'],r['b']) for r in pool]).transpose();rhs=vector(QQ,coefficients(a,b))
 proposal=linprog(np.zeros(len(pool)),A_eq=np.array(M,dtype=float),b_eq=np.array(rhs,dtype=float),bounds=(0,None),method='highs')
 if not proposal.success:raise ArithmeticError('proposal failed; no theorem-level impossibility')
 support=[i for i,v in enumerate(proposal.x) if v>1e-9]
 weights=M.matrix_from_columns(support).solve_right(rhs)
 if any(x<0 for x in weights) or M.matrix_from_columns(support)*weights!=rhs:raise ArithmeticError('exact nonnegative barycentric identity')
 selected=[(pool[i],Q(str(v))) for i,v in zip(support,weights) if v]
 g=add(*[(r['g'],v) for r,v in selected]);hp=add(*[(r['h'],v) for r,v in selected]);h=add((hp,1),(h0,-1));J={i:-v for i,v in J0.items()}
 target=max(T/8,(T+abs(D))/14)
 assert p.arithmetic_delta(2,hp)==add((g,1),(base,-1))
 assert g==add((f,1),(p.arithmetic_delta(2,h),1),(J,1))
 assert all((p.periods(g)[k]-v).denominator==1 for k,v in p.periods(f).items())
 c=B0 if cone=='middle' else add((B1,-1),(B2,-1)) if cone=='positive' else add((B0,1),(B2,1))
 assert not n.boundary(3,c)
 value=n.evaluate(f,c);bound=abs(p.centered(value))/sum(abs(v) for v in c.values())
 assert bound==target==n.inf_norm(g)
 return dict(schema='Theory363SinkMismatchConstruction-v1',automatic_promotions=0,authority='advisory exact construction and written general proof',cone=cone,a=enc(a),b=enc(b),T=str(T),D=str(D),f=enc(f),h0=enc(h0),J0=enc(J0),g=enc(g),h=enc(h),J=enc(J),lower_cycle=enc(c),dual_l1=sum(abs(v) for v in c.values()),input_dual_period=str(value),centered_dual_period=str(p.centered(value)),optimum=str(target),all324equations=True,all85periods=True,primitive_dimension=486,barycentric_weights=[dict(atom=r['name'],weight=str(v),radius=str(r['radius'])) for r,v in selected],scipy_authority='support proposal only; exact rational positivity/marginals and full native equations decisive')

def distributed(special,total,keys):
 weights=[1,2,3,5,7,11];restkeys=[i for i in keys if i!=special];den=sum(weights)
 return {i:total*Q(wt,den) for i,wt in zip(restkeys,weights)}
if __name__=='__main__':
 cases=[]
 for k,(A,B) in enumerate([(Q(19,100),Q(1,100)),(Q(1,100),Q(19,100)),(Q(11,100),Q(3,100)),(Q(9,100),Q(9,100))]):
  T=Q(1,5);a=distributed(0,T-A,L);a[0]=A;b=distributed(8,T-B,R);b[8]=B
  base=phase(a,b);h0={i:Q((i*23+7)%43-21,71) for i in range(486) if (i*23+7)%43!=21};J0={i:(i*17+3)%19-9 for i in range(324) if (i*17+3)%19!=9};f=add((base,1),(p.arithmetic_delta(2,h0),1),(J0,1))
  r=construct(a,b,f,h0,J0);cases.append(r);print(k,r['cone'],r['optimum'],len(r['barycentric_weights']),flush=True)
 (OUT/'sink-mismatch-dense-fixtures-v1.json').write_text(json.dumps(cases,indent=2)+'\n')
 guard=[]
 r=cases[0];a=dec(r['a']);b=dec(r['b']);f=dec(r['f']);h0=dec(r['h0']);J0={i:int(Q(v)) for i,v in r['J0']}
 try:construct(a,b,add((f,1),({317:Q(1,101)},1)),h0,J0)
 except ValueError as e:guard.append(dict(hostile='changed f coordinate317 without complete primitive/integer operand',rejected=str(e)))
 try:construct({i:4*v for i,v in a.items()},{i:4*v for i,v in b.items()},f,h0,J0)
 except ValueError as e:guard.append(dict(hostile='uncentered14cut',rejected=str(e)))
 (OUT/'sink-mismatch-hostiles-v1.json').write_text(json.dumps(guard,indent=2)+'\n')
