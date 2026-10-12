from pathlib import Path
import json
from sage.all import *
D=Path(__file__).parent;R=PolynomialRing(GF(3),['y','v']);y,v=R.gens();f=v**3-v-y**4+y**2;I=R.ideal(f);t=y**3-y;rows=[]
K=GF(27,'b');P=PolynomialRing(K,'X');X=P.gen()
for j in range(3):
 u=v-2*y*y-(j+1)*y
 assert I.reduce(u**3-u-t*t+(j+1)*t)==0
 assert I.reduce(u(y+1,v+y+j)-u)==0 and t(y+1,v+y+j)==t
 roots=(X**3-X+K((j+1)**2)).roots(multiplicities=False);assert len(roots)==3
 rows.append(dict(j=j,quotient_coordinates=[str(t),str(u)],quotient_equation='u^3-u=t^2-'+str((j+1)%3)+'*t',weierstrass='T²=u³-u+'+str((j+1)**2%3),two_torsion=[[str(q),'0']for q in roots],mod2_symplectic_pair=[str(roots[0]),str(roots[1])],map_degree=3))
counts=[];powers=[]
for n in range(1,7):
 L=GF(3**n,'c');z=sum(1 for y in L if (y**4-y*y).trace()==0);num=1+3*z;counts.append(num);powers.append(3**n+1-num)
coeff=[ZZ(1)]
for n in range(1,7):
 val=-sum(coeff[n-i]*powers[i-1]for i in range(1,n+1));assert val%n==0;coeff.append(val//n)
Q=PolynomialRing(ZZ,'T');T=Q.gen();poly=sum(coeff[i]*T**i for i in range(7))
out=dict(schema='Theory390ActualASQuotientMarkings-v1',tests=[42],curve='v^3-v=y^4-y^2 over F3, unique smooth projective completion, genus3',group='A(y,v)=(y,v+1), B_j(y,v)=(y+1,v+y+j); A,B0 generate C3²',quotients=rows,point_counts=counts,L_polynomial=str(poly),factorization=str(poly.factor()),integral_2adic_decomposition='On H1(C,Z2), e_j=(1/3)sum_{g in<B_j>}g is an integral projector. Different subgroup norm products equal N_G. Sum over all four subgroup norms equals3+N_G. Since C/<A>=P1, N_A=0, hence N_G=0 and sum_j e_j=1. Thus H1(C,Z2)=direct sum pi_j^*H1(E_j,Z2), three actual rank2 summands. Norm after pullback is3; cross norm is0.',marking='Each displayed Weierstrass cubic has three simple roots (derivative=-1) inF27. Two distinct nonzero2-torsion points form a symplectic mod2 basis; their Weil pairing is-1. These are actual geometric points, not merely an abstract rank6 symplectic lattice.',hostile='Degree3 is a unit at2 but not at3. The idempotent splitting and normalized transfer cannot be moved toZ3 by dividing3. Mod2 point markings do not specify compatible lifts through every2power torsion level.',remaining='The actual geometric quotient correspondences and mod2 markings are supplied; a chosen full Tate-module marking and comparison to the original84period module remain pending.',automatic_promotions=0)
(D/'artin-schreier-actual-quotient-marking-v1.json').write_text(json.dumps(out,sort_keys=True,indent=2)+'\n');print(counts,poly)
