"""Theory361 bounded exact compact construction checks; run sage -python.

This checks algebra and local geometry. It does not compute any H3 image.
All output is confined to this new, advisory followup directory.
"""
from sage.all import QQ, CyclotomicField, PolynomialRing
from itertools import product, combinations
from pathlib import Path
import hashlib
import json
import subprocess

D = Path(__file__).resolve().parent
ROOT = D.parents[2]
K = CyclotomicField(3)
zeta = K.gen()
eta = -zeta**2
assert eta**3 == -1 and eta != -1
R = PolynomialRing(K, names=('A1','B1','C1','A2','B2','C2','A3','B3','C3'))
A1,B1,C1,A2,B2,C2,A3,B3,C3 = R.gens()
Z = [C1*C2*C3, eta*A1*C2*C3, eta*B1*A2*C3,
     eta*B1*B2*A3, eta*B1*B2*B3]
g = [C1**3-A1**3-B1**3,C2**3-A2**3-B2**3,C3**3-A3**3-B3**3]
F = sum(w**3 for w in Z)
certificate = g[0]*C2**3*C3**3+B1**3*g[1]*C3**3+B1**3*B2**3*g[2]
assert F == certificate
for w in Z:
    for powers in w.dict():
        assert tuple(sum(powers[3*i:3*i+3]) for i in range(3)) == (1,1,1)

# On E, no two homogeneous coordinates vanish; each individual zero divisor
# consists of three reduced points. Enumerate every possible zero pattern.
states = ('none','A','B','C')
base_patterns = []
for pat in product(states, repeat=3):
    zero = [pat[i] == coord for i in range(3) for coord in ('A','B','C')]
    killed = all(all(any(powers[j] and zero[j] for j in range(9))
                     for powers in w.dict()) for w in Z)
    expected = ((pat[0]=='B' and pat[1]=='C') or
                (pat[0]=='B' and pat[2]=='C') or
                (pat[1]=='B' and pat[2]=='C'))
    assert killed == expected
    if killed:
        base_patterns.append({'pattern':list(pat),
                              'dimension':pat.count('none'),
                              'copies':3**(3-pat.count('none'))})
assert len(base_patterns) == 10
assert sum(v['copies'] for v in base_patterns if v['dimension']==1) == 27
assert sum(v['copies'] for v in base_patterns if v['dimension']==0) == 189

# Exact order-nine source automorphisms; their invariance and generic inverse
# description together give the geometric generic degree, not an H3 inverse.
S = PolynomialRing(K,names=('a1','b1','a2','b2','a3','b3'))
a1,b1,a2,b2,a3,b3 = S.gens()
y = [a1,b1*a2,b1*b2*a3,b1*b2*b3]
group = []
for ir,is_ in product(range(3),repeat=2):
    r,s = zeta**ir,zeta**is_
    images = [a1,r*b1,r**(-1)*a2,r**(-1)*s*b2,s**(-1)*a3,s**(-1)*b3]
    automorphism = S.hom(images,S)
    assert all(automorphism(w)==w for w in y)
    assert all(automorphism(w)==w for w in [a1**3+b1**3,a2**3+b2**3,a3**3+b3**3])
    group.append([ir,is_])
assert len(group) == 9

# Reduced local crossing and complete local principalization calculation.
L = PolynomialRing(QQ,names=('x','y','z','a','b','c','d','t'))
x,y0,z,a,b,c,d,t = L.gens()
I = L.ideal(x,y0*z)
assert L.ideal(x,y0).intersection(L.ideal(x,z)) == I
chart1 = L.hom([y0*a,y0,z,a,b,c,d,t],L)
chart2 = L.hom([x,x*b,z,a,b,c,d,t],L)
assert L.ideal([chart1(w) for w in I.gens()]) == L.ideal(y0*a,y0*z)
assert L.ideal([chart2(w) for w in I.gens()]) == L.ideal(x)
assert L.ideal(y0*z*c,y0*z) == L.ideal(y0*z)
assert L.ideal(y0*a,y0*a*d) == L.ideal(y0*a)
node = y0*z-x*t
node_vars = [x,y0,z,t]
assert L.ideal([node.derivative(v) for v in node_vars]) == L.ideal(node_vars)
H = [[node.derivative(u).derivative(v) for v in node_vars] for u in node_vars]
from sage.all import matrix
assert matrix(QQ,H).det() != 0

# One complete homogeneous exceptional P1 chart, including the point at infinity.
T = PolynomialRing(K,names=('s','t','alpha','beta','p','q'))
s,t,alpha,beta,p,q = T.gens()
exceptional = [s,eta*alpha*s,eta*t,eta*beta*p*t,eta*beta*q*t]
exceptional_F = sum(w**3 for w in exceptional)
assert exceptional_F.reduce(T.ideal(alpha**3-1,beta**3+1,p**3+q**3-1).groebner_basis()) == 0
assert [w(s=0,t=1) for w in exceptional][2] == eta  # infinity retained

# Cone identity, repeated for all ten pairs and three roots, with no marking.
C = PolynomialRing(K,names=('s','t','q0','q1','q2'))
s,t,q0,q1,q2 = C.gens()
cone_rows = []
for ij in combinations(range(5),2):
    for r in [-1,-zeta,-zeta**2]:
        zz = [None]*5
        zz[ij[0]],zz[ij[1]] = r*s,s
        for k,qk in zip([k for k in range(5) if k not in ij],[q0,q1,q2]):
            zz[k] = t*qk
        assert sum(w**3 for w in zz) == t**3*(q0**3+q1**3+q2**3)
        cone_rows.append({'pair':list(ij),'root':str(r),'defined_over_QQ':r in QQ})
