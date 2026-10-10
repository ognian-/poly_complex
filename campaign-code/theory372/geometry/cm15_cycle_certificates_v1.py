"""Explicit integer cycle combinations, correcting conservative shadow flags."""
import json,pathlib,hashlib,math
from sage.all import ZZ,QQ,matrix
P=pathlib.Path(__file__).parent
def pin(p):
 p=pathlib.Path(p);b=p.read_bytes();return dict(path=str(p),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
def rows(M):return [list(map(int,r))for r in M]
j=json.load(open(P/'CM15-full-integral-H4-and-divisor-products-v1.json'));d=json.load(open(P/'CM15-explicit-divisor-endomorphism-maps-v1.json'));N=matrix(ZZ,j['NS_saturated_basis']);R=matrix(ZZ,j['NS_raw_traces']);rawbasis=R.row_module().basis_matrix();X=matrix(ZZ,[r['NS_coordinates']for r in d['explicit_actual_divisors']]);D=matrix(ZZ,j['all28_divisor_products']);Ds=matrix(ZZ,j['divisor_saturated_basis']);T=matrix(ZZ,j['divisor_product_to_saturation']);
def integer_left_inverse(M):
 # Smith decomposition gives exact integer right inverse for a primitive
 # full-column-rank matrix: A*M*B=[I;0].
 S,A,B=M.smith_form();n=M.ncols();assert all(S[i,i]==1 for i in range(n));K=B*matrix(ZZ,n,M.nrows(),lambda i,k:1 if i==k else 0)*A;assert K*M==matrix.identity(ZZ,n);return K
NSrecipes=integer_left_inverse(X);assert NSrecipes*X==matrix.identity(ZZ,7)
productrecipes=integer_left_inverse(T);assert productrecipes*D==Ds
theta_half=matrix(ZZ,1,21,[int(QQ(x))for x in j['theta_divided_square_in_divisor_saturation']]);theta_recipe=theta_half*productrecipes;actualthetahalf=theta_recipe*D
sqrecipes=[]
for r in j['divided_square_rows']:
 v=matrix(ZZ,1,1001,r);pivs=list(Ds.change_ring(QQ).pivots());c=v.matrix_from_columns(pivs)*Ds.matrix_from_columns(pivs).inverse();assert c*Ds==v and all(x.denominator()==1 for x in c.list());k=c*productrecipes;assert k*D==v;sqrecipes.append(list(map(int,k.row(0))))
out=dict(schema='Theory372CM15ActualDivisorCycleRecipes-v1',status='PASS',necessary_full_lattice=pin(P/'CM15-full-integral-H4-and-divisor-products-v1.json'),necessary_explicit_divisors=pin(P/'CM15-explicit-divisor-endomorphism-maps-v1.json'),explicit_NS_divisor_integer_recipes=rows(NSrecipes),NS_recipe_source_divisors=[r['id']for r in d['explicit_actual_divisors']],all21_saturated_divisor_cycle_integer_recipes=rows(productrecipes),product_source_labels=j['divisor_product_labels'],theta_square_half_actual_integer_cycle_recipe=list(map(int,theta_recipe.row(0))),all_seven_NS_divided_square_actual_cycle_recipes=sqrecipes,raw_NS_module_basis=rows(rawbasis),raw_NS_backward_identity='NS_saturated_to_raw from v1 refers to this row_module basis, not directly to the21 rectangular trace rows',cycle_class_meaning='Formal signed integer combinations of intersections of actual line bundles Theta and (1+sigma^k)^*Theta-2Theta onA15; not effectiveness or Chow-ring identities',append_only_qualification=dict(frozen_v1_field='theta2_half_cycle_not_supplied=True and divided_squares_automatically_algebraic=False',qualified_current_meaning='v1 rejected automatic division as an authority rule. The NEW explicit integer recipes here prove these integral cohomology classes are actual cycle classes without division in Chow; no exceptional cycle is inferred.'),exceptional_CH2_cycles_supplied=False,standing_target_native_maps=False,automatic_promotions=0)
(P/'CM15-explicit-integer-divisor-cycle-recipes-v1.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n');print(json.dumps(dict(status='PASS',Theta2_half_recipe=out['theta_square_half_actual_integer_cycle_recipe'],NS_cycle_recipes=7,saturated_divisor_cycle_recipes=21,pin=pin(P/'CM15-explicit-integer-divisor-cycle-recipes-v1.json'))))
