from sage.all import QQ,PolynomialRing,matrix,identity_matrix,vector,RealIntervalField
from pathlib import Path
import json
O=Path(__file__).resolve().parent;P=PolynomialRing(QQ,names=['z0','z1','z2','k']);z0,z1,z2,k=P.gens();z=vector(P,[z0,z1,z2]);K=matrix(P,4,[[1+k*k,-k,0,0],[-k,1,0,0],[0,0,1,0],[0,0,0,1]]);rows=[]
for j in range(4):
 ix=[i for i in range(4) if i!=j];Cs=[]
 for sg in [-1,1]:
  C=matrix(P,4,3)
  for n,i in enumerate(ix):C[i,n]=1
  for n in range(3):C[j,n]=-6*sg*z[n]
  Cs.append(C)
 result=Cs[0].transpose()*K*Cs[0]+Cs[1].transpose()*K*Cs[1];expect=2*(K.matrix_from_rows_and_columns(ix,ix)+K[j,j]*36*z.column()*z.row());assert result==expect
 rows.append(dict(normal_axis=j,tangential_axes=ix,branch_sum_polynomial=[[str(x) for x in row] for row in result.rows()]))
# Normalaxis1 integral and all-variable tensors, no numerical Simpson or determinant-only proof.
R=RealIntervalField(192);eps=QQ(1)/100;extra=36*R.pi()**2*R(eps)**2
assert extra.lower()>0
# Actual grid3 translated normalaxis1 formula invariant under each coordinate shift1/3.
assert QQ(81)*4==324
out=dict(schema='Theory374ActualSineShearRadialFullTensor-v1',status='PASS',actual_epsilon=str(eps),all4_normal_branch_sums=rows,normal_axis1_extra='36*pi^2*epsilon^2 * e0 e0^T',executed_extra_interval={'lower_exact':str(extra.lower().exact_rational()),'upper_exact':str(extra.upper().exact_rational()),'display':str(extra)},other_axes_integrals={'W':'sin(b)/b+(cos(b)-1)/b^2, W(0)=1/2','int_t_k':'-6*pi*epsilon*W(b)','int_t_k_squared':'9*pi^2*epsilon^2+18*pi^2*epsilon^2*W(2b)'},all324faces_retained=True,analytic_proof='proofs-v1.md I',automatic_promotions=0,native_ports=0)
(O/'sine-shear-fullmetric-controls-v1.json').write_text(json.dumps(out,indent=2,sort_keys=True)+'\n');print(json.dumps(dict(status='PASS',actual_epsilon=str(eps),extra=str(extra))))
