# Theory 95 -- Schubert--Bott adaptive descent and proof-fibre geometry

Status: scoped unified theorem for Works 1971--2025. Date: 2026-09-08.

## 1. The finite carrier and its authority

Let

\[
  W_{\leq 4}=S_3\sqcup S_4.
\]

All unconditional enumerative assertions below are about this 30-object
carrier.  Type-A conventions, coefficient ring, action side, term order, and
opposite-chamber adapter are part of the type.  General source theorems are
recorded as guarded source edges; the finite computations below were rebuilt
natively and do not inherit authority merely by agreeing with a paper.

For each \(w\in W_{\leq4}\), the packet retains several objects at once:

\[
\begin{array}{c}
\text{descending words and nilHecke paths}\tag{H_w}\\
\downarrow\\
\mathfrak S_w\in\mathbb Z[x_1,\ldots,x_n]\tag{P_w}\\
\downarrow\\
(\operatorname{supp}\mathfrak S_w,
  \operatorname{Newt}\mathfrak S_w)\tag{N_w}
\end{array}
\qquad
\begin{array}{c}
\text{Rothe/rank data}\tag{R_w}\\
\downarrow\\
I_w\text{ and its bounded initial complex}\tag{I_w}\\
\downarrow\\
\text{pipe, subword, and Hochster witnesses}\tag{C_w}
\end{array}
\]

and

\[
  C_w^{\circ}\subset X_w\subset \operatorname{Fl}_n,
  \qquad Z_{\mathbf a}\longrightarrow X_w
\]

for the Bruhat cell, closure, and a Bott--Samelson word presentation.  These
columns are related by typed arrows; none is identified with another.

## 2. The bounded Schubert--Bott adaptive descent theorem

### Theorem 95

On \(W_{\leq4}\), the following statements hold simultaneously.

1. **Polynomial descent.**  The longest-monomial divided-difference recursion
   constructs all 30 Schubert polynomials.  All 84 legal descending branches
   agree, and every descending reduced history to the same target has the
   same polynomial image.  Commutation and the two type-A braid relations are
   exact higher cells over this fold.

2. **Operator separation and adapter.**  The bounded divided differences
   satisfy the nilHecke square-zero, distant-commutation, and braid laws.  The
   isobaric operators satisfy the corresponding 0-Hecke idempotent law.  They
   are not the same action.  The valid local adapter is

   \[
     \pi_i(f)=\partial_i(x_i f),
   \]

   with its typed side and polynomial domain retained.  The naïve ordinary
   Schubert-basis down-action fails on all 42 descents, so no unguarded
   intertwiner is promoted.

3. **Positive wall multiplication.**  In all 84 stable bounded products,
   Monk--Chevalley multiplication is positive incidence along legal Bruhat
   walls.  Iterating walls counts histories, so coefficients are fibre
   cardinalities rather than merely Boolean reachability.

4. **Rank-to-ideal incidence.**  Rothe diagrams and rank matrices classify all
   612 bounded Bruhat comparisons.  The essential determinantal conditions
   vanish on exactly the corresponding upper Bruhat loci at all tested
   permutation points.  Across 107 essential minors, every selected
   antidiagonal leading monomial is squarefree and all 222 bounded S-pairs
   reduce to zero.

5. **Four proof species.**  NilHecke histories, reduced pipe dreams,
   opposite-chamber subword facets, and Bott--Samelson words give 242 retained
   proof leaves.  The 48 pipe witnesses fold coefficientwise to the 30
   Schubert polynomials.  Pipe one-cross graphs and word-move graphs are
   connected in every nontrivial fibre, while their seven cycle chords remain
   higher coherence rather than being deleted by spanning-tree compression.
   Opposite-chamber subword facet counts agree with pipe counts, but a
   canonical map is not inferred from that agreement.

6. **Polytope shadow and coefficient sheaf.**  Every bounded Schubert support
   passes all 58 exchange obligations and is saturated/M-convex in the tested
   packet.  Degree and Newton hull provide powerful equality sieves.  They are
   lossy: for \(w=12543\), 14 pipe histories occupy 13 weights, with
   coefficient two at \((1,1,1,0,0)\).  Booleanization preserves support and
   Newton polytope but changes evaluation at one from 14 to 13.  Hence the
   coefficient/proof fibre over a Newton point is intrinsic data.

7. **Representation-selected factorization.**  Direct sums split Rothe data,
   length, and reduced histories by shuffles, but ordinary Schubert-polynomial
   factorization fails in 18 of 28 bounded nontrivial direct blocks.  Skew
   sums do factor after the required rectangle monomial is retained.  Thus
   factorization is a typed choice of representation, not a consequence of a
   block-looking carrier alone.

