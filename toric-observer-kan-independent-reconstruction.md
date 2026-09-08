# Score-free reconstruction of the Toric Observer--Kan search

Status: independently reconstructed at Work 2145.

The reviewer received the twenty frozen query identifiers and the set of
retained route nodes, but not their visibility scores or ordering.  A new
standard-library implementation rebuilt the finite group, category, cone,
monomial, Taylor-complex, covariance, and p-adic linear laboratories without
importing any campaign helper.  Only after those checks were fixed was the
public synthesis compared.

## 1. Adjudication of all twenty queries

| query | score-free disposition | surviving boundary |
|---|---|---|
| TOK01 | split observer fibrations reconstruct by Grothendieck totalization | fibres without transport do not reconstruct a nonsplit functor |
| TOK02 | composite isotropy reaches the outer kernel iff it is contained in the lifted image | nonliftable symmetry remains residual |
| TOK03 | finite-set and groupoid zero criteria remain separately typed | coarse singleton does not kill isotropy |
| TOK04 | toric localization intersections give guarded Beck--Chevalley squares | commuting nonpullbacks remain invalid |
| TOK05 | fan gluing is an open-descent colimit, not bare pointwise Kan data | rings without overlap cocycles do not glue |
| TOK06 | a fixed cone-assignment lift fibre is an integer polyhedral feasibility set | it may be empty; isomorphism conditions add determinant constraints |
| TOK07 | orbit/stabilizer dual ranks need lattice-index residuals | equal orbit counts do not imply smoothness |
| TOK08 | quotient lattice groups and literal stack inertia are different types | equality requires an explicit stacky presentation |
| TOK09 | the graded Cox/irrelevant/group-action quotient packet reconstructs the named examples | the plain ring is nonconservative |
| TOK10 | a star-subdivision comma fibre is the orbit poset of the exceptional toric divisor | general subdivision/blowup identification stays guarded |
| TOK11 | native path lifting is connectivity in the induced native subgroupoid | ambient Markov connectivity alone is insufficient |
| TOK12 | the Taylor complex gives an ETP adapter for arbitrary finite SR monomial ideals | it is generally nonminimal; geometric meaning needs guards |
| TOK13 | a finite GKZ fold obeys the law of total covariance | the within-fibre metric residual need not vanish |
| TOK14 | R03 groupoid descent is valid; scalar descent iff deck-kernel invariant | zeros and global branch loci remain open |
| TOK15 | R11 monomial folds linearize; additive folds fail the domain test | inverse-limit and full-torus coordinates retain guards |
| TOK16 | free/native Work2 fillers are separated by the source-lift criterion | all fourteen source-native lifts remain open |
| TOK17 | BGP outside-arrow orientation selects left versus right zero Kan extension | only the finite path example is certified |
| TOK18 | unconditional ambient BGP reflection is rejected | reflect the ambient quiver or remove the outgoing incidence |
| TOK19 | logarithmic EML Bell jets are metric-free and deck-invariant in positive order | singular boundary and character-free intrinsicity remain open |
| TOK20 | one exponent matrix controls toric index, complex isogeny, p-adic log response, and scalar boundary ramification | general boundary ramification is not reduced to determinant alone |

Eleven rows confirm or strengthen construction-phase clauses, five are new
cross-lineage promotions (`TOK06,10,12,13,20`), and four are sharp typed
nonpromotions (`TOK05,08,16,18`).

## 2. New theorem: toric-morphism lift fibres are polyhedral

Fix source and target rational fans and, for every source cone `sigma`, a
target cone `a(sigma)`.  An integral linear map `A in Hom(N1,N2)` realizes
that assignment exactly when

\[
 \langle m,A v\rangle\geq0                                      \tag{2145.1}
\]

for every source ray generator `v` of `sigma` and every generator `m` of the
dual cone `a(sigma)^vee`.  These are finitely many homogeneous integral
linear inequalities.  Hence the lift fibre is the lattice-point set of a
rational polyhedral cone (or a finite union when target-cone choices are not
fixed).  Additional prescribed ray images give linear equations.

This explains both earlier controls: positive integers form the `A1` lift
ray, while the incompatible `P2` relation cuts out the empty fibre.  Requiring
a lattice isomorphism adds `det=+-1`, which is arithmetic rather than convex
and must remain a separate filter.

## 3. New theorem: the exceptional divisor is a subdivision-comma fibre

