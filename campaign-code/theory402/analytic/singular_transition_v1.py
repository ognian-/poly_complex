"""Actual nilpotent singular coefficient transition shape through W3 and W5.

The constant e specialization is declared: it is not an absent inverse-Frobenius
sequence e_h. Matrices are exact over F3 on ker(F) Witt coordinates.
"""
from sage.all import GF, matrix, identity_matrix, zero_matrix
from pathlib import Path
import json
D=Path(__file__).parent;F=GF(3)
def operators(n):
 dim=6*n;V=matrix(F,dim);M={a:matrix(F,dim)for a in [2,3,5]}
 for j in range(n):
  for p in range(4,10):
   col=6*j+p-4
   if j+1<n:V[6*(j+1)+p-4,col]=1
   for a,A in M.items():
    exp=p+a*3**j
    if exp<10:A[6*j+exp-4,col]=1
 T=zero_matrix(F,2*dim);T[:dim,dim:]=M[3];T[dim:,:dim]=-M[2]
 VV=V.block_sum(V);comm=T*VV-VV*T
 assert T**3==0 and (T*T).rank()==2
 assert T.rank()==7 and comm.rank()==(0 if n==1 else 7)
 return T,VV,comm
rows=[]
for n in [2,3,5]:
 T,V,C=operators(n);d=T.nrows()
 for length in [2,4,7]:
  S=matrix(F,d*length)
  for j in range(length-1):S[j*d:(j+1)*d,(j+1)*d:(j+2)*d]=T
  I=identity_matrix(F,d*length);delta=I-S;inverse=I+S+S*S
  assert delta*inverse==I and inverse*delta==I
  rows.append({'Witt_length':n,'history_length':length,'coefficient_dimension':d,'T_rank':T.rank(),'T_squared_rank':(T*T).rank(),
   'T_cubed_zero':True,'delta_kernel_dimension':delta.right_kernel().dimension(),'delta_cokernel_dimension':delta.nrows()-delta.rank(),
   'FV_coefficient_commutator_rank':C.rank(),'largest_V_compatible_coefficient_subspace_dimension':C.right_kernel().dimension()})
out={'schema':'Theory402SingularTransitionNilpotentSector-v1','receiver':'R=F3[e]/e10, K_n=ker(F:W_nR->W_nR), two components, constant e specialization of actual T_h shape[[0,[e]^3],[-[e]^2,0]]',
 'Witt_coordinate_action':'[e]^a (x0,...,xn-1)=(e^a x0,e^(3a)x1,...,e^(3^(n-1)a)xn-1); all xi in(e4)',
 'new_result':'T^3=0 onK_n^2 and S^3=0 on all one-sided/bilateral histories; delta=1-S has polynomial inverse1+S+S^2. Kernel and cokernel both vanish on this explicit sector at every length and in any topology on which finite shifts are continuous.',
 'V_boundary':'TV=0 but VT has rank7 for n>=2. Its maximal coefficient kernel has u0 in(e8),v0 in(e7); there T itself vanishes. AdditiveF/V invariance alone does not make the nontrivial original transition compatible.',
 'inverse_Frobenius_guard':'Original e_h would require e_(h+1)^3=e_h with e0=e. No first successor exists inR; a constant e specialization changes the coefficients and is not original fullAinf transition transport.',
 'negative_cotangent':'L_R/F3=[R --e9--> R]. H^-1=(e),dimension9 and H0=R/(e9),dimension9. The transition multiplication preserves this complex, but K_n inclusion into derived Witt cotangent degrees is not supplied.',
 'checks':rows,'hostiles':['Assuming[e]V=V[e] fails on actual torsion witnesses.','Acyclic coefficient sector does not kill9 negative cotangent classes in a different complex.','Finite polynomial inverse on declared sector does not supply Galois/solid tensor comparison for full original coefficients.'],
 'source_mechanism':'2609.36089v1 split insertion and difference map; nilpotence replaces infinite tail summation on this changed singular sector only.',
 'automatic_promotions':0,'native_ports':0}
(D/'singular-transition-output-v1.json').write_text(json.dumps(out,indent=2,default=int)+'\n');print('finite transitions',len(rows),'W3 coefficient commutator rank',rows[3]['FV_coefficient_commutator_rank'])
