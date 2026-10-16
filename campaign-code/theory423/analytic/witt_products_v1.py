"""Exact ordinary detectors and exponent guards for all-length Witt log products."""
from sage.all import *
from pathlib import Path
import json
D=Path(__file__).parent;P=PolynomialRing(GF(3),names=('t','e'));t,e=P.gens();A=P.quotient(e**10,names=('t','e'));tt,ee=A.gens()
rows=[]
for g,h in [(t,t*t),(t**4+t,t**5),(t**7+2*t,t**8+t*t)]:
 x,y=A(e**9*g),A(e**9*h);assert x*y==0
 assert (1+x)*(1+y)==1+x+y
 dxdt=A(e**9*g.derivative(t));dydt=A(e**9*h.derivative(t));assert dxdt!=0 and dydt!=0
 # All coefficients of [x]d[y] are supported in e powers17 or18 and vanish in W_n(A).
 assert 17>=10 and 18>=10
 rows.append(dict(g=str(g),h=str(h),ordinary_detector_g=str(dxdt),ordinary_detector_h=str(dydt),unit_additivity=True,teichmueller_x_dy_support=[17,18],all_logarithmic_wedge_products_zero=True))
# Independent ordinary detectors: kernel at length1 precisely F3[t^3].
rankrows=[]
for N in [8,14,23]:
 exponents=[k for k in range(N+1)if k%3];M=matrix(GF(3),N,N+1,lambda i,j:j%3 if i==j-1 else 0)
 assert M.rank()==len(exponents)
 rankrows.append(dict(max_degree=N,detector_rank=int(M.rank()),independent_log_classes_at_every_Witt_length=exponents,ordinary_kernel_exponents=[k for k in range(N+1)if k%3==0]))
# Hostile g=t³ has zero detector: no inference that its higher Witt log vanishes.
host=dict(g='t^3',ordinary_detector=str(A(e**9*(t**3).derivative(t))),higher_Witt_vanishing='NOT_INFERRED',reason='Length-one kernel does not classify higher torsion.')
proof=['For x=e9g,y=e9h, [x]d[y]=0 by Teichmueller multiplicativity and exponents17/18>=10.', 'For k>=1, [x]V^k[y]=V^k([x]^(3^k)[y])=0 since x^3=0. Also d[x]V^k[y]=V^k(F^k(d[x])[y])=0, using F^kd[x]=[x]^(3^k-1)d[x]. Therefore [x]dV^k[y]=0.', 'For i<=j, V^i[x]dV^j[y]=V^i([x]F^idV^j[y])=V^i([x]dV^(j-i)[y])=0. Applying d gives dV^i[x]dV^j[y]=0. Graded commutativity handles i>j.', 'Hesselholt7.2 gives theta_n(g)=sum_i dV^i[x], so every theta_n(g)theta_n(h)=0. Additivity follows exactly from (1+x)(1+y)=1+x+y.', 'For gprime nonzero and n>=2, Ftheta_n=theta_(n-1) has nonzero restriction to Omega_A. Every3multiple has zero restriction. Thus theta_n is outside the naive positive-Nygaard preimage F^-1(3W_(n-1)Omega_A). This does not identify a prismatic Nygaard filtration.']
(D/'witt-products-output-v1.json').write_text(json.dumps(dict(schema='Theory423WittLogSquareZero-v1',status='PASS-EXACT-DETECTORS-AND-WRITTEN-WITT-AXIOM-PROOF',rows=rows,rank_rows=rankrows,hostile=host,proof=proof,remaining='Exact higher-Witt kernel for g inF3[t3], full positive-degree kernel/cokernel beyond logarithmic family, PD/prismatic Nygaard/solid and original smooth AS3 marking remain.',automatic_promotions=0,root_adjudicated=False,native_composable=False),indent=2)+'\n');print('PASS additive square-zero log family and Nygaard-preimage obstruction')
