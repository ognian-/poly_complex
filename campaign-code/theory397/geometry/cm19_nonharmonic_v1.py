from sage.all import *
from pathlib import Path
import json
P=Path(__file__).parent;p=191;E=CyclotomicField(19);z=E.gen();rows=[]
for n in [1,2]:
 F=GF(p**n,'a');g=F.multiplicative_generator();N=F.cardinality()-1
 roots={g**((N//19)*j):j for j in range(19)};counts=[0]*19;zero=0
 for x in F:
  y=x*(x-1)*(x-3)**5
  if not y:zero+=1
  else:counts[roots[y**(N//19)]]+=1
 trace=-sum(counts[j]*z**j for j in range(19));rows.append({'n':n,'counts':counts,'zero':zero,'trace':trace})
# Choose extensiongenerator charrestriction: restriction toF_p differs by exponent depending g2norm.
F1=GF(p);g1=F1.multiplicative_generator();F2=GF(p*p,'a');g2=F2.multiplicative_generator();norm=F1(g2**(p+1));r=discrete_log(norm,g1);r%=19
# chi2 compatible with chi1 composed norm uses exponent r, so relabelsecondfrequency.
t1=rows[0]['trace'];t2=-sum(rows[1]['counts'][j]*z**(r*j)for j in range(19));det=(t1*t1-t2)/2;disc=t1*t1-4*det
square=disc.is_square()
out={'schema':'Theory397NonharmonicCM19FinitePrimeProbe-v1','automatic_promotions':0,'actual_characteristic_zero_donor':'C_lambda:y19=x(x−1)(x−lambda)^5 withlambda=3; fourbranchweights(1,1,5,12), genus18. lambda3 isnotin theharmonic/equianharmoniccrossratioorbit.','changed_receiver':'Smooth goodreduction overF191; retainsfourdistinctbranchpoints and19invertible.','prime':p,'character':'Teichmullerorder19character normalizedonexplicitfinitefieldgenerator; extensioncharacterusesnorm.','counts':[{'n':r['n'],'counts':r['counts'],'zero':r['zero']}for r in rows],'extension_norm_character_relabeling':int(r),'character_trace_F':str(t1),'character_trace_F2':str(t2),'degree2_character_determinant':str(det),'discriminant':str(disc),'discriminant_square_in_Qzeta19':bool(square),'scoped_conclusion':'Ifdiscriminantisnonsquare, theactualsingle-characterF191Frobeniusquadratic hasnoQ(zeta19)-rationaleigenline overthisfield. Thisdoesnotexcludeafactorafterfieldextension, a different prime, or acharacteristiczeroCM19donor withoutfurtherdescent.','original_six_exceptional_CH2_supports_supplied':False,'original_H1_cup_maps_supplied':False,'next_test':'Study powersoftheactualFrobenius eigenvalues andtheirratios; establish/deny a compatible fieldofdefinitionfor aweight-oneCM19factor, thenconstruct anactualcycle. Thefiniteprimeprobeisnot a universalnonharmonicexclusion.'}
P.joinpath('cm19-nonharmonic-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS lambda3 good-prime191 characterquadratic; discriminantsquare=',square)
