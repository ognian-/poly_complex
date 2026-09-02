# Theory 57 — Curvature sources, metric observers, and categorical witness fibres

Status: scoped synthesis through Work 876. Date: 2026-09-02.

Theory 56 established that typed attachments carry residual curvature before
exactness is imposed.  Works 857–875 asked whether the Kähler-adjacent
structures of Lozenge algebras, stability masses, quiver metrics, filtrations,
and categorical lifts refine that residual geometry and connect it more
tightly to EML, ETP, fold, factorization, the polynomial complex, Work2, and
object-per-dimension.

They do, but the correct result is not one universal vertical ladder.  It is a
system of three typed spans joined by explicit adapters.

## 1. Scoped curved-metric-witness theorem

On the finite algebraic, analytic, stability, quiver, DVR, and stable-category
models constructed in Works 858–875, the following three spans coexist.

### Curvature span

For an odd operator `A`, the inner differential and curvature object

\[
d=[A,-]_s,\qquad F=A^2
\]

satisfy

\[
\boxed{d^2=\operatorname{ad}_F.}
\tag{57.1}
\]

Twists and idempotent corners transport `F` with nonlinear receipts.

### Weighted-incidence span

For an incidence carrier `B` and declared edge weights `W`, nonlinear
potentials have Hessian

\[
\boxed{H=B^TWB,}
\tag{57.2}
\]

whose minors lead to tree polynomials, Fitting data, and valuation shadows.

### Categorical-witness span

A framed lift, filtered attachment, or exact triangle retains a witness above
its semantic base.  Reduction, total cofiber, mass, and phase energy are
typed observers of that witness.  In particular, exact triangles obey a
factorized phase-energy drop, and paired filtrations obey a two-degree Euler
receipt.

The main conclusion is:

\[
\boxed{
\text{source or witness}
\longrightarrow
\text{residual, cofiber, or energy}
\longrightarrow
\text{factor/metric/scalar observers},}
\tag{57.3}
\]

with every arrow carrying its own hypotheses and information-loss boundary.
The spans meet through proved adapters, not by identifying their semantic
objects.

This is the **scoped curved-metric-witness theorem**.  It is not a definition
of categorical Kähler geometry, a claim that every Theory 56 residual is
inner, or a completed global category of all lineages.

## 2. Curvature objects refine residual operators

The Lozenge matrix model verifies (57.1) on every homogeneous basis element,
and it satisfies the Bianchi law `dF=0`.  The map from curvature objects to
residual operators is strict.  If

\[
A=\begin{pmatrix}0&1\\2&0\end{pmatrix},
\qquad F=A^2=2I,
\]

then `F` is nonzero while `ad_F=0`.  Hence

\[
\boxed{F\;>\;\operatorname{ad}_F=d^2\;>\;\text{scalar residual shadows}.}
\tag{57.4}
\]

Residual flatness therefore cannot be promoted to Lozenge harmonicity without
recovering the curvature object and its central component.

For an odd twist `delta`, the transported differential and curvature are

\[
\widetilde d=d+[\delta,-]_s,
\qquad
\boxed{\widetilde F=F+d\delta+\delta^2.}
\tag{57.5}
\]

Both the linear and quadratic terms are necessary.  Sequential twists compose
only when the second derivative is evaluated in the already-twisted
differential, which supplies the ordered cross term.

The equation `d^2=[F,-]` by itself forces only that `dF` act centrally; it does
not imply `dF=0` in an arbitrary curved graded algebra.  The Lozenge truncation
or a separately declared Bianchi axiom is essential outside the inner matrix
model.

## 3. Fold becomes a curvature-bearing operation

For a degree-zero idempotent `p`, write `r=dp`.  The compressed differential
has curvature

\[
\boxed{F_p=p(F+r^2)p.}
\tag{57.6}
\]

The term `p r^2 p` is the attachment receipt.  In the path algebra of
`0 -> 1 -> 2`, it exactly cancels the ambient curvature after the middle
vertex is removed; naïve restriction `pFp` gives the wrong answer.

