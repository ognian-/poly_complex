"""Independent matrix-model reconstruction; no imported campaign arithmetic code."""
from sage.all import *
from pathlib import Path
import hashlib, json, os, time

P = Path(__file__).parent
os.chdir(P.parents[2])
start = time.time()
base = Path('campaign-code/theory389/geometry')
saved = json.loads((base/'CM11-kernel-quotient-v1.json').read_text())
ambient = json.loads((base/'CM11-ambient-order-probe-v1.json').read_text())
universal = json.loads((base/'CM11-universal-fixed-degree-v1.json').read_text())
old = json.loads(Path('campaign-code/theory388/geometry/CM11-order-pairing-v1.json').read_text())
E = CyclotomicField(11)
z = E.gen()
s = [E.hom([z**(3**k)]) for k in range(5)]
conj = E.hom([z**-1])
g = sum(kronecker(a,11)*z**a for a in range(1,11))
alpha = -12+3*g
I = identity_matrix(E,5)
F = matrix(E,5,5)
for i in range(4):
    F[i,i+1] = 1
F[4,0] = alpha
Fpowers = [F**j for j in range(5)]
V = 3*F.inverse()
Vpowers = [V**j for j in range(5)]
def scalar(a):
    return diagonal_matrix(E,[sigma(a) for sigma in s])
Z = scalar(z)
assert F*Z == Z**3*F and F**5 == alpha*I
assert g*g == -11 and alpha*conj(alpha) == 243

def coordinates(A):
    # In this splitting representation, the first row is exactly the five
    # coefficients of 1,F,...,F^4, eliminating a second multiplication formula.
    return vector(QQ,[A[0,j][k] for j in range(5) for k in range(10)])
def from_coordinates(v):
    return sum((scalar(E(list(v[10*j:10*j+10])))*Fpowers[j]
                for j in range(5)), zero_matrix(E,5,5))
def dagger(A):
    return sum((Vpowers[j]*scalar(conj(A[0,j])) for j in range(5)),
               zero_matrix(E,5,5))
def zspan(rows):
    M = matrix(QQ,rows)
    den = M.denominator()
    return (den*M).change_ring(ZZ).row_module().basis_matrix()/den
def same_lattice(A,B):
    R = A*B.inverse()
    return R.denominator()==1 and abs(R.det())==1
def reduced_trace(A):
    # Trace in the 5x5 splitting representation lies in K0. Its E/Q trace
    # counts the K0/Q trace five times.
    return A.trace().trace()/5

h = (F+I)*(I-Z).inverse()
assert h*(I-Z) == F+I
wrong_h = (I-Z).inverse()*(F+I)
assert wrong_h*(I-Z) != F+I
assert dagger(h*h)==dagger(h)*dagger(h)
assert dagger(Z)==Z.inverse() and dagger(F)==V
assert h == from_coordinates(vector(QQ,saved['new_endomorphism_coordinates']))
assert h.det().norm()==20**5
assert (F+I).det().norm()==220**5
assert F*h*F.inverse()!=h and F**5*h*F**(-5)==h

# Independently derive the old spanning lattice; it is an input to the
# changed overorder proof, not an unmotivated replay of the old campaign.
oldO = zspan([coordinates(Z**a*F**b) for b in range(5) for a in range(10)] +
             [coordinates(Z**a*V**b) for b in range(1,5) for a in range(10)])
assert same_lattice(oldO,matrix(QQ,old['order_basis']))
assert (coordinates(h)*oldO.inverse()).denominator()==11
O = oldO
steps = []
generators = [Z,F,V,h,dagger(h)]
for n in range(8):
    basis = [from_coordinates(r) for r in O]
    rows = list(O.rows()) + [coordinates(A*B) for A in basis for B in generators]
    rows += [coordinates(dagger(A)) for A in basis]
    larger = zspan(rows)
    steps.append(int(abs((O*larger.inverse()).det())))
    print('matrix closure',n,steps[-1],round(time.time()-start,2),flush=True)
    if same_lattice(O,larger):
        O = larger
        break
    O = larger
else:
    raise AssertionError('nontermination')
