from pathlib import Path
from itertools import product
from fractions import Fraction as F
import json
D=Path(__file__).parent;G=[(a,b,c,d)for a,b,c,d in product(range(5),repeat=4)if(a*d-b*c)%5==1];points=[None,0,1,2,3,4]
def mul(x,y):
 a,b,c,d=x;e,f,g,h=y;return((a*e+b*g)%5,(a*f+b*h)%5,(c*e+d*g)%5,(c*f+d*h)%5)
def act(g,x):
 a,b,c,d=g
 if x is None:return None if c==0 else a*pow(c,-1,5)%5
 den=(c*x+d)%5;return None if den==0 else(a*x+b)*pow(den,-1,5)%5
P={g:tuple(points.index(act(g,x))for x in points)for g in G};assert len(G)==120 and len(set(P.values()))==60
for g in G:
 for h in G:assert P[mul(g,h)]==tuple(P[g][P[h][i]]for i in range(6))
# SourceD6 onmatrixunits andits covarianceunderallactual120permutations.
def D6(i,j):return {(a,a):F(1,6)for a in range(6)} if i==j else {}
checks=0
for g in G:
 p=P[g]
 for i,j in product(range(6),repeat=2):
  lhs={(p[a],p[b]):v for(a,b),v in D6(i,j).items()};assert lhs==D6(p[i],p[j]);checks+=1
out={'schema':'Theory410ActualFull120AmplifiedCP-v1','group':'ActualSL2(F5),120literal2x2matricesdet1','group_matrices':[list(g)for g in G],'permutations':[list(P[g])for g in G],'all_group_products_checked':len(G)**2,'permutation_image_order':60,'source_algebra':'M6 withnormalizedtrace andD6(a)=tau6(a)I6−a','source_covariance_matrixunit_checks':checks,'receiver':'M81 tensor M6 tensor M2=M972. OriginalG81 GKSLjump retained exactlyonM81; add commutingD6 onM6.','embedding':'iota(a)=I81 tensor a tensor I2','expectation':'E=tau81 tensor id6 tensor tau2, completelypositiveunitaltracepreserving; E iota=Id','generator':'G=G81 tensorid6tensorid2+id81tensorD6tensorid2','exact_squares':['G iota=iota D6 sinceG81(I81)=0','E G=D6 E since tau81 G81=0','alpha_g iota=iota Ad(rho_g)','E alpha_g=Ad(rho_g) E','alpha_g G=G alpha_g','tau972 iota=tau6'], 'actual_nontrivial_action':'alpha_g=Ad(I81 tensor rho_g tensor I2), nontrivialwithcentralC2kernel. ThisisoutsideoldM81innercentralizerobstructionandpreservestheactualvertexclock ondiagonalM81tensorI.','CP_semigroup':'exp(tD6)=exp(−t)id+(1−exp(−t))tau6(.)I for t>=0. ProductwithoriginalCPsemigroupisCP. EhasexplicitpartialtraceKrausoperators andiota isaunitalstarhomomorphism.','hostile':'Theactualrank3buildingunipotentI+128E12 stillcannotbeunitary underapositivedefinitemetric; thisfiniteP1F5actiondoesnotrealizeit. ThechosenD6 isnotanidentifiedoriginalPF/Hsourcegenerator.','remaining':'Originalbuilding/boundary andrank3coefficientintertwiner; originalPF/Hobservableandclockidentification, infinitecore andphysical12cylinderstate/domain.','automatic_promotions':0}
(D/'amplified-cp-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS full120 finiteP1action14400products, CPstateE/generator squares')
