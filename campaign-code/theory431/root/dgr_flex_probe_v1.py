"""Exact flex identities on the actual DGR Painleve cover; no marking promotion."""
from pathlib import Path
import json
from sage.all import *
D=Path(__file__).resolve().parent
S=PolynomialRing(QQ,names=('h','g','r'));h,g,r=S.gens()
quartic=4*g*g*r**4+16*g*h*r**3-12*g*r*r-3
T=PolynomialRing(S,'z');z=T.gen()
disc=T(quartic(r=z)).discriminant() if False else None
# Treat r as polynomial variable over the rational h,g coefficient ring.
K=PolynomialRing(QQ,names=('h','g'));hh,gg=K.gens();U=PolynomialRing(K,'r');rr=U.gen()
F=4*gg**2*rr**4+16*gg*hh*rr**3-12*gg*rr**2-3
disc=F.discriminant().factor()
rows=[]
V=PolynomialRing(QQbar,'x');x=V.gen()
for hv,gv in [(1,1),(2,5),(1,-2),(0,1)]:
 hv,gv=QQ(hv),QQ(gv);c3=QQ(9)*gv/4;k=1/c3
 f3=c3*x**3-9*hv*x*x-6*x
 Q=4*gv*gv*x**4+16*gv*hv*x**3-12*gv*x*x-3
 roots=Q.roots(multiplicities=False);assert len(roots)==4
 maps=[];coefficient_rows=[];zero_charts=0
 for rv in roots:
  b=QQ(4)/3*rv;dsq=4*(rv+hv/gv);d=dsq.sqrt()
  if d==0:
   assert gv==-2*hv*hv and 3*b*b+QQ(8)/(3*gv)==0
   e=(b**3).sqrt();zero_charts+=1;chart='constant-B'
  else:e=(3*b*b+QQ(8)/(3*gv))/(2*d);chart='nonzero-slope-B'
  A=x+b;B=d*x+e
  assert A**3-B**2==k*f3
  assert gcd(A,f3).degree()==0 and gcd(B,f3).degree()==0
  numerator=3*f3-A*f3.derivative()
  omega=c3*(-d*x+2*d*b-3*e)/6
  assert numerator==6*B*omega
  assert A**3-(B+1)**2!=k*f3
  coefficient_rows.append([omega[0],omega[1]])
  maps.append(dict(quartic_root=str(rv),b=str(b),d=str(d),e=str(e),chart=chart,polynomial_identity=True,primitive_differential=[str(omega[0]),str(omega[1])],target_k=str(k),X='(lambda+b)/xi^2',Y='(d*lambda+e)/xi^3',branch_coprimality=True,degree_argument='X has a pole of order2 at each of the three totally ramified finite branch points and none at infinity; deg(X)=6, target X degree2, hence map degree3.'))
 M=matrix(QQbar,coefficient_rows);ranks=[int(M.matrix_from_rows([i,j]).rank()) for i in range(4) for j in range(i+1,4)]
 assert M.rank()==2 and all(v==2 for v in ranks)
 rows.append(dict(h=str(hv),g=str(gv),discriminant=str(gv*(3*hv*hv+2*gv)),maps=maps,differential_span_rank=2,all_pair_ranks=ranks,constant_B_charts=zero_charts))
 print(hv,gv,'four maps, span2, d0charts',zero_charts,flush=True)
assert rows[2]['constant_B_charts']==1
out=dict(schema='Theory431DGRFlexMapProbe-v1',status='PASS-COMPUTATIONAL-REVIEW-PENDING',source_quartic=str(F),quartic_discriminant=str(disc),rows=rows,all_source_equation_identities_exact=True,hostile_wrong_B_rejected=True,source_singular_parameters_excluded=True,guards=['QQbar numbers are exact algebraic numbers; displayed approximations identify chosen roots but are not standalone exact coefficient encodings.','Degree argument uses smooth compact normalization of xi^6=f3 and distinct roots.','Actual curve maps and two holomorphic rows do not yet give DGR surface-coordinate functions or original integral H1 marking.','Twisted target E_k must be compared with the unit CM3 curve with retained sixth-root choice.','No automatic source theorem, native or formal promotion.'],automatic_promotions=0)
(D/'dgr-flex-probe-output-v1.json').write_text(json.dumps(out,indent=2)+'\n')
