from pathlib import Path
import itertools
import json,sys
from sage.all import *
ROOT=Path(__file__).resolve().parents[3];sys.path.insert(0,str(ROOT));sys.path.insert(0,str(ROOT/'campaign-code/theory436/octic'))
import orbit_core_v1 as core
from apoly import theory293_hodge as old
import sympy as sp
K,L,R,x,F,z,c,s,D,PS=core.setup();ii=z*z
C=old.special_cycles()['initial_residue_columns'];chars=[tuple(a)for a in old.CHARACTERS]
def evaluate(co):
 p=sp.Poly(sp.expand(co),old.a,old.ZETA)
 return sum(QQ(str(q))*c**i*z**j for(i,j),q in p.terms())
M=matrix(L,C.rows,C.cols,[evaluate(q)for q in list(C)])
inds=[j for j,a in enumerate(chars)if any(M[j,k] for k in range(4))]
alphas=[chars[j]for j in inds];M=M.matrix_from_rows(inds)
assert len(alphas)==4 and all(a[0]+a[2]!=8 for a in alphas)
Cs=[4*s if sorted(a)==[1,1,5,5,6,6]else 2*s for a in alphas]
assert all(sorted(a)in([1,1,5,5,6,6],[2,2,3,3,7,7])for a in alphas)
weights=[Cs[j]*z**(-(a[2]+a[5])//2)*prod(1-z**(-q)for q in a)/(2*ii*8**6)for j,a in enumerate(alphas)]
patterns={}
for a in itertools.product(range(8),repeat=5):
 key=tuple(sum(u*v for u,v in zip(alpha[1:],a))%8 for alpha in alphas)
 patterns.setdefault(key,a)
P=matrix(QQ,4,len(patterns),lambda row,col:QQ(sum(M[j,row]*weights[j]*z**list(patterns)[col][j]for j in range(4))))
V=matrix(QQ,[[1,0,1,-1],[0,1,1,1]])
PV=V*P
# A degree-one plane is disjoint in character support, hence contributes zero.
P=P.augment(matrix(QQ,4,1));PV=PV.augment(matrix(QQ,2,1))
def period_dual(P):
 den=P.denominator();J=matrix(ZZ,den*P.transpose()).row_module().basis_matrix().change_ring(QQ)/den
 Sat=J.inverse().transpose()
 assert all(v in ZZ for v in (Sat*P).list())
 return J,Sat
J4,S4=period_dual(P);J2,S2=period_dual(PV)
G2=V*32*V.transpose()
rows=lambda A:[[str(q)for q in r]for r in A.rows()]
out=dict(schema='Theory438MovingPlanePham-v1',status='PASS',automatic_promotions=0,characters=alphas,Pham_phases=list(patterns.values()),all_affine_patterns_exhausted=len(patterns),old_ABCD_periods=rows(P),V1_periods=rows(PV),old_ABCD_period_row_lattice=rows(J4),old_ABCD_ambient_integral_basis=rows(S4),V1_period_row_lattice=rows(J2),V1_ambient_integral_basis_in_v1_v2=rows(S2),V1_Gram=rows(G2),V1_ambient_integral_Gram=rows(S2*G2*S2.transpose()),projective_plane='x2=x0,x5=x3,x4=eta*x1; degree1; zero pairing by disjoint character support',authority='Exact periods plus cited projective generation argument, root review required',integral_Chow_realization_claimed=False)
Path('campaign-code/theory438/moving/plane-period-output-v1.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps({k:out[k]for k in ['status','all_affine_patterns_exhausted','old_ABCD_period_row_lattice','old_ABCD_ambient_integral_basis','V1_period_row_lattice','V1_ambient_integral_basis_in_v1_v2','V1_ambient_integral_Gram']},indent=2))
