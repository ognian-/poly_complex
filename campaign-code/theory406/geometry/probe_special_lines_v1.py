from sage.all import *
from pathlib import Path
import json
D=Path(__file__).parent;K=CyclotomicField(12);zz=K.gen();R=PolynomialRing(K,names=('r','s','u'));r,s,u=R.gens();ii=zz**3;lines=[]
for family in ['A','B','C']:
 for j in range(6):
  a=zz**(2*j+(family=='B'))
  for ep in [1,-1]:
   linear=u-a*s if family=='A' else u-a*r if family=='B' else r-a*s
   cubic=ep*r**3 if family=='A' else ep*ii*s**3 if family=='B' else ep*u**3
   # exact identity on projective line
   rem=(cubic*cubic-r**6+s**6-u**6).reduce([linear]);assert rem==0
   lines.append({'family':family,'index':j,'sign':ep,'linear':linear,'cubic':cubic})
def intersect(i,j):
 if i==j:return -2
 a,b=lines[i],lines[j]
 m=matrix(K,[[p.monomial_coefficient(v)for v in [r,s,u]]for p in [a['linear'],b['linear']]])
 if m.rank()==1:return 3
 v=m.right_kernel().basis()[0]
 av,bv=a['cubic'](*v),b['cubic'](*v)
 assert av!=0 or av!=bv # distinct projected lines do not both lift through branch
 return 1 if av==bv else 0
G=matrix(ZZ,36,36,intersect);H=G[:24,:24]
sel=[]
for i in range(24):
 jj=sel+[i]
 if H.matrix_from_rows_and_columns(jj,jj).rank()==len(jj):sel=jj
print('ranks24,36',H.rank(),G.rank(),'sel',sel,flush=True)
out={'schema':'Theory406SpecialFermatLinePortfolio-v1','receiver':'a=1/3 K3 after explicit algebraic linear/rescaling coordinate transformation','field':'Q(zeta12) for normalized Fermat receiver; original inverse scaling field retained separately','surface':'v²=r6−s6+u6','coordinate_transform':'k²=−3,g²=1/(108k),h6=−g²;r=z+k t,s=z−k t,U=u/h,v=V/g','lines':[{'family':a['family'],'index':a['index'],'sign':a['sign'],'saturated_ideal':[str(a['linear']),'v−('+str(a['cubic'])+')']}for a in lines],'multiplicity':1,'Gram36':[[int(a)for a in row]for row in G],'rank24':int(H.rank()),'rank36':int(G.rank()),'selected_indices24':sel,'selected_Gram_det':int(H.matrix_from_rows_and_columns(sel,sel).det()),'conic_decompositions':'Each of the12 degenerate section conics is the sum of two distinct lines in familiesA,B; familyC supplies12 branch-line divisors.','saturation_proof':'After imposing the linear equation and v=cubic, quotient is polynomial ring in two independent homogeneous variables; hence prime saturated with multiplicity1.','automatic_promotions':0}
(D/'special-lines-output-v1.json').write_text(json.dumps(out,indent=2)+'\n')