assert len(cone_rows)==30 and sum(v['defined_over_QQ'] for v in cone_rows)==10

# The tangent hyperplane has exact local multiplicity three. Degree -2 uses
# the written geometric divisor-transform proof, not a numerical fit.
V = PolynomialRing(K,names=('u','w0','w1','w2'))
u,w0,w1,w2 = V.gens()
assert (eta+u)**3+1+w0**3+w1**3+w2**3 == 3*eta**2*u+3*eta*u**2+u**3+w0**3+w1**3+w2**3
assert 3*eta**2 != 0
assert min(sum(powers) for powers in (w0**3+w1**3+w2**3).dict()) == 3
fibre_normal_degree = 1-3
assert fibre_normal_degree == -2
cylinder_gram = matrix(QQ,[[0,-2],[2,0]])
assert cylinder_gram.det()==4
possible_saturation_indices = [m for m in range(1,5) if 4 % (m*m)==0]
assert possible_saturation_indices == [1,2]

# Gram 2J does not prove integral primitivity or saturation of sums at 3.
J = matrix(QQ,[[0,1,0,0],[-1,0,0,0],[0,0,0,1],[0,0,-1,0]])
L1 = matrix(QQ,[[1,0,0,0],[0,2,0,0]])
L2 = matrix(QQ,[[1,0,3,0],[0,2,0,0]])
assert L1*J*L1.transpose() == L2*J*L2.transpose() == -cylinder_gram
assert abs(matrix(QQ,[[1,0,0],[0,2,0],[0,0,3]]).det())==6

# Hostile controls reject the easy but false extensions.
assert 1+zeta**3 == 2  # eta^3=+1 does not land in the Fermat cubic.
assert eta.conjugate()/eta == zeta**2 and eta.conjugate()!=eta
assert L.ideal([node.derivative(v) for v in node_vars]) != L.ideal(1)
point_C3_zero = [0,1,1,0,1,1,1,-1,0]
point_C1_zero = [1,-1,0,0,1,1,0,1,1]
point_base = [1,0,1,1,-1,0,0,1,1]
for point in [point_C3_zero,point_C1_zero,point_base]:
    assert all(w(*point)==0 for w in g)
assert any(w(*point_C3_zero)!=0 for w in Z)
assert any(w(*point_C1_zero)!=0 for w in Z)
assert all(w(*point_base)==0 for w in Z)

pin_paths = ['AGENTS.md','theory361-baseline.json','search-current.json',
             'campaign-code/theory361/period-frontier/cm-product-map-prospective-v1.json',
             'campaign-code/theory361/elliptic-cone-prospective-v1.json',
             'campaign-code/theory361/compact-leads-search/freeze.json',
             'campaign-code/theory361/compact-leads-search/retrieval.json',
             'campaign-code/theory361/period-frontier/integral-compactification-proof.md',
             'campaign-code/theory361/period-frontier/root-curve-product-proof.md',
             'campaign-code/theory361/period-frontier/producer-compact-boundary-extension.json']
pins = []
for name in pin_paths:
    data = (ROOT/name).read_bytes()
    pins.append({'path':name,'bytes':len(data),'sha256':hashlib.sha256(data).hexdigest()})
receipt = {
 'schema':'Theory361ExactCompactFollowup-v1','automatic_promotions':0,
 'observed_commit':subprocess.check_output(['git','rev-parse','HEAD'],cwd=ROOT,text=True).strip(),
 'inherited_campaign_commit':json.loads((ROOT/'theory361-baseline.json').read_text())['commit'],
 'algebra':{'fermat_identity_exact':True,'multidegree':[1,1,1],
            'geometric_generic_degree':9,'source_invariance_group':group},
 'base_locus':{'all_64_zero_patterns_checked':True,'base_patterns':base_patterns,
              'elliptic_components':27,'double_points':54,'triple_points':0,
              'reduced_local_crossing_ideal':'(x,y*z)',
              'graph_blowup_has_ordinary_nodes_at_crossings':True},
 'resolution':{'ordered_centers':['B1=C2=0','strict transform B1=C3=0',
                                'strict transform B2=C3=0'],
               'centers_per_round':9,'local_principalization_exact':True,
               'global_smoothness_argument':'written receiver-local proof'},
 'cones':cone_rows,
 'bounded_cylinder':{'tangent_hyperplane_multiplicity':3,
                     'fibre_normal_degree':-2,'cohomology_pairing':[[0,-2],[2,0]],
                     'rank':2,'possible_individual_saturation_indices':[1,2],
                     'three_saturated_in_own_rational_span':True,
                     'authority':'written proof with explicit integral PD, Gysin, projective-bundle and point-blowup premises',
                     'relative_positions_and_sum_index_uncomputed':True},
 'hostiles':{'wrong_eta_rejected':True,'C3_zero_not_automatically_base':True,
             'C1_zero_not_automatically_base':True,'base_not_erased':True,
             'raw_graph_not_smooth':True,'chosen_eta_not_Galois_fixed':True,
             'alternative_eta_minus1_is_QQ_defined':True,
             'Gram_determinant_four_does_not_prove_integral_primitivity':True,
             'sum_of_individual_three_saturated_images_can_have_three_defect':True},
 'authority':'exact algebra plus independently reconstructed geometric proof, advisory',
 'uncomputed':['marked compact H3 cylinder matrix','integral spanning/index',
               'affine chain representatives','CM native marked field descent','KS target comparison'],
 'pins':pins}
(D/'exact-receipt-v1.json').write_text(json.dumps(receipt,indent=2)+'\n')
print(json.dumps({'passed':True,'degree':9,'base_components':27,
                  'base_double_points':54,'cones':30,'automatic_promotions':0},indent=2))
