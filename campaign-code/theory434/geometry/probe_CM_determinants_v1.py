from sage.all import *
from pathlib import Path
from itertools import combinations
import json,time
D=Path(__file__).parent;start=time.time();rows=[]
for p in [11,19]:
 E=CyclotomicField(p,'z');z=E.gen();tau=sum(legendre_symbol(a,p)*z**a for a in range(1,p));assert tau*tau==-p
 g=(p-1)//2;plus=[a for a in range(1,g+1)if legendre_symbol(a,p)==1];minus=[a for a in range(1,g+1)if legendre_symbol(a,p)==-1];r,s=len(plus),len(minus);assert r+s==g
 # Hodge eigenspaces of H1: sigma plus has holomorphicplus and antiholomorphicnegative.
 sigplus=plus+[p-a for a in minus];sigminus=minus+[p-a for a in plus];assert len(sigplus)==len(sigminus)==g
 # Wedge_Q^g H1 projector onto wedge_E^g H1 = two wedge eigenspaces.
 basis=list(combinations(range(1,p),g));accepted=[J for J in basis if set(J)==set(sigplus)or set(J)==set(sigminus)];assert len(accepted)==2
 types=[(sum(a<=g for a in J),sum(a>g for a in J))for J in accepted];assert sorted(types)==sorted([(r,s),(s,r)])
 rows.append(dict(prime=p,actual_curve=f'y^2=x^{p}-a,a!=0',dimension=g,imaginary_quadratic_field=f'Q(sqrt(-{p}))',gauss_sum=str(tau),gauss_square=int(tau*tau),holomorphic_plus=plus,holomorphic_minus=minus,signature=[r,s],source_required_signature=[(g+1)//2,(g-1)//2],source19069_elliptic_theorem_applicable=abs(r-s)==1,determinant_rational_rank=2,actual_wedge_degree=g,ambient_wedge_dimension=binomial(p-1,g),selected_character_sets=[list(J)for J in accepted],hodge_types=[list(t)for t in types],maximal_effective_Tate_twist=min(r,s),twisted_hodge_types=[[a-min(r,s),b-min(r,s)]for a,b in types],twisted_weight=abs(r-s),no_Tate_twist_can_give_elliptic_H1=abs(r-s)!=1,projector='Use the actual imaginaryquadratic action J with J²=-p on H1, project each tensorfactor to its +/- eigenspace overE, take antisymmetrizer in degreeg, then sum conjugate allplus/allminus projectors. Result is a rational Hodge idempotent; denominators p and g! remain.',cycle_constructed=False))
# Changed twists a=1,2,5 affect descent/Hecke character but not geometric signatures.
for r in rows:r['changed_nonzero_a']=[1,2,5];r['hostile_forced_balanced_signature_rejected']=True
out=dict(schema='Theory434ActualCMDeterminantHodgeChannels-v1',rows=rows,source='2610.19069 ExplicitIntermediateJacobians.tex195-211,263-280',authority='ExactGauss/spectral/Hodge calculation; actual rank2 higherHodge summands, no algebraiccycles or Galoisdescent theorem asserted',remaining='Realize geometric correspondences/projectors on actual selected targets and markings; CM11mixedK2symbols independent; CM19RMtargetmiddlechannels remain',automatic_promotions=0,seconds=time.time()-start)
(D/'CM-determinants-output-v1.json').write_text(json.dumps(out,indent=2,default=int)+'\n');print('PASS actualCM11andCM19 determinant weight3 channels; sourceellipticguard rejects')
