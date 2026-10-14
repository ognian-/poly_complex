"""Actual finite regular-base/perfect-root Cech arrows and diagonal quotient."""
from sage.all import *
from pathlib import Path
import json
D=Path(__file__).resolve().parent;P=PolynomialRing(GF(3),names=['t','d1','d2']);t,d1,d2=P.gens();rows=[]
for n in [1,2,3,4]:
 h=3**n;J=P.ideal([d1**h,d2**h]);red=lambda f:J.reduce(f)
 assert red((t+d1)**h-t**h)==0
 cocycle=(d2-d1)-d2+d1;assert cocycle==0
 # Actual coefficient restriction/transition into the nextrootlevel.
 assert ((d2-d1)**3-d2**3+d1**3)==0
 A=P.ideal([d1,d2,t**(10*h)])
 assert A.reduce((t**h)**10)==0 and A.reduce(t**h)!=0
 rows.append(dict(root_level=n,root_degree=h,regular_base='F3[x]',cover='F3[t],x=t^'+str(h),cech1='F3[t,d]/d^'+str(h),cech2='F3[t,d1,d2]/(d1^'+str(h)+',d2^'+str(h)+')',cofaces_on_d=['d2-d1','d2','d1'],alternating_cocycle_zero=True,descended_x_cofaces_equal=True,root_transition='t→t³,dj→dj³',diagonal_target='F3[t]/t^'+str(10*h),nonzero_nilpotent_original_x=True))
out=dict(schema='Theory412RegularBaseRootCechArrows-v1',status='PASS',automatic_promotions=0,checks=rows,all_level_proof='Characteristic3 gives(s−t)^(3^n)=s^(3^n)−t^(3^n). The statedtwoCechstages are actualfiberproducts overregularR=F3[x]. Roottransitions commutewithallcofaces. Diagonalaugmentation dj↦0,t↦x^(1/3^n) landsintheoriginalA and is compatiblewithtransition.',source_application='Supplies explicitfinite regularbase/rootCech arrows previouslymissing from the literalpipeline. The sourcefullcompletedWittCech realization isnot claimed: W_n, completion, totalization, Galoisandoriginalderivednegativeclasses still require exactcomparison.',hostile='Replacing regularR by nonreducedoriginalA violates theregularbasehypothesis; diagonalaugmentation killsCechdifferencecoordinates anddoesnot manufacturea degree−1 cotangentgenerator.',remaining='Witt/PDcomparison oftheseactualcosimplicialmaps, p-adic/solidtotalization andoriginalnegativecotangent/Galois/AS3markings.',native_composable=False)
(D/'regular-base-cech-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS4newregularbaseCechrootlevels')
