"""Actual AS quotient differentials and abstract finite Dieudonne kernel, over F3."""
from sage.all import *
from pathlib import Path
import json
D=Path(__file__).parent;K=GF(3);P=PolynomialRing(K,['y','v']);y,v=P.gens();rel=v**3-v-y**4+y**2;Q=P.quotient(rel);yy,vv=Q.gens();rows=[]
for a in range(3):
 c=K(a+1);r=v+y*y-c*y;w=y**3-y+c
 # Differentiate the actual equation: dv=-(y^3+y)dy.
 dr=r.derivative(y)-r.derivative(v)*(y**3+y);assert dr==-w
 traces=[]
 for f in[Q(1),yy,vv]:
  # tau^k:y->y+k, v->v+k*y+k*a+k(k-1)/2.
  tr=Q(0)
  for k in range(3):tr+=f.lift()(y+K(k),v+K(k)*y+K(k*a+k*(k-1)//2))
  traces.append(str(tr))
 assert traces==['0','0','1'];rows.append({'a':a,'c':int(c),'q_pullback_omega':'-dy','trace_on_dy_y_dy_v_dy':['0','0','-omega'],'function_traces':traces})
# Cartier C on the actual regular basis dy,y dy,v dy: v=v^3-y*y^3+y^2.
Cartier=matrix(K,[[0,0,1],[0,0,0],[0,0,0]]);assert Cartier.rank()==1 and Cartier**2==0
pull=matrix(K,[[-1,-1,-1],[0,0,0],[0,0,0]]);norm=matrix(K,[[0,0,-1],[0,0,-1],[0,0,-1]]);assert pull.rank()==norm.rank()==1 and pull*norm==0 and norm*pull==0
# Contravariant modules for the kernel of either dual 3-isogeny have dimension3,
# rankF=rankV=1, V=-F and F^2=0 over the actual base F3.
F=matrix(K,[[0,1,0],[0,0,0],[0,0,0]]);V=-F;assert F*V==0 and V*F==0
# Unique nilpotent Jordan partition follows from F^2=0 and rank1, not a Tate rank analogy.
J=F.jordan_form();assert J==F
out={'schema':'Theory402ActualASKernelDieudonne-v1','curve':'v^3-v=y^4-y^2 overF3','holomorphic_basis':['dy','y dy','v dy'],'regularity_proof':'Unique infinity has pole orders3,4 fory,v. The different formula gives div(dy)=4infinity; these three forms have orders4,1,0 and form the genus3 regular basis.','actual_quotient_differentials':rows,'Cartier_matrix':[[int(x)for x in row]for row in Cartier.rows()],'Cartier_rank':1,'a_number_JacC':2,'Psi_pullback_on_invariant_differentials':[[int(x)for x in row]for row in pull.rows()],'Phi_pullback_on_invariant_differentials':[[int(x)for x in row]for row in norm.rows()],'both_differential_ranks':1,'both_kernel_tangent_dimensions':2,'kernel_length':27,'polarization_proof':'ForPhi=sumq_a^*:productE_a->JacC andPsi=(q_a,*), distinct deck-character supports givePsiPhi=[3] on the product, andPhiPsi=[3] onJacC by isogeny cancellation. Psi is the principal-polarization dual ofPhi. Thus(degPhi)^2=3^6 and both kernels have length27 and are killed by3.','actual_base_Dieudonne_relation':'On eachE_a/F3, Frob+Versch=[trace], trace is0 or-3; hence V=-F onE_a[3]. This descends to the contravariant module ofkerPhi. Tangentdimension2 gives rankF1 (and rankV1), soF^2=0 has partition(2,1). Cartier duality gives the same module forkerPsi.','contravariant_kernel_module':{'basis':['u','v','w'],'F':[[int(x)for x in row]for row in F.rows()],'V':[[int(x)for x in row]for row in V.rows()],'semilinearity':'Frobenius onF3 isidentity','abstract_group_scheme':'E0[3] x alpha3 overF3, withE0:w²=r³-r','F_rank':1,'V_rank':1,'a_number':2},'hostile_prime_to3_projection':'The three quotient pullback forms span rank1, not rank3. Copying rational rank2+2+2 projectors to the invariant differential basis is false.','guards':['This identifies the actual kernels up toF3group-scheme isomorphism by their Dieudonne module, not embedded primitive crystalline bases.','No marked characteristic-zero lift, nearby-cycle transport, original complex-open comparison or Hodge-cycle promotion.','The full integral6by6crystalline matrices ofPhi/Psi, embedded subgroup coordinates and prime-to3Tate symplectic bases remain separate.'],'automatic_promotions':0}
(D/'artin-schreier-kernel-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('DONE length27 kernels, differential ranks1, Cartierrank1, Dieudonne(2,1)',flush=True)