This is a concrete strengthening of fold:

\[
\boxed{
\text{folded source}
=\text{restricted source}+\text{lost-attachment receipt}.}
\tag{57.7}
\]

It complements Theory 56's curved homotopy formula.  It does not yet show that
the paper's star, trace, positivity, or Lefschetz structures survive an
arbitrary corner; those require additional self-adjointness and commutation
conditions.

## 4. One incidence Hessian, three semantic charts

For

\[
S(x)=\sum_a f_a((Bx+c)_a)-\theta^Tx,
\]

direct differentiation gives

\[
\boxed{
\nabla S=B^Tf'(Bx+c)-\theta,
\qquad
\operatorname{Hess}S=B^T\operatorname{diag}(f''_a)B.}
\tag{57.8}
\]

Positive edge weights make the quadratic form a sum of squared edge
differences.  Its kernel contains constants, and for positive weights on a
connected graph it consists exactly of constants.  Disconnected carriers add
one zero mode per component; negative weights can make the form indefinite.

Three previously separate constructions are exact charts of (57.8):

1. relative logarithm-deck coordinates in an EML network;
2. the local aligned-phase Hessian of a stability mass measure; and
3. the Hessian of a rank-one quiver potential.

Their common operator is `B^TWB`.  Their semantic inputs remain branch lifts,
phase masses, and quiver variables respectively.  Equal Hessians do not erase
that provenance.

Zero vertex gradient is also weaker than zero edge residual: equal nonzero
tensions can circulate around a cycle.  Finally, a positive real Hessian is
not by itself a Kähler metric; a complex structure, closed `(1,1)` form, and
the appropriate categorical semantics are still missing.

## 5. Metric minors connect factorization and the polynomial complex

For every connected labelled four-vertex graph in the finite census, a
reduced determinant of the weighted Hessian equals its weighted spanning-tree
sum.  On a triangle,

\[
\boxed{
\det H^{(i)}
=w_{01}w_{12}+w_{12}w_{20}+w_{20}w_{01}.}
\tag{57.9}
\]

The right side is a native three-monomial object for the original polynomial
complex.  This gives the poly lineage an exact representation role and gives
factorization a geometric source.  The polynomial does not recover the
deleted vertex, edge orientation, metric provenance, or categorical chart.

The observer hierarchy is strict:

\[
\boxed{
H
>\text{all determinantal/Fitting levels}
>\det H
>\text{valuation and reduced-support shadows}.}
\tag{57.10}
\]

The diagonal DVR matrices with profiles `(1,3)` and `(2,2)` have equal top
determinant valuation but different lower Fitting data.  Ideals can likewise
share a Gauss valuation while having different support, or share reduced
support while having different thickness.  Factorization diagnoses
degeneration; it does not reconstruct the source matrix or module.

## 6. Mass supplies phase energy and a guarded attachment observer

For a positive finite phase measure satisfying

\[
m=\int d\mu,
\qquad
Z=\int e^{\pi i\phi}\,d\mu(\phi),
\]

define

\[
\boxed{E_{\rm ph}=m^2-|Z|^2.}
\tag{57.11}
\]

It has the exact pairwise form

\[
E_{\rm ph}
=\iint(1-\cos\pi(\phi-\psi))\,d\mu(\phi)d\mu(\psi),
\tag{57.12}
\]

and its local Hessian near aligned phases is a weighted complete-graph
Laplacian.  This is a derived observer, not the source paper's proposed flow
energy.

The observer is lossy.  It sees phases modulo two, and `(m,Z,E_ph)` does not
determine the measure.  Thus zero energy implies literal one-phase support
only in a guarded unwrapped phase window.

The imported exact-triangle mass theorem supplies a different signal.  In
the guarded nonsplit `A_2` extension,

\[
m(P_1)=\sqrt2<m(S_2)+m(S_1)=2.
\tag{57.13}
\]

