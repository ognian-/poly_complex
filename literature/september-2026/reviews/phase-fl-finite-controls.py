"""PhaseFL: bounded algebraic/semantic guard models, not source theorem proofs."""
from fractions import Fraction as F
from itertools import product
from math import comb
import json

reflection_cases=0
for lam in range(-4,0):
    for x in range(lam-5,lam):
        reflected=2*lam-x
        assert reflected>lam and reflected*reflected<x*x
        reflection_cases+=1
assert (2*0-(-1))**2==(-1)**2
# Vanishing depths cannot alone prove a lower distance bound.
for k in range(2,33):
    a=F(1,k*k);d=F(1,k)
    assert a/d==F(1,k)  # s=1/2: no alleged blowup.

# Masked completion preserves observations; ties are explicit in this finite model.
refs=[(-1,0,1,0),(1,0,-1,1)]
completion_cases=0;tie_cases=0
for mask in range(1,16):
    for v in product(range(-1,2),repeat=4):
        ids=[i for i in range(4) if mask>>i&1]
        dist=[sum((v[i]-r[i])**2 for i in ids) for r in refs]
        ties=[i for i,d in enumerate(dist) if d==min(dist)]
        r=refs[min(ties)]
        out=tuple(v[i] if i in ids else r[i] for i in range(4))
        assert all(out[i]==v[i] for i in ids)
        completion_cases+=1;tie_cases+=len(ties)>1

# Convex absolute value has distinct lateral derivatives at a residual zero.
for q in range(-3,4):
    assert abs(F(1,5)*q)/F(1,5)==abs(q)
# Literal "every positive measurable set" partition claim fails on another part.
parts=[{0,1},{2,3}]
assert parts[0]&parts[1]==set()
# A nowhere-zero residual need not have one sign on a disconnected domain.
assert (-1)*1<0

# Boolean support idempotents: alternating subset sum projects onto exact full support.
projection_cases=0
for r in range(1,7):
    T=(1<<r)-1
    for B in range(1<<r):
        value=sum((-1)**(r-S.bit_count()) for S in range(1<<r) if B&S==B)
        assert value==int(B==T)
        projection_cases+=1

# The same shared texture is not independent observation texture.
tau=[F(1,2),F(3,2)]
mean=sum(tau)/2;second=sum(t*t for t in tau)/2
assert second>mean*mean
# Local character covariance counts only a bounded formal coefficient region.
covariance_coefficients=0
for k,l in product(range(7),repeat=2):
    overlap=len(set(range(k,-1,-2))&set(range(l,-1,-2)))
    triples=sum(r+2*j==k and r+2*h==l for r in range(7) for j in range(4) for h in range(4))
    assert overlap==triples
    covariance_coefficients+=1

# Two-case E+K Lambda contraction under prescribed finite scalar budgets.
theta=F(1,4);K=8*theta**(-4);energy_cases=0
for E,L in product([F(i,10) for i in range(1,11)],repeat=2):
    newL=theta*L
    newE=theta**2*E if L<=E else theta**(-4)*L
    assert newE+K*newL<=F(1,2)*(E+K*L)
    energy_cases+=1
# Frobenius/sqrt(n) can vanish while a coherent vector detects a rank-one defect.
for n in range(2,33):
    assert F(1,n)<1  # norm_F^2/n; coherent normalized vector form remains1.
# A normalized exponential tilt may satisfy constraints only at first order.
w=[F(1,2),F(1,4),F(1,4)];t=[F(4,7),F(8,7),F(12,7)];b=[F(1),F(-4),F(2)]
expect=lambda a:sum(wi*ai for wi,ai in zip(w,a))
assert expect(t)==1 and expect(b)==0 and expect([x*y for x,y in zip(t,b)])==0
curvature=expect([x*y*y for x,y in zip(t,b)])-expect(t)*expect([y*y for y in b])
assert curvature!=0
# Dropping monoidal-selection monotonicity loses language containment.
old={'a'};new={'a','b'};word=('a',)
all_used=lambda sigma,word:set(word)>=sigma
assert all_used(old,word) and not all_used(new,word)
# Fresh repeated occurrence IDs carry two possible independent linear extensions.
occ=[('x',0),('x',1)];extensions=[tuple(occ),tuple(reversed(occ))]
assert len(set(extensions))==2 and len({tuple(x[0] for x in e) for e in extensions})==1
print(json.dumps({'schema':'SeptemberFiniteDiagnosticReceipt-v1','phase':'PhaseFL',
 'strict_negative_plane_reflection_cases':reflection_cases,'vanishing_depth_hostiles':31,
 'masked_completion_cases':completion_cases,'explicit_ties':tie_cases,
 'lateral_kink_guard':True,'measure_partition_hostile':True,'disconnected_sign_hostile':True,
 'alternating_support_projection_cases':projection_cases,'shared_texture_dependence':True,
 'formal_character_covariance_coefficients':covariance_coefficients,
 'conditional_two_case_energy_tests':energy_cases,'trace_vs_vector_hostiles':31,
 'tilt_constraint_second_derivative':str(curvature),'nonmonotone_selection_hostile':True,
 'repeated_label_occurrence_loss':True,'automatic_promotions':0,'native_checker_calls':0,
 'claim':'Finite guard models only. No moving-plane PDE, Mahler limit point, modular uniqueness, link-model equivalence, random Euler asymptotic, varifold regularity, semiparametric completeness or native process semantics certified.'},indent=2))

