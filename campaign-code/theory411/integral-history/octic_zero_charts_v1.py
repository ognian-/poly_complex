from sage.all import *
from pathlib import Path
import json
D=Path(__file__).parent;R=PolynomialRing(QQ,names=('A','a','u','v','x','y','z','C','D','q','h'));A,a,u,v,x,y,z,C,B,q,h=R.gens();f=x**8+y**8-z**8;I=R.ideal([-A*a*u*x+C*C*q*z*z,-A*a*v*y+B*B*q*z*z,f]);rows=[]
# Actual a=0 and z=1 chart, including its nonreduced transverse square ideal.
J=I+R.ideal(a,z-1);rhs=R.ideal(a,z-1,f,q*C*C,q*B*B);assert J==rhs
base=R.ideal(a,z-1,f);assert J==(base+R.ideal(q)).intersection(base+R.ideal(C*C,B*B));rows.append({'chart':'a=0,z=1','equations':['x8+y8=1','qC²=0','qD²=0'],'primary_factorization':'(q) intersection (C²,D²), modulo a,z−1,f','fat_component_length':4,'fat_basis':['1','C','D','CD']})
# u=0, with the actual opposite equation unit; no x=0 exclusion needed.
U=I+R.ideal(u,z-1,h*a*v*y-1);V=R.ideal(u,z-1,f,h*a*v*y-1,A-q*B*B*h,q*C*C);assert U==V;rows.append({'chart':'u=0,z=1,a*v*y unit','equations':['A=qD²/(avy)','qC²=0','x8+y8=1'],'generic_residual_branch_thickness':2})
U=I+R.ideal(v,z-1,h*a*u*x-1);V=R.ideal(v,z-1,f,h*a*u*x-1,A-q*C*C*h,q*B*B);assert U==V;rows.append({'chart':'v=0,z=1,a*u*x unit','equations':['A=qC²/(aux)','qD²=0','x8+y8=1'],'generic_residual_branch_thickness':2})
# The overlap u=v=0 agrees with the a=0 residual thickening, regardless of a.
U=I+R.ideal(u,v,z-1);V=R.ideal(u,v,z-1,f,q*C*C,q*B*B);assert U==V
# Projective infinity, x*y units: z=0 removes q,C,D terms exactly.
U=I+R.ideal(z,h*x*y-1);base=R.ideal(z,f,h*x*y-1);V=base+R.ideal(A*a*u,A*a*v);assert U==V;decomp=(base+R.ideal(A)).intersection(base+R.ideal(a)).intersection(base+R.ideal(u,v));assert U==decomp
rows.append({'chart':'z=0,x*y unit','equations':['x8+y8=0','A a u=0','A a v=0'],'decomposition':'(A) intersection (a) intersection (u,v), modulo z,f and x*y localization','scope':'This is the unreduced ambient inverse-ideal chart; saturation/strict transform may remove excess components.'})
# Actual transverse fat component is length4; reducing drops3 units, not just1.
S=PolynomialRing(QQ,names=('c','d'));cc,dd=S.gens();F=S.quotient(S.ideal(cc*cc,dd*dd));assert S.ideal(cc*cc,dd*dd).vector_space_dimension()==4
out={'schema':'Theory411ActualOcticZeroCharts-v1','original_residual_quadrics':['−A a u x+C²q z²','−A a v y+D²q z²'],'actual_base':'x8+y8=z8','rows':rows,'all_ideal_equalities_exact':True,'new_overlap':'u=v=0,z=1 gives the same q(C²,D²) fat branch as a=0,z=1, so the length4 contribution is shared, not two disjoint length2 points.','hostile':'Replacing (C²,D²) by (C,D) changes transverse length4 to1; replacing a0 by q0 discards an entire fat component.','remaining':'Match these actual ambient charts with original global exceptional E1/E2a/E2b/E3 labels, saturate the chosen strict inverse transform, glue refined Segre/normal cones and compute all24 original marked columns.','automatic_promotions':0};(D/'octic-zero-charts-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS actuala/u/v/z zerocharts, sharedlength4 fatbranch and exactdecompositions')
