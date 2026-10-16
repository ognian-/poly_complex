from sage.all import *
from pathlib import Path
import json, importlib.util
HERE=Path(__file__).resolve().parent;ROOT=HERE.parents[2]
K8=CyclotomicField(8);zz=K8.gen();om=zz+zz**3;ell=-1-om
r=-64*(ell+1)/(ell**2-3)
assert r==QQ(32)/3*(1-om)
assert (3*r-16)/8==(om-2)**2
sp=importlib.util.spec_from_file_location('recipe_v2',ROOT/'campaign-code/theory421/root/octic_marked_recipe_v2.py')
mod=importlib.util.module_from_spec(sp);sp.loader.exec_module(mod)
rows=[]
for sigma in [1,-1]:
 for tau in [1,-1]:
  val=dict(receiver='Fermat-octic-original-V1-equation-cycle',r='13/29',s='-17/31',sigma=sigma,tau=tau)
  out=mod.construct(val)
  translation=sage_eval(out['specialized_parameters']['r'],locals={'zeta8':zz})
  assert translation==r
  mat=json.loads((ROOT/'campaign-code/theory421/root/octic-native-slice-output-v2.json').read_text())
  b=next(x for x in mat['branches']if(x['sigma'],x['tau'])==(sigma,tau))
  assert matrix(QQ,b['comparison_M'])*vector(QQ,out['cycle_basis_coefficients'])==vector(QQ,[QQ(13)/29,-QQ(17)/31])
  rows.append(dict(sigma=sigma,tau=tau,r_parameter=str(translation),terms=len(out['line_terms'])))
prior=json.loads((ROOT/'campaign-code/theory420/root/remaining-pencil-relative-output-v2.json').read_text())
cat=json.loads((ROOT/'campaign-code/theory409/root/marking/integral-cycle-catalog-v1.json').read_text())['generators']
P=PolynomialRing(QQ,'w');xx=P.gen();f=P(cat[49]['coefficient_field']['g_polynomial'])
K=NumberField(f,'g',check=False);g=K.gen();T=PolynomialRing(K,'T');t=T.gen()
fs=[T([sage_eval(c,locals={'g':g})for c in v['coefficients']])for v in prior['relative_factors']]
assert prod(fs)==T(f)
target=next(p for p,v in zip(fs,prior['relative_factors'])if v['retained_roots_not_excluded']==[1])
other=next(p for p,v in zip(fs,prior['relative_factors'])if v['retained_roots_not_excluded']==[2])
# Independent linear algebra model of multiplication by the retained root.
M=matrix(K,6,6)
for j in range(5):M[j+1,j]=1
for j in range(6):M[j,5]=-target[j]
assert T(M.charpoly().list())==target
assert sum((M**j)*target[j]for j in range(7))==matrix.zero(K,6)
assert sum((M**j)*K(f[j])for j in range(17))==matrix.zero(K,6)
assert M.det()!=0 and M**6!=matrix.identity(K,6)
# Reconstruct the i-translation formally without adjoining an unnecessary
# embedded square root: for even exponents i^(2j)=(-1)^j.
assert all(other[2*j]==-(-1)**j*target[2*j]for j in range(4))
assert all(other[j]==target[j]==0 for j in [1,3,5])
receipt=json.loads((ROOT/'campaign-code/theory421/root/pencil-relative-extension-output-v3.json').read_text())
assert [str(c)for c in target.list()]==receipt['polynomial_coefficients']
assert receipt['unique_factor_interval_exclusions']==[False,False,False,True,False]
assert receipt['root2_phase_candidates']==[]
out=dict(schema='Theory421FreshRevisionAndPencilChecks-v1',status='PASS',automatic_promotions=0,
         recipe_v2_cases=rows,translation_formula_verified=True,
         pencil={'companion_matrix_size':6,'base_field_degree':16,'absolute_degree':96,
                 'exact_characteristic_polynomial':str(target),'full_degree16_polynomial_annihilates':True,
                 'other_factor_phase_identity':True,'retained_embedding':'Author interval exclusions inspected; no root isolation replay. Exact product plus exclusions of every other factor forces the selected factor.',
                 'irreducibility':'Inherited exact Theory420 factorization; not recomputed in this review.',
                 'no_new_I2_or_conic_intersection_claim':True})
(HERE/'revision-and-pencil-checks-v1.json').write_text(json.dumps(out,indent=2,sort_keys=True)+'\n')
print(json.dumps(dict(status='PASS',recipe_v2_cases=4,pencil_companion_size=6)))
