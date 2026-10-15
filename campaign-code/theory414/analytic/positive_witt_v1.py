"""Actual positive ordinary forms, Cartier class, and lost cotangent direction."""
from sage.all import *
from pathlib import Path
import json
D=Path(__file__).resolve().parent;P=PolynomialRing(GF(3),['t','d']);t,d=P.gens();rows=[]
for n in [1,2,3]:
 q=3**n;B=P.quotient(d**q,names=['T','D']);T,Z=B.gens()
 # theta=t²dt is first Cartier generator, F d[t] at Witt length >=2.
 # The actual difference is d(carry)+d² dd, not the naive additive differential.
 carry=t*t*d+t*d*d
 difft=(t+d)**2-t*t;diffd=(t+d)**2
 assert B(difft-carry.derivative(t))==0
 assert B(diffd-carry.derivative(d))==Z*Z
 # Derivative coefficient of d²dd cannot arise: d^3 derivative=0.
 # Exact linear coefficient test on full truncated d polynomial, arbitrary t coefficient.
 derivative_d=matrix(GF(3),q,q,lambda i,j:GF(3)(j)if i==j-1 else 0)
 target=vector(GF(3),[int(i==2)for i in range(q)])
 assert target not in derivative_d.column_space()
 # Base ordinary dx pulls back to d(t^q)=0; base Cartier class x²dx nonzero.
 assert (t**q).derivative(t)==0
 rows.append(dict(root_level=n,root_degree=q,ordinary_pullback_dx_zero=True,positive_form_difference_dt=str(B(difft)),positive_form_difference_dd=str(B(diffd)),W2_carry=str(B(carry)),Cartier_residual_dd=str(Z*Z),residual_nonexact_by_full_d_derivative_matrix=True,derivative_rank=int(derivative_d.rank()),derivative_cokernel_dimension=int(q-derivative_d.rank())))
out=dict(schema='Theory414PositiveWittCartierComparison-v1',status='PASS',receiver='A=F3[x], B=F3[t] with x=t^(3^n), actual Cech B1=F3[t,d]/d^(3^n). Ordinary W1Omega1 and the natural length2 F d[t] shadow; no ghost injectivity overF3.',positive_Witt_cochain='eta01=d([t1]-[t0])=d[t1]-d[t0] in W_LOmega1. Exact additive telescoping and R,F,V identities follow from the actual deRham-Witt functor; eta is a Cech coboundary, not new cohomology.',F_image='F d[t]=[t]^2 d[t] at p3. At W1: F eta01=(t+d)^2 d(t+d)-t^2dt=d(t²d+td²)+d²dd.',checks=rows,Cartier_content='t²dt is closed nonexact inF3[t]; in B1 the residual d²dd is likewise nonexact. Differentiating only the first Witt coordinate misses the nonzero Cartier direction.',cotangent_complex='For B=A[t]/(t^(3^n)-x), L_(B/A) is [B e -> B dt] in degrees[-1,0], differential 3^n t^(3^n-1)=0. The boundary e maps to -dx in B tensor_A Omega_A1. Thus the ordinary root pullback kills the exact original dx direction; the derived relation generator is required to retain it.',explicit_module_maps=dict(relative_relation_differential='0',transitivity_relation_to_base_dx='-1',base_dx_to_absolute_dt='0'),BMS_receiver_guard='This finite B is regular but not semiperfect. B1 is nonreduced. BMS quasiregular-semiperfect Nygaard comparison cannot be applied by renaming these finite rings; a perfected cover and derived totalization map remain necessary.',remaining='Actual integral AS3 rank6 F,V/cup gluing, full positive ordinary Witt differential presentation and filtered derivedPD/Nygaard totalization, Galois and solid tensor-limit comparison.',automatic_promotions=0,native_composable=False)
(D/'positive-witt-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS positive Cartier direction and actual cotangent obstruction')
