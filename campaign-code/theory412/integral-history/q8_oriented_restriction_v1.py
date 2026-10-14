from sage.all import *
from pathlib import Path
from itertools import product
import json,gzip
D=Path(__file__).parent;o=json.load(gzip.open('campaign-code/theory411/integral-history/q8-periodicity-v1.json.gz','rt'));m=json.load(gzip.open('campaign-code/theory402/integral-history/arithmetic-full-coherence-v1.json.gz','rt'))['quotient_multiplication'];e=o['identity'];C={tuple(t[:4]):t[4]for t in o['normalized_bar_degree4_sparse']};rows=[]
for h in o['cyclic_order4_restrictions']:
 H=h['elements'];g=next(g for g in H if m[g][g]!=e and g!=e);cyc=[e,g,m[g][g],m[m[g][g]][g]];N=cyc[1:];bs3=list(product(N,repeat=3));bs4=list(product(N,repeat=4));ix={t:i for i,t in enumerate(bs3)}
 def faces(t):
  yield 1,t[1:]
  for j in range(len(t)-1):yield(-1)**(j+1),t[:j]+(m[t[j]][t[j+1]],)+t[j+2:]
  yield(-1)**len(t),t[:-1]
 A=matrix(ZZ,len(bs4),len(bs3))
 for i,t in enumerate(bs4):
  for sg,v in faces(t):
   if e not in v:A[i,ix[v]]+=sg
 S,U,V=A.smith_form();j=next(j for j,x in enumerate(S.diagonal())if abs(x)==4);a2=vector(ZZ,[(cyc.index(a)+cyc.index(b))//4*((cyc.index(c)+cyc.index(d))//4)for a,b,c,d in bs4]);u=vector(ZZ,[C.get(t,0)for t in bs4]);ca=(U*a2)[j]%4;cu=(U*u)[j]%4;coef=ZZ(cu*inverse_mod(ca,4)%4);assert coef in [1,3]
 # Exact integral primitive for u−coef*a² after SNF; these are actual cochains.
 defect=u-coef*a2;z=U*defect;y=vector(ZZ,A.ncols())
 for k in range(A.rank()):assert z[k]%S[k,k]==0;y[k]=z[k]//S[k,k]
 fill=V*y;assert A*fill==defect
 rows.append({'subgroup':H,'chosen_generator':g,'powers':cyc,'coefficient_of_canonical_c1_square_mod4':int(coef),'primitive_u_minus_coefficient_square':list(map(int,fill))})
coefs={z['coefficient_of_canonical_c1_square_mod4']for z in rows};assert len(coefs)==1;c=coefs.pop();units=[a for a in [1,3,5,7]if(a*c)%4==3]
out={'schema':'Theory412Q8OrientedCyclicComparison-v1','status':'PASS','automatic_promotions':0,'rows':rows,'units_taking_saved_u_to_defining_SU2_c2_on_all_C4':units,'exact_residual_unit_ambiguity':'Both units differ by4 inZ/8. Restrictionto allthreeC4 cannot distinguish u from5u; 4u=beta0cupbeta1 is nonzero but restricts0 to everyC4. Thus cyclicsignnormalization alone cannot identify the oriented originalperiodicgenerator.','next_quotient_probe':'The original LHS quotientC2rows require a degree2 H2(N,Z)-valued Q8 cocycle plus lower-row corrections through the actualbar-to31cell comparison. Test whether its4-cell transgression agrees with the savednormalizedu; then compute itsdouble against theexplicitbeta_i cupu kernels. No complete originalhigher comparison has been supplied.','changed_guard':'Any claimed uniquechoice from allthree cyclicrestrictions is refutedby thetwo explicitunitmultiples; the knowncup4u witnesses theactual difference.','remaining':'Originalperiodic/sectioncell orientedcomparison and quotient-rowfilteredlifts, full120 andweight11coefficientmodules.'}
(D/'q8-oriented-restriction-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS exactorientedC4 coefficients',[z['coefficient_of_canonical_c1_square_mod4']for z in rows],'units',units)
