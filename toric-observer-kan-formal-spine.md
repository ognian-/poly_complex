# The finite Toric Observer--Kan spine

Status: formally certified at Work 2146.

The [Lean module](env-lean/EnvLean/ToricObserverKanFrontier.lean) contains
thirty-one theorems with no axioms or proof escapes.  It freezes the finite
algebraic core of the campaign while leaving analytic, derived, and genuinely
scheme-theoretic claims at their proper guarded interfaces.

## 1. Observer and totalizer spine

For an observer `q : X -> Y`, invisible endomorphisms contain the identity,
compose, and remain invisible after any further coarsening.  For group
homomorphisms `G -f-> H -g-> K`, Lean proves

\[
 x\in\ker(gf)\iff f(x)\in\ker g,                                 \tag{2146.1}
\]

and the exact lift criterion

\[
 \text{every element of }\ker g\text{ lifts through }\ker(gf)
 \iff \ker g\subseteq\operatorname{im}f.                         \tag{2146.2}
\]

The codiagonal kernel is also kept explicitly:

\[
 \ker[(a,b)\mapsto a+b]=\{(a,-a)\},                              \tag{2146.3}
\]

so a split totalizer need not be conservative.  Independently of finiteness,
a function is bijective exactly when every target fibre has a unique object.
The finite empty left and right totalizers are respectively `0` and `1`; this
keeps the two variances typed rather than merging their hostile controls.

The five relative ranks—boundary, witness, comparison, coherence, and
residual—are an inductive type.  They are interface ranks, not an ontology of
absolute dimensions.

## 2. Toric and subdivision spine

For finitely many integral homogeneous inequalities, the integer solution set
contains zero and is closed under addition and nonnegative integral scaling.
This is the algebraic kernel of the Work 2145 lift-fibre theorem: once a target
cone is fixed, a toric morphism lift fibre is the lattice-point set of a
rational polyhedral cone.  The file separately verifies:

- the index-two singular cone determinant;
- the two unimodular cones in the `A2` star subdivision;
- determinant six for the response-index witness;
- the dense-torus intersection of the two coordinate localizations; and
- the three-object `V` incidence of the exceptional orbit fibre.

No claim that every subdivision is a blowup, or that lattice quotient groups
are literal stack inertia, is imported into Lean.

## 3. Taylor--ETP and metric residuals

The five-generator associahedral Stanley--Reisner example has `2^5-1=31`
nonempty Taylor cells.  Lean proves the commutative signed-pair cancellation
which makes the two orders of removing a pair cancel.  The independent Work
2145 executable remains the authority that checks `d^2=0` on all thirty-one
cells; minimality is deliberately not asserted.

For arbitrary finite coordinates, Lean proves the entrywise total-covariance
identity once the two conditional cross sums vanish:

\[
 \operatorname{Cov}(g,h)
 =\mathbb E\operatorname{Cov}(g,h\mid Q)
 +\operatorname{Cov}(\mathbb E[g\mid Q],\mathbb E[h\mid Q]).      \tag{2146.4}
\]

It also checks the three independent entries of the exact rational pentagon
witness.  Thus a fold that is not an isometry retains a canonical positive
semidefinite within-fibre covariance residual rather than merely being marked
as lossy.

## 4. One exponent carrier and intrinsic EML jets

The determinant-six exponent matrix is checked together with its scalar
logarithmic response and the prime-sensitive gcd shadows at `2`, `3`, and
`5`.  These are finite algebraic consequences; the complex-isogeny and
p-adic analytic statements remain in their independently reconstructed
receipts.

Finally, the first three logarithmic EML jets are definitions in a commutative
ring.  Positive-order jets are unchanged when the base logarithm is shifted
by a deck value, and the first jet is linear in tangent inputs.  This captures
the intrinsic, metric-free differential mechanism without pretending to
formalize the singular boundary or global analytic continuation.

> **Freeze evidence, not ontology.**  The formal spine records reusable
> algebraic mechanisms and exactly where their geometric or analytic guards
> begin.