Reversing phases, splitting the extension, or aligning phases restores
equality.  Kronecker extension directions with equal masses show that the
deficit detects attachment without classifying it.

## 7. Exact triangles acquire a phase-energy law

Work 875 independently reconstructed the campaign's strongest new adapter.
For an exact triangle

\[
A\longrightarrow B\longrightarrow C\longrightarrow A[1]
\]

in one stability condition, put

\[
M=m(A)+m(C),\qquad b=m(B),\qquad z=|Z(B)|,
\qquad \tau=M-b.
\]

The boundary and middle BPS deficits satisfy

\[
\boxed{M-z=\tau+(b-z),}
\tag{57.14}
\]

and their phase energies satisfy

\[
\boxed{
E_{\partial}-E_B
=(M^2-z^2)-(b^2-z^2)
=\tau(M+b).}
\tag{57.15}
\]

Consequently the HN mass triangle inequality becomes phase-energy
monotonicity.  Strict mass loss gives strict energy loss.  If `B` is
semistable, `b=z`, and the boundary BPS deficit equals the triangle deficit.

This is more than the universal difference-of-squares identity because the
typed triangle supplies meanings for the two factors.  It remains a scoped
corollary of the imported mass theorem, not a general metric-flow theorem.

## 8. The DVR witness family realizes the energy law

For `R=k[[t]]`, `K=k((t))`, localization

\[
L:\operatorname{Perf}(R)\longrightarrow\operatorname{Perf}(K)
\]

has a literal isomorphism-groupoid 2-fibre above `K`.  The framed lifts

\[
W_{n,q}=t^nR\oplus k^q
\]

all have the same localized object, while derived reduction gives

\[
W_{n,q}\otimes_R^L k\simeq(q+1)k\oplus qk[1].
\tag{57.16}
\]

Hence

\[
\boxed{m_q=2q+1,\qquad E_{\rm ph}=4q(q+1).}
\tag{57.17}
\]

This mass measure is literally the boundary measure of the projection
triangle

\[
k^{q+1}\longrightarrow k\longrightarrow k^q[1]
\longrightarrow k^{q+1}[1].
\tag{57.18}
\]

Its triangle deficit is `2q`, and (57.15) reads

\[
4q(q+1)=(2q)(2q+2).
\tag{57.19}
\]

Thus a categorical lift, its reduction mass, a guarded attachment, phase
energy, and factorization meet in one explicit family.  The scalar observer
still forgets `n`, the framed lift, and the extension direction.

The local 2-fibre is not yet a Grothendieck fibration.  A base map may lift
only after changing the target lattice, and the fixture supplies no canonical
cartesian choice.

## 9. Paired filtrations are nested relative folds

For heart subobjects `A,B` of `E`, let

\[
T=\operatorname{cofib}(A\oplus B\to E).
\]

Then

\[
\boxed{
H^{-1}(T)=A\cap B,
\qquad
H^0(T)=E/(A+B).}
\tag{57.20}
\]

The two fold orders agree:

\[
T\simeq\operatorname{cofib}(A\to E/B)
\simeq\operatorname{cofib}(B\to E/A),
\tag{57.21}
\]

and the bicartesian quotient pair retains the inverse presentation of `E`.

The independently reconstructed decategorified receipt is

\[
\boxed{
[T]=[E]-[A]-[B],
\qquad
\dim H^{-1}(T)-\dim H^0(T)
=\dim A+\dim B-\dim E.}
\tag{57.22}
\]

The first identity needs a stable/exact carrier; the second needs a finite
additive rank.  For derived inputs with more cohomological degrees, only the
full alternating Euler sum survives.

Equation (57.22) is an exact observer of the nested fold, not an attachment
classifier.  Quotient maps, connecting classes, cross-ratios, and
bicartesian coherence can vary while the Euler receipt stays fixed.

## 10. Object-per-dimension is relative twice over

