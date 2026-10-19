"""Actual DGR section multiplication in degree2, coefficients certified by balls."""
import os;os.chdir('/home/ogi-agent/github/poly_complex')
from sage.all import *
from pathlib import Path
from itertools import product,combinations
import json
D=Path('campaign-code/theory434/analytic');R=RealBallField(224);C=ComplexBallField(224)
tau=(C(1)+C(-3).sqrt())/2;Om=matrix(C,[[(1+tau)/3,-2],[-QQ(1)/3,(tau-2)/3]]);K=Om*diagonal_matrix(QQ,[1,QQ(1)/6]);N=10
# Uniform complex-point Gaussian bound by completing squares: for |Imw_j|<=B_j,
# -pi eta_j*r_j²+2pi B_j*abs(r_j)<=-pi eta_j/2*r_j²+2pi B_j²/eta_j.
def coeff(i,j,l1,l2):
 if (l2-i-j)%6:return C(0)
 a=2*R.pi()*R(3).sqrt()/6;b=2*R.pi()*R(3).sqrt()
 h1=abs(QQ(1)/2-QQ(l1)/2);h2=abs((QQ(i)-QQ(l2)/2)/6)
 def tail(c,h):
  x=R(N+1)-h;assert x>0;return 2*(-c*x*x).exp()/(1-(-c*(2*x+1)).exp())
 def whole(c,h):return 1+2*sum((-c*(R(n)-h)**2).exp()for n in range(1,N+1))+tail(c,h)
 error=tail(a,h1)*whole(b,h2)+whole(a,h1)*tail(b,h2)
 z=C(0)
 for n,m in product(range(-N,N+1),repeat=2):
  u=vector(C,[QQ(n)+QQ(1)/2-QQ(l1)/2,6*QQ(m)+i-QQ(l2)/2]);z+=(2*C.pi()*C.gen(0)*(u*(K*u))).exp()
 return z+C(R(0,error.upper()),R(0,error.upper()))
cols=list(combinations(range(6),2))+[(i,i)for i in range(6)];cols.sort();rr=list(product(range(2),range(12)));A=matrix(C,24,21,lambda a,b:coeff(*cols[b],*rr[a]));ranks=[]
for residue in range(6):
 ci=[j for j,(i,k)in enumerate(cols)if (i+k)%6==residue];ri=[j for j,(i,k)in enumerate(rr)if k%6==residue];found=None
 for rows in combinations(ri,len(ci)):
  det=A.matrix_from_rows_and_columns(rows,ci).det()
  if not det.contains_zero():found=dict(rows=list(rows),columns=ci,determinant=str(det));break
 ranks.append(dict(residue=residue,columns=len(ci),certified_full_column_rank=found is not None,minor=found))
rank_lower=sum(x['columns']for x in ranks if x['certified_full_column_rank'])
out=dict(schema='Theory434ActualDGRThetaMultiplication-v1',status='PASS',receiver='actual-DGR-CM3-adjugate-divisor-GU',CM='Q(sqrt(-3))',polarization_type=[1,6],domain_dimension=21,codomain_dimension=24,certified_rank_lower=rank_lower,rank_blocks=ranks,columns=cols,rows=rr,coefficients=[[str(x)for x in row]for row in A.rows()],formula='F_i F_j=sum_l c_ij,l G_l, G_l=sum_{s in 2D Z²+l} exp(pi*i/2*s^T K*s+2pi*i*s^T(w+D^-1 beta)), c=sum_u exp(2pi*i*u^T K*u), u=(n+1/2-l1/2,6m+i-l2/2), coefficient0 unless l2=i+j mod6.',conclusion='The21 quadratic products are linearly independent.'if rank_lower==21 else 'Only the printed certified minor rank is established; no full rank claim.',algebraic_conversion_progress='Actual multiplication tensor in the analytic theta basis. If rank21, the image admits no homogeneous quadratic relation. This constrains a proposed projective-coordinate conversion but is not rational algebraic expressions, original coordinate identification or boundary section coefficients.',complex_tail='For eta_j=ImK_jj>0 and |Imw_j|<=B_j, each exponent is bounded by exp(2pi sum B_j²/eta_j)*exp(-pi/2 sum eta_j*r_j²). Thus old real-only bounds extend to compact complex points after halving Gaussian coefficients and adding that prefactor.',distinct_receiver='Central Q(i) type(1,9) is not this receiver; dimensions and coefficient rings cannot be transferred.',automatic_promotions=0,native_composable=False)
(D/'theta-multiplication-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS degree2 rank lower',rank_lower)
