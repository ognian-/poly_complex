from sage.all import *
from itertools import combinations
from pathlib import Path
import json,time
P=Path(__file__).parent;start=time.time();src=json.load(open('theory329-scroll-receiver.json'));R=PolynomialRing(QQ,6,'x');x=R.gens();F=R(src['integral_cubic']);rows=[]
for piv in combinations(range(5),3):
 rest=[k for k in range(5)if k not in piv];A=PolynomialRing(QQ,6,'a');aa=A.gens();T=PolynomialRing(A,3,'s');ss=T.gens();coords=[T(0)]*6
 for j,k in enumerate(piv):coords[k]=ss[j]
 for i,k in enumerate(rest):coords[k]=sum(aa[3*i+j]*ss[j]for j in range(3))
 coords[5]=coords[4];coords[4]=T(0)
 p=F(*coords);equations=p.coefficients();I=A.ideal(equations);G=I.groebner_basis();unit=list(G)==[A(1)]
 row={'pivot':list(piv),'coordinates':list(map(str,coords)),'coefficient_equations':list(map(str,equations)),'Groebner_basis':list(map(str,G)),'no_plane_in_chart':unit}
 if unit:
  cert=list(A(1).lift(I));assert sum(f*g for f,g in zip(cert,equations))==1;row['unit_certificate']=list(map(str,cert))
 rows.append(row);print(piv,unit,flush=True)
out={'schema':'Theory406CubicChangedHyperplanePlaneSearch-v1','receiver':'Literal cubic329, all projective planes contained in hyperplane x4=0','scope':'All10standardGrassmanncharts onGr(3,5), overQbar; excludesno planeoutside thishyperplane andno generalhigherdegree surface','rows':rows,'all_charts_empty':all(r['no_plane_in_chart']for r in rows),'automatic_promotions':0,'seconds':time.time()-start};(P/'cubic-newplane-output-v1.json').write_text(json.dumps(out,indent=2)+'\n')
