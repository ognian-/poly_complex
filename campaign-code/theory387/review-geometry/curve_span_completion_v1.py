from sage.all import *
from pathlib import Path
import json
P=Path(__file__).parent;S=P.parent/'geometry';d=json.loads((S/'CM11-special-orbits-v1.json').read_text());c=json.loads((S/'CM11-enlarged-curve-lattice-v1.json').read_text());G=matrix(ZZ,d['rosati_gram']);T=matrix(QQ,d['galois_matrix']);A=matrix(ZZ,c['pairing_matrix']);K=CyclotomicField(11);z=K.gen()
basis=[K(1)]+[z**k+z**-k for k in range(1,5)];B=matrix(QQ,[[x[i]for i in range(10)]for x in basis])
new=[];norms=[]
for j in [1,2]:
 for k in range(11):
  n=zero_vector(ZZ,25);diag=2+3**j+z**k+z**-k;dc=B.solve_left(vector(QQ,[diag[i]for i in range(10)]));assert dc.denominator()==1
  for i,x in enumerate(dc):n[i]=x
  m=(-3**j*k)%11
  n[5+10*(j-1)]+=1
  for i in range(10):n[5+10*(j-1)+i]+=(z**m)[i]
  f=n*G
  if j==1:assert f==A[11+k] # independent norm formula agrees with all original mixed curves
  else:new.append(f);norms.append(n)
AA=matrix(ZZ,list(A.rows())+new);W=AA.row_module().basis_matrix();assert W.nrows()==25
F=matrix(QQ,[W.solve_left(v*T.inverse().transpose())for v in W]);assert F.denominator()==1
I=(F-1).change_ring(ZZ).left_kernel().basis_matrix();fixed=I*W;assert fixed.nrows()==5
Deg=gcd(fixed.column(0));assert Deg==5
DD=matrix(ZZ,d['fixed_integral_recipe_basis']);assert (fixed*DD.transpose()).rank()==5
out=dict(schema='Theory387IndependentCM11CurveSpanCompletion-v1',actual_curves=['(1+zeta^%s+pi^2)_*C'%k for k in range(11)],field='F243',norm_formula='ffdagger=(11+zeta^k+zeta^-k)+D(2,0)+D(2,-9k mod11)',norm_divisor_recipe_vectors=[list(map(int,r))for r in norms],new_pairing_functionals=[list(map(int,r))for r in new],new_theta_degrees=[int(r[0])for r in new],old_functional_rank=15,new_functional_rank=25,new_lattice_basis=[list(map(int,r))for r in W],new_fixed_functional_rank=5,new_fixed_pairing_rank=5,fixed_lattice_basis=[list(map(int,r))for r in fixed],fixed_degree_gcd=int(Deg),full_pairing_lattice_index=str(abs(W.det())),two_previous_blind_fixed_divisors_now_detected=True,authority='Independent exact construction plus actual endomorphism/projection-formula derivation; same finite field and marked NS recipe basis',retained_residual='All rational geometric divisor directions now detected by actual enumerated curve functionals, but invariant integral theta degree remains5Z. This does not certify whole numerical curve lattice or Chow descent; new curve producers with different fixed degree divisibility remain necessary.',automatic_promotions=0)
(P/'curve-span-completion-v1.json').write_text(json.dumps(out,indent=2));print({k:out[k]for k in ['old_functional_rank','new_functional_rank','new_fixed_functional_rank','new_fixed_pairing_rank','fixed_degree_gcd','full_pairing_lattice_index','new_theta_degrees']})
