"""Serialize root's scoped decisions after the three fresh mathematical reviews."""
import hashlib,json
from pathlib import Path
R=Path(__file__).resolve().parents[3];D='campaign-code/theory408/';H=D+'root/'
def pin(p):
 b=(R/p).read_bytes();return dict(path=p,bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
reviews=[D+'review-'+x+'/advisory-packet-v1.json'for x in ['geometry','analytic','integral']]
for p in reviews:
 j=json.loads((R/p).read_text());assert j.get('automatic_promotions',0)==0
 assert ('PASS' in str(j.get('status','')) or str(j.get('status','')).startswith('accept receiver-local families')), (p,list(j))
text='''# Theory408 root mathematical adjudication

This campaign consumes the full Theory407 scope and its completed fixed rational
Hodge40 constructor. The fresh blind packet preceded corpus work. Root admits
the current receiver-local results only with the exact independent qualifications
and dependency evidence referenced by the selected-record manifest. Written
proofs, exact reconstruction, interval bounds and callable checks retain their
own authority; there is no new Lean proof, native constructor, learned proof or
broad benchmark closure. Automatic promotions remain zero.

## Actual integral geometry and inverse equations

The branch divisor identity fixes the compact index-five gluing orientation.
It yields an actual unimodular compact22 marking and primitive NS18 of absolute
discriminant2304; the former18-divisor basis has index720. These are completed
inputs, no longer missing coordinate producers. The specified product Hodge
star supplies a positive metric on primitive integral Hodge40, whose cup form
has signature(21,19). Primitive(1,1) tensor primitive(1,1) components also have
product star +1; the original pure-(2,0) explanation is qualified by the saved
addendum. No comparison to Work2 is inferred from positivity or dimension.

The exact short-root enumeration and K3 Riemann–Roch give1620 irreducible conic
classes. Only the explicitly constructed new mixed orbit is admitted as new
cycle equations. For its marked class, the degree-two annihilator has dimension1
and the degree-three kernel dimension4. The split-conic complete-intersection
argument identifies the annihilator, and containment, smoothness, sheet and full
Jacobian-ring class equality are checked independently. This is a proved
restricted inverse construction, not a rule that arbitrary period kernels are
geometric ideals. The48 mixed conics enlarge the known equation lattice from
index16 to index4 in primitive NS. Its rank36 divisor-product lattice has current
index16; the earlier256 receipt is an intermediate stage. Two explicit conic
classes remain as index4-to2-to1 targets. Full integral Hodge40 cycle generation
requires separate treatment of transverse cycles and algebraic components.

The new integral product service emits actual signed polynomial ideals only for
the generated index-four lattice. Missing-coset rejection records a missing
producer, not nonalgebraicity. The special-fibre service similarly uses a named
rational84 basis: the prior82 classes plus raw W and its omega translate. Their
quotient classes are independent; uncomputed centering is not needed for that
basis argument. Its two explicitly isomorphic ambient presentations are retained.
Neither service supplies the relative18/special84 or original134 converter.

All fifteen actual tau-plus pencils have index2 and branch bisections. They
cannot be silently identified with the old Hensel-labelled pencils. The common
degree192 coefficient field and4177 prime are genuine progress, with cube roots,
eight ordered labels and compatible complex embedding still missing. Actual
conics move on finite etale coefficient covers; full family/monodromy and cochain
comparison remain. Four charts of the same nonzero W are regular Koszul graphs.
The old Ext2 lower bound is inherited, and the next target is the actual reduced
Kuranishi obstruction image, not impossible full semiregularity injectivity.

## Integral, group, object and fold receivers

Work2 reaches H7 with all81 sectors and80 strict support gaps and adds two
off-ray certified minimizers. Source-based invariant filling bounds improve to
13/6+epsilon and3/2+epsilon on the declared order3 and27 quotient complexes.
An explicit H4 retains alternative cap comparisons. The signed degree-six
Moore-pair repair is integral and local; it is not a global skew resolution or
an original-cell realization. The Q8 argument determines the additive H4 as
C8 plus four C2 summands and bounds the H6 exponent by8; products, filtered
representatives and the full coefficient/quotient receiver remain.

The literal seven-rule recorder now normalizes the selected bounded rational
pair by an actual finite-control Euclidean computation. It remains separate
from an unbounded arithmetic compiler, Gaussian inverse CDF and physical PDE.
The earlier x-dependent force solution is a completed input; the two new
stationary ansatz failures do not exclude general x/time-dependent fields.
The cable Green formula now handles actual edge-L2 forcing with its proper
domain and full Schur dependence. The DPP congruence sub-DGA introduces H1
torsion, so it is not a quasi-isomorphic repair of the original torus.

The actual AS3 polarization forces types(3) and(1,3) with discriminant graph
gluing; the explicit model is not the missing actual marked embedding. For
Work2, the supplied-mark criterion G-Pt(BBt)^(-1)P positive semidefinite with
rank at most240 is exact. The actual geometric P remains the required map.

## Analytic and operator receivers

The full M81 construction is on the actual geometric B(L2), using Rosenblatt
cells and retained tails. Its quantum Markov generator restricts exactly to
L81 on the diagonal, and a faithful normal state restricts to the original
integral on multiplication observables. It is not an embedding into commutative
L-infinity, a smooth H1 operator, a tracial state on all B(L2), or a finite heat
trace. The27 translations act; the full120 group cannot extend through
commuting cell permutations. Arbitrary unitary or CP actions remain separate.

Killing before subordination changes the clock to Psi(lambda+x)-Psi(lambda).
The correlated finite-entropy bound applies to the explicit commutative
nonnested finite-head/binary-tail product; noncommutative ancillas and arbitrary
moving supports remain. The four-cumulant inverse has determinant1/1260 and
radius1/132874 in the specified Euler-Gamma-sheared coordinates near(k,r)=(9,1).
It does not apply to the original infinite-moment(1,2) law. All inherited
K-and-epsilon observer dependence and fixed bounded-Laplace-window guards remain.

Theory365 already excludes finite ordinary Fox-H/Gamma-quotient representations
of the original clock under its exact Mellin-strip and scaling hypotheses.
The recovered exclusion earns no new research credit. New effective all-order
remainders do. General parameters and infinite/broader representations remain.
Moving-root period differentiability holds on the collision-free larger interval;
the actual numerical second-derivative/Taylor certificates cover[0,1/20].
The canonical inverse perfection is the restricted x-adic completion, not the
chosen polynomial perfection. Its mod3 PD normal form agrees with the prior
one, while ordinary Witt torsion and solid/Galois/limit comparisons persist.

## Benchmark and historical corrections

The twisted F3 Weil-restriction target admits an odd-degree isogeny from J7 by
integral Tate-module comparison; equations, degree and polarization remain.
It does not reverse the standard-target obstruction. CM15 Hodge profiles show
that the previous endomorphism-generated-cycle obstruction covers every
endomorphism of the same donor; non-tautological cycles and other donors remain.
The cubic already had a complete plane exclusion in402. New residual degree-nine
surfaces have actual equations but remain in the old span. No other-hyperplane
search is an open route. Local exact cotangent Floer comparison advances the
categorical receiver with its coefficient/global guards. Octic rank-drop and
corner calculations expose a multiplicity-eight boundary rather than complete
the24 marked global columns. All four standing clients and all15 gates retain
their original broader predicates.

## Authority, conservation and successor

The current search receives89 qualified scoped records and four separately
callable services after runtime admission. The literal trajectory policy has
six manual contracts, equal measured forward/reverse checker budgets, temporal
and whole-lineage abstention and zero training sample size. It establishes no
ranking advantage or learned receiver inference. Fresh postactivation public
calls and the official continuity checker remain mandatory closure conditions.

All original2299 pending bindings,562 facets,63 parents,5353 contexts and their
literal guards are conserved unless a separate exact completion admission says
otherwise. A current completed subclause is an input; it cannot erase its
compound parent. Every new source and discovered relation receives mandatory
successor consumers. Priority starts with the two remaining integral conic
equations, actual family/cochain/Work2 comparison, same-object reduced obstruction
image and changed arithmetic target maps, while all other original lanes remain
in the complete unopened409 scope. The protected paper-to-execution estimate
counts actual research/implementation and excludes reading, administration,
unchanged replay and duplicate propagation.
'''
p=R/H/'mathematical-adjudication-v1.md';b=text.encode()
if p.exists():assert p.read_bytes()==b
else:p.write_bytes(b)
print('Root adjudication serialized with fresh review pins:',[pin(p)for p in reviews])
