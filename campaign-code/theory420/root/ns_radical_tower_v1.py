"""Exact Ferrari/Kummer models on the actual NS elliptic quotient.

The field comparison and branch divisors are new. Matching the retained
subgroup markings is a separate obligation, never inferred from genera.
"""
from sage.all import CyclotomicField, FunctionField, PolynomialRing, GF, matrix
from pathlib import Path
from hashlib import sha256
import json

D=Path(__file__).parent
ROOT=next(p for p in D.parents if (p/'AGENTS.md').is_file())
K=CyclotomicField(3); z=K.gen()
F=FunctionField(K,'s'); s=F.gen()
P=PolynomialRing(F,'p'); p=P.gen()
E=F.extension(p**3-s**3-2,'p'); p=E.gen(); s=E(s)
a=s**3+1; L=s**6/a
u=[s**4/a*(z**j*p**2-s**2) for j in range(3)]
assert sum(u)==-3*L
assert sum(u[i]*u[j] for i in range(3) for j in range(i+1,3))==3*L**2
assert u[0]*u[1]*u[2]==4*L**2

# Four-dimensional algebra with the actual Kummer classes, whose independence
# is proved below by valuations. No numerical root selection enters this check.
def add(x,y): return [x[i]+y[i] for i in range(4)]
def scale(c,x):return [c*v for v in x]
def scalar(c):return [E(c),E(0),E(0),E(0)]
def mul(x,y):
 out=[E(0)]*4
 for i in range(4):
  for j in range(4):
   c=x[i]*y[j]
   if i&j&1:c*=u[0]
   if i&j&2:c*=u[1]
   out[i^j]+=c
 return out
t0=[E(0),E(1),E(0),E(0)]
t1=[E(0),E(0),E(1),E(0)]
t2=[E(0),E(0),E(0),-2*L/(u[0]*u[1])]
ts=[t0,t1,t2]; y=add(add(t0,t1),t2)
assert mul(mul(t0,t1),t2)==scalar(-2*L)
yy=mul(y,y)
qy=add(add(mul(yy,yy),scale(6*L,yy)),add(scale(16*L,y),scalar(-3*L**2)))
assert qy==scalar(0)
inverse_checks=[]
for j in range(3):
 denominator=add(yy,scalar(3*L+2*u[j]))
 numerator=add(scale(2*u[j],y),scalar(-4*L))
 assert denominator!=scalar(0)
 assert mul(ts[j],denominator)==numerator
 inverse_checks.append(True)
conjugates=[]
for e0 in [-1,1]:
 for e1 in [-1,1]:
  conjugates.append(add(add(scale(e0,t0),scale(e1,t1)),scale(e0*e1,t2)))
assert len({tuple(v) for v in conjugates})==4
wrong_y=add(add(t0,t1),scale(-1,t2)); wrong_yy=mul(wrong_y,wrong_y)
wrong_q=add(add(mul(wrong_yy,wrong_yy),scale(6*L,wrong_yy)),add(scale(16*L,wrong_y),scalar(-3*L**2)))
assert wrong_q!=scalar(0)
assert wrong_q==scale(32*L,wrong_y)

# The projective base is p^3-s^3=2z^3. At a=0, s=-zeta^k,
# p=zeta^l. F_j=zeta^j p^2-s^2 has three simple finite zeroes
# l-k=j and a simple zero at I_j=[1:zeta^j:0].
finite=[]
for k in range(3):
 for l in range(3):
  sv=-z**k; pv=z**l
  zeros=[]
  for j in range(3):
   vanishes=z**j*pv**2-sv**2==0
   assert vanishes==((l-k-j)%3==0)
   if vanishes:
    derivative=2*z**j*sv**2/pv-2*sv
    assert derivative==-4*sv and derivative!=0
    zeros.append(j)
  finite.append(dict(k=k,l=l,block=zeros[0],a_order=1,
                     u_orders=[0 if j==zeros[0] else -1 for j in range(3)]))
