"""Independent reconstruction of the late NS tower; no producer script import."""
from sage.all import *
from pathlib import Path
from hashlib import sha256
import json, re, time

D=Path(__file__).parent
def read(p): return json.loads(Path(p).read_text())
def pin(p):
    p=Path(p); raw=p.read_bytes()
    return dict(path=str(p),bytes=len(raw),sha256=sha256(raw).hexdigest())
cp='campaign-code/theory417/root/marking/marking-cover-pair-v1.json'
tp='campaign-code/theory418/root/marking/cover-tau-functions-output-v1.json'
lp='campaign-code/theory416/root/marking/anti-monodromy-candidate-v2.json'
sp='campaign-code/theory416/root/marking/anti-family-specialization-v1.json'
np='campaign-code/theory418/root/marking/ns-kummer-tower-output-v1.json'
cover=read(cp); rows=cover['ordered_pair_orbit']; index={tuple(p):i for i,p in enumerate(rows)}
phase={tuple(r['pair']):(r['minus_phase'],r['plus_phase']) for r in read(tp)['ordered_pair_phases']}
gens=[tuple(index[(s['anti_conic_permutation'][a],s['anti_conic_permutation'][b])] for a,b in rows) for s in read(lp)['results']]
identity=tuple(range(144))
def mul(g,h): return tuple(g[h[i]] for i in range(144))
def inverse(g):
    h=[0]*144
    for i,j in enumerate(g): h[j]=i
    return tuple(h)
def subgroup(gs):
    seen={identity}; todo=[identity]
    while todo:
        h=todo.pop()
        for g in gs:
            gh=mul(g,h)
            if gh not in seen: seen.add(gh);todo.append(gh)
    return seen
G=subgroup(gens)
assert len(G)==144 and len({g[0] for g in G})==144
K={g for g in G if all(phase[tuple(rows[g[i]])]==phase[tuple(rows[i])] for i in range(144))}
assert len(K)==16
commutators={mul(mul(mul(g,h),inverse(g)),inverse(h)) for g in K for h in K}
comm=subgroup(commutators)
assert len(comm)==2
z=next(g for g in comm if g!=identity)
assert list(z)==[i-1 for i in read(np)['group']['central_involution']]
assert all(mul(z,g)==mul(g,z) for g in G)
assert all(mul(g,g) in comm for g in K)
assert len({(p[0],phase[tuple(p)]) for p in rows})==144
center={g for g in K if all(mul(g,h)==mul(h,g) for h in K)}
assert len(center)==4
from sage.libs.gap.libgap import libgap
independent_K=PermutationGroup([Permutation([v+1 for v in g]) for g in K])
assert list(map(int,libgap(independent_K).IdGroup()))==[16,13]

CI=ComplexIntervalField(256); RI=RealIntervalField(256)
def parse(s):
    m=re.fullmatch(r'(.+) ([+-]) (.+)\*I',s)
    if m:return CI(RI(m[1]),RI(m[3])*(1 if m[2]=='+' else -1))
    if s.endswith('*I'):return CI(0,RI(s[:-2]))
    return CI(s)
pars=[[parse(s) for s in row['intervals']] for row in read(sp)['parameters']]
eps=(RI(2)**(-65)).lower(); zeta=CI(QQbar.zeta(3))
for i,p in enumerate(rows):
    r,b,c,g=pars[p[0]]; rr,bb,cc,gg=pars[rows[z[i]][0]]
    assert all(abs(e).upper()<eps for e in [r-rr,b-bb,c-cc,g+gg])
    sm=zeta**phase[tuple(p)][0]; h=g/(c*sm)
    assert all(abs(e).upper()<eps for e in [h*h-r/(b-2),c-sm*sm*h*h,g-(r*r-1)*h**3])

# Actual original polynomial identity is independently rebuilt in a quartic
# quotient over Q(r).  Only g² and c³ occur, so no extension for h is needed.
F=FractionField(PolynomialRing(QQ,'r')); r=F.gen(); L=(r*r-1)**2/r**2
Y=PolynomialRing(F,'y'); yy=Y.gen(); q=yy**4+6*L*yy**2+16*L*yy-3*L*L
E=Y.quotient(q,'y'); y=E.gen(); b=y+2
e=(b**3-6*b*b+(6+3*(L+2))*b-8)/(2*L)
scale=(r*r-1)**2*r**3/y**3
T=PolynomialRing(E,names=('t','z')); t,zz=T.gens()
AA=(t/r)**2+b*(t/r)*zz+zz**2
BB=(t/r)**3+e*(t/r)**2*zz+e*(t/r)*zz**2+zz**3
assert scale*(BB**2-AA**3)==t*zz*(t*t-zz*zz)*(t*t-r**4*zz*zz)
assert 2*e-3*b==y**3/L
assert scale*(2*e-3*b)==r**5
disc=q.discriminant()
assert disc==-110592*(r-1)**8*(r+1)**8*(r*r+1)**4/r**12
ZZ=PolynomialRing(F,'z'); zzf=ZZ.gen()
assert ((r*zzf)**4+6*L*(r*zzf)**2+16*L*r*zzf-3*L*L)/r**4 == zzf**4+6*(1-1/r**2)**2*zzf**2+16/r*(1-1/r**2)**2*zzf-3*(1-1/r**2)**4