assert same_lattice(O,matrix(QQ,saved['order_basis']))
assert prod(steps)==11**10
basis = [from_coordinates(r) for r in O]
OI = O.inverse()
assert (coordinates(I)*OI).denominator()==1
assert (coordinates((I+scalar(g))/2)*OI).denominator()==1
assert all((coordinates(A*B)*OI).denominator()==1 for A in basis for B in generators)
J = matrix(QQ,[coordinates(dagger(A))*OI for A in basis])
assert J.denominator()==1 and J**2==1
trace = matrix(QQ,50,50,lambda i,j: reduced_trace(basis[i]*basis[j]))
assert trace.denominator()==1
disc = abs(trace.det())
assert disc == 3**40*11**25
# Hostile trace normalization must fail the claimed discriminant.
assert abs((5*trace).det()) == 5**50*disc != disc
print('trace and order accepted',round(time.time()-start,2),flush=True)

# Reconstruct every divisor coordinate and the metric, independently of G.
divisors = [I]+[Z**k+Z**(-k) for k in range(1,5)]
divisors += [Z**k*F**j+dagger(Z**k*F**j) for j in (1,2) for k in range(10)]
DC = matrix(QQ,[coordinates(A) for A in divisors])
piv = DC.pivots()
project = DC.matrix_from_columns(piv).inverse()
def dcoordinates(A):
    v = coordinates(A)
    r = vector(QQ,[v[i] for i in piv])*project
    assert r*DC==v
    return r
G = matrix(QQ,25,25,lambda i,j: reduced_trace(divisors[i]*divisors[j])/2)
assert G==matrix(QQ,old['rosati_gram'])
# Frobenius here means arithmetic Galois conjugation on coefficients,
# represented as F A F^{-1}; it is not degree-scaled isogeny pullback.
Fa = matrix(QQ,[dcoordinates(F*A*F.inverse()) for A in divisors])
assert Fa==matrix(QQ,old['divisor_action']) and Fa**5==1
assert Fa*G*Fa.transpose()==G
# A short geometric certificate makes the universal divisibility independent
# even of the full old order calculation. B is an actual signed pullback.
Boperator = 2*I-dagger(I+Z**5)*(I+Z**5)
assert Boperator==-(Z**5+Z**(-5))
orbit_exponents = sorted({int(sign*5*3**j % 11) for j in range(5) for sign in [-1,1]})
assert orbit_exponents==list(range(1,11))
Borbit = [F**j*Boperator*F**(-j) for j in range(5)]
assert sum(Borbit,zero_matrix(E,5,5))==I
Bcoords = dcoordinates(Boperator)
assert Bcoords==vector(QQ,[1,1,1,1,1]+[0]*20)
assert sum((Bcoords*Fa**j for j in range(5)),zero_vector(QQ,25))==vector(QQ,[1]+[0]*24)
Sym = (J-identity_matrix(QQ,50)).change_ring(ZZ).left_kernel().basis_matrix()*O
S = matrix(QQ,[dcoordinates(from_coordinates(r)) for r in Sym])
norms = []
for i,A in enumerate(basis):
    # Actual pullback divisors have A^dagger A, independently of the
    # producer's curve-norm orientation A A^dagger.
    norms.append(dcoordinates(dagger(A)*A))
    for B in basis[:i]:
        norms.append(dcoordinates(dagger(A)*B+dagger(B)*A))
L = zspan(norms)
assert same_lattice(L,S)
assert same_lattice(L,matrix(QQ,saved['divisor_lattice_basis']))
H = L*G*L.transpose()
T = L*Fa*L.inverse()
assert T.denominator()==1 and T**5==1
theta = vector(QQ,[1]+[0]*24)*L.inverse()
assert theta.denominator()==1
assert abs(H.det())==3**20*11**10
print('independent pullback norms equal fixed order',round(time.time()-start,2),flush=True)