Theory 56 assigned each rank-`k` attachment its own residual relative to the
rank below.  Paired filtrations add a second earned pattern:

\[
\boxed{
\text{degree }-1=\text{overlap or lost relation},
\qquad
\text{degree }0=\text{surviving quotient}.}
\tag{57.23}
\]

The bicartesian square or connecting map is a coherence witness, not another
absolute homology dimension.  The same construction can be attached in
different ambient dimensions.  This strengthens object-per-dimension as a
relative attachment grammar while rejecting a universal ontology tied to
absolute geometric dimension.

## 11. Towers retain virtual loss without becoming chain complexes

The `t`-adic approximants

\[
J_n=R/(t^{n+1})
\tag{57.24}
\]

form a symbolic nested-fold family.  Their Fitting ideals have the same
reduced support and strictly increasing thickness; localization kills every
stage.  A finite stage cannot reconstruct the completion.

The witness sequence `W_4 -> ... -> W_0` keeps the localized object fixed
while lowering mass and phase energy, terminating at the one-phase
representative.  This is a finite optimization model, not a proof of a
general minimizing flow.

The transition composites in the `J_n` tower are nonzero.  It is therefore
not a Theory 56 square-zero chain.  Nor has this campaign constructed the
adjunction and Barr–Beck hypotheses needed by the paper's comonadic
stability-transport theorem.  It is not yet an application of that theorem;
its current status is a scoped model and analogy.

## 12. EML gains a typed differential and gauge interface

For the uniform EML cell

\[
E(x,y)=e^x-\operatorname{Log}y,
\]

the first-jet lift is

\[
\boxed{
E^{(1)}((x,\dot x),(y,\dot y))
=\left(E(x,y),e^x\dot x-\frac{\dot y}{y}\right).}
\tag{57.25}
\]

Composed EML gates form a Jacobian quiver.  A hidden-coordinate rescaling
preserves the total Jacobian only under contragredient scaling of adjacent
maps, and only when the scale is a unit or an explicitly invertible field
scalar.  The blinded search's weaker “nonzero divisor” guard was caught and
repaired during clean-room review.

Logarithm sheets can share a derivative while carrying different deck lifts;
first jets can agree while second jets differ.  The correct local packet is

\[
\boxed{
(\text{germ},\text{domain},\text{deck lift},
\text{jet},\text{copy incidence}).}
\tag{57.26}
\]

This gives EML a real calculus and systems-of-equations interface without
identifying scalar `exp/log` with operator functional calculus or claiming a
categorical Kähler metric.

## 13. ETP, Work2, and the topological line receive typed routes

Three based additive phase differences satisfy

\[
r_{01}+r_{12}+r_{20}=0.
\tag{57.27}
\]

Because every pivot coefficient is a unit, a declared realized relation can
delete any one coordinate by the existing ETP syzygy rule.  This is an exact
local use of ETP.  It does not reinterpret the native one-operation magma as
a ring.

The paired-filtration bicartesian square is also a candidate Work2 comparison
cell: its two staged folds have a coherent common output.  It becomes a
native Work2 cell only after histories, boundaries, and the filler are
supplied.  Stable-category coherence does not manufacture cellular rewrite
topology.

Thus the Work2 and ETP lineages gain new sources of proof cells while their
realization rules remain stricter than numerical closure.

## 14. Harmonicity and reflection remain hypothesis-typed

Five roles called “harmonic” are kept separate:

1. King moment-map balance;
2. non-Archimedean associated-graded harmonicity;
3. harmonicity in the non-expansive subcategory;
4. vanishing Lozenge curvature; and
5. one-phase support in the categorical program.

The paper's general non-Archimedean result proves, under its stated
spherically complete hypotheses,

\[
\text{polystable}\Longrightarrow\text{harmonic}
\Longrightarrow\text{semistable},
\tag{57.28}
\]

while the non-expansive subcategory has its own equivalence.  Neither can be
substituted for the other.  King/Kempf–Ness, ramp plurisubharmonicity,
vertex-category properties, and the paper's further metric theorems remain
external proved inputs rather than results re-proved by the finite fixtures.

