from sage.all import *
from pathlib import Path
import json
D=Path('/home/ogi-agent/github/poly_complex/campaign-code/theory434/review-late-source')
K=CyclotomicField(3,'u');u=K.gen();Q=PolynomialRing(K,'c');L=K.extension(Q.gen()**3-3,'c');c=L.gen();Q=PolynomialRing(L,'x');x=Q.gen();f=x**8-8*(u*c)**2*x**4+4*(u*c)**4
A=Q.quotient(f,'k');k=A.gen();t=k*k/(u*c);w=k*k;Z=-(t**4-4)/(3*t*t)
d=lambda w:Z*(2*c/3)*(w-c*t)/(w*w)
delta=(u-1)*k*(d(u*u*w)-d(w));assert delta.is_unit() and gcd(f,f.derivative())==1
# Monomial basis independent of service geometric basis.
b=[k**j for j in range(8)]
G=matrix(L,8,lambda i,j:(b[i]*b[j]/delta).matrix().trace());assert G.det()
Gi=G.inverse();dual=[sum((Gi[j,i]*b[j] for j in range(8)),A.zero()) for i in range(8)]
assert all((b[i]*dual[j]/delta).matrix().trace()==(i==j) for i in range(8) for j in range(8))
# Casimir as two-variable quotient; check the essential balance on algebra generator.
S=PolynomialRing(L,names=['r','s']);r,s=S.gens();B=S.quotient([S(f(r)),S(f(s))],names=['r','s']);r,s=B.gens()
C=sum((r**i*B(S(dual[i].lift()(S.gen(1)))) for i in range(8)),B.zero());assert (r-s)*C==0
out={'etale':True,'weighted_trace_nondegenerate':True,'monomial_dual_64_pairings':True,'Casimir_generator_balance':True,'trace_normalization':'weighted trace only; no CY volume identification','automatic_promotions':0}
(D/'trace-independent-v1.json').write_text(json.dumps(out,indent=2)+'\n');print(out)