# Dual lattice restriction argument: full NS surjectivity is not used.
dual = L.transpose().inverse()
action = dual*Fa.inverse().transpose()*dual.inverse()
assert action.denominator()==1 and action**5==1
fixed = (action-identity_matrix(QQ,25)).change_ring(ZZ).left_kernel().basis_matrix()*dual
degrees = fixed.column(0)
assert gcd(degrees)==5 and fixed.nrows()==5
assert (fixed*L.transpose()).denominator()==1
assert fixed*Fa.inverse().transpose()==fixed
abel = vector(QQ,[reduced_trace(D)/2 for D in divisors])
assert (abel*dual.inverse()).denominator()==1
assert abel*Fa.inverse().transpose()==abel and abel[0]==5
assert (abel/5)[0]==1
assert (abel/5*dual.inverse()).denominator()==5
# Forgetting arithmetic invariance permits degree 1; record a primitive
# dual degree vector and an explicit nonfixed functional as a hostile guard.
nonfixed_degree_gcd = gcd(dual.column(0))
assert nonfixed_degree_gcd==1
degree_one = vector(QQ,25)
degree_column = list(dual.column(0))
gcd_so_far = QQ(0)
combination = vector(ZZ,25)
for i,d in enumerate(degree_column):
    new_gcd,u,v = xgcd(ZZ(gcd_so_far),ZZ(d))
    combination *= u
    combination[i] += v
    gcd_so_far = new_gcd
degree_one = combination*dual
assert degree_one[0]==1 and degree_one*Fa.inverse().transpose()!=degree_one
assert action!=3*action # Isogeny pullback scaling is not this action.
f = I+Z+F
pushforward = vector(QQ,[reduced_trace(D*f*dagger(f))/2 for D in divisors])
signed_degree_one = 5*abel-pushforward
assert pushforward[0]==24 and signed_degree_one[0]==1
assert (signed_degree_one*dual.inverse()).denominator()==1
assert signed_degree_one*Fa.inverse().transpose()!=signed_degree_one
W = matrix(QQ,saved['curve_pairing_lattice_basis'])
assert (W*dual.inverse()).denominator()==1
index = abs((W*dual.inverse()).det())
assert index==3**20*11**10 and gcd(index,5)==1

# Historical reopening: the newly added geometric endomorphism is not
# necessary for this particular obstruction. The old actual divisor recipe
# also forces it; the changed index is prime to the obstruction prime.
oldL = matrix(QQ,old['curve_pairing_lattice_basis'])*G.inverse()
olddual = oldL.transpose().inverse()
oldaction = olddual*Fa.inverse().transpose()*olddual.inverse()
assert oldaction.denominator()==1
oldfixed = (oldaction-identity_matrix(QQ,25)).change_ring(ZZ).left_kernel().basis_matrix()*olddual
assert gcd(oldfixed.column(0))==5
assert (vector(QQ,[1]+[0]*24)*oldL.inverse()).denominator()==1
old_in_new_index = abs((oldL*L.inverse()).det())
assert old_in_new_index==11**6 and gcd(old_in_new_index,5)==1

# Independent arithmetic of the center/local split guard.
Qx = PolynomialRing(QQ,'t'); t = Qx.gen()
K0 = NumberField(t*t+11,'r'); r = K0.gen()
a0 = -12+3*r
primes3 = K0.primes_above(3)
valuations = sorted(int(a0.valuation(pr)) for pr in primes3)
assert K0.discriminant()==-11 and len(primes3)==2 and valuations==[1,4]
assert all(pr.residue_class_degree()==1 for pr in primes3)
assert Mod(3,11).multiplicative_order()==5
pr11 = K0.primes_above(11)[0]
assert a0.valuation(pr11)==0 and (a0+1).valuation(pr11)>0
assert 5%11 != 0 # Hensel at x=-1 for x^5-alpha; local fifth root.
local_disc = abs(K0.discriminant())**25 * prod(pr.norm()**20 for pr in primes3)
assert local_disc==disc

# The finite-field point counts are a necessary geometric input to the
# changed full-End claim; reconstruct this inexpensive input directly.
counts = []
for n in range(1,6):
    finite = GF(3**n,'b')
    counts.append(int(1+sum(1 if x**11==1 else
                           (2 if (x**11-1).is_square() else 0) for x in finite)))
assert counts==[4,10,28,82,364]
assert (alpha*alpha+24*alpha+243)==0

files = [base/'CM11-kernel-quotient-v1.json',base/'CM11-ambient-order-probe-v1.json',
         base/'CM11-universal-fixed-degree-v1.json',
         base/'sources/Nebe-Steel-recognition.pdf',base/'sources/Milne-Abelian-Varieties.pdf']
