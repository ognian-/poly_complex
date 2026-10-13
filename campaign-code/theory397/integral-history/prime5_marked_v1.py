from pathlib import Path
from sage.all import *
from itertools import product
import json
D=Path(__file__).parent;K=GF(5**8,'a');E=EllipticCurve(K,[0,0,0,-1,0]);P=PolynomialRing(K,'x');roots=E.division_polynomial(3).roots(K,multiplicities=False);pts=[E(0)]
for x in roots:
 for y in (x**3-x).sqrt(all=True):pts.append(E(x,y))
assert len(pts)==9 and all(3*p==E(0)for p in pts)
coords=lambda p:None if p.is_zero()else[str(p[0]),str(p[1])]
frob=[pts.index(E(0)if p.is_zero()else E(p[0]**5,p[1]**5))for p in pts];marks=[(i,j)for i in range(9)for j in range(9)];F=[marks.index((frob[i],frob[j]))for i,j in marks];assert len(set(F))==81
out=dict(schema='Theory397Prime5Original81MarkedSections-v1',test=42,base_field='F_(5^8)',curve='y²=x³-x',torsion3_points=list(map(coords,pts)),puncture_marks=marks,frobenius_on_E3=frob,frobenius_on_A3=F,exact_cardinality=81,geometric_open='A=E² minus(a+A[3]) with a chosen rational translation (a=0 is recorded here; translating the original marked coset after adjoining its section gives the same construction). Since3is invertible in characteristic5, E[3] is finite etale ofdegree9 and A[3] has81 disjoint geometricsections.',graded_etale_ranks=[1,4,6,84],comparison='Over a strictly henselian mixed-characteristic(0,5)base with good j1728 reduction, adjoin the3torsion and translation section. The relative localization sequence is compatible with smooth proper basechange for A and finite etalebasechange for81sections. For ell not5 its residue term is Z_ell(-2)^81/diagonal withrank80.',guard='This is a marked characteristic5 realization and etale comparison, not an integral Betti-to-characteristic3 map, not preservation of the characteristic3deck64module, and not a CM15Hodgecorrespondence. Characteristic3collapse remains unchanged.',next='Construct an explicit comparison of the named original integral85cycles with these81specializedsectionlabels, including Galois and cup actions; etale ranks alone are not that matrix.',automatic_promotions=0)
(D/'prime5-original81-sections-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('actual3torsion',len(pts),'A3sections',len(marks),flush=True)
