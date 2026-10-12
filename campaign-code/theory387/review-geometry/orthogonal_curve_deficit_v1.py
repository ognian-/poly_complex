from sage.all import *
from pathlib import Path
import json
P=Path(__file__).parent;S=P.parent/'geometry';d=json.loads((S/'CM11-special-orbits-v1.json').read_text());c=json.loads((S/'CM11-enlarged-curve-lattice-v1.json').read_text())
D=matrix(ZZ,d['fixed_integral_recipe_basis']);C=matrix(ZZ,c['fixed_lattice_basis']);G=matrix(ZZ,d['rosati_gram']);T=matrix(QQ,d['galois_matrix'])
Pair=C*D.transpose();assert Pair.rank()==3
K=Pair.right_kernel_matrix();assert K.base_ring()==ZZ and K.nrows()==2
Div=K*D;assert Div*T==Div and C*Div.transpose()==0
Norm=Div*G*Div.transpose();assert Norm.is_positive_definite();raw=matrix(ZZ,c['pairing_matrix']);assert raw*Div.transpose()==0
out=dict(schema='Theory387IndependentCM11CurveBlindDivisors-v1',fixed_divisor_rank=5,invariant_curve_functional_rank=3,restricted_pairing_rank=3,integral_pairing_matrix=[list(map(int,r))for r in Pair],kernel_in_fixed_divisor_basis=[list(map(int,r))for r in K],actual_fixed_divisor_recipes=[list(map(int,r))for r in Div],positive_Rosati_gram=[list(map(int,r))for r in Norm],gram_determinant=str(Norm.det()),all_old_and_new_curve_functionals_vanish=True,positive_rosati_norms=[str(x)for x in Norm.diagonal()],authority='independent exact construction on actual divisor and curve recipe lattices; no integral NS saturation',interpretation='Two independent rational F3-invariant divisor recipe directions are invisible to every currently enumerated old and new curve functional. This is a producer-span deficit within the declared family, detected by a nondegenerate positive Rosati metric.',nonclaims=['Not numerically trivial divisors: Rosati norms are positive.','No vanishing against all curves.','A nonzero Frobenius-fixed divisor class does not supply rational CM15 H1 maps.','No Chow descent of a particular representative is inferred solely from class invariance.'],successor='Add actual curves with a nonzero pairing on one of these two explicit fixed divisor combinations; retain all orbit functions and recompute invariant degree image.',automatic_promotions=0)
(P/'orthogonal-curve-deficit-v1.json').write_text(json.dumps(out,indent=2));print(json.dumps(out,indent=2))
