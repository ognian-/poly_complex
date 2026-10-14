"""Exact independent catalog consumer: field constants, word actions, class map."""
from sage.all import *
from pathlib import Path
from hashlib import sha256
import json
D=Path(__file__).parent;root=Path('campaign-code/theory406/root/marking')
def read(p):return json.loads(Path(p).read_text())
def pin(p):
 raw=Path(p).read_bytes();return dict(path=str(p),bytes=len(raw),sha256=sha256(raw).hexdigest())
paths=[root/'original-anti8-conic-catalog-v1.json',root/'actual-conic-orbit-v2.json',root/'prepare_conic_catalog_v1.py',root/'conic-service-dependencies-v1.json',Path('campaign-code/theory401/geometry/section-short-fields-v1.json'),Path('campaign-code/theory405/root/marking/original-symmetry-lattice-v1.json')]
data,orb,models,sym=read(paths[0]),read(paths[1]),read(paths[4]),read(paths[5])
dep=read(paths[3])['catalog'];assert pin(paths[0])['sha256']==dep['sha256']and pin(paths[0])['bytes']==dep['bytes']
F=CyclotomicField(24);e=F.gen();ii=e**6;rt2=e**3+e**(-3);z3=e**8
assert ii**2==-1 and rt2**2==2 and z3**2+z3+1==0
R=PolynomialRing(F,names=('g','c','t','z','u','V'));g,c,t,z,u,vv=R.gens()
loc=dict(zip(R.variable_names(),R.gens()));loc.update(ii=R(ii),rt2=R(rt2),zz3=R(z3))
W=PolynomialRing(QQ,'w');w=W.gen()
def word_action(poly,h,gpower,degree):
 answer=R(0)
 for exps,coeff in poly.dict().items():
  eg,ec,et,ez,eu,ev=exps;assert eu==ev==0
  # Independent monomial action, h first, then g; only surface t,z change.
  value=coeff*g**eg*c**ec
  if h:
   et,ez=ez,et;value/=2**et
   value*=2 if degree==2 else 2*rt2
  value*=(-1)**(gpower*et)
  value*=(-1)**gpower if degree==2 else(-ii)**gpower
  answer+=value*t**et*z**ez
 return answer
reconstructed=[]
for row,orow in zip(data['curves'],orb['cycles']):
 seed=orow['seed'];mid=seed['model'];model=models[mid];wd=orow['word']
 coeffs={k:W(rule['g_polynomial'])(g)*c**rule['c_power']for k,rule in model['coordinates'].items()}
 A=coeffs['a']*t*t+coeffs['b']*t*z+c*z*z
 B=coeffs['d']*t**3+coeffs['e']*t*t*z+coeffs['f']*t*z*z+g*z**3
 A1=word_action(A,wd['h'],wd['g'],2)*z3**(2*wd['sigma'])
 B1=word_action(B,wd['h'],wd['g'],3)
 expected=[u*u+A1,vv-B1]
 actual=[R(sage_eval(s,locals=loc))for s in row['ideal_generators']]
 assert actual==expected,(row['index'],wd)
 assert row['original16']==orow['original16']and row['anti_coordinates']==orow['anti_coordinates']and row['word']==wd
 field=row['field'];assert field['g_polynomial']==model['g_polynomial']
 assert field['g_root_index']==seed['root_index']and field['g_root_order']=='lexicographic exact(realpart,imagpart) among all16 QQbar roots'
 if mid==0:
  # Its exact c relation is linear and cubic consequence is checked in F16.
  cexpr=R(sage_eval(field['c_equation'],locals=loc));assert cexpr.degree(c)==1
  cp=-cexpr.subs({c:0});K=NumberField(W(model['g_polynomial']),'gg');gg=K.gen()
  assert all(not any(exps[1:])for exps in cp.dict())
  cvalue=sum(QQ(v)*gg**exps[0]for exps,v in cp.dict().items())
  assert cvalue**3==gg**2
 else:
  assert field['c_equation']=='c³-g²'and field['c_embedding']=='principal algebraic cube root of g²'
 assert row['divisor_class']=='R-h'and row['hyperplane_ideal_generators']==['z']
 assert row['dimension']==row['multiplicity']==1 and row['saturated']
 reconstructed.append(row['index'])
V=matrix(ZZ,[r['anti_coordinates']for r in data['curves']]);Rinv=matrix(ZZ,data['integral_cycle_right_inverse_96_by8']);assert V.transpose()*Rinv==identity_matrix(ZZ,8)
A=matrix(ZZ,data['anti_basis_8_by16']);coord=matrix(QQ,data['coordinate_map_8_by16']);Proj=matrix(QQ,data['anti_projector_16_by16'])
assert A==matrix(ZZ,sym['anti_basis_original16'])
assert A.transpose()*coord==Proj and coord*A.transpose()==identity_matrix(QQ,8)
assert Proj==matrix(QQ,sym['rational_anti_projector'])and Proj**2==Proj
out=dict(schema='Theory406IndependentAntiDivisorCatalogReview-v1',status='PASS',automatic_promotions=0,inputs=[pin(p)for p in paths],all96_equations_reconstructed_by_exact_monomial_actions=True,cyclotomic_constant_field=24,all96_field_model_and_root_bindings_match=True,all96_original_coordinates_match=True,exact_integer_right_inverse=True,exact_original16_projection=True,hyperplane_correction_required='Each row isR-h, so sum qR−(sumq)h; h is the reduced z=0 divisor.',limits=['No old Hensel joint embedding','No invariant NS or compact134 constructor','No native composition'])
(D/'independent-catalog-v1.json').write_text(json.dumps(out,indent=2)+'\n')
print('PASS96 expanded conic equations/fieldwords and exact integralrightinverse/originalprojection',flush=True)
