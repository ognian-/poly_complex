"""Independent exact action on the already constructed twenty-five forms."""
from sage.all import *
from pathlib import Path
import json
from itertools import product
D=Path(__file__).resolve().parent
K=CyclotomicField(3);z=K.gen();M=matrix(K,25);M[0,0]=z
# Twelve f_j H_j omega/t_j forms; sigma sends j to j-1.
for j in range(3):
 for h,power in enumerate([2,0,0,1]):M[1+4*((j-1)%3)+h,1+4*j+h]=z**power
# Six [1,s,p,s^2,sp,p^2]omega/r forms.
for n,power in enumerate([1,1,2,1,2,0]):M[13+n,13+n]=z**power
# Six [1,p-kappa_j*s]omega/v_j forms.
for j in range(3):
 for h,power in enumerate([1,2]):M[19+2*((j-1)%3)+h,19+2*j+h]=z**power
assert M**3==identity_matrix(K,25)
ranks=[25-(M-z**j).rank() for j in range(3)]
assert ranks==[7,10,8]
fixed=[]
for signs in product([-1,1],repeat=3):
 if prod(signs)==1 and tuple(signs)==tuple([signs[2],signs[0],signs[1]]):fixed.append(list(signs))
assert fixed==[[1,1,1]]
fixed_points=3*len(fixed)*2
assert fixed_points==6 and (2*25-2-fixed_points*2)/3==2*7-2
R=PolynomialRing(K,names=('p','s'));p,s=R.gens()
for j in range(3):
 k=z**j;kn=z**((j-1)%3)
 assert (z**j*p**2-s**2)(p=z*p)==z**((j-1)%3)*p**2-s**2
 H=[R(1),p-k*s,s*(p-k*s),p*(p-k*s)]
 Hn=[R(1),p-kn*s,s*(p-kn*s),p*(p-kn*s)]
 for h,power in enumerate([0,1,1,2]):assert H[h](p=z*p)==z**power*Hn[h]
 assert (p+k*s)(p=z*p)==z*(p+kn*s)
Q=PolynomialRing(QQ,names=('t0','t1','t2'));t0,t1,t2=Q.gens();tt=t0+t1+t2;uu=t0*t1+t1*t2+t2*t0
assert (tt**2-(t0*t0+t1*t1+t2*t2))==2*uu
assert uu**2-(t0*t0*t1*t1+t0*t0*t2*t2+t1*t1*t2*t2)==2*t0*t1*t2*tt
assert any((z**j*p**2-s**2)(p=z*p)!=z**((j+1)%3)*p**2-s**2 for j in range(3))
assert (-1)**3!=1
out=dict(quotient_equations=['T^4+6bT^2+16bT-3b^2=0','r^2=s^3+1','b=s^6/(s^3+1)'],quotient_field='C(s,T,r) with smooth projective normalization',direct_pullback_holomorphic_multiplicities=[7,10,8],source_inverse_pullback_holomorphic_multiplicities=[7,8,10],schema='Theory421IndependentNSOrderThreeReconstruction-v1',status='PASS-SCOPED',actual_map='sigma(s,p,r,t_j,v_j)=(s,zeta3*p,r,t_(j-1),v_(j-1)) with indices modulo3',holomorphic_action_matrix=[[str(v)for v in row]for row in M.rows()],holomorphic_eigenmultiplicities=ranks,source_sector_counts=dict(base=[0,1,0],t=[4,4,4],r=[1,3,2],v=[2,2,2]),fixed_sign_triples=fixed,fixed_points=fixed_points,quotient_genus=7,nontrivial_complex_H1_character_ranks=[18,18],new_integral_period_comparison=False,automatic_promotions=0,guards=['The C49 lift and its24 odd holomorphic forms have not been constructed here.','Finite-order action on actual C25 forms does not supply the marked98-cycle action, period integration or original Work2 comparison.','Projectors use denominator3; an integral isotypical direct sum is not asserted.'])
(D/'ns-order-three-reconstruction-v2.json').write_text(json.dumps(out,indent=2)+'\n')
print('PASS holomorphic multiplicities7,10,8; six fixed points; quotient genus7')
