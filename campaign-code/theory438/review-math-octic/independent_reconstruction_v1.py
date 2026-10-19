"""Fresh source-bound reconstruction; advisory, with no authoritative writes.

Uses the unreduced eta/sine period formula and an independently declared
degree16 field, rather than importing the author's period or orbit kernels.
"""
from pathlib import Path
import hashlib, json, sys, time
from itertools import product
from sage.all import QQ, ZZ, CyclotomicField, PolynomialRing, matrix, vector, prod

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
sys.path.insert(0, str(ROOT))
pins = []
def read(path):
    raw = (ROOT / path).read_bytes()
    pins.append(dict(path=path, bytes=len(raw), sha256=hashlib.sha256(raw).hexdigest()))
    return json.loads(raw)

started = time.time()
frozen = read('campaign-code/theory436/octic/orbit-lattice-output-v1.json')['Aoki']
ph = read('campaign-code/theory438/octic/full-pham-output-v2.json')
gm = read('campaign-code/theory438/octic/galois-marking-output-v1.json')
mov = read('campaign-code/theory438/moving/plane-period-output-v1.json')
lift = read('campaign-code/theory438/moving/central-integral-witness-output-v1.json')
rank37 = read('campaign-code/theory438/octic/rank37-corollary-v1.json')

K = CyclotomicField(16, 'eta')
eta = K.gen()
z = eta**2
T = PolynomialRing(K, 't')
L = K.extension(T.gen()**2 - (z-z**3), 'r')
r = L.gen()
eta, z = L(eta), L(z)
c, ii = z*r, z**2
assert c*c == z+z**3 and r**4 == 2
R = PolynomialRing(L, 6, 'x')
x = R.gens()
x0,x1,x2,x3,x4,x5 = x
F = x0**8+x1**8-x2**8+x3**8+x4**8-x5**8
f = [x2**2-c*x0*x1, x5**2-c*x3*x4, x0**4+x1**4-ii*(x3**4+x4**4)]
g = [-(x2**6+c*x0*x1*x2**4+c**2*x0**2*x1**2*x2**2+c**3*x0**3*x1**3),
     -(x5**6+c*x3*x4*x5**4+c**2*x3**2*x4**2*x5**2+c**3*x3**3*x4**3),
     x0**4+x1**4+ii*(x3**4+x4**4)]
assert sum(a*b for a,b in zip(f,g)) == F
interleaved = [h for fg in zip(f,g) for h in fg]
det = matrix(R, [[h.derivative(q) for q in x] for h in interleaved]).det()
det = R({e:a for e,a in det.dict().items() if max(e)<7})
chars = [tuple(a) for a in frozen['characters']]
coeff = [det.monomial_coefficient(prod(q**(a-1) for q,a in zip(x,ch))) for ch in chars]
assert len(det.dict()) == len(chars) == 36
assert all(coeff)

# Gamma duplication/reflection are independently justified in review-v1.md.
gamma_exp = {(1,5,6):5,(5,1,6):5,(2,6,4):2,(6,2,4):2,(3,7,2):3,(7,3,2):3}
def unreduced_monomial_period(ch, phase, gamma):
    sine = (eta**ch[0]-eta**(-ch[0]))/(2*ii)
    return (eta**(24-ch[0]-ch[2]-ch[5])*gamma*sine
            *prod(1-z**(-a) for a in ch[1:])
            *z**sum(a*b for a,b in zip(ch[1:],phase))/8**6)

phases = [tuple(w) for w in ph['Pham_phases']]
seeds = []
for phase in phases:
    value = sum(-coeff[j]/4 * unreduced_monomial_period(ch,phase,r**(gamma_exp[ch[:3]]+gamma_exp[ch[3:]])) for j,ch in enumerate(chars))
    seeds.append(ZZ(value))
assert list(map(int,seeds)) == ph['seed_periods']
keys = [tuple(sum(a*b for a,b in zip(ch[1:],w))%8 for ch in chars) for w in phases]
lookup = dict(zip(keys,seeds))
P = matrix(ZZ, [[lookup[tuple((a+b)%8 for a,b in zip(ki,kj))] for kj in keys] for ki in keys])
UA = matrix(ZZ, frozen['integral_basis_in_orbit_generators'])
CA = matrix(ZZ, frozen['orbit_in_integral_basis'])
H = matrix(QQ, frozen['integral_basis_coefficients'])
B = UA*P
assert B == matrix(ZZ, ph['integral_basis_Pham_period_matrix']) and CA*B == P
BF = B.augment(matrix(ZZ,36,1))
dual = matrix(ZZ,ph['integral_dual_cycles_in_Pham_plus_plane'])
assert BF*dual.transpose() == matrix.identity(ZZ,36)
assert all(a==1 for a in B.elementary_divisors())
G = matrix(ZZ,frozen['Gram'])
assert G.det() == 2**276

# An actual degree-one projective plane, with a separately built determinant.
fp=[x2-x0,x5-x3,x4-eta*x1]
gp=[-sum(x2**(7-j)*x0**j for j in range(8)),
    -sum(x5**(7-j)*x3**j for j in range(8)),
    sum(x4**(7-j)*(eta*x1)**j for j in range(8))]
