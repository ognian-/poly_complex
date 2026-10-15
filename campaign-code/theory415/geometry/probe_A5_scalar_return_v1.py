from sage.all import *
import json,pathlib
counts=[]
for n in range(1,5):
 k=GF(3**n,'a');N=1
 for x in k:
  z=x**5-1;N+=1 if z==0 else (2 if z.is_square() else 0)
 counts.append(N)
powers=[3**(n+1)+1-counts[n] for n in range(4)]
# Newton's identities in the Frobenius characteristic polynomial.
coeff=[ZZ(1)]
for k in range(1,5):coeff.append(-sum(coeff[k-i]*powers[i-1]for i in range(1,k+1))/k)
assert coeff==[1,0,0,0,9]
rows=[]
for n in [4,8,12]:
 for k in range(1,5):
  r=n*k//2;scalar=(-9)**(n//4*k);unit=scalar/3**r
  assert unit in [-1,1]
  rows.append({'Frobenius_iterate':n,'wedge_degree':k,'Tate_level':r,'rank':int(binomial(4,k)),'F_scalar':str(scalar),'Nygaard_lattice':'full original lattice','differential_scalar':int(1-unit),'H0_free_rank':int(binomial(4,k)) if unit==1 else 0,'H1_free_rank':int(binomial(4,k)) if unit==1 else 0,'torsion':[]})
out={'schema':'Theory415A5ScalarReturnComplex-v1','status':'PASS','receiver':'actual A5=J(y²=x⁵-1) over F3 and its Z3 crystalline H1','point_counts_F3_to_F81':counts,'Frobenius_power_sums':powers,'characteristic_polynomial':'T^4+9','exact_identity':'F^4=-9I on original crystalline H1, by the actual Weil polynomial and Cayley-Hamilton; no eigenbasis identification is needed','complexes':rows,'new_result':'At iterate4 and critical Tate degree2k, odd exterior degrees have differential2I and are acyclic, while even degrees have zero differential. In H² this gives H0=H1=Z3^6. At iterate8 every critical exterior complex has zero differential.','coefficient_guard':'These are Z3-linear absolute F3-return maps. On an unramified coefficient extension, Frobenius remains semilinear; do not replace 1-sigma^n by zero without restricting to a genuine return/fixed coefficient ring.','source_mechanism':'Finite perfect-complex maximal-minor/saturation checks from2610.05892 applied to actual scalar differentials; a zero differential has free cohomology, not an acyclic determinant.','nonclaims':['No original complex Betti marking or physical95 state map.','No singular AS3/Witt or solid tensor-limit comparison.','No claim that the uncomputed one-step Tate H² complex has this same cohomology.'],'automatic_promotions':0}
pathlib.Path('campaign-code/theory415/geometry/A5-scalar-return-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS',counts,'actual scalar return, exterior parity')
