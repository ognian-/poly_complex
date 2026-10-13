"""Exact changed Galerkin probes for the original weighted shear energy guard."""
from sage.all import QQ,PolynomialRing,matrix,vector
from pathlib import Path
import json
D=Path(__file__).parent;P=PolynomialRing(QQ,'x');x=P.gen();rho=1+x
integ=lambda p: p.integral()(1)-p.integral()(0)
rows=[]
for n in [2,3,5,8]:
 b=[x*(1-x)*x**j for j in range(n)]
 M=matrix(QQ,n,n,lambda i,j:integ(rho*b[i]*b[j]));K=matrix(QQ,n,n,lambda i,j:integ(rho*b[i].derivative()*b[j].derivative()))
 L=M.inverse()*K
 assert all(M[:j,:j].det()>0 and K[:j,:j].det()>0 for j in range(1,n+1))
 assert L.transpose()*M+M*L==2*K
 # Original weighted integration by parts, not unweighted/Lebesgue adjoint.
 assert all(integ(b[i]*(rho*b[j].derivative()).derivative())==-K[i,j] for i in range(n)for j in range(n))
 a=vector(QQ,[(-1)**j*QQ(j+1)/(j+2)for j in range(n)])
 assert (a*M*(-L*a))==-(a*K*a)
 rows.append({'degree_count':n,'weighted_mass_determinant':str(M.det()),'energy_determinant':str(K.det()),'mass_symmetry_identity':True,'integration_by_parts':True,'changed_vector_energy_derivative':str(-a*K*a)})
# Boundary control: w=1+x does not obey the homogeneous boundary hypothesis.
w=1+x;boundary=(w*rho*w.derivative())(1)-(w*rho*w.derivative())(0)
assert boundary==3 and integ(w*(rho*w.derivative()).derivative())==boundary-integ(rho*w.derivative()**2)
# Unweighted mass cannot replace original rho-weighted inner product.
raw=matrix(QQ,2,2,lambda i,j:integ(b[i]*b[j]));K2=matrix(QQ,2,2,lambda i,j:integ(rho*b[i].derivative()*b[j].derivative()));M2=matrix(QQ,2,2,lambda i,j:integ(rho*b[i]*b[j]));L2=M2.inverse()*K2
assert L2.transpose()*raw !=raw*L2
out={'schema':'Theory399OriginalWeightedShearEnergy-v1','receiver':'rho=viscosity=1+x, original prescribed force(0,x), difference of shears on[0,1] with identical initial and homogeneous difference boundary values','changed_exact_checks':rows,'hostile_boundary_term':str(boundary),'hostile_unweighted_adjoint_rejected':True,'continuum_argument':'The force cancels when subtracting the two shears. Weighted integration by parts gives halfd_t||w||rho²=-||w_x||rho². Zero initialdifference and zero boundaryterm imply w=0. Exact changed Galerkin matrices support the same identity but do not replace this continuum proof.','guards':['Higher-dimensional solutions and changed boundaries are outside this shear uniqueness conclusion.','A changed initial same-force shear is not the original initialized receiver.'],'automatic_promotions':0,'native_composition':False}
(D/'weighted-force-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('weighted original shear4 changed,2hostile guards')
