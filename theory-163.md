# Theory 163 -- Multiplicity, moments, and adaptive spectral descent

Status: **completed successor campaign, Works 9141--9260**.

Theory 163 asks what must be retained when a rich mathematical carrier is
compressed to rank, multiplicity, measure, spectrum, or a search fingerprint.
Its answer is not one universal invariant.  It is a typed comparison packet

\[
(K,N,P(N),q,R,\Gamma,\mu,g,\beta,\mathcal O,\mathsf A),
\]

where (K) is the carrier, (N) a chart-relative grading, (q) a fold or
quotient, (R) its residual, (Gamma) symmetry data, (mu) a measure with
external grade, (g) a metric, (eta) a branch/address, (mathcal O) a
typed observer tower, and (mathsf A) the authority class.

## 1. Polynomial calculus on relative rank

For a finite declared chart

\[
X=\bigoplus_{\rho\in S}X_\rho,
\qquad N_i|_{X_\rho}=\rho_i\operatorname{id},
\]

every polynomial (P(N_1,\ldots,N_m)) acts diagonally.  If an incidence map
has homogeneous shift (alpha), then

\[
[P(N),d]|_{X_\rho}
=\bigl(P(\rho+\alpha)-P(\rho)\bigr)d.
\]

In the binomial basis, finite differences lower the binomial index and the
coproduct is Vandermonde's identity.  A grading-exact fold intertwines every
polynomial.  A rank-losing fold with one-step defect

\[
R=N_Yq-qN_X
\]

has the exact power defect

\[
N_Y^kq-qN_X^k
=\sum_{j=0}^{k-1}N_Y^{k-1-j}RN_X^j.
\]

Rational Lagrange polynomials project to individual separated rank strata.
Their denominators and modular eigenvalue collisions are part of the result,
not implementation noise.  Equal polynomial moments do not recover labelled
incidence.

The P3 exterior client satisfies the unshifted wedge degree law and the
translated Schouten law.  The ETP client has

\[
\binom N2\ne0\text{ first at pair response},
\qquad
\binom N3\ne0\text{ first at triple response}.
\]

These are degree statements; they do not assert that every operation is
nonzero or that every rank skip has an admissible witness.

## 2. A nonsquarefree occurrence--Möbius complex

Let (e=(e_1,\ldots,e_s)) be an addressed prime-exponent chart and let
(O_e=\coprod_iO_i), (|O_i|=e_i).  Counting occurrences defines

\[
\pi:\mathcal B(O_e)^\circ\longrightarrow
D_e^\circ=\left(\prod_i[0,e_i]\right)\setminus\{0,e\}.
\]

This is the orbit map for (G_e=\prod_i\mathfrak S(O_i)), and

\[
|\pi^{-1}(a)|=\prod_i\binom{e_i}{a_i}.
\]

It sends strict flags to strict flags, is surjective on simplex bases, and is
a map of augmented chain complexes.

The signed sum (z_{O_e}) of maximal occurrence flags is a primitive
integral cycle.  If (e) is squarefree, (pi_*z_{O_e}) is the divisor
orientation from Theory 162.  If some (e_i\ge2), an equal-colour
transposition pairs opposite coefficients with the same image, so

\[
\pi_*z_{O_e}=0,
\qquad
0\ne[z_{O_e}]\in\ker\pi_*.
\]

The surviving line transforms by the restricted determinant character.
Over (mathbf F_2) the sign explanation degenerates, while direct paired
cancellation still proves the pushforward zero.  This coefficient distinction
is retained.

Exponent states, divisor orders, and cyclic-subgroup orders are chain-
isomorphic.  A repeated exponent coordinate gives an ascending closure of the
proper exponent grid, proving the target contractible without contracting the
source occurrence sphere.  Multiplicity can be relifted by several typed
receivers:

- prime-addressed Fitting lengths recover (e_i);
- the divided-power coefficient in
  (gamma_a\gamma_{e-a}) is (prod_i\binom{e_i}{a_i});
- the occurrence fibre itself retains the labelled choices; and
- the weighted orbit operator retains prime-colour addresses.

On the full exponent chart,

\[
U_i|a\rangle=(e_i-a_i)|a+\epsilon_i\rangle,
\quad
D_i|a\rangle=a_i|a-\epsilon_i\rangle,
\quad
[D_i,U_i]=e_iI-2N_i.
\]

