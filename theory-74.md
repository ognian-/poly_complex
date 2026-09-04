# Theory 74 — Grove–Plücker information geometry and all-rank folds

Status: promoted scoped theory. Date: 2026-09-05.

## 1. Grove ensembles have an intrinsic information geometry

Let a finite support (A\subset\mathbb Z^E) carry positive weights and write

\[
 \psi(\theta)=\log\sum_{a\in A}w_a e^{\langle a,\theta\rangle}.
\tag{74.1}
\]

For spanning trees, boundary-rooted forests, and pair-marked groves, (a)
is the edge-incidence vector. Log-partition differentiation gives

\[
 g_{ij}=\partial_i\partial_j\psi=\kappa_{ij},
 \qquad
 \Gamma_{ijk}=\tfrac12\kappa_{ijk}.
\tag{74.2}
\]

On the quotient by the exact affine-support gauge, the Levi–Civita curvature
is

\[
 \boxed{
 R_{ijkl}=\frac14g^{pq}
 (\kappa_{ilp}\kappa_{jkq}-\kappa_{ikp}\kappa_{jlq}).}
\tag{74.3}
\]

Fourth derivatives cancel from this Hessian-metric formula. Curvature can
have either sign and can vanish for a nontrivial exchange family. Its rank
is not the number of parameters: exactly

\[
 \ker g=\{v:\langle v,a\rangle\text{ is constant on }A\},
 \qquad
 \operatorname{rank}g=\dim\operatorname{aff}(A).
\tag{74.4}
\]

All higher cumulants kill those gauge directions. Cartesian products and
graphic one-sums split the metric, connection, and curvature into blocks.
Support loss is a genuine stratification where rank can jump.

## 2. Relative response information is signed

For a nonzero pair channel

\[
 q^B_{ij}=-\Lambda_B(i,j)=\frac{\Psi_{ij\mid B}}{\Phi_B},
\tag{74.5}
\]

its Hessian is the difference of the marked-grove and rooted-forest Fisher
metrics. It can be indefinite. Theory 74 therefore keeps three distinct
objects:

- the positive Fisher geometry of each native ensemble;
- the signed relative Hessian of a ratio; and
- the response tensor obtained after Schur folding.

They are linked by exact adapters but are not one metric ontology.

## 3. Oriented minors lift Plücker geometry to groves

Every ordered response minor has a signed forest numerator divided by a
power of \(\Phi_B\). The sign is determined by the row order, column order,
and boundary pairing. Desnanot–Jacobi and Plücker relations therefore lift
coefficientwise to signed grove identities.

This produces a genuine exchange geometry, but positivity is extra. In a
circular-planar chart, noncrossing boundary partitions give a
subtraction-free sector and the (\operatorname{Gr}(2,5)) exchange pattern
has its (A_2) associahedral pentagon. Crossing partitions and arbitrary
oriented minors do not inherit that positivity automatically.

Under a nonlinear cluster coordinate change, (g) and (R) transform as
tensors, while the connection acquires its second-coordinate-jet term. A
coordinate Hessian without that acceleration term is not an invariant.

## 4. Exchange and curvature are compatible, not identical

A positive Plücker exchange

\[
 Z=A+B
\tag{74.6}
\]

is a finite information mixture. Its covariance and third cumulant obey the
laws of total covariance and total cumulance. This supplies a typed higher
cell with two observers:

\[
 \text{exchange branches}
 \quad\longleftrightarrow\quad
 \text{mixture information}.
\]

The observers are compatible, but neither determines the other. The
campaign's smallest positive exchange model factors as a product of two
one-dimensional families and is intrinsically flat. Thus “Plücker exchange
implies curvature” is a proved no-go, not an unfinished theorem.

## 5. One-port folding is a grove exchange

For (B=C\setminus\{s\}), forest partitioning gives

\[
 \Phi_B=\sum_{k\in B}\Psi_{sk\mid C},
\tag{74.7}
\]

and Schur/star–mesh elimination gives

\[
 \boxed{
 \Psi_{ij\mid B}\Phi_C
 =\Psi_{ij\mid C}\Phi_B
  +\Psi_{is\mid C}\Psi_{sj\mid C}.}
\tag{74.8}
\]

This is simultaneously an observer fold, a positive grove–Plücker exchange,
a star–mesh law, and an information mixture. Pair-channel Čech assembly
must occur before the seam fold; otherwise the through-seam branch is lost.

## 6. Boundary forest-of-groves rank-skip theorem

The main new theorem removes the one-port restriction. Let (G=(V,E)) be
any finite undirected loopless multigraph, let

\[
 \varnothing\ne B\subsetneq C\subseteq V,
 \qquad r=|C\setminus B|,
\]

and put weight \(W_{uv}=\Psi_{uv\mid C}\) on every edge of the complete graph
on (C). Let \(\mathcal F_B(C)\) be the forests of this complete graph with
exactly one (B)-root in every component. Then

\[
 \boxed{
 \Phi_B\Phi_C^{r-1}
 =\sum_{F\in\mathcal F_B(C)}
   \prod_{uv\in F}\Psi_{uv\mid C}.}
\tag{74.9}
\]

For distinct (i,j\in B), let \(\mathcal G_{ij\mid B}(C)\) be the boundary
groves inducing the pair block \(\{i,j\}\) and singleton blocks on the other
vertices of (B). Then

\[
 \boxed{
 \Psi_{ij\mid B}\Phi_C^r
 =\sum_{H\in\mathcal G_{ij\mid B}(C)}
   \prod_{uv\in H}\Psi_{uv\mid C}.}
\tag{74.10}
\]

