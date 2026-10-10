from pathlib import Path
import sympy as S,json
O=Path(__file__).resolve().parent
v1,v2,a1,a2,b1,b2,w,r,r1,r2,r3,T=S.symbols('v1 v2 a1 a2 b1 b2 w r r1 r2 r3 T')
W=v1*a2-v2*a1;F1=v1*v1*b2-v1*v2*b1-3*v1*a1*a2+3*v2*a1*a1;F2=v1*v2*b2-v2*v2*b1-3*v1*a2*a2+3*v2*a1*a2
V=r*v2+r1*w*v1;A=r*a2+2*r1*v1*v2+r1*w*a1+r2*w*v1*v1;B=r*b2+3*r1*(v1*a2+a1*v2)+r1*w*b1+3*r2*(v1*v1*v2+w*v1*a1)+r3*w*v1**3
L1=S.expand(F1.xreplace({v2:V,a2:A,b2:B})-r*F1);L2=S.expand(F2.xreplace({v2:V,a2:A,b2:B})-(r*r1*w*F1+r*r*F2))
assert S.expand(L1-(3*r1*v1*v1*W+3*r2*v1**4*v2+r3*w*v1**5))==0
L2W=S.cancel(L2.subs(a2,(T+v2*a1)/v1));assert not L2W.free_symbols&{a1,a2,b1,b2};assert S.denom(L2W)==1
(O/'generic-full-jet-kernel-receipt-v1.json').write_text(json.dumps(dict(schema='Theory369GenericFullJetKernel-v1',status='PASS',automatic_promotions=0,coordinate_map='(z,w)->(z,r(z)w);r nonzero on declared overlap',input_derivatives=['r','r1=dr/dz','r2=d2r/dz2','r3=d3r/dz3'],V2=str(V),A2=str(A),B2=str(B),F1=str(F1),F2=str(F2),top_matrix=[['r','0'],['r*r1*w','r^2']],lower_F1=str(L1),lower_F2=str(L2),lower_F2_in_W=str(L2W),lower_reparam_invariants_only=True,original_native_adapter_supplied=False),indent=2,sort_keys=True)+'\n');print('PASS generic full third-jet map and exact lower invariant terms')
