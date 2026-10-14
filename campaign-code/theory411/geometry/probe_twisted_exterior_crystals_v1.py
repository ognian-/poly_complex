from sage.all import *
from pathlib import Path
from itertools import combinations
import json
D=Path(__file__).parent;R=PolynomialRing(QQ,'T');T=R.gen();rows=[]
for n,g in [(5,2),(11,5)]:
 # Actual characteristic polynomials; A5 independently counted through2g, C11 inherited input.
 if n==5:
  counts=[];power=[None]
  for d in range(1,5):
   F=GF(3**d,'a');N=1+sum(1 if not(z**n-1)else(2 if(z**n-1).is_square()else 0)for z in F);counts.append(int(N));power.append(3**d+1-N)
  coeff=[QQ(1)]
  for k in range(1,5):coeff.append(-sum(coeff[k-i]*power[i]for i in range(1,k+1))/k)
  poly=sum(coeff[k]*T**(4-k)for k in range(5))
 else:poly=T**10+24*T**5+243;counts=None
 A=companion_matrix(poly,format='right');ij=list(combinations(range(2*g),2));W=matrix(QQ,[[A.matrix_from_rows_and_columns(I,J).det()for J in ij]for I in ij]);U=W/3
 cases=[]
 for d in [1,2,4,5,10]:
  cases.append({'unramified_extension_degree':d,'rational_Tate_twist_F_equals_one_dimension':int((U**d-identity_matrix(QQ,len(ij))).right_kernel().dimension())})
 rows.append({'curve':f'C{n}:y²=x^{n}−1 overF3','actual_Weil_polynomial':str(poly),'independent_A5_point_counts':counts,'exterior_degree':2,'normalized_Frobenius_characteristic_polynomial':str(U.charpoly()),'cases':cases,'interpretation':'Ranks computed on the isocrystal by Weil-polynomial companion; finite-field Frobenius is semisimple on rational crystallineH1, so these invariants do not require a chosen integralcompanion basis. No integralorfilteredbasis isidentified.'})
assert rows[1]['cases'][0]['rational_Tate_twist_F_equals_one_dimension']==5
assert rows[1]['cases'][3]['rational_Tate_twist_F_equals_one_dimension']==25
out={'schema':'Theory411ActualTwistedExteriorCrystal-v1','rows':rows,'new_result':'The actual Tate-twisted H2 receivers have nonzero F=1 parts, unlike the untwisted positive-exterior1−F Neumann argument. The originalC11 has5 overF3 and25 overF(3^5).','hostile':'CastingthecompleteduntwistedadditiveacyclicitytoH2(1)failsontheseactualnonzerokernels. Rationalcompanionmatricesdonotfurnishintegralfilteredcochains ororiginalmarks.','remaining':'IntegralNygaardlattices andelementarydivisors, totalfilteredcrystallinecomplex, singularWitt/full95 andphysical/solidcomparison','source_mechanism':'Ozeki coefficient/filtrationguards andcrystalline slope/Tatetwist mechanism, implementedonactualA5/C11Weilreceivers','automatic_promotions':0}
(D/'twisted-exterior-crystal-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS actualA5/C11twistedH2 kernels',[(r['curve'],r['actual_Weil_polynomial'],r['cases'])for r in rows])