These are identities over the universal polynomial ring and hence specialize
to every commutative coefficient ring. Response ratios and information
geometry require their additional invertibility and positivity guards.

## 7. Why the theorem holds

Let \(\Lambda_C\) be the response on (C), and form the complete effective
graph (Q_C) with conductances

\[
 q_{uv}=-\Lambda_C(u,v)
 =\frac{\Psi_{uv\mid C}}{\Phi_C}.
\tag{74.11}
\]

Its Laplacian is exactly \(\Lambda_C\). If (S=C\setminus B), the block
determinant identity gives

\[
 \det\Lambda_C[S,S]=\frac{\Phi_B}{\Phi_C}.
\tag{74.12}
\]

The rooted matrix-forest theorem on (Q_C) expands the determinant on the
left. Every forest has (r) edges; substituting (74.11) and clearing
denominators proves (74.9).

Schur transitivity says that eliminating (S) from (Q_C) gives
\(\Lambda_B\). The marked-grove response theorem on (Q_C) then compares
its marked and rooted partitions. Every marked grove has (r+1) edges;
substitution and clearing prove (74.10). The proof first holds in the
fraction field of \(\mathbb Z[x_e]\), hence in the polynomial ring itself.
Disconnected graphs follow by adjoining formal bridges, applying the
connected identity, and specializing the bridge weights to zero.

## 8. Two former theorems are boundary faces

At (r=1), (74.9) and (74.10) are exactly (74.7) and (74.8). At
(|B|=1), (74.9) becomes Theory 73's tree-of-groves factorization

\[
 \tau_G\Phi_C^{|C|-2}
 =\sum_{T\text{ on }C}\prod_{uv\in T}\Psi_{uv\mid C}.
\tag{74.13}
\]

The one-port observer law and the global tree factorization were therefore
not isolated coincidences. They are opposite faces of one relative-rank
theorem.

## 9. What an arbitrary fold preserves

The theorem gives a precise answer to “where does deleted boundary
information go?” It becomes a rooted or marked forest of pair channels on
the larger boundary. Relative dimension is therefore semantic:

\[
 \text{rank drop }r
 \quad\rightsquigarrow\quad
 \text{(r)-edge boundary forest},
\]

and the marked channel carries one additional edge.

On a positive chart, taking logarithms turns (74.9) and (74.10) into finite
mixture potentials. Their derivatives at every order obey total-cumulance
laws. Under a nonarchimedean valuation, the same theorem selects
minimum-weight boundary forests; ties remain full initial forms.

For a flag (B\subset C\subset D), normalized direct and staged folds have
the same endpoint. Their expanded forest sets can have different
cardinalities and factorizations. Schur transitivity supplies a higher
coherence cell; it does not erase Work2 or Cambrian histories.

## 10. Cross-lineage interpretation

- **Poly/factorization.** Equations (74.9)–(74.10) are universal positive-
  coefficient identities before specialization. Effective pair factors
  reconstruct lower-boundary forest polynomials.
- **Fold.** Schur elimination is the semantic fold, and the boundary forest
  is its exact residual transfer for an arbitrary rank skip.
- **ETP/object-per-dimension.** The two equations are proof cells addressed
  independently by boundary rank, drop rank, minor rank, orientation,
  coefficient ring, and proof history.
- **Work2.** Stepwise eliminations and direct elimination share a terminal
  response but retain distinct parented refinement histories.
- **EML/Kähler.** Positive grove partitions can be represented by guarded
  log-sum-exp macros; their Fisher tensors and mutation jets attach through
  explicit analytic charts. EML does not supply the combinatorial theorem.
- **Coxeter/representation.** Root aggregation and Solomon fusion preserve
  the exchange polynomial under their checked homomorphisms. A 0-Hecke
  quotient preserves information only on sufficient-statistic fibres.
- **Completion/condensed/perfectoid.** Coefficientwise identities survive
  base change and completion. No analytic positivity or perfectoid geometry
  is inferred from that fact.

## 11. Reflection succeeded without becoming authority

After the native information and Plücker lanes were frozen, the global atlas
held 144 nodes, 270 adapters, 77 higher cells, and 64 residual species. Its
130-production grammar could construct effective boundary graphs and their
ordinary forest polynomials, but only a generic review rule could compare
them with rank-skipped network polynomials.

Twelve exact sieves retained two degree-balanced templates and rejected six
nearby overclaims. Anonymous search ranked twenty candidates and selected
`X014` while retaining 3,235 routes. Only after ranking was `X014` revealed
as (74.9)–(74.10). A clean implementation, reading none of those artifacts,
reconstructed both formulas on all 43 connected labelled graphs through four
vertices. The determinant proof then promoted them. Hostile tests covered
9,408 cleared identities, 31,464 finite-ring reductions, and 390 nested
flags.

The final atlas has 146 nodes, 276 adapters, 79 higher cells, and 66 residual
species; its grammar has 135 productions. The old rank-skip residual is
marked discharged but remains visible with its discovery path.

## 12. Frontier

The next high-value problem is **nested grove substitution and higher-minor
coherence**. It should seek an explicit refinement law between direct and
staged boundary forests, rather than only their equal scalar endpoint, and
lift (74.10) from pair blocks to arbitrary boundary partitions and oriented
minors. Its information lane should derive the all-rank mixture connection
and curvature while preserving the flat-exchange counterexample. Its
history lane should compare ETP higher cells, Work2 elimination balls, and
Cambrian orientations.

This theory does not close the global program. It does establish a reusable
mechanism: a fold can preserve lost relative dimension as a factorization
object on the attachment boundary, and that object can simultaneously carry
algebraic, differential, information, valuation, and proof-history readings.

> **Freeze evidence, not ontology.**
