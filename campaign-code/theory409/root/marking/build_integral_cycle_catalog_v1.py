from sage.all import *
from pathlib import Path
from hashlib import sha256
import json,re,copy
D=Path(__file__).parent;rd=lambda p:json.loads(Path(p).read_text());M=lambda x:matrix(QQ,x)
old=rd('campaign-code/theory408/root/marking/integral-cycle-catalog-v1.json');out=copy.deepcopy(old);mixed=rd(D/'second-conic-actual-output-v2.json');inv=rd(D/'second-conic-inverse-output-v6.json');orb=rd(D/'second-conic-orbit-candidate-v1.json')
assert mixed['status']=='PASS' and orb['known_plus_mixed_index_in_primitive_NS']=='1'
N=M(old['primitive_NS_original22']);gens=out['generators'];before=len(gens)
for j,o in enumerate(orb['orbit']):
 a=o['g'];b=o['sigma'];subs={'t':'((-1)^%d*t)'%a,'u':'(i^(-%d)*zeta3^(-%d)*u)'%(a,b),'z':'z','V':'(i^%d*V)'%a}
 ideal=[re.sub(r'\b(t|u|z|V)\b',lambda m:subs[m[1]],s)for s in mixed['ideal_generators']]
 field=dict(symbols=['k','r','i','zeta3'],base_polynomial=mixed['field_polynomial'],tower_relation='r^3-3',z12_in_base=inv['base_generator_in_absolute'],g_in_base=inv['g_in_absolute'],relations=['i=z12(k)^3','zeta3=z12(k)^4'],embedding=dict(z12='exp(pi*i/6)',g_isolating_rectangle=['-2.236','-2.235','-0.170','-0.169'],r='positive real cube root3'),absolute_degree=192)
 v=vector(QQ,o['original22']);nc=N.solve_left(v);assert all(x in ZZ for x in nc)
 gens.append(dict(id='second-conic-'+str(j),NS_coordinates=list(map(str,nc)),original22=list(map(str,v)),ideal_generators=ideal,coefficient_field=field,multiplicity=1))
A=matrix(ZZ,[g['NS_coordinates']for g in gens]);H,T=A.hermite_form(transformation=True,include_zero_rows=False)
assert H==identity_matrix(ZZ,18) and T*A==H
out.update(schema='Theory409ActualIntegralDivisorCycleCatalog-v1',status='PASS',automatic_promotions=0,integral_cycle_lattice_basis_NS=[[str(v)for v in row]for row in H.rows()],input_to_lattice_basis=[[str(v)for v in row]for row in H.inverse().rows()],basis_to_actual_generators=[[str(v)for v in row]for row in T.rows()],known_cycle_index=1,quotient='0',full_primitive_NS_generated=True,inherited_actual_divisor_count=before,new_actual_divisor_count=12)
targets=rd('campaign-code/theory408/root/marking/conic-census-output-v1.json')['remaining_explicit_equation_targets'];recipes=[]
for row in targets:
 v=vector(ZZ,row['NS_coordinates']);coef=v*T;assert coef*A==v
 recipes.append(dict(original22=row['original22'],NS_coordinates=row['NS_coordinates'],actual_signed_divisor_coefficients=[dict(id=g['id'],coefficient=int(c))for g,c in zip(gens,coef)if c],all_coefficients_integral=True,single_irreducible_conic_ideal=False,guard='Full exact class recipe; the individual irreducible representative equation remains a distinct inverse target.'))
enc=lambda v:json.dumps(v,indent=2)+'\n'
(D/'integral-cycle-catalog-v1.json').write_text(enc(out))
(D/'retained-target-integral-recipes-v1.json').write_text(enc(dict(status='PASS',automatic_promotions=0,targets=recipes)))
pin=lambda p:dict(path=str(p),bytes=Path(p).stat().st_size,sha256=sha256(Path(p).read_bytes()).hexdigest())
orb.update(schema='Theory409ActualSecondConicOrbitGluing-v2',all_actual_equations_by_declared_automorphisms=True,guard='Fixed geometric source and declared coefficient embedding; no family transport inferred.',equation_certificate=pin(D/'second-conic-actual-output-v2.json'),catalog=pin(D/'integral-cycle-catalog-v1.json'))
(D/'second-conic-orbit-output-v2.json').write_text(enc(orb))
assert (D/'integral-cycle-catalog-v1.json').stat().st_size<100_000_000
print('PASS',len(gens),'actual divisors; primitive NS equation index1; both retained target integral recipes')
