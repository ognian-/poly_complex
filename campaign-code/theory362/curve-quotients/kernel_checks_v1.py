from sage.all import *
from pathlib import Path
import json,hashlib
D=Path('campaign-code/theory362/curve-quotients')
R=PolynomialRing(QQ,names=('s','w')); ss,ww=R.gens();K=R.fraction_field();s,w=map(K,(ss,ww));F=4*ww**3-ss**6+1;k=w/(s**2-1);Bc=4*k**3-1;Ac=16*k**3-1;y=(s+1/s)*Bc
cks=[]
def c(n,f):
 p=R(f.numerator()).reduce([F]);assert p==0,n;cks.append({'name':n,'passed':True})
c('common_branch_B_factor',Bc-3*s**2/(s**2-1)**2)
c('other_branch_A_factor',Ac-3*(s**2+1)**2/(s**2-1)**2)
c('hyperelliptic_y_simplification',y-3*s*(s**2+1)/(s**2-1)**2)
c('original_E_B_coordinate_X',12*(w/s)/(s-1/s)-12*k)
c('original_E_B_coordinate_Y',36/(s-1/s)-36*s/(s**2-1))
c('B_weierstrass_double_cover', (36*s/(s**2-1))**2-432*Bc)
U=PolynomialRing(QQ,'u');u=U.gen();q=u**3-3*u-QQ(5)/2
assert q.is_squarefree();assert q(-2)!=0 and q(2)!=0
cks.append({'name':'elliptic_pair_common_branch_cubic_squarefree_not_origins','passed':True})
V=PolynomialRing(QQ,'k');kv=V.gen();A=16*kv**3-1;B=4*kv**3-1
assert A.is_squarefree() and B.is_squarefree() and gcd(A,B)==1
cks.append({'name':'S_V4_branch_cubics_squarefree_disjoint','passed':True})
# Both kernels are graph identifications of full rank-two 2-torsion; generic order4 arithmetic is a written divisor proof.
f= {'schema':'Theory362ActualCurveKernelExactChecks-v1','status':'PASS','automatic_promotions':0,'authority':'exact new rational factor identities; full kernel and polarization theorem in written proof','check_count':len(cks),'checks':cks,'written_kernel_claim_not_a_computed_homology_matrix':True,'prospective_freeze':{'path':str(D/'prospective-freeze-v1.json'),'sha256':hashlib.sha256((D/'prospective-freeze-v1.json').read_bytes()).hexdigest()}}
p=D/'kernel-checks-v1.json';assert not p.exists();p.write_text(json.dumps(f,indent=2)+'\n');print(json.dumps({'status':'PASS','checks':len(cks)}))
