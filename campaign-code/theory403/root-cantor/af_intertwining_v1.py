"""Explicit positive Bratteli realization and compatible cylinder embedding."""
from fractions import Fraction as Q
from math import lcm, factorial
from pathlib import Path
import json,hashlib
D=Path(__file__).parent
delta=Q(1,5)
def matmul(A,B):return [[sum(a*b for a,b in zip(row,col)) for col in zip(*B)] for row in A]
def mix(d,e):return [[(1-e if i==j else 0)+e/d for j in range(d)]for i in range(d)]
def denom(A):return lcm(*(q.denominator for r in A for q in r))
stages=[];prev=None;qprev=1
for n in range(1,5):
 d=4*3**(n-1);e=Q(1,n+5);T=mix(d,e);Ti=mix(d,-e/(1-e));rho=mix(d,delta)
 C=matmul(Ti,rho)
 assert min(x for r in C for x in r)>0 and all(sum(r)==1 for r in C)
 if prev:
  dp=len(prev['T']);R=[[Q(int(i//3==j))for j in range(dp)]for i in range(d)]
  B=matmul(matmul(Ti,R),prev['T'])
  assert min(x for r in B for x in r)>0
  assert matmul(B,prev['C'])==matmul(C,R)
  q=qprev*denom(B)*denom(Ti)*denom(C)*factorial(n+6)
  M=[[int(Q(q,qprev)*x) for x in row]for row in B]
  assert all(Q(m)*qprev==q*x for row,ms in zip(B,M)for x,m in zip(row,ms))
  assert all(sum(ms)*qprev==q for ms in M)
 else:
  q=denom(Ti)*denom(C)*factorial(n+6);M=None
 ranks=[[int(q*x)for x in row]for row in C]
 assert all(Q(k)==q*x for row,rs in zip(C,ranks)for x,k in zip(row,rs))
 # These ranks specify actual diagonal projections in every summand M_q.
 intervals=[]
 for row in ranks:
  pos=0;rr=[]
  for k in row:rr.append([pos,pos+k]);pos+=k
  assert pos==q;intervals.append(rr)
 stages.append(dict(depth=n,cylinders=d,epsilon=str(e),matrix_size=q,connecting_multiplicities=M,diagonal_projection_intervals=intervals,commuting_square_verified=prev is not None))
 prev=dict(T=T,C=C);qprev=q
source=Path('campaign-code/theory397/root/sources/gardella-tracial-amenability-2024.html')
out=dict(schema='Theory403ExplicitSimpleAFIntertwining-v1',automatic_promotions=0,source=dict(path=str(source),sha256=hashlib.sha256(source.read_bytes()).hexdigest(),window='Example2.11 strict dimension group and AF lift'),delta=str(delta),stages=stages,all_depth_construction='A_n=directsum_(d_n) M_(q_n), d_n=4*3^(n-1), epsilon_n=1/(n+5), T_n=(1-epsilon_n)I+epsilon_n P_n. B_n=T_(n+1)^(-1) R_n T_n has strictly positive rational entries. Choose q_(n+1)/q_n to clear their denominators and all inverse T and rho ranks, and include(n+7)! as in code. Multiplicities(q_(n+1)/q_n)B_n define unital *-embeddings.',chosen_cylinder_map='At depthn use diagonal projections with ranks q_n T_n^(-1)rho_delta(e_w). At each next stage, conjugate the target connecting embedding by the canonical colour-matching permutation so that it agrees with the sum of child projections. Match equal-colour positions in increasing order; ranks agree by B_n C_n=C_(n+1)R_n. This finite interval algorithm specifies the permutation without materializing gigantic matrices.',limit='The compatible maps induce a unital injective *-homomorphism C(X)→A. Injectivity follows from positive rank of every nonempty cylinder projection. Every connecting multiplicity is positive, so A is simple AF.',dimension_group='Stage normalized ranks x map to T_n x in C(X,Q_discrete). This identifies K0(A) with all rational locallyconstant functions: factorial factors clear each fixed rational denominator and inverse-T denominators. Every nonzero stage positive maps strictly positive. Conversely for strictly positive f, T_n^(-1)f is positive for sufficiently small epsilon_n, so the cone is exactly strict positive union0; order unit1.',state='nu T_n=nu, hence the chosen normalized uniform traces are compatible and the induced trace restricts to nu on C(X).',action_hostile='OnK0, rho_delta alpha_a(1_[a])−alpha_a rho_delta(1_[a])=−delta/6. The selected trace is notF2-invariant. No equivariant lifting of this embedding, original PF core identification or scalar-heat intertwining is supplied.',authority='Explicit finite exact checks plus all-depth written construction; root review required.',native_composable=False)
(D/'af-intertwining-v1.json').write_text(json.dumps(out,indent=2,sort_keys=True)+'\n')
print('PASS4 actual finite AF stages,3 exact commuting squares; all-depth constructive lift retained')
