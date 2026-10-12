"""Exact cyclotomic orbit norms and the actual two-sheet module comparison."""
from pathlib import Path
from hashlib import sha256
import json
from sage.all import PolynomialRing,QQ,ZZ,euler_phi,moebius,matrix,identity_matrix,vector
R=Path(__file__).resolve().parents[3];P=PolynomialRing(QQ,'x');x=P.gen()
rows=[]
for n,q in [(11,3),(15,17),(19,3),(9,2)]:
 m=int(euler_phi(n)//2);res=[pow(q,j,n) for j in range(m)];pairs={min(a,(-a)%n) for a in res};assert len(pairs)==m
 norm=-sum(x**a+x**((-a)%n) for a in res);rem=norm%P.cyclotomic_polynomial(n);assert rem==-moebius(n)
 rows.append(dict(n=n,q=q,inverse_pair_orbit=res,m=m,primitive_cyclotomic_norm=str(rem),mobius=int(moebius(n)),theta_norm_up_to_sign=abs(moebius(n))==1))
norm15=-sum(x**pow(17,j,15)+x**((-pow(17,j,15))%15) for j in range(4))
full={str(d):str(norm15%P.cyclotomic_polynomial(d)) for d in [3,5,15]};assert full=={'3':'4','5':'2','15':'-1'}
nonprimitive=-sum(x**((3*pow(17,j,15))%15)+x**((-3*pow(17,j,15))%15) for j in range(4)); nonprimitive=nonprimitive%P.cyclotomic_polynomial(15);assert nonprimitive==2
S=matrix(ZZ,[[0,1],[1,0]]);theta=vector(ZZ,[1,1]);b=vector(ZZ,[1,0]);assert (identity_matrix(ZZ,2)+S)*b==theta
out=dict(schema='Theory389OrbitNormCrosslineExact-v1',cyclotomic_comparisons=rows,whole_C15_nonprimitive_hostile=full,nonprimitive_a3_norm=str(nonprimitive),
 two_sheet_module=dict(action=[list(r) for r in S.rows()],theta=list(theta),b=list(b),invariant_dual_degree_ideal=2,source='Actual geometric Rees two-sheet extension has two copies of this swap module.'),
 actual_CM11='Existing reviewed signed divisor B=2Theta-(1+zeta^5)^*Theta has this n11/q3 norm; see independent CM11 review.',
 other_CM_receivers_instantiated=False,automatic_promotions=0)
p=R/'campaign-code/theory389/root/orbit-norm-exact-v1.json';p.write_text(json.dumps(out,indent=2,default=str)+'\n');print(json.dumps({'status':'PASS','cyclotomic_cases':len(rows),'whole_C15_guard':full,'new_CM15_CM19_geometric_construction':False}))
