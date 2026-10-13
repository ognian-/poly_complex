"""Independent all-good-prime argument audit, with symbolic root algebra."""
from pathlib import Path
from hashlib import sha256
from sage.all import QQ,PolynomialRing,matrix
import json
R=Path(__file__).resolve().parents[3];D=Path(__file__).parent
def pin(path):
 b=(R/path).read_bytes();return dict(path=path,bytes=len(b),sha256=sha256(b).hexdigest())
A=PolynomialRing(QQ,names=('a','ac','b','t'));a,ac,b,t=A.gens();K=A.fraction_field()
U=matrix(K,[[1,a,b],[0,1,-ac],[0,0,1]])
d=matrix.diagonal(K,[t,1,1/t]);comm=d*U*d.inverse()*U.inverse()
target=matrix(K,[[1,(t-1)*a,(t*t-1)*b+(t-1)*a*ac],[0,1,-(t-1)*ac],[0,0,1]])
assert comm==target
# At t=2, b=(beta-a*bar(a))/3. Given beta+bar(beta)=-a*bar(a),
# its sum with the conjugate is (-a*bar(a)-2a*bar(a))/3=-a*bar(a).
assert (-a*ac-2*a*ac)/3==-a*ac
classes=[]
for k in (1,2,4,7,8,11,13,14):
 powers={1};x=k
 while x not in powers:powers.add(x);x=x*k%15
 classes.append(dict(residue=k,decomposition_subgroup=sorted(powers),nonsplit=14 in powers))
assert [x['residue']for x in classes if x['nonsplit']]==[14]
level=2**23*3**10*5**15*31**10
assert level==12389947063789905471744000000000000000
proof='campaign-code/theory401/review-final/weil-good-primes-proof-v1.md'
old='campaign-code/theory376/geometry/cm15-commutator-proof-v1.md'
theta='../openai/math/preprints/The-rational-Hodge-conjecture-for-CM-abelian-varieties-September-30-2026/build/sections/04-theta.tex'
out=dict(schema='Theory401IndependentCM15GoodPrimeReview-v1',status='PASS-WITH-EXPLICIT-SOURCE-IMPORTS',automatic_promotions=0,root_adoption_required=True,proof=pin(proof),bad_prime_input=pin(old),actual_matrix_and_finite_probe=pin('campaign-code/theory401/review-final/weil-good-primes-output-v2.json'),primary_source_reread=dict(source=pin(theta),line_intervals=[[354,372],[540,691]]),Steinberg_generation_boundary='The root separately checked the pinned primary Lemma64; this review treats opposite-unipotent generation as an explicit classical source import and independently checks the commutator/perfectness deduction.',symbolic_commutator=True,residue_classes=classes,sufficient_level=str(level),
 reviewed_steps=[
  'At good rational primes the declared actual charts and inverse switches are integral; trace-character conductor is standard because the cyclotomic/real local extensions are unramified and all chart denominators are units.',
  'Only Frobenius class14 contains complex conjugation in its cyclic decomposition group. Then its image in Gal(F/Q) is trivial, so every nonsplit factor is unramified quadratic overQ_p and p>=29. Other local factors are split SL3 over unramified extensions.',
  'Norm-surjectivity on units identifies the actual unimodular diagonal H with identity as an integral Hermitian lattice. It does not change the labeled arithmetic/source embedding.',
  'For p!=2,3, t=2 makes every root element a single displayed commutator. Opposite-root generation then makes finite SU3 perfect, including its center; projective simplicity is not substituted.',
  'The trace pairing on the trace-zero skew-Hermitian Lie algebra is nondegenerate after scalar extension to sl3, hence before extension. Norm-one diagonal characters are distinct for the actual q>=29, and the determinant-one cyclic permutation forces a common centralizer to be scalar. Trace zero and3 invertible annihilate that scalar.',
  'Zero adjoint invariants imply zero coinvariants via the invariant pairing. Images of Ad(g)-1 are already F_q-linear, so this also kills every invariant additive F_p-character; there is no hidden scalar-field gap.',
  'Reduction and each congruence quotient follow by smooth integral unitary lifting. The determinant correction is the unique cube root near1; its norm is1 because its norm cubed is1 and the near1 cube map is injective. Thus it preserves the already corrected Hermitian equation.',
  'A smooth character is trivial on some principal K_N. Descending through zero Lie coinvariants kills K_1, then finite perfectness kills the remaining quotient. This proves the needed character statement, not arbitrary discontinuous character triviality.',
  'At odd good p, integral chirps fix the lattice characteristic function because1/2 and the form coefficients are integral; linear lattice changes have determinant norm1; self-dual Fourier normalization fixes it. Standard integral symplectic generation gives projective line stability.',
  'Unique unit-circle normalization fixing the nonzero Schwartz vector is multiplicative in the same operator circle extension. Its smoothness comes from the standard smooth Schwartz action. The actual source lift is separately genuine and smooth, so the ratio is a smooth character and hence trivial. A bare metaplectic sign is not discarded.',
  'Local good-prime stabilization combines with the retained bad-prime depths in the actual restricted tensor action to fix both finite inputs at the displayed global principal level.'],
 normalization_caveats=['The source local circle-splitting theorem and the standard odd-prime Schwartz/Heisenberg normalization remain explicit classical imports.','Both lifts must project to the same actual symplectic tensor representation in each actual chart. Comparing unrelated projective sections would invalidate the ratio-character step.','The source charts and character conductor are necessary operands; merely knowing abstract SU3 or matrix congruence is insufficient.'],
 nonclaims=['No minimal conductor or individual bad-prime phase computation.','No same-surface rationalH1 maps, nonzero ordered exceptional period, twelve exceptional CM15 cycles, index5 gluer or prescribed Hodge correspondence.','The compound literal facet530 is not wholly closed by this sufficient-level clause.','No new native service, formal Lean proof or finite-sample proof of all primes.'],
 unchanged_arithmetic=True,proof_gap_found=False,authority='Independent written review and symbolic exact algebra, conditional on the stated pinned classical imports; root alone admits the local sufficient-level clause.',implementation=pin(str(Path(__file__).relative_to(R))))
p=D/'weil-level-independent-review-v1.json';assert not p.exists();p.write_text(json.dumps(out,indent=2,sort_keys=True)+'\n')
print('PASS symbolic root formula, all8decomposition classes, sufficient M and written normalization audit')