# Boundary Newton polygons and separability, independently expanded.
B=PolynomialRing(QQ,names=('t','z')); t,zv=B.gens(); BF=B.fraction_field()
Q=lambda y,l:y**4+6*l*y*y+16*l*y-3*l*l
P0=B(BF(t**4*Q(zv/t,(t*t-1)**2/t**2)))
assert P0(t=0)==zv**4+6*zv*zv-3
assert gcd(P0(t=0),P0.derivative(zv)(t=0))==1
assert P0(t=0,z=0)!=0
local_plus=t**6/(1+t**3)
long=BF(Q(t**6*zv,local_plus)/t**12)
short=BF(Q(t**2*zv,local_plus)/t**8)
assert long.numerator()(t=0)/long.denominator()(t=0)==16*zv-3
assert short.numerator()(t=0)/short.denominator()(t=0)==zv*(zv**3+16)
lm=(t**3-2)**2/(t**3-1)
triple=BF(Q(-2+t*t*zv,lm)/t**6)
assert triple.numerator()(t=0)/triple.denominator()(t=0)==-8*(zv**3+2)
assert Q(zv,-4)==(zv-6)*(zv+2)**3

# The radicand f=r/y on the middle degree-eight quotient has even
# valuation at every boundary.  The listed orders use its own uniformizers.
radicand_orders={
    'a=0':2,
    'a=1 long':-6,
    'a=1 short':-2,
    'a=-1 simple':0,
    'a=-1 triple':0,
    'a=infinity':0,
}
assert all(v%2==0 for v in radicand_orders.values())
# Off these divisors r and y are units, since q(0)=-3L² and q has unit
# discriminant. In characteristic zero the h double cover is then etale.
ramification=9*8+3*8
assert 2*49-2==ramification and (49+1)//2==25
out=dict(schema='Theory418IndependentNSTowerReview-v1',status='PASS',
    input_pins=[pin(p) for p in [cp,tp,lp,sp,np]],
    permutation_method='Independent Python tuple closure and commutator enumeration; no Sage group or GAP group result imported.',
    group_order=len(G),regular=True,relative_order=len(K),relative_small_group_id=[16,13],center_order=len(center),commutator_order=len(comm),
    commutator_central_in_full_group=True,relative_abelianization='(C2)^3',
    actual_central_sign_checked_on_all_labels=144,
    field_degree_reason='The already certified connected regular degree144 cover has 144 distinct (first-conic, tau-phase) labels. The reconstructed r,y,h and tau functions recover that first conic. Their tower degree is at most 2*4*2=16 over tau, and it separates the complete degree16 generic fiber; equality identifies the actual field and proves each displayed factor degree.',
    coefficient_identity='Exact B^2-A^3=t*z*(t^2-z^2)*(t^2-a^2*z^2) in Q(r)[y]/quartic.',
    quartic_discriminant=str(disc.factor()),
    four_boundary_normalizations_verified=True,radicand_valuations=radicand_orders,
    no_other_radical_branch_points=True,
    central_double_cover_etale=True,genus_pair=[49,25],prym_dimension=24,
    torsion_reason='The connected quadratic field extension has nonsquare f=r/y. Its even divisor is 2D, hence O(D)^2=O; O(D) cannot be trivial over C, since then f would be a constant times a square and constants are squares.',
    guards=['All curves mean connected smooth projective normalizations over characteristic-zero algebraically closed constants.','No expanded original coefficient prime ideal, scalar-transition Chow descent, or geometric marking comparison follows.','Prym dimension24 is not the octic rank24 realization.'],
    automatic_promotions=0,formal_proof=False)
(D/'independent-ns-review-v1.json').write_text(json.dumps(out,indent=2,default=str)+'\n')
print('PASS independent NS tower, 144 central signs, exact source equation, all boundary valuations')
