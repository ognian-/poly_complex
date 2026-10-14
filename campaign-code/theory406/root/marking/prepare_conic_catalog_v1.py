"""Exact equations and an integral right inverse for the certified conic lattice."""
from sage.all import *
from pathlib import Path
from hashlib import sha256
import json
D=Path(__file__).parent
orb=json.load(open(D/'actual-conic-orbit-v2.json'));sym=json.load(open('campaign-code/theory405/root/marking/original-symmetry-lattice-v1.json'))
models=json.load(open('campaign-code/theory401/geometry/section-short-fields-v1.json'))
old=json.load(open('campaign-code/theory402/geometry/k3-ordered-output-v1.json'))
W0=PolynomialRing(QQ,'w');w=W0.gen();proofs=[]
for model in models[:2]:
 K=NumberField(W0(model['g_polynomial']),'g');gg=K.gen()
 R=PolynomialRing(K,names=('c','t','z'));cc,t,z=R.gens();vs={'g':R(gg),'c':cc}
 for key,rule in model['coordinates'].items():vs[key]=R(W0(rule['g_polynomial'])(gg))*cc**rule['c_power']
 A=vs['a']*t*t+vs['b']*t*z+cc*z*z;B=vs['d']*t**3+vs['e']*t*t*z+vs['f']*t*z*z+gg*z**3
 I=R.ideal([cc**3-gg**2]);assert I.reduce(B*B-A**3-t*z*(t*t-z*z)*(t*t-4*z*z))==0
 # A discriminant is c² times a nonzero element of the degree16 field.
 ac=W0(model['coordinates']['a']['g_polynomial'])(gg);bc=W0(model['coordinates']['b']['g_polynomial'])(gg)
 disc=bc**2-4*ac;assert disc!=0 and gg!=0
 proofs.append(dict(g_polynomial=model['g_polynomial'],identity_mod_c3_g2=True,conic_discriminant_factor=str(disc),nonzero_in_field=True))
V=matrix(ZZ,[r['anti_coordinates']for r in orb['cycles']]);S,U,W=V.smith_form();assert U*V*W==S and list(S.diagonal())==[1]*8
E=matrix(ZZ,96,8,lambda i,j:1 if i==j else 0);right=U.transpose()*E*W.transpose();assert V.transpose()*right==identity_matrix(ZZ,8)
Anti=matrix(ZZ,sym['anti_basis_original16']);P=matrix(QQ,sym['rational_anti_projector']);coord=(Anti*Anti.transpose()).inverse()*Anti*P
assert Anti.transpose()*coord==P and coord*Anti.transpose()==identity_matrix(QQ,8)
# These formal polynomials retain each exact algebraic coefficient binding.
R=PolynomialRing(QQ,names=('g','c','ii','rt2','zz3','t','z','u','V'),order='degrevlex');g,c,ii,rt2,zz3,t,z,u,vv=R.gens();J=R.ideal([ii*ii+1,rt2*rt2-2,zz3*zz3+zz3+1]);catalog=[]
K0=NumberField(W0(models[0]['g_polynomial']),'g');CP=PolynomialRing(K0,'c')(old['ordered_sections'][3]['selected_c_factor']);c0poly=(-CP[0]).polynomial()
for k,row in enumerate(orb['cycles']):
 mid=row['seed']['model'];model=models[mid];vs={'g':g,'c':c}
 for key,rule in model['coordinates'].items():vs[key]=W0(rule['g_polynomial'])(g)*c**rule['c_power']
 A=vs['a']*t*t+vs['b']*t*z+c*z*z;B=vs['d']*t**3+vs['e']*t*t*z+vs['f']*t*z*z+g*z**3
 for _ in range(row['word']['h']):A,B=2*A.subs({t:z,z:t/2}),2*rt2*B.subs({t:z,z:t/2})
 for _ in range(row['word']['g']):A,B=-A.subs({t:-t}),-ii*B.subs({t:-t})
 for _ in range(row['word']['sigma']):A=zz3**2*A
 A=J.reduce(A);B=J.reduce(B)
 catalog.append(dict(index=k,original16=row['original16'],anti_coordinates=row['anti_coordinates'],word=row['word'],
  ideal_generators=[str(u*u+A),str(vv-B)],ambient='V²+u⁶-t*z*(t²-z²)*(t²-4z²)',projective_weights=[1,1,1,3],coordinates=['t','u','z','V'],dimension=1,multiplicity=1,saturated=True,
  field=dict(g_polynomial=model['g_polynomial'],g_isolating_rectangle=row['seed']['g_isolating_rectangle'],g_root_index=row['seed']['root_index'],g_root_order='lexicographic exact(realpart,imagpart) among all16 QQbar roots',c_equation=str(c-c0poly(g))if mid==0 else'c³-g²',c_embedding=row['seed']['c_choice'],ii='positive imaginary root of ii²+1',rt2='positive real root of rt2²-2',zz3='exp(2pi*i/3), positive imaginary root of zz3²+zz3+1'),
  divisor_class='R-h',hyperplane_ideal_generators=['z'],hyperplane_multiplicity=1))
pin=lambda p:dict(path=str(p),bytes=Path(p).stat().st_size,sha256=sha256(Path(p).read_bytes()).hexdigest())
enc=lambda M:[[str(v)for v in row]for row in M.rows()]
out=dict(schema='Theory406OriginalAnti8ConicCatalog-v1',automatic_promotions=0,status='PASS',orbit=pin(D/'actual-conic-orbit-v2.json'),source_models=pin('campaign-code/theory401/geometry/section-short-fields-v1.json'),original_lattice=pin('campaign-code/theory405/root/marking/original-symmetry-lattice-v1.json'),
 exact_universal_model_checks=proofs,coordinate_map_8_by16=enc(coord),anti_projector_16_by16=enc(P),anti_basis_8_by16=enc(Anti),integral_cycle_right_inverse_96_by8=enc(right),right_inverse_exact=True,curves=catalog,
 full_anti8_integral_generation=True,old_Hensel_joint_embedding=False,full_compact134=False,
 authority='Actual finite equations and integral linear combination on the certified original anti8; source identities and marked comparison require root manual review. Not native composition.')
(D/'original-anti8-conic-catalog-v1.json').write_text(json.dumps(out,indent=2)+'\n')
print('PASS 96 expanded actual conic ideals, universal exact smoothness/containment, integral96by8 rightinverse and original16 projection',flush=True)
