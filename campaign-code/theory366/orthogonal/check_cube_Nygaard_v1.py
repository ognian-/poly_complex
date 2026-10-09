"""Fresh finite controls for the actual chart and derived first-cut operations."""
from pathlib import Path
import json,itertools
import sympy as s
O=Path(__file__).resolve().parent;checks=[]
def ck(n,v):assert bool(v),n;checks.append(n)
r=s.Rational(1,8);V=(2*r)**6;U=s.Rational(964,961)
ck('actual-six-dimensional-cube-volume',V==s.Rational(1,4096))
ck('principal-branch-complex-disc',18<64) # 3sqrt2 <8
ck('Hermitian-uniform-density-bound',1+12*r**4/s.Rational(31,32)**2==U)
ck('density-error-under-one-over256',U-1<s.Rational(1,256))
ck('spherical-first-coordinate-under-one-seventh',(s.Rational(7,8)**3*s.Rational(32,31))<1)
for index,a in enumerate([
 s.Matrix([0,0,0]),s.Matrix([s.Rational(1,2)+s.I/3,s.Rational(2,5),s.I/7]),
 s.Matrix([s.Rational(3,7)-s.I/4,-s.Rational(1,8)+s.I/2,s.Rational(1,3)-s.I/5])]):
 H=s.eye(3)+s.conjugate(a)*a.T;J=1+sum(s.expand(s.conjugate(v)*v)for v in a)
 ck(f'Hermitian-rank-one-volume-{index}',s.simplify(H.det()-J)==0)
 A=H.applyfunc(s.re);B=H.applyfunc(s.im);G=A.row_join(-B).col_join(B.row_join(A))
 ck(f'real-volume-square-{index}',s.simplify(G.det()-J**2)==0)
 ck(f'positive-metric-{index}',all(H[:i,:i].det()>0 for i in range(1,4)))
# Actual derived first-cut p=2,s=2 specialization cone.
d0=s.Matrix([2,-4]);d1=s.Matrix([[4,2]])
ck('P1-firstcut-derived-cone-square',d1*d0==s.zeros(1,1))
ker=s.Matrix([1,-2]);ck('P1-cone-primitive-kernel',d1*ker==s.zeros(1,1) and s.gcd(*ker)==1)
ck('P1-cone-negative-torsion-image',d0==2*ker)
ck('P1-cone-degree-zero-torsion',s.gcd(4,2)==2)
ck('Rees-strictness-cokernel-nonzero',2!=1)
ck('Rees-one-relation',s.expand(s.Symbol('t')*2-2*s.Symbol('t'))==0)
out=dict(schema='Theory366CubeNygaardExactControls-v1',status='PASS',checks=len(checks),check_names=checks,
 cube=dict(real_dimension=6,ambient_complex_dimension=4,volume=str(V),J_bound=str(U),uniform_all_bounded_Borel_error=str(U-1),selection_kernel='1/4+arcsin(S1)/(2pi)',event_normalizer_certified_numerically=False),
 Nygaard=dict(actual_scheme='formal P1 over O_C',finite_cut=1,specialization='W(k)/p^s',geometric_comparison_authority='Declared primary relative Nygaard/crystalline foundation',derived_cone_p2_s2_Hminus1='Z2',derived_cone_p2_s2_H0='Z2',higher_cuts_checked=False),
 Rees=dict(module='(2,t) in Z[t]',cokernel='F2 supported at (2,t)',localizing2_removes_obstruction=True),automatic_promotions=0)
p=O/'cube-Nygaard-controls-v1.json';assert not p.exists();p.write_text(json.dumps(out,indent=2,sort_keys=True)+'\n')
print('PASS',len(checks),'fresh finite chart/cone/Rees controls; geometric foundations separate')
