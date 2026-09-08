# Theory 96 -- addressed proof fibrations and local comparison geometry

Status: scoped unified theorem for Works 2027--2046. Date: 2026-09-08.

## 1. Common object

Let a finite typed computation carry an endpoint fold

\[
q:\mathcal H\longrightarrow X,
\]

where \(\mathcal H_x\) retains proof histories above \(x\), each history has
an occurrence address \(a_h\), and \(m_h\) records multiplicity.  The Wave I
adapter stores

\[
(X,\mathcal H,q,a,m,\text{path incidence},\text{higher chords},
  \text{Cech transitions},\text{authority}).
\]

This is an **addressed proof fibration**.  It is not required to be a bundle:
fibres may change size, local comparisons may have monodromy, and some horns
remain unfilled.  Work2 histories, ETP reduction traces, pipe/subword proofs,
Bott profiles, and EML branch germs instantiate different typed sectors of
this one object without being identified.

For a finite positive fibre define

\[
Z_x(t)=\sum_{h\in\mathcal H_x}m_h e^{\langle a_h,t\rangle}.
\]

Then

\[
Z_x(0)=\sum_hm_h,\qquad
\nabla\log Z_x(0)=\mathbb E_x(a),\qquad
\operatorname{Hess}\log Z_x(0)=\operatorname{Cov}_x(a).
\]

Thus the first addressed jet recovers a normalized endpoint profile, the
Hessian is a positive-semidefinite information metric, and total proof mass
remains an independent coordinate.  If an observer folds addresses, total
variation and triangular discrimination contract; their loss is an exact
quantitative residual of that fold.

## 2. The finite Wave I theorem

On the pinned Work2 torus and the bounded \(S_3/S_4\) Schubert--Bott carrier,
the following statements hold simultaneously.

1. **Addressed response.**  The 73 Bott proof fibres have 21 braid
   comparisons.  The complete addressed first jet separates all 21; every
   scalar length jet is blind on eleven.  Doubling all histories preserves
   normalized gradient and Hessian while doubling mass.

2. **Work2 composite tails.**  The 157 Work2-50 residues each have an exact
   child pair face and two exact stellar-transport side faces.  A guarded
   three-way continuation checks their common endpoint geometry at bounded
   depth.  Occurrence-addressed seam words and absent higher fillers remain
   separate from endpoint closure, and right exterior whiskering cannot
   erase a literal seam mismatch.  All 157 endpoint packets close on exact
   support, but no packet has both seams literal: 239 of 314 seams are
   nonliteral and form nineteen retained residual schemas.

3. **Retrospective authority.**  All 74 old derivation shells and 112
   recursive schema candidates receive the missing typed coordinates.  A
   prospectively committed ranking selects sixteen of each.  Independent
   reconstruction resolves five apparent horns as nonparallel once slot
   addresses are restored; eleven semantic shells and all sixteen selected
   schema obligations stay open.  Search promotes none.

4. **Native ETP syzygies.**  All 222 S-pairs of the thirty bounded
   matrix-Schubert ideals give literal occurrence-addressed ETP cells over
   107 ordered generators.  Their retained reduction fibres contain 327
   states, 139 edges, and 256 paths.  Every one of 34 local critical forks is
   exactly a scalar/monomial whiskering of a primary S-pair cell, yielding 46
   derived parallel-path comparisons.  An incomplete-basis control has a
   nonzero residual.

5. **Pipe/subword comparison.**  Ordering the triangular staircase rowwise
   right-to-left gives words \(121\) and \(123121\).  Complementing pipe-cross
   positions is a classwise bijection from all 48 pipe witnesses to the
   opposite-chamber subword facets.  It recovers weights and preserves and
   reflects all 21 flip edges and three cycle directions.

6. **Initial/SR identification.**  In the fixed bounded antidiagonal order,
   the 97 raw \(S_4\) initials have 84 unique and 76 divisibility-minimal
   monomials.  Under the same staircase coordinates these equal, class by
   class, the 76 minimal subword nonfaces.  Hence each bounded initial ideal
   is the corresponding Stanley--Reisner ideal extended by ten free ambient
   matrix variables.  The six-position staircase is not the nine-vertex
   \(A_3\) cluster complex, so the direct associahedral identification is
   rejected rather than inferred from nearby counts.