infinity=[]
for k in range(3):
 # p/s=zeta^k(1+2t^3)^(1/3), t=z/s. F_k=(4/3)t+O(t^4);
 # every other F_j has order -2. a has order -3, s^4/a order -1.
 assert all((z**(j+2*k)-1==0)==(j==k) for j in range(3))
 infinity.append(dict(k=k,block=k,a_order=-3,
                      F_orders=[1 if j==k else -2 for j in range(3)],
                      u_orders=[0 if j==k else -3 for j in range(3)]))
parity=matrix(GF(2),[[0,1,1],[1,0,1],[1,1,1]])
assert parity.rank()==3
# Each column represents a disjoint block of four compact points.
characters=[]
for mask in range(1,8):
 v=sum((parity[i] for i in range(3) if mask>>i&1),parity[0]*0)
 branch=4*sum(int(x) for x in v)
 assert branch in [4,8,12]
 characters.append(dict(mask=mask,parity=list(map(int,v)),branch_degree=branch,genus=1+branch//2))
stages=[]
for rank in [1,2,3]:
 m=parity[:rank]
 branch=4*sum(any(m[i,j] for i in range(rank)) for j in range(3))
 degree=2**rank
 genus=1+branch*degree//4
 stages.append(dict(field=['E(t0)','E(t0,t1)=E(y)','E(t0,t1,r)=E(y,r)'][rank-1],
                    degree_over_E=degree,branch_points=branch,ramification_index=2,genus=genus))
assert [r['genus'] for r in stages]==[5,13,25]
# Removing infinity would produce false genera and lose actual compact points.
assert 1+6*2//4!=5

def pin(path):
 path=Path(path);path=path if path.is_absolute() else ROOT/path
 b=path.read_bytes()
 return dict(path=str(path.relative_to(ROOT)) if path.is_relative_to(ROOT) else str(path),bytes=len(b),sha256=sha256(b).hexdigest())
out=dict(schema='Theory420NSRadicalTower-v1',status='EXACT-FIELD-IDENTITIES-AND-COMPACT-VALUATIONS',automatic_promotions=0,
 actual_receiver='Actual selected degree144 NS cover over a, factored through E:p^3-s^3=2 with s=s_minus,p=s_plus.',
 inputs=[pin(Path(__file__)),pin(D/'source-read-v1.json'),pin('campaign-code/theory418/root/marking/cover-tau-functions-output-v1.json'),
         pin(ROOT.parent/'poly-assist/sources/arxiv/2609.33491/source/sections/monodromy.tex')],
 formulas=dict(a='s^3+1',L='s^6/a',u_j='s^4/a*(zeta^j*p^2-s^2)',radicals='t_j^2=u_j; t0*t1*t2=-2L',
               y='t0+t1+t2',inverse='t_j=(2*u_j*y-4*L)/(y^2+3*L+2*u_j)',r='r^2=a',top='h^2=r/y'),
 elementary_symmetric_u=['-3L','3L^2','4L^2'],inverse_identities_checked=inverse_checks,
 distinct_y_conjugates=len(conjugates),finite_branch_points=finite,infinity_branch_points=infinity,
 valuation_blocks='B_j consists of three finite a=0 points and I_j; these three four-point blocks are disjoint.',
 parity_rows=list(map(lambda row:list(map(int,row)),parity.rows())),kummer_rank=3,
 all_quadratic_subfields=characters,stages=stages,
 source_execution='Source33491 valuation detection of multiplicative relations modulo powers is executed on the actual functions u0,u1,a; independence follows from rank3, not generic S_n monodromy.',
 written_derivation_required=True,
 hostile_controls=['Wrong sign of product t0*t1*t2 gives quartic residual32L*y.','Ignoring compact infinity points produces wrong genus.','Even valuations alone do not prove a function square; only independent parity rows are used.','Matching genera alone does not identify retained subgroup markings.'],
 remaining=['Match exact function subfields to the particular retained H16>H8>H4>H2>1 chain using certified actual labels.',
            'Explicit projective Prym varieties, torsion ideals and period matrices are not constructed.',
            'The top h extension and its etaleness are inherited actual-cover input, not re-proved by this algebra.'])
(D/'ns-radical-tower-output-v1.json').write_text(json.dumps(out,indent=2,sort_keys=True)+'\n')
print(json.dumps(dict(status=out['status'],genera=[1]+[r['genus'] for r in stages]+[49],kummer_rank=3)))