The quotient is equitable and self-adjoint in the binomial fibre measure.
All 62 ordered exponent patterns with (2\le\Omega\le6) passed the exact
census.  The integers (12) and (18) give the principal hostile pair:
they have the same scalar Möbius value and coordinate-conjugate unweighted
adjacency and Laplacian traces, but prime-addressed Fitting packets and
prime-weighted traces distinguish them.

## 3. Chow--Wasserstein normalization as a geometric client

The source reconstruction pins both versions of arXiv:2609.15965.  Version 2
adds the degree-two endpoint through a symmetric-root convolution estimate;
the project independently checks its finite algebraic shadow but does not
claim an independent proof of the global analytic dependencies.

For a finite effective zero-cycle (C=\sum_xa_x[x]) of degree (D),

\[
\mu_C=\sum_x\frac{a_x}{D}\delta_x.
\]

The pair ((D,\mu_C)) reconstructs all multiplicities.  Addition is the
degree-weighted convex mixture.  Without (D), however,
(mu_{kC}=\mu_C); normalized moments cannot recover absolute multiplicity.
The source Chow factorization keeps the exponents in

\[
R_C=\prod_iR_{C_i}^{a_i},
\]

while the curvature normalization records weights (a_i/(D(m+1))).

Resolution addresses may collapse only with the source's connected-fibre and
weak-gradient descent witness.  Distinct normalization branches remain split.
For the guarded irreducible nodal plane-quartic fixture, (delta=2) gives one
pair address and (delta=3) gives three.  All measure-only moments collide
between the three branches.  This is a useful Work2 hostile control and a
branch-aware Kähler/Hodge client, not a Work2 equivalence or a Hodge theorem.

## 4. Adaptive operator search

The new `OperatorChart` is a disposable finite view with separately typed:

- structural incidence;
- verified signed boundaries;
- hypothetical boundary sidecars;
- address, weight, grading, and isotype decorations; and
- residual observer/kernel/zero semantics.

Its observer registry escalates through structural, polynomial-rank, Hodge,
weighted, isotypic, and grading-moment diagnostics.  Cache keys include chart
digest, observer version, and operator channel.  Hypothetical operators are
quarantined and never enter the verified overlay.

The adaptive controller surrounds, rather than replaces, V3.  It recomputes
the current chart after each visible refinement, escalates only while
collisions persist, delays every new observation by a round, and hands grammar
candidates to an external checker.  On the frozen synthetic occurrence
interface:

| Mode | Mask recovered | Review candidates | Promotions |
|---|---:|---:|---:|
| V3 | 0/1 | 0 | 0 |
| static structural + Hodge | 0/1 | 0 | 0 |
| active recomputation | 1/1 | 0 | 0 |
| full adaptive feedback | 1/1 | 1 | 0 |

The ablation isolates active recomputation as the recovery mechanism and
delayed feedback as candidate generation.  The fixture is an interface test,
not evidence about arithmetic prevalence.  A separate current-root V3 smoke
test remains zero-copy.

## 5. Cross-lineage consequence

The campaign's common theorem is loss-labelled rather than identificatory:

\[
\boxed{
\text{rich carrier}
\xrightarrow{\text{typed quotient}}
\text{shadow}
+
\text{residual sufficient for the declared relift}.}
\]

Rank finite differences, occurrence fibres, determinant isotropy, Fitting
lengths, divided powers, cycle degree, normalized metric, branch addresses,
and adaptive observers are distinct realizations of this pattern.  Their
shared interface explains why they compose; their type guards explain why
they cannot be collapsed into one number.

## 6. Assurance and open boundary

The finite claims are independently reconstructed by 8,806 standard-library
checks.  A warning-free Lean shadow contains 65 elementary theorems, including
17 named scope stops.  Twenty-three hostile controls pass.  The prospective
mask is digest-frozen, all hypothetical operators remain quarantined, and all
search modes report zero automatic promotions.

Still open are:

1. the full irreducible decomposition of (ker\pi_*);
2. a universal property for the rich multiplicity packet;
3. native occurrence and Chow clients for adaptive search;
4. verified signed boundaries over broader atlas patches;
5. sparse large-chart spectral computation;
6. Čech gluing of local polynomial-rank charts;
7. object-level (P(N)) under chain-map or curved hypotheses;
8. classic Hodge cycle construction and global comparison;
9. categorical Kähler Conjecture 5.8;
10. higher-rank discrete-Lie rigidity;
11. global Langlands reciprocity;
12. a solid/condensed perfectoid comparison; and
13. analytic cancellation sufficient for prime asymptotics.

No global benchmark is claimed solved.

> **Freeze evidence, not ontology.**
