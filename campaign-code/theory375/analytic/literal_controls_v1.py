from pathlib import Path
import json
from fractions import Fraction as F
import sympy as s
O=Path(__file__).resolve().parent
x,y,m,n=s.symbols('x y m n',real=True)
G=s.Matrix([[x*x+m*m,x*y+m*n],[x*y+m*n,y*y+n*n]])
v1,v2,a1,a2,b1,b2,z=s.symbols('v1 v2 a1 a2 b1 b2 z')
W=v1*a2-v2*a1;V=v1*b2-v2*b1;F1=v1*V-3*a1*W;F2=v2*V-3*a2*W
sub={v2:v2+2*z*v1,a2:a2+2*z*a1+2*v1*v1,b2:b2+2*z*b1+6*v1*a1}
F1p=s.expand(F1.subs(sub,simultaneous=True));F2p=s.expand(F2.subs(sub,simultaneous=True))
S1=v1*(v1*b2-v2*b1);S2=v2*(v1*b2-v2*b1)
q2=[S1*S1,S1*S2,S2*S2];topsub={v2:v2+2*z*v1,b2:b2+2*z*b1}
M=s.Matrix([[1,0,0],[2*z,1,0],[4*z*z,4*z,1]])
q2p=s.Matrix([s.expand(p.subs(topsub,simultaneous=True)) for p in q2])
assert all(s.expand(c)==0 for c in q2p-M*s.Matrix(q2))
point={v1:1,v2:1,a1:0,a2:0,b1:0,b2:0,z:0}
dirac=[]
for N in (2,5,13):
 for k in [(0,0,0,0),(1,0,0,0),(1,1,1,1),(N-1,0,0,0),(N,0,0,0),(-1,2,-3,1)]:
  counts=1
  for kj in k:counts*=sum(1 for aa in range(N) if 0<=aa-kj<N)
  expected=F(1)
  for kj in k:expected*=max(F(0),F(N-abs(kj),N))
  assert F(counts,N**4)==expected
  dirac.append(dict(N=N,mode=k,pair_count=counts,normalizer=N**4,multiplier=str(expected)))
rows={'independent_feature_Gram_determinant':str(s.factor(G.det())),
 'shared_leg_bias':'E phi_b(X)^2 >0 while E phi_b(X)phi_b(Xprime)=0 for independent target legs',
 'q2_symbol_transition':[[str(c) for c in row] for row in M.tolist()],
 'q2_transition_verified_exact':True,'q2_full_weight10_quadratic_shear_original_F2_squared':str((F2**2).subs(point)),
 'q2_full_weight10_quadratic_shear_transformed_F2_squared':str((F2p**2).subs(point)),
 'q2_highest_symbol_at_point':[str(p.subs(point)) for p in q2p],
 'Dirac_full4_coordinate_pair_counts':dirac,
 'source_contracts':'Complex smooth characteristic0 jets; realPSD independent-leg Gram; actual fullT4 normalized Fourier cube',
 'native_source_applications':0,'automatic_promotions':0}
assert rows['q2_full_weight10_quadratic_shear_transformed_F2_squared']=='144'
(O/'literal-controls-v1.json').write_text(json.dumps(rows,indent=2)+'\n')
print(json.dumps({k:v for k,v in rows.items() if k!='Dirac_full4_coordinate_pair_counts'},indent=2))