For the `A2` star subdivision, map each refined cone to the smallest coarse
cone containing it.  Over the old maximal cone the strict fibre is

\[
 \rho_v\preceq\langle e_1,v\rangle,
 \qquad
 \rho_v\preceq\langle v,e_2\rangle.                              \tag{2145.2}
\]

After quotienting the star by the new ray, these are the zero cone and two
rays of the fan of `P1`.  Thus the fibre poset is exactly the orbit--cone
poset of the exceptional divisor.  Its nerve is a contractible `V`, even
though the geometric fibre has nontrivial `H^2(P1)`.  This is a decisive
lesson for the homological sieve: comma-nerve homology and coefficiented
geometric fibre cohomology are distinct observers.

The same star/quotient construction identifies the fan of the exceptional
divisor for guarded toric blowups along invariant strata.  Work 2145 promotes
that adapter, not an arbitrary-subdivision blowup theorem.

## 4. New theorem: SR relations have a general Taylor--ETP carrier

For ordered monomial generators `m_1,...,m_r` of a Stanley--Reisner ideal,
give every nonempty subset `I` a basis cell labelled by `lcm(m_i:i in I)` and
boundary

\[
 d e_I=\sum_{j\in I}(-1)^{\operatorname{pos}(j,I)}
 \frac{\operatorname{lcm}(I)}{\operatorname{lcm}(I\setminus j)}
 e_{I\setminus j}.                                                \tag{2145.3}
\]

Paired removals cancel, so `d^2=0`.  The independent executable verifies all
31 cells of the five-generator associahedral-cycle SR ideal, including its
overlapping nonfaces.  This unfreezes the prior disjoint-block restriction:
ETP can ingest arbitrary finite SR relation systems via the Taylor complex.
The price is nonminimality; Hochster homology and algebraic minimization
remain pruning tools, not reasons to delete Taylor proof paths.

## 5. New theorem: folds split the GKZ metric by total covariance

For a finite weighted feature `g` and a fold variable `Q`,

\[
 \operatorname{Cov}(g)=
 \operatorname{Cov}(\mathbb E[g\mid Q])+
 \mathbb E[\operatorname{Cov}(g\mid Q)].                          \tag{2145.4}
\]

This is proved by writing `g-Eg=(g-E[g|Q])+(E[g|Q]-Eg)`; the cross terms
vanish fibrewise.  Since GKZ Hessians are feature covariances, the first term
is the metric visible after folding and the second is the exact positive
semidefinite metric residual lost inside fibres.  The pentagon partition has
nonzero terms on both sides and satisfies (2145.4) entry by entry over the
rationals.

This finally gives metric-preserving folds a general correction law when
exact isometry fails.

## 6. New theorem: monomial response--index packet

For a full-rank square integer exponent matrix `A`, the monomial torus map
has logarithmic differential `A`.  Smith normal form gives

\[
 |\ker(f_A:(\mathbb C^*)^n\to(\mathbb C^*)^n)|
 =|\operatorname{coker}(A:\mathbb Z^n\to\mathbb Z^n)|
 =|\det A|.                                                       \tag{2145.5}
\]

On p-adic principal logarithms it is again `A`; it is an analytic
automorphism exactly when `det A` is a p-adic unit, while the response
cokernel has index `p^{v_p(det A)}`.  For
`A=((2,1),(0,3))`, the independent finite charts have indices three mod
`3^4`, one mod `5^3`, and two on the safe mod-`2^6` chart, matching the
determinant valuations.

For the scalar toric extension `x -> x^d` on `A1`, the dense-torus map has
kernel `mu_d`, while its boundary ramification divisor is `(d-1){0}` in
characteristic zero.  Thus lattice index, observer isotropy, complex deck
factorization, p-adic response, and intrinsic ramification are governed by
one exponent carrier—but are different functions of it.

## 7. Review boundary

No score or ranking was consulted.  The Taylor adapter retains every proof
cell even when nonminimal; total covariance retains both metric summands;
and every rejected broad claim stays in the relation complex.  None of the
five new theorems promotes arbitrary derived Kan extension, stacky
equivalence, global analytic descent, general toric ramification, or native
Work2 fillers.

> **Freeze evidence, not ontology.**  Independent reconstruction converted
> heuristic intersections into five scoped theorems and four sharper
> boundaries without pruning alternate routes.