8. **Flag and closure response.**  The finite \(\operatorname{Fl}_3\) and
   \(\operatorname{Fl}_4\) atlas has 30 cells, 232 closure incidences, and 66
   covers.  The ambient flags are smooth.  Pattern avoidance, fixed-chart
   tangent excess, and Poincare palindromicity agree on 28 smooth closures and
   the two singular closures indexed by \(3412\) and \(4231\).  The six
   excess fixed charts belong to those closures; singularity is never
   transferred to the ambient manifold sort.

9. **Bott--Samelson residual and Cech repair.**  The 73 reduced-word schemas
   contain 1,900 subexpression states and 916 duplicate endpoint-fibre states.
   Commutation preserves subexpression profiles, whereas every one of the 21
   braid edges changes the profile while preserving its endpoint and total
   mass.  For a braid edge \(\mathbf a\leftrightarrow\mathbf b\), the signed
   profile

   \[
     R_{\mathbf a,\mathbf b}(u)
       =m_{\mathbf a}(u)-m_{\mathbf b}(u)
   \]

   is nonzero and has total mass zero.  These residuals are transition
   coboundaries on the finite word cover; every retained cycle closes.  Thus
   undecorated histories Morita-fold to their 30 endpoints, but profile data
   descends only in the Cech-decorated object.

10. **Cell-potential EML lift.**  A scalar length potential separates only ten
    braid residuals; eleven have identical complete scalar length
    distributions.  Give every endpoint cell \(u\) its own parameter and put

    \[
      Z_{\mathbf a}(t)=\sum_u m_{\mathbf a}(u)e^{t_u}.
    \]

    Since \(Z_{\mathbf a}(0)=2^{\ell(w)}\),

    \[
      \left.\frac{\partial}{\partial t_u}\log Z_{\mathbf a}(t)
      \right|_{t=0}
      =\frac{m_{\mathbf a}(u)}{2^{\ell(w)}}.
    \]

    Therefore the first multivariate jet recovers the normalized full profile
    and separates every nonzero braid residual; it separates all 21 in the
    bounded packet.  This is a local positive-real EML macro with the existing
    logarithm branch contract, not a global single-valued analytic theorem.

11. **Relative object-per-dimension and adaptive recognition.**  Each target
    has the seven-coordinate observation

    \[
    (\ell(w),\,N-\ell(w),\,|\operatorname{Ess}(w)|,\,
      b_1(\text{word graph}),\,\max\text{ tangent excess},\,
      |[e,w]|,\,|\operatorname{Red}(w)|).
    \]

    These yield 16 signatures, not 30.  Right-descents refine them to 28 and
    left-descents refine the remaining two collision fibres to all 30.  The
    adaptive policy therefore asks only 27 cheap queries for the 23 objects
    lying in collision fibres and invokes no heavy observer.  Relative rank is
    semantic resolution, not an absolute cell dimension.

12. **Typed Coxeter boundary.**  The history, braid-length, nilHecke, and
    0-Hecke mechanisms transfer to the explicit \(B_2\) and \(I_2(5)\)
    controls with their correct Coxeter lengths.  The type-A three-braid,
    Rothe, Schubert-polynomial, and flag-geometric plugins do not.  The global
    object is therefore a Coxeter core with typed geometric plugins, not a
    type-A theorem relabelled as universal.

13. **Reflective authority.**  Twenty prospective heldouts were committed
    before recursive search and all 20 predictions later matched.  Search
    proposed 12 extensions.  Independent reconstruction accepted eight,
    left three open, and rejected one.  Forty-four Lean theorems formalize the
    stable finite mechanisms.  Neither a prediction, score, SCC path, nor
    grammar reachability is theorem authority.

## 3. Proof architecture

The proof is a composition of independently gated finite arguments.

- Sparse polynomial arithmetic and exact division establish the recursion and
  operator packets.  Every branch is enumerated before word-independence is
  asserted.
- Bruhat rank inequalities, essential minors, S-pair reduction, pipe weights,
  and subword facets are constructed by separate implementations and joined
  only at explicitly checked interfaces.
- Convex support is tested by exchange and lattice saturation; the hostile
  coefficient-two example proves the forgetful map is not faithful.
- Flag closure response is checked independently by pattern, tangent, and
  Poincare observers.
- Bott profiles are full endpoint counters, so braid subtraction and Cech
  telescoping are exact integer identities.  The multivariate partition
  derivative is then a direct finite calculation.
- The prospective deck is opened only after search.  A standalone
  implementation that imports neither campaign mathematics nor search code
  reconstructs the eight accepted candidates.
- Lean verifies the stable algebraic spine and the separation of types.  It
  deliberately does not restate the enumerative evidence as a universal
  theorem.

