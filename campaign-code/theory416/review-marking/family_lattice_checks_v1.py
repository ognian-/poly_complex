"""Direct all96 family reconstruction and finite exact candidate lattice audit."""
from sage.all import *
from pathlib import Path
from hashlib import sha256
from itertools import permutations
import json,time
D=Path(__file__).parent;R=D.parent/'root'/'marking';started=time.monotonic()
catp=Path('campaign-code/theory409/root/marking/integral-cycle-catalog-v1.json')
oldp=Path('campaign-code/theory415/root/marking/catalog-section-expansion-output-v1.json')
cat=json.loads(catp.read_text());old=json.loads(oldp.read_text())
spec=json.loads((R/'anti-family-specialization-v1.json').read_text())
C=PolynomialRing(QQ,['g','c','ii','rt2','zz3']);g,c,ii,rt2,zz3=C.gens();F=C.fraction_field()
P=PolynomialRing(C,['t','u','z','V']);t,u,z,V=P.gens();env=dict(zip(C.variable_names(),C.gens()));env.update(t=t,u=u,z=z,V=V)
W=PolynomialRing(QQ,'w');w=W.gen();ideals={};checked=[]
for i,entry in enumerate(cat['generators'][:96]):
    field=entry['coefficient_field'];model=i//48
    if model not in ideals:
        f=W(sage_eval(field['g_polynomial'],locals={'w':w}))
        crel=C(sage_eval(field['c_equation'],locals={'g':g,'c':c})) if model==0 else c**3-g*g
        ideals[model]=C.ideal([f(g),crel,ii*ii+1,rt2*rt2-2,zz3*zz3+1+zz3])
    J=ideals[model]
    parameters={n:F(sage_eval(e,locals=env)) for n,e in spec['parameters'][i]['exact_parameters'].items()}
    r,b,cc,gg=[parameters[n] for n in ['r','b','c','g']]
    lam=r*r+r**(-2);L=lam-2
    e=(b**3-6*b*b+(6+3*lam)*b-8)/(2*L)
    q,vmB=[P(sage_eval(s,locals=env)) for s in entry['ideal_generators']];B=V-vmB
    expectedq=[cc/r**2,cc*b/r,cc]
    actualq=[F(q.monomial_coefficient(m)) for m in [t*t,t*z,z*z]]
    expectedB=[gg/r**3,gg*e/r**2,gg*e/r,gg]
    actualB=[F(B.monomial_coefficient(m)) for m in [t**3,t*t*z,t*z*z,z**3]]
    tests=[a-bb for a,bb in zip(actualq+actualB,expectedq+expectedB)]
    tests += [r**4-4,cc**3-gg**2,(b-2)**4+6*L*(b-2)**2+16*L*(b-2)-3*L**2,gg**2*(2*e-3*b)-r**5]
    assert q.monomial_coefficient(u*u)==1 and vmB.monomial_coefficient(V)==1
    for test in tests:assert J.reduce(test.numerator())==0,(i,str(test))
    checked.append(i)
    if i%24==23:print('PASS family coefficients',i+1,flush=True)

A=matrix(ZZ,old['NS_class_matrix']);G=matrix(ZZ,cat['primitive_NS_Gram'])
candidate=json.loads((R/'anti-monodromy-candidate-v2.json').read_text())
outer=json.loads((R/'anti-monodromy-outer-candidate-v1.json').read_text())
matrices=[];summary=[];perms=[]
for row in candidate['results']+outer['results']:
    M=matrix(QQ,row['NS18_matrix']);assert all(x in ZZ for x in M.list())
    assert M*G*M.T==G and abs(M.det())==1
    ids=row['all_catalog_indices'];targets=row['all_catalog_images']
    assert A.matrix_from_rows(ids)*M==A.matrix_from_rows(targets)
    assert A.matrix_from_rows(ids).rank()==18
    order=next(k for k in range(1,25) if M**k==1)
    matrices.append(M);perms.append(Permutation([ids.index(i)+1 for i in targets]))
    summary.append(dict(center=row['center'],integral_isometry=True,full_rank_marked_input=True,exact_matrix_order=order))
PG=PermutationGroup(perms[:3]);assert PG.order()==144
assert perms[3] in PG
relations=[]
for ordering in permutations(range(3)):
    product=identity_matrix(QQ,18)
    for i in ordering:product*=matrices[i]
    if product==matrices[3]:relations.append([candidate['results'][i]['center'] for i in ordering])
pins=[catp,oldp,R/'anti-family-specialization-v1.json',R/'anti-monodromy-candidate-v2.json',R/'anti-monodromy-outer-candidate-v1.json',Path(__file__)]
def pin(p):return dict(path=str(p),sha256=sha256(p.read_bytes()).hexdigest())
out=dict(schema='Theory416FamilyCandidateIndependentReview-v1',status='PASS_EXACT_FAMILY_AND_CANDIDATE_LATTICES',automatic_promotions=0,
  pins=[pin(p) for p in pins],all96_direct_family_coefficient_identities=True,
  candidate_lattice_checks=summary,candidate_permutation_group_order=int(PG.order()),outer_permutation_in_finite_generator_group=True,
  finite_matrix_product_orders_equal_outer=relations,seconds=time.monotonic()-started,
  authority='Exact family identities and exact lattice checks. This does not certify path transport or global geometric monodromy.',
  guards=['Parameter denominators use the retained nonzero algebraic places; exact root/interval audit is separate.','Full NS module generation remains inherited geometric input.'])
(D/'family-lattice-checks-v1.json').write_text(json.dumps(out,indent=2)+'\n')
print('PASS all96 family identities; candidate group144; matrix products',relations,flush=True)