Guarded BGP reflection is now a relation-grammar production.  It transports
dimension and weight data at a source or sink with positive reflected weight
and nonnegative reflected dimension.  The resulting Kähler-quotient
isomorphism and, under acyclicity, `C*`-Morita equivalence are distinct
external theorem outputs—not literal equality or algebra isomorphism.

Horn/honeycomb nonemptiness is retained as a proved external feasibility
theorem, with a finite rank-two census separating trace conservation from all
Horn inequalities.  The harmonic-path/paired-filtration bijection remains
Conjecture 7.10.  Horn feasibility does not prove that path's existence or
uniqueness.

## 15. Reflection produced mathematics and repaired a guard

The anonymous corpus contained 46 rows across seven semantic families.  A
blinded grammar generated eleven review requests without seeing the attack
deck and without promoting any candidate.  Clean-room reconstruction then
rebuilt every request from primary definitions and tested all eighteen
withheld attacks.

Two relations survived as promotions:

1. the exact-triangle phase-energy adapter (57.14)–(57.15), including its
   literal `W_q` projection family; and
2. the total-cofiber `K_0`/Euler receipt (57.22).

The search also exposed the invalid nonzero-divisor gauge premise.  Repairing
it to a unit is a success of reflection: the heuristic did not become a
source of truth; it made a proof obligation visible.

The bare factorization `u^2-v^2=(u-v)(u+v)` was not promoted as a new
invariant.  Its promotion became meaningful only after reconstruction found
the exact triangle and categorical witness behind the factors.

One legacy atlas archive serialized eight prose loss fields as character
arrays.  Its mathematical records and counts are unchanged, and the issue is
recorded rather than triggering a cascade through dependent discovery
archives.

## 16. Formal spine

[env-lean/EnvLean/CurvedMetricWitnessGeometry.lean](env-lean/EnvLean/CurvedMetricWitnessGeometry.lean)
contains thirty machine-checked theorems.  The principal payloads are:

- strict loss of a nonzero central curvature object under `F -> ad_F`;
- nonlinear twist algebra and the compression-receipt expansion;
- scalar phase-energy identities underlying the exact-triangle adapter;
- positivity and constant modes for incidence energies;
- a generic `B^TWB` kernel theorem;
- a unit-typed contragredient gauge law;
- the two-degree Euler arithmetic derived from two rank balances; and
- typed distinctions among harmonic regimes, receipt roles, and witnesses.

Several declarations are deliberately algebraic shadows.  In particular,
Lean does not claim Lozenge derivation hypotheses for the corner formula,
stable-category `K_0` additivity for the Euler arithmetic, Matrix–Tree or
Fitting theory, analytic branch continuation, stability theorems, or a global
categorical fibration.  Those meanings enter only through the separately
checked adapters and external hypotheses.

## 17. What is now easier

The unified framework turns several previously disconnected questions into
short typed workflows.

### Is residual flatness enough?

Check whether the residual has a curvature-object lift and retain the center
of `F`.  Equation (57.4) immediately diagnoses the missing information.

### What does a fold lose?

In a curved corner compute `(dp)^2`; in paired filtrations compute overlap and
quotient; in a witness tower retain valuation thickness.  The receipt species
depends on the fold, but the “restriction plus attachment receipt” grammar is
common.

### When do several metrics have the same geometry?

Factor through the incidence packet `(B,W)`.  Equality of `B^TWB` proves a
common quadratic form, while provenance fields prevent an EML branch, a mass
phase, and a quiver potential from being identified.

### Can a scalar deficit see an attachment?

Use (57.14)–(57.15).  The mass deficit controls the energy drop, but extension
classes remain in the witness fibre.

### Can a metric determinant be compiled by the poly complex?

Use (57.9), then retain the metric-to-polynomial adapter.  Lower Fitting data
and support thickness tell exactly what the determinant forgot.

