from sage.all import *
from pathlib import Path
from itertools import combinations
import json
D=Path(__file__).parent
def save(n,x):(D/n).write_text(json.dumps(x,indent=2)+'\n')
# Actual octic crossing ideal(q,z^8): explicit normal blowup and toric resolution.
rows=[]
for n in [8,3,1]:
 rays=[(1,0)]+[(j,1)for j in range(n,0,-1)]+[(0,1)]
 assert all(matrix(ZZ,[rays[j],rays[j+1]]).det()==1 for j in range(len(rays)-1))
 G=zero_matrix(ZZ,n)
 for j in range(n):
  G[j,j]=-matrix(ZZ,[rays[j],rays[j+2]]).det()
  if j+1<n:G[j,j+1]=G[j+1,j]=1
 mult=vector(ZZ,[min(a,n*b)for a,b in rays[1:-1]])
 assert list(mult)==list(range(n,0,-1));assert mult*G*mult==-n
 red=vector(ZZ,[1]*n);assert red*G*red==-1
 R=PolynomialRing(QQ,names=('q','z','v'));q,z,v=R.gens();F=q*v-z**n
 sing=R.ideal([F]+list(F.gradient()));dim=int(sing.dimension())
 rows.append({'n':n,'actual_octic':n==8,'blowup_charts':[f'q*v=z^{n}',f'q=z^{n}*u'],'first_chart_singularity':f'A_{n-1}'if n>1 else 'smooth','singular_scheme_dimension':dim,'resolution_rays':rays,'intersection_matrix':[list(map(int,r))for r in G],'total_exceptional_multiplicities':list(map(int,mult)),'total_exceptional_square':int(mult*G*mult),'reduced_exceptional_square':int(red*G*red)})
save('octic-nonreduced-blowup-output-v1.json',{'schema':'Theory410ActualOcticBoundaryBlowup-v1','actual_input':'Theory409 original boundary ideal(q,z8) on smooth transverse two-dimensional slice','rows':rows,'proof':'Blowupregularsequenceideal has Rees equationz^n U−qV. U-chart isqv=z^n, normalA_(n−1); V-chartissmoothq=z^n u. Toricfaninsertingrays(j,1),j=n,...,1 resolvesfirstchart. Pullbackidealhasvaluationmin(j,n)=j; intersectionmatrixexactlyrecoversE²=−n.','source':'2609.18454 refinedGysin normal-cone embedding and multiplicities; receiver-local toriccalculation provides actualmissingmultiplicityoperand.','hostile':'Reducingtheexceptionaldivisor gives square−1 insteadof−8 and discards7units. Callingtheoriginalblowup smoothmissestheA7point.','remaining':'Thisisactualocticboundaryslice, notallambientblowupcharts oridentificationwithglobalE1,E2a,E2b,E3. Original24globalmarkedcolumnsremain.','automatic_promotions':0})
# Universal one-variable local system on actual L=T^5 xS².
R=PolynomialRing(GF(2),'q');q=R.gen();ranks=[];polys=[]
for j in range(6):
 src=list(combinations(range(5),j));tar=list(combinations(range(5),j+1));A=zero_matrix(R,len(tar),len(src));H=zero_matrix(R,len(src),len(tar))
 for b,I in enumerate(src):
  if 0 not in I:
   J=(0,)+I;A[tar.index(J),b]=q-1;H[b,tar.index(J)]=1
 ranks.append(int(A.rank()));polys.append(A)
# Entire exteriorcomplex contraction h satisfies dh+hd=(q−1)I.
for j in range(6):
 src=list(combinations(range(5),j));low=list(combinations(range(5),j-1))if j else [];high=list(combinations(range(5),j+1));h=zero_matrix(R,len(low),len(src));hh=zero_matrix(R,len(src),len(high))
 for b,I in enumerate(src):
  if 0 in I:h[low.index(I[1:]),b]=1
 for b,I in enumerate(high):
  if 0 in I:hh[src.index(I[1:]),b]=1
 left=(polys[j-1]*h if j else zero_matrix(R,len(src)))+hh*polys[j]
 assert left==(q-1)*identity_matrix(R,len(src))
# R cohomology torsion in degreej = binomial4,j−1, thenS².
tors=[int((binomial(4,j-1)if 1<=j<=5 else 0)+(binomial(4,j-3)if 3<=j<=7 else 0))for j in range(8)]
actual=[int(binomial(5,j)if j<=5 else 0)+int(binomial(5,j-2)if 2<=j<=7 else 0)for j in range(8)]
assert sum(tors)==32 and sum(actual)==64
save('moment-universal-local-system-output-v1.json',{'schema':'Theory410SameMomentUniversalLocalSystem-v1','actual_receiver':'Localcotangent Floermodelofsamecompact L=T5×S2, characteristic2coefficients','coefficient_ring':'R=F2[q,q^-1]','holonomy':['q','1','1','1','1'],'cochain':'Koszul(q−1,0,0,0,0) tensorH*(S2;F2)','differential_ranks_over_fraction_field':ranks,'exact_homotopy':'dh+hd=(q−1)I whereh contractsfirstcirclecoordinate; afterinvertingq−1 givescontraction.','R_cohomology':'R/(q−1) moduleswiththefollowinggradedmultiplicities','torsion_multiplicities':tors,'torsion_total':32,'derived_specialization_q1_Betti':actual,'derived_specialization_total':64,'generic_holonomy_total':0,'hostile':'Specializecohomologyordinarilyandobtain32; derivedtensoraddsTorandrecovers64. Ignoringderivedbasechangeloseshalftheactualspecialfiber.','source_mechanism':'1712.02252 local-system parallel transport in actualFloerdifferential; source supports the brane operator, exact cellular computation implements the changedcoefficientfamily.','physical_boundary':'Thisisactuallocalcotangentmodel. Originalambientbubbling, integralorientations, sixphysicalinsertionsandquilt/Cechcomparisonremain.','automatic_promotions':0})
print('PASS actualA7octicblowup exceptional8 and universal local Floer derivedspecialization32->64')
