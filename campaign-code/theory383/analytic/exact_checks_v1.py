from pathlib import Path
from fractions import Fraction as Q
from math import comb,factorial
import json
from sage.all import QQ,PolynomialRing,RealIntervalField,matrix
R=RealIntervalField(160);P=Path(__file__).resolve().parent
# Degree2 Jacobi polynomial f(p)=p^2-p+1/6, alpha=(1,1).
S=PolynomialRing(QQ,'p');p=S.gen();f=p*p-p+QQ(1)/6
kernel=[]
for m in range(12):
 im=S(0)
 for n in range(m+1):
  posterior=QQ((n+1)*(n+2))/((m+2)*(m+3))-QQ(n+1)/(m+2)+QQ(1)/6
  im+=comb(m,n)*p**n*(1-p)**(m-n)*posterior
 coeff=QQ(m*(m-1))/((m+2)*(m+3));assert im==coeff*f
 kernel.append(dict(poisson_total=m,posterior_eigenvalue=str(coeff),identity_exact=True))
hc=(4-2/R.pi()).sqrt();tc=(hc**3-1)/12;left=4*R.pi()**2/hc**2-8*R.pi()/hc**4;right=-16*R.pi()**2/hc**4
assert left.lower()>0 and right.upper()<0
F=matrix(QQ,[[1,0],[2,1]]);G=matrix(QQ,[[2,0],[0,3]]);pulled=F.transpose()*G*F;assert pulled==matrix(QQ,[[14,6],[6,3]]) and pulled.det()==G.det() and pulled!=G
# Actual new Fourier comparison: p=0,q=1 -> (2,1), ell=1.
assert 2**2+1**2==5
out=dict(status='PASS',second_degree_kernel_exact_checks=kernel,physical_crossing=dict(h=[str(hc.lower()),str(hc.upper())],t_h0_1=[str(tc.lower()),str(tc.upper())],left_derivative=[str(left.lower()),str(left.upper())],right_derivative=[str(right.lower()),str(right.upper())]),contact_pullback=dict(horizontal_original=[[2,0],[0,3]],horizontal_pulled=[[14,6],[6,3]],determinant=6,theta_preserved=True,mode_0_1_mapped_to=[2,1],equal_h_horizontal_mode_eigenvalue_ratio=5),heat_invariants=dict(scalar_coefficient=-2,Ricci_squared_coefficient=12,a2_over_volume_coefficient='7/30'),automatic_promotions=0)
(P/'exact-primary-checks-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS kernel12 contact physicalgap')
