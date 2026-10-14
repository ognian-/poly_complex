from sage.all import *
from pathlib import Path
from collections import Counter
import json
D=Path(__file__).parent
counts=[];sums=[]
for n in range(1,7):
 K=GF(3**n,'z');image=Counter(v**3-v for v in K);N=1+sum(image[y**4-y**2]for y in K);counts.append(int(N));sums.append(3**n+1-N)
# det(T-F)=T6+c1T5+...+c6 by exact Newton identities.
c=[ZZ(1)]
for k in range(1,7):c.append(-sum(c[k-j]*sums[j-1]for j in range(1,k+1))/k);assert c[-1]in ZZ
P=PolynomialRing(ZZ,'T');T=P.gen();poly=sum(c[i]*T**(6-i)for i in range(7));assert c[6]==27
out={'schema':'Theory404ActualASWeilCrystallineConstraint-v1','curve':'v³−v=y⁴−y² overF3, onepointatinfinity','counts_F3_through_F729':counts,'Frobenius_power_sums':list(map(int,sums)),'actual_Frobenius_characteristic_polynomial':str(poly),'factorization':str(poly.factor()),'Newton_polygon_vertices':[[6-i,str(c[i].valuation(3))]for i in range(7)if c[i]],'source_binding':'Perfect-field Dieudonne equivalence and actual isogeny functoriality constrain embedded F,V by this characteristic polynomial; arbitrary Smith normal form is insufficient.','hostile':'diag(1,1,1,3,3,3) is the isogeny Smith normalform, not Frobenius; its polynomial(T−1)^3(T−3)^3 differs from actualcurve polynomial.','remaining':'Actualembedded integral deRham crystalline basis, isogenyPhi/Psi matrices and F/V integralcompatibility; counts do not selectthese matrices or a characteristiczero nearby adapter.','automatic_promotions':0}
(D/'as-weil-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS actualAS counts',counts,'Weil',poly.factor())
