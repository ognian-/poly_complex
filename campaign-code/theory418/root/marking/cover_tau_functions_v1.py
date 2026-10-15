"""Explicit quotient functions on the actual144-sheet ordered-conic cover."""
from sage.all import *
from pathlib import Path
from hashlib import sha256
import json,re

P=Path(__file__).parent
R=PolynomialRing(QQ,'L');F=R.fraction_field();L=F.gen()
Q=PolynomialRing(F,names=('y1','y2'),order='degrevlex');y1,y2=Q.gens()
q=lambda y:y**4+6*L*y*y+16*L*y-3*L*L
divdiff=(q(y1)-q(y2)).quo_rem(y1-y2)
assert divdiff[1]==0
I=Q.ideal([q(y1),divdiff[0]])
gb=I.groebner_basis()
prod=y1*y2
# z=prod-3L²/prod; rho=(z-2L)/4.
znum=prod**2-3*L*L
identity=(znum-2*L*prod)**3-64*L**2*(L+4)*prod**3
assert identity.reduce(gb)==0
assert Q.ideal(list(gb)+[y1-y2]).is_one()

specp='campaign-code/theory416/root/marking/anti-family-specialization-v1.json'
coverp='campaign-code/theory417/root/marking/marking-cover-pair-v1.json'
loopsp='campaign-code/theory416/root/marking/anti-monodromy-candidate-v2.json'
spec=json.loads(Path(specp).read_text())
cover=json.loads(Path(coverp).read_text())
loops=json.loads(Path(loopsp).read_text())['results']
CI=ComplexIntervalField(256);RI=RealIntervalField(256)
def parse(s):
    m=re.fullmatch(r'(.+) ([+-]) (.+)\*I',s)
    if m:return CI(RI(m[1]),RI(m[3])*(1 if m[2]=='+' else -1))
    if s.endswith('*I'):return CI(0,RI(s[:-2]))
    return CI(s)
pars=[[parse(a) for a in row['intervals']] for row in spec['parameters']]
zeta=QQbar.zeta(3)
minus_roots=[CI(zeta**k) for k in range(3)]
plus_roots=[CI(QQbar(3)**QQ(1/3)*zeta**k) for k in range(3)]
def identify(v,roots):
    close=[i for i,r in enumerate(roots) if abs(v-r).upper()<(RI(2)**(-60)).lower()]
    assert len(close)==1
    return close[0]
rows=[]
for i,j in cover['ordered_pair_orbit']:
    r,b,c,g=pars[i];r2,b2,c2,g2=pars[j]
    assert abs(r*r-2).upper()<(RI(2)**(-60)).lower()
    assert abs(r+r2).upper()<(RI(2)**(-60)).lower()
    yy=b-2;yy2=b2-2
    scale=c*yy/r
    sm=scale**2/(r*r-1)
    lv=r*r+1/(r*r)-2
    z=yy*yy2-3*lv*lv/(yy*yy2)
    rho=(z-2*lv)/4
    sp=(rho*2/sm**4)**2/3
    assert abs(sm**3-1).upper()<(RI(2)**(-50)).lower()
    assert abs(sp**3-3).upper()<(RI(2)**(-50)).lower()
    rows.append(dict(pair=[i,j],minus_phase=identify(sm,minus_roots),plus_phase=identify(sp,plus_roots)))
image={(r['minus_phase'],r['plus_phase']) for r in rows}
assert len(image)==9
counts={str(p):sum((r['minus_phase'],r['plus_phase'])==p for r in rows)for p in image}
assert set(counts.values())=={16}
phase_by_pair={tuple(r['pair']):(r['minus_phase'],r['plus_phase'])for r in rows}
loop_actions=[]
for row in loops:
    perm=row['anti_conic_permutation'];moves={}
    for pair,phase in phase_by_pair.items():
        target=phase_by_pair[(perm[pair[0]],perm[pair[1]])]
        moves.setdefault(phase,set()).add(target)
    assert all(len(v)==1 for v in moves.values())
    action={str(k):list(next(iter(v)))for k,v in moves.items()}
    loop_actions.append(dict(center=row['center'],phase_action=action))

def pin(f):
    b=Path(f).read_bytes();return dict(path=f,bytes=len(b),sha256=sha256(b).hexdigest())
out=dict(schema='Theory418NSCoverExplicitTauQuotient-v1',status='EXACT_FUNCTION_IDENTITIES_AND_CERTIFIED_INITIAL_PHASES',automatic_promotions=0,
    inputs=[pin(specp),pin(coverp),pin(loopsp)],
    actual_receiver='Selected144-sheet component through ordered catalog pair(0,12), base a notin{0,1,-1}',
    coefficient_recovery=['r_i=B2_i/B1_i','b_i=A1_i*r_i/A2_i','c_i=A2_i','y_i=b_i-2'],
    selected_component_relations=['r_1^2=r_2^2=a','r_2=-r_1','y_1 and y_2 are distinct roots of y^4+6L*y^2+16L*y-3L^2'],
    function_formulas=dict(L='a+a^(-1)-2',scale='c_1*y_1/r_1',
        s_minus='scale^2/(a-1)',z='y_1*y_2-3*L^2/(y_1*y_2)',rho='(z-2L)/4',
        s_plus='(rho*a/s_minus^4)^2/(a+1)'),
    identities=['s_minus^3=a-1','rho^3=(a-1)^4*(a+1)^2/a^3','s_plus^3=a+1','s_plus^3-s_minus^3=2'],
    quotient_degree=16,target_base_degree=9,target_compact_genus=1,source_compact_genus=49,
    polynomial_resolvent_checked=True,distinct_root_guard_checked=True,
    initial_phase_certificate_bits=256,phase_identification_radius_bound='2^-60',
    exact_initial_identity_basis='The inherited actual coefficient identities imply cube equations exactly; outward interval enclosures select which algebraic cube root, not approximate equality alone.',
    fibers=counts,ordered_pair_phases=rows,generator_actions=loop_actions,
    normalized_relative_ramification=dict(above_a0=dict(tau_points=9,points_each=8,index=2),
        above_infinity=dict(tau_points=3,points_each=8,index=2),above_plus_minus1=dict(index=1),total_different_degree=96),
    written_degree_proof='The two independent Kummer classes(a-1),(a+1) generate a degree9 extension of C(a), detected by valuations at+1 and-1. The exact rational functions lie in the current degree144 field; thus their map has degree16. Initial phase fibers and all actual generator actions independently check16-to1.',
    ramification_proof='Fullcover inertia(3,2,3,6) at(1,0,-1,infinity) versus tau inertia(3,1,3,3) gives relative indices(1,2,1,2), and96 total ramification, consistent with2*49-2=16*(2*1-2)+96.',
    guards=['Displayed rational recovery uses B1_i*A2_i and y1*y2 nonzero; the function-field morphism extends uniquely between the smooth compactifications.',
        'No claim of an expanded prime ideal or explicit original-coefficient normalized boundary charts.',
        'Constant cube-root phases are fixed by the displayed original pair, not silently identified with an independently chosen tau marking.',
        'NS18 transport is not the transcendental rank4 or original134 geometric/deRham comparison.',
        'No function-level Chow descent or line-bundle triviality follows solely from this quotient.'])
(P/'cover-tau-functions-output-v1.json').write_text(json.dumps(out,indent=2,sort_keys=True)+'\n')
print(json.dumps(dict(status='PASS',quotient_degree=16,phase_fibers=counts,generator_actions=loop_actions)))
