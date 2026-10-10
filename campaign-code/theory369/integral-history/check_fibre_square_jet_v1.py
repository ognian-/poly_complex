from pathlib import Path
import sympy as S,json
O=Path(__file__).resolve().parent
v1,v2,a1,a2,b1,b2,w=S.symbols('v1 v2 a1 a2 b1 b2 w')
W=v1*a2-v2*a1
F1=v1*v1*b2-v1*v2*b1-3*v1*a1*a2+3*v2*a1*a1
F2=v1*v2*b2-v2*v2*b1-3*v1*a2*a2+3*v2*a1*a2
V=2*w*v2;A=2*w*a2+2*v2*v2;B=2*w*b2+6*v2*a2
Wp=S.expand(v1*A-V*a1)
G1=S.expand(F1.xreplace({v2:V,a2:A,b2:B}))
G2=S.expand(F2.xreplace({v2:V,a2:A,b2:B}))
assert S.expand(Wp-(2*w*W+2*v1*v2*v2))==0
assert S.expand(G1-(2*w*F1+6*v1*v2*W))==0
assert S.expand(G2-(4*w*w*F2-12*w*v2*v2*W-12*v1*v2**4))==0
assert S.expand(G1.subs(w,0)-6*v1*v2*W)==0
assert S.expand(G2.subs(w,0)+12*v1*v2**4)==0
R=dict(schema='Theory369FibreSquareFullJet-v1',status='PASS',automatic_promotions=0,
 coordinate_map='GLOBAL fibre-square F:S->Sprime; local (z,w)->(z,w^2), admitted target line bundle L^2',
 W_pullback=str(Wp),F1_pullback=str(G1),F2_pullback=str(G2),top_matrix=[['2*w','0'],['0','4*w^2']],
 variance='F^*(Omega_Sprime tensor K_Sprime) -> Omega_S tensor K_S',
 local_cokernel='O/(w) direct_sum O/(w^2), complex characteristic zero; at infinity use u=1/w -> u^2',
 determinant_local='8*w^3',determinant_divisor='3*(D0+Dinf)',
 ramification_guard='top quotient zero at ramification does not force full lower generators zero',
 global_cokernel_splitting_claim=False,original_native_adapter_supplied=False)
(O/'fibre-square-full-jet-receipt-v1.json').write_text(json.dumps(R,indent=2,sort_keys=True)+'\n')
print('PASS literal fibre-square full jets; variance and local ramification cokernel stated')