receipt = {
 'schema':'Theory389IndependentCM11MatrixReview-v1',
 'automatic_promotions':0,
 'method':'Independent 5x5 cyclotomic splitting matrices; no import/exec of campaign arithmetic',
 'baseline_commit':'ac9f74d830d5bdab2bfb977a7e221548c8739b08',
 'input_sha256':{str(p):hashlib.sha256(p.read_bytes()).hexdigest() for p in files},
 'order_closure_indices':steps,
 'quotient_endomorphism_degree':20,
 'numerator_endomorphism_degree':220,
 'quotient_not_defined_over_F3_but_defined_over_F243':True,
 'old_order_index':str(prod(steps)),
 'trace_discriminant':str(disc),
 'trace_factorization':str(factor(disc)),
 'center_discriminant':-11,
 'alpha_valuations_at_3':valuations,
 'actual_curve_point_counts_F3_through_F243':counts,
 'local_maximal_discriminant_matches':True,
 'pullback_norm_generators':len(norms),
 'norm_lattice_equals_integral_symmetric_order':True,
 'norm_lattice_matches_saved_divisor_lattice':True,
 'rosati_determinant_factorization':str(factor(abs(H.det()))),
 'actual_divisor_galois_action_reconstructed':True,
 'fixed_dual_rank':int(fixed.nrows()),
 'fixed_dual_theta_degrees':list(map(str,degrees)),
 'fixed_dual_degree_ideal_generator':5,
 'all_dual_degree_ideal_generator':str(nonfixed_degree_gcd),
 'degree_one_nonfixed_dual_functional':list(map(str,degree_one)),
 'actual_degree_one_nonfixed_signed_cycle':{
     'cycle':'5[C]-(1+zeta+pi)_*[C]',
     'field':'F243',
     'theta_degree':1,
     'functional':list(map(str,signed_degree_one)),
     'F3_invariant':False,
     'effective_claim':False
 },
 'abel_curve_fixed_degree':5,
 'one_fifth_abel_denominator_in_dual':5,
 'curve_lattice_dual_index':str(index),
 'minimal_universal_obstruction_premise':'Frobenius-stable actual divisor lattice L containing theta; full NS equality not needed',
 'historical_reopening':{
   'old_actual_divisor_fixed_dual_degree_ideal_generator':5,
   'old_fixed_dual_degree_vector':list(map(str,oldfixed.column(0))),
   'old_to_new_divisor_index':str(old_in_new_index),
   'new_h_or_full_NS_not_required_for_universal_degree_obstruction':True,
   'authority':'New logical extraction from an inherited actual divisor operand; full NS is a distinct new theorem'
 },
 'short_geometric_degree_certificate':{
   'actual_signed_divisor':'B = 2 Theta - (1+zeta^5)^*Theta',
   'rosati_operator':'-(zeta^5+zeta^-5)',
   'original_divisor_coordinates':list(map(str,Bcoords)),
   'five_frobenius_conjugates_sum_to':'Theta in NS',
   'orbit_exponents':orbit_exponents,
   'proof':'All ten nontrivial eleventh roots sum to -1, so the sum of five negative conjugate pairs is 1. NS injects into End under the principal polarization. Every invariant integral curve functional c therefore has c(Theta)=5 c(B).',
   'requires_full_old_or_new_divisor_lattice':False,
   'requires_maximal_order_or_new_quotient_endomorphism':False,
   'does_not_assert':'Equality in Pic or Chow; actual F3 descent of individual orbit divisors'
 },
 'hostile_controls':{
   'left_quotient_instead_of_right_quotient_rejected':True,
   'regular_trace_discriminant_rejected_factor':'5^50',
   'drop_frobenius_invariance_degree_one_functional_exists':True,
   'rational_one_fifth_abel_has_degree_one_and_denominator_five':True,
   'base_F243_action_trivial_no_degree_divisibility_in_full_dual':True
 },
 'scope':'Exact algebra/lattice reconstruction plus separate geometric and source-scoped written review; not Lean formalization or arbitrary Chow classification',
 'seconds':float(time.time()-start)
}
(P/'independent-cm11-review-v1.json').write_text(json.dumps(receipt,indent=2)+'\n')
print('PASS',json.dumps({k:receipt[k] for k in ['trace_factorization','fixed_dual_degree_ideal_generator','seconds']}),flush=True)