assert sum(a*b for a,b in zip(fp,gp)) == F
dp=matrix(R,[[h.derivative(q) for q in x] for fg in zip(fp,gp) for h in fg]).det()
ps={tuple(a+1 for a in e) for e in dp.dict() if max(e)<7}
assert len(ps)==343 and all(a[0]+a[2]==a[3]+a[5]==a[1]+a[4]==8 for a in ps)
assert not set(chars) & {tuple(8-a for a in ch) for ch in ps}
PB37=matrix(ZZ,1,129,[0]*128+[1]).stack(BF)
assert PB37*matrix(ZZ,rank37['explicit_dual_cycles_in_Pham_plus_plane']).transpose()==matrix.identity(ZZ,37)

# Every supplied action is checked on actual basis determinant coefficients.
def unfold(row,zz=z,cc=c):
    return vector(L,[sum(row[8*j+4*b+k]*cc**b*zz**k for b in range(2) for k in range(4)) for j in range(36)])
actual=matrix(L,[unfold(row) for row in H.rows()])
actions=[]
for emb in gm['field_embeddings']:
    a=emb['zeta_image_power']
    cp=sum(QQ(q)*c**(j//4)*z**(j%4) for j,q in enumerate(emb['c_image_coefficients']))
    assert cp**2==z**a+z**(3*a)
    transformed=matrix(L,[unfold(row,z**a,cp) for row in H.rows()])
    action=matrix(ZZ,emb['Aoki_basis_action'])
    assert action*actual==transformed and action*G*action.transpose()==G
    w=emb['literal_seed_phase']
    substitute=R.hom([z**v*q for v,q in zip(w,x)],R)
    conjugate=[x2**2-cp*x0*x1,x5**2-cp*x3*x4,x0**4+x1**4-(z**a)**2*(x3**4+x4**4)]
    assert substitute(F)==F
    assert substitute(f[0])==z**(2*w[2])*conjugate[0]
    assert substitute(f[1])==z**(2*w[5])*conjugate[1]
    assert substitute(f[2])==conjugate[2]
    actions.append(action)
fixed=matrix.block([[a-matrix.identity(ZZ,36) for a in actions]]).left_kernel().basis_matrix()
assert fixed.nrows()==6
norm=sum(actions,matrix(ZZ,36,36))
normcoords=matrix(ZZ,[fixed.row_module().coordinate_vector(v) for v in norm.rows()])
assert [int(v) for v in normcoords.elementary_divisors() if v]==[1,1,2,2,8,8]

# Original residue columns, evaluated with old Omega = -source Omega.
from apoly import theory293_hodge as old
import sympy as sp
C=old.special_cycles()['initial_residue_columns']
oldchars=[tuple(a) for a in old.CHARACTERS]
def eval_old(q):
    return sum(QQ(str(v))*c**a*z**b for (a,b),v in sp.Poly(sp.expand(q),old.a,old.ZETA).terms())
M=matrix(L,C.rows,C.cols,[eval_old(q) for q in list(C)])
inds=[j for j in range(M.nrows()) if any(M[j,k] for k in range(4))]
assert len(inds)==4
actual_old=[]
for phase in mov['Pham_phases']:
    actual_old.append([QQ(sum(-M[j,k]*unreduced_monomial_period(oldchars[j],phase,(4 if sorted(oldchars[j])==[1,1,5,5,6,6] else 2)*r**2) for j in inds)) for k in range(4)])
MP=matrix(QQ,actual_old).transpose().augment(matrix(QQ,4,1))
assert MP==matrix(QQ,mov['old_ABCD_periods'])
assert (8*MP.transpose()).row_module().basis_matrix()==matrix.identity(ZZ,4)
V=matrix(QQ,[[1,0,1,-1],[0,1,1,1]])
assert (8*(V*MP).transpose()).row_module().basis_matrix()==matrix.identity(ZZ,2)

# Full character identities for central integral lifts, independent of projector image.
W=matrix(ZZ,lift['basis_coordinates_in_Aoki'])
O=matrix(ZZ,lift['basis_coordinates_in_actual128_orbits'])
assert W*UA==O
perm=(0,3,2,1,4,5)
for k,row in enumerate((W*actual*1024).rows()):
    mapped={tuple(ch[j] for j in perm):-row[t]/4 for t,ch in enumerate(chars) if row[t]}
    expected={oldchars[j]:8*M[j,k] for j in inds if M[j,k]}
    assert mapped==expected

out=dict(schema='Theory438IndependentOcticMovingReview-v1',status='PASS',automatic_promotions=0,
    independent_field='Q(eta16,r), r^2=eta16^2-eta16^6; positive analytic root chosen in proof',
    literal_complete_intersection=True,normalization='-(2!/8) determinant = -P/4',
    independent_unreduced_seed_periods=128,rank36_dual_identity=True,rank37_dual_identity=True,
    plane_support=343,arithmetic_actual_scheme_actions=8,fixed_rank=6,norm_smith=[1,1,2,2,8,8],
    original_ABCD_actual_periods_match=True,ABCD_integral_lattice='8 Z^4',V1_integral_lattice='8 Z^2',
    central_lift_full_character_identities=4,central_lift_orbit_term_counts=[sum(bool(q) for q in row) for row in O.rows()],
    central_vs_moving_guard='Integral lifts are central only; no extension as moving integral cycles checked',
    source_proof='review-v1.md',pins=pins,elapsed_seconds=time.time()-started)
(HERE/'independent-reconstruction-output-v1.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps({k:v for k,v in out.items() if k!='pins'},indent=2))