## 4. The unifying relation

The campaign isolates a reusable pattern.  A semantic endpoint is surrounded
by a hierarchy of increasingly informative fibres:

\[
\boxed{
\begin{array}{ccccc}
\text{word histories}&\longrightarrow&\text{proof/exceptional fibres}
  &\longrightarrow&\text{Cech profile sheaf}\\
\downarrow&&\downarrow&&\downarrow\\
\text{Schubert polynomial}&\longrightarrow&\text{coefficient support}
  &\longrightarrow&\text{multivariate response jet}\\
\downarrow&&\downarrow&&\downarrow\\
\text{Bruhat endpoint}&\longrightarrow&\text{Rothe/minor geometry}
  &\longrightarrow&\text{flag-closure response}.
\end{array}}
\]

Each downward arrow is a fold.  A fold is safe for a requested observer when
that observer factors through it.  When it does not, the failure is not noise:
it is a residual living over the attachment where information was lost.
Coefficient fibres repair the Newton fold; Cech profiles repair the
Bott--Samelson endpoint fold; tangent response repairs the passage from cell
dimension to closure regularity; convention and type plugins repair the
Coxeter-to-Schubert specialization.

This gives a precise answer to what arranging operations in a complex adds.
Incidence records not only composition, but also which quotients commute,
which histories remain distinct, where a local comparison needs a transition,
and which observer is first capable of detecting the difference.  Higher
cells record commuting or coherently corrected routes; residual cells record
failed commutation; proof fibres preserve multiplicity even after semantic
endpoints agree.

## 5. Consequences for the established lineages

### Poly and factorization

The polynomial is no longer only a value invariant.  It is the common fold of
nilHecke paths and pipe witnesses, a multidegree-facing shadow of rank ideals,
and the base of a coefficient sheaf over its Newton support.  Factorization
gains a sharp representation selector: skew blocks factor with a rectangle
term, direct blocks factor combinatorially but generally not polynomially.

### ETP and Coxeter structure

ETP now has a nontrivial multi-operation example in which generator colour,
side, law, and type plugin are indispensable.  Divided differences, 0-Hecke
operators, Bruhat-wall multiplication, copy/history expansion, and fold are
different typed operations over a common Coxeter carrier.  \(B_2\) and
\(I_2(5)\) show exactly which structure belongs to the core and which belongs
to type A.

### EML

EML gains a geometrically addressed role.  A single scalar partition function
can be blind even at every scalar derivative order, while one independent
potential per cell makes the first jet complete for the finite profile.  EML
therefore acts as a response adapter over a typed complex, not as a reason to
erase the complex into a large homogeneous tree.

### Fold and Work2 topology

There are now three exact, composable folds: histories to polynomial,
histories to Bruhat endpoint, and coefficients to Newton support.  Each has a
measured information kernel and an explicit repair.  Word graphs, Cech
transitions, Morita endpoint groupoids, and SCC higher chords put those repairs
inside the Work2 topological language.

### Object-per-dimension and reflection

The seven ranks become operational rather than descriptive.  They are a cheap
first chart, after which right and left descents refine only collision fibres.
This is a concrete adaptive-resolution theorem: add an object at the first
relative attachment rank where the current observer ceases to be faithful.
The same policy now guides grammar search over the global relation complex.

## 6. What is not proved

The following remain named frontiers.

1. A canonical, statistic-preserving map between reduced pipe witnesses and
   the opposite-chamber subword facets has not been constructed.
2. The bounded antidiagonal initial complex has not been identified
   generator-by-generator with the constructed subword Stanley--Reisner
   complex.
3. The ordinary direct-sum failure has no promoted stable symmetric repair.
4. No bounded computation is promoted to arbitrary-rank completeness.
5. General Coxeter history geometry does not yet carry a type-independent
   Rothe/flag/Schubert plugin.
6. The cell-potential partition jet does not establish a global EML branch
   theorem.
7. Tangent excess does not predict exceptional braid mass: the proposed
   correlation fails in both directions.

These are productive boundaries.  They identify missing adapters rather than
forcing the neighbouring objects to be equal.

## 7. Persistent realization

The promoted grammar has 886 productions.  The global atlas has 896 nodes,
1,960 typed edges, 748 higher cells, 670 residual signatures, and 647 proof
routes.  The new region retains all 242 proof-species leaves, all 20 heldout
routes, all 12 search candidates, all eight independent reconstruction
routes, and six formal proof groups.  Seven SCC chords remain as higher cells.

Search operates on this full typed region.  It may rank, compose, anti-unify,
or expose candidate horns, but it cannot change an authority label.  That
remains the job of native reconstruction and proof.

> **Freeze evidence, not ontology.**