7. **Local EML descent.**  A five-chart punctured-annulus cover has a rank-one
   Cech cycle.  Its logarithm transition cochain closes on the triple overlap
   and has one deck turn on the fundamental cycle, so no global logarithm
   section exists.  EML values transform by deck translation while their
   Jacobians and Hessians descend.  All 243 tested changes of trivialization
   preserve cocycle and monodromy.

8. **Information-guided search.**  Full proof-profile geometry separates all
   21 braid panels, while length folding loses exactly eleven.  On 346 exact
   word-graph tasks, zero, scalar, and addressed A* heuristics expand 2,504,
   2,296, and 2,146 vertices respectively and return identical shortest
   distances.  The metric is useful search guidance, not theorem authority.

## 3. Unifying consequences

The campaign reveals three distinct repairs of a lossy fold.

\[
\boxed{
\begin{array}{rcl}
\text{incidence loss}&\leadsto&\text{occurrence addresses},\\
\text{relation loss}&\leadsto&\text{proof/syzygy fibres and higher cells},\\
\text{globalization loss}&\leadsto&\text{Cech transitions and monodromy}.
\end{array}}
\]

They compose but do not collapse into one another.  Addresses can reject a
phantom horn without filling a semantic one.  A zero polynomial residual can
support many distinct ETP reduction paths.  A locally invariant derivative
does not make a branch-dependent value global.  An endpoint metric can guide
search without granting an equality proof.

The previously separate lineages gain the following precise roles.

- The **poly complex** supplies coefficient rings, ordered reductions,
  initial monomials, and incidence shadows.
- **Factorization** exposes syzygy coefficients and distinguishes a
  Stanley--Reisner extension from its free ambient variables.
- **ETP** is the native relation-cell language for polynomial reduction
  traces; critical forks become higher cells by exact whiskering.
- **EML** supplies local nonlinear response and branch-covariant values;
  Cech data, not a principal-branch convention, supplies globalization.
- The **fold** is the endpoint quotient together with a measured information
  kernel.  Relative and nested folds retain the first observer that fails to
  factor through the quotient.
- **Object-per-dimension** becomes relative attachment rank: endpoint,
  addressed path, relation cell, critical comparison, and Cech/higher
  coherence occupy successive semantic levels independently of absolute CW
  dimension.
- The **Work2 topology** supplies the strongest test that equal endpoints are
  weaker than a strictly pasteable boundary and weaker again than a higher
  filler.

## 4. What became easier

Several questions that previously required unrelated arguments now have a
common workflow.

1. To ask whether a quotient is safe, test whether the requested observer
   factors through it; otherwise retain the conditional information residual.
2. To diagnose two identical-looking derivations, restore occurrence
   addresses before searching for a filler.
3. To turn a polynomial reduction into geometry, retain its coefficient
   vector and trace as an ETP cell; critical-pair algebra supplies its local
   higher comparisons.
4. To compare combinatorial models, demand an explicit carrier map and check
   incidence, weights, and cycles—not counts alone.
5. To globalize an analytic macro, store local germs, domains, transition
   classes, and deck action; derivative descent and value descent can then be
   decided separately.
6. To accelerate exact search, derive a consistent heuristic from a
   contracting observer while retaining the full proof graph and exact final
   checker.

## 5. Boundaries

Theory 96 is finite and typed.  It does not prove generic ETP completeness,
arbitrary-descendant Work2 coherence, an unbounded matrix-Schubert theorem, a
direct associahedral identification, a global single-valued logarithm, or
asymptotic superiority of metric-guided search.  The nonliteral Work2 seam
schemas, cluster-word associahedral adapter, stable direct-sum factorization,
unbounded sheaf effectivity, and generic Schubert/ETP extension are retained
as explicit frontier objects.

The durable advance is therefore not a universal identification.  It is a
single typed mechanism for locating where a fold loses incidence, relation,
or descent data—and for adjoining exactly that data without erasing the old
proof alternatives.

The persistent grammar has 904 productions.  The global relation complex has
919 nodes, 1,989 edges, 819 higher cells, 708 residual signatures, and 1,630
retained proof routes.  Thirteen Lean theorems formalize the stable mechanism
spine; finite enumerations remain in their exact certificates.
