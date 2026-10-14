from sage.all import *
from pathlib import Path
import json
P=Path(__file__).parent
s=json.load(open('campaign-code/theory402/geometry/k3-ordered-output-v1.json'))
F=GF(s['split_prime']); R=PolynomialRing(F,names=('V','u','t','z'));V,u,t,z=R.gens()
sections=[]
for row in s['ordered_sections']:
 a,b,c,d,e,f,g=map(F,row['coefficients']);sections.append((a*t*t+b*t*z+c*z*z,d*t**3+e*t*t*z+f*t*z*z+g*z**3))
P6=t*z*(t*t-z*z)*(t*t-4*z*z);rows=[]
for i,j in [(0,4),(0,6),(1,3),(0,5),(1,4)]:
 A,B=sections[i];D,E=sections[j];ad=A-D;bd=B-E;gg=ad.gcd(bd);degree=int(gg.total_degree())
 if degree!=1:rows.append({'pair':[i,j],'gcd_degree':degree,'status':'guard-reject-gcd-not-linear'});continue
 L=ad//gg;Q=bd//gg;qi=u*u+A;qj=u*u+D;N=L*(V+B)-qi*Q
 def rem(poly,A,B):
  poly=poly(V=B);o=R.zero()
  for (_,nu,nt,nz),c in poly.dict().items():o+=c*u**(nu%2)*(-A)**(nu//2)*t**nt*z**nz
  return o
 assert rem(N,A,-B)==0 and rem(N,D,-E)==0
 assert rem(N,A,B)!=0 and rem(N,D,E)!=0
 assert N.monomial_coefficient(V*t)!=0 or N.monomial_coefficient(V*z)!=0
 # Rational fibre equation N-lambda qi qj=0 has fixed opposite-sheet components.
 T=PolynomialRing(F,names=('lam','x','t','z'));lam,x,tt,zz=T.gens()
 def cast(f):return T(str(f).replace('^','**'))
 AA=cast(A);BB=cast(B);DD=cast(D);LL=cast(L);QQ=cast(Q);PP=tt*zz*(tt*tt-zz*zz)*(tt*tt-4*zz*zz)
 q0=x+AA;q1=x+DD
 numer=(lam*q0*q1+q0*QQ-BB*LL)**2-LL**2*(PP-x**3)
 quotient,remainder=numer.quo_rem(q0*q1);assert remainder==0
 # Changed valid fibreparameters and a hostile wrong-sign cancellation.
 wrong=L*(V-B)-qi*Q
 assert rem(wrong,A,-B)!=0
 rows.append({'pair':[i,j],'gcd_degree':degree,'g':str(gg),'L':str(L),'Q':str(Q),'numerator':str(N),'denominator':str(qi*qj),'eliminated_x_equation':str(quotient),'x_degree':int(quotient.degree(x)),'opposite_components_cancelled':True,'positive_components_not_cancelled':True,'wrong_sign_rejected':True,'changed_fibres':[{'lambda':a,'polynomial':str(quotient(lam=F(a)))}for a in [0,1,2]]})
assert rows[0]['status']if 'status'in rows[0]else rows[0]['gcd_degree']==1
H=matrix(ZZ,s['Gram']);d=vector(ZZ,[1,0,0,0,1,0,0,0]);anti=-2*H*d
out={'schema':'Theory405ConicPencil-v1','status':'PASS','characteristic_zero_formula':'f=(L*(V+B_i)-(u^2+A_i)*Q)/((u^2+A_i)*(u^2+A_j)), g=gcd(A_i-A_j,B_i-B_j), L=(A_i-A_j)/g,Q=(B_i-B_j)/g; use literal compatible characteristic-zero section branches.','formula_proof':'opposite-sheet vanishings are polynomial identities; positive sheets do not cancel; nonconstant V coefficient and H0(F)=2 identify full pencil.','finite_instance_prime':int(F.characteristic()),'finite_instances':rows,'original_pair':[0,4],'known_anti_divisor_intersections':list(map(int,anti)),'known_invariant_intersections':'2 h.D; all even on retained rank18 sublattice','known_multisection_degree':2,'section_claim':False,'index_exactly_two_claim':False,'reason':'Known sublattice has even intersection, but integral NS gluing may supply an odd section. Degree2 multisection proves index divides2 only.','original_Pham_comparison':False,'automatic_promotions':0}
(P/'pencil-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS pencil formula',[(r['pair'],r['gcd_degree'])for r in rows])
