# Theory320 — independent skeptical transmission/domain review

Fresh cross-lane review by the Hodge/source attacker after completing that
lane. Baseline `07fb516882d521767740fe84b78531e2f5c42384`;
automatic_promotions=0. Reviewed the written RDIC packet, complete receiver
and tests, plus its inherited exact matrix primitives. No RDIC files were
edited by this reviewer. Pins in the JSON freeze the version reviewed.

## Verdict

Accept the core analytic construction as independently reconstructed
written mathematics: the stated full-boundary cochain condition produces
a closed densely defined complex; the weighted trace threshold, minimal
domain classification, canonical rank-changing transmission and signed
domain invariance are valid. The finite receiver checks its advertised
sufficient algebraic hypotheses and does not claim to compute unbounded
operator domains. Its16 tests pass.

One scope clarification is needed before expansive use of the output:
the obstruction to an invertible **full ambient boundary cochain map**
does not classify all closed matching domains. When a singular trace
image shrinks, valid domain-invariant matching can exist without the
ambient matrix identity. An explicit counterexample is reconstructed
below. This does not refute the canonical construction or the stated
sufficient theorem; it refutes a broader reading of “no invertible
boundary map.” The author and main integrator were notified.

## 1. Closedness and domain invariance checked without a matrix surrogate

For bounded d, the graph norm of
`D_n(a,b)=(d a,(-1)^n nabla a+d b)` controls `||nabla a||` because
`nabla a=(-1)^n((D_n(a,b))_1-d b)`. Together with the reverse estimate,
this proves equivalence with `||a||+||nabla a||+||b||`. Thus cancellation
between nabla a and d b cannot hide loss of the derivative domain.

The singular maximal derivative is closed by distributional passage on
each compact subset of the open interval, where its coefficients are
bounded and smooth. A continuous finite trace relation is closed for
this graph norm. Smooth compact support on the open strata is dense in
L2 and satisfies the relation, proving dense definition. No derivative
has been imposed on b; imposing one would change the total domain.

The actual parallel identity, not pointwise dimension counting, places
d a in the next maximal domain. The full-boundary chain identity places
its trace in the next matching domain. Then the mixed terms in D² are
`(-1)^(n+1)nabla d a+(-1)^n d nabla a`, which cancel. The claim includes
domain invariance. The compact core is invariant for these locally smooth
coefficients, so graph closure supplies the minimal subcomplex.

## 2. Weighted trace and minimal cutoff reconstructed

For `L_w u=f`, bounded positive w on (0,1) gives h=wu in L2 and weak
derivative h'=wf in L2. Therefore h is H1 up to0 even when u is not,
and r(u)=h(0) is graph-norm continuous. Nonzero r forces |h| bounded
below near0 and hence requires w^-1 in L2. Conversely a cutoff of r/w
has the requested residue and L_w image supported away from0. Thus the
power threshold is exactly a<1/2; equality is divergent, and all displayed
flat weights have no nonzero residue.

For r=0, the monotonicity w(t)<=w(x) for t<=x gives

    |u(x)| <= integral_0^x |f(t)|dt
           <= sqrt(x) ||f||_(0,x).

This applies vectorwise, proves u(0)=0, and yields the cutoff estimate
with |chi'_epsilon|<=C/epsilon on(epsilon,2epsilon):

    integral |chi'_epsilon u|^2
       <= (C^2/epsilon^2) integral_epsilon^(2epsilon)
                                 x ||f||_(0,2epsilon)^2 dx
       = (3C^2/2) ||f||_(0,2epsilon)^2 ->0.

The other graph-norm errors are L2 tails of u and f. Near1 the coefficient
is regular, so ordinary zero-trace H1 cutoff applies. Interior smoothing
then proves `Dom L_min={r=0,u(1)=0}`. No unproved weighted Hardy theorem
or numerical limiting calculation is needed. It is essential that r=0
is automatic, not an extra trace constraint, in the supercritical/flat
cases.

## 3. Actual boundary cochains and transmission checked

On the positive side, d0 u=wJu lies in H1 and has trace Jr(u), since
its distributional derivative is wJ nabla0 u in L2. Thus its boundary
arrow is J, not cJ: the amplitude already belongs to r=(wu)(0).
J P0=0 and S commute with the stated constant projections. Consequently
T=(P0,I4,I1) satisfies both full-boundary cochain equations.

The canonical matching kills the available Q0 residue in the subcritical
power case and imposes no additional right-Q0 condition in the other
regimes. It leaves left Q0 unrestricted. Degree-one Q1 and the S-acyclic
pair may still glue by ordinary matching, so the packet correctly avoids
the claim that only harmonic channels glue.

For regular endpoints, the interface Green form is left trace minus right
trace, with both derivatives oriented in increasing x. It vanishes for
all `a_+=T a_-` exactly when `v_-=T^*v_+`. Free primal outer traces force
zero adjoint outer traces. This is an adjoint derivative-domain result,
not an undeclared selfadjointness theorem for the total complex.

## 4. Scope separator: trace-restricted matching can evade the ambient test

Choose any power a>=1/2, or any displayed flat weight. Then the actual
right degree-zero trace image is P0, while the left trace image is all
C3. Consider the invertible ambient presentation

    T0=I3, T1=I4, T2=I1.

Its degree-zero matching relation is

    (P0u_+)(0)=u_-(0).

This forces the left Q0 trace to vanish and matches the two P0 traces.
The right weighted Q0 residue already vanishes automatically. For any
a in this domain, d0 a has zero left and right interface trace, since
d0-=0 and `(wJu_+)(0)=Jr(u_+)=0`. Hence d0a satisfies the ordinary
degree-one identity matching. Degree-one-to-two matching is preserved
by S. The same closedness/density argument applies, so this is a genuine
closed densely defined domain-invariant matching complex.

Nevertheless its ambient matrix defect is `B0+ T0-T1 B0-=J`, nonzero.
The receiver rejects it as “degree-zero boundary chain defect,” as expected
for a service accepting only the stronger sufficient premise. The exact
matrix check independently confirms both `J P0=0` and `J !=0`.

Therefore recommend:

- Name the obstruction “no invertible full ambient boundary cochain map
  satisfying B+T=TB-,” including the executable output flag.
- State that the current receiver is intentionally not a classification
  or complete recognizer of all closed transmission domains.
- Retain the rejected identity input as a receiver-scope separator, not
  an invalid Hilbert-complex example, in supercritical/flat regimes.

The natural larger theorem uses actual trace images V_±^q and a closed
linear subspace L^q of V_-^q plus V_+^q. Requiring
`(B_-^q plus B_+^q)L^q subset L^(q+1)` makes the same proof work. This
criterion covers the identity presentation above. It is a suggested
successor/optional clarification; this reviewer did not expand the code.

## Tests and authority

Ran `PYTHONDONTWRITEBYTECODE=1 python tests/test_theory320_rdic.py`:
16/16 passed in0.084s. An independent exact Fraction-based probe verified
the nonzero ambient identity defect and its vanishing on the actual P0
trace subspace. Analytic claims were reconstructed as written arguments,
not inferred from those tests. No claim about total cohomology, Fredholmness,
selfadjoint total Laplacians, arbitrary weights, or broad RDIC benchmarks
was added. Main integration retains all promotion authority.