### Is an EML Jacobian equality branch-safe?

No.  Require the packet (57.26), and type internal rescaling by a unit.

### Does an Euler equality reconstruct a fold?

No.  It is the additive shadow of a bicartesian witness; maps and connecting
classes must remain attached.

These answers are easier not merely because the calculations are short, but
because the framework identifies the correct source, observer, guard, and
lost fibre for each calculation.

## 18. Consequence for the global relation complex

Theory 57 strengthens the global picture in five directions.

First, **curvature has a source object**.  Theory 56's residual can be the
adjoint shadow of a richer `F`, and central curvature explains false flatness.

Second, **fold has typed receipts in several categories**.  `(dp)^2`,
cofiber cohomology, Euler index, and valuation thickness are not the same
object, but each records attachment information lost by a quotient.

Third, **metric and factorization are complementary observers**.  The
Hessian measures stiffness; its minors and Fitting strata measure
degeneration.  The polynomial complex can represent the resulting formulas
without replacing their source geometry.

Fourth, **categorical metrics become a witness fibre rather than a scalar**.
The DVR model supplies a literal local 2-fibre and an optimization path while
making the missing cartesian transport explicit.

Fifth, **reflection is now self-catalytic but subordinate to proof**.  Its
typed grammar can use newly discovered adapters to propose further relations,
while clean-room reconstruction, external theorem status, and retained loss
fibres decide admission.

The global relation complex is therefore not a pile of analogous diagrams.
It is becoming an atlas of typed spans whose overlaps are exact theorems and
whose non-overlaps are recorded as fibres, guards, or open realization
problems.

## 19. Frozen conclusions and open frontier

Frozen within their declared scopes:

- the Lozenge curvature-object lift and strict central loss;
- nonlinear twist transport and the idempotent curvature receipt;
- phase energy and its local Laplacian Hessian;
- guarded exact-triangle mass strictness;
- nonlinear quiver incidence Hessians and their positivity controls;
- Matrix–Tree polynomial observers and strict Fitting/tropical losses;
- five separate harmonic regimes;
- guarded BGP grammar records;
- paired-filtration total cofibres and relative object roles;
- the local DVR witness 2-fibre and its derived reduction family;
- the scoped `t`-adic nested-fold model;
- EML first jets, unit gauge covariance, and branch controls;
- the ETP, poly, factor, and conditional Work2 routes in the atlas;
- the exact-triangle phase-energy adapter;
- the total-cofiber Euler receipt; and
- the thirty-theorem formal algebraic spine.

Open:

1. characterize which Theory 56 residuals admit natural Lozenge curvature
   objects rather than only adjoint operators;
2. transport star, trace, positivity, and Lefschetz data through general
   folds and corners;
3. turn the source paper's programmatic categorical-Kähler desiderata into a
   complete definition with proved existence and functoriality;
4. globalize the local witness 2-fibre to a cartesian or Grothendieck
   fibration;
5. connect the `t`-adic model to an explicit adjunction satisfying the
   comonadic/Barr–Beck hypotheses;
6. prove or refute the proposed mass-flow monotonicity of Question 5.18;
7. determine whether spherical completeness can be removed in Question
   6.24;
8. resolve the harmonic-path/paired-filtration Conjecture 7.10;
9. resolve the approximate special-Lagrangian Conjecture 3.4;
10. resolve quiver `C*` presentation-independence Conjecture 5.8;
11. extend EML transport to higher jets, nonlinear branch sheaves, and
    categorical/operator-valued semantics;
12. construct native Work2 realizations for the bicartesian and spectral
    comparison cells;
13. globalize metric/Fitting support beyond finite rank-one charts and across
    zero-divisor strata; and
14. establish sound convergence or completeness bounds for the reflective
    grammar and homological sieve on external subjects.

The campaign freezes a strong intersection theorem while leaving the larger
ontology available for discovery.

> **Freeze evidence, not ontology.**
