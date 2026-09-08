# Theory 98 -- compositional residual towers and addressed derivation incidence

Status: scoped unified theorem for Works 2069--2092. Date: 2026-09-08.

## 1. The compositional theorem

Let

\[
 X\xrightarrow{F}Y\xrightarrow{G}Z
\]

be maps of typed objects.  Suppose `r:X->A` repairs the information forgotten
by `F` and `s:Y->B` repairs the information forgotten by `G`, in the exact
sense that

\[
 (F,r):X\longrightarrow Y\times A,
 \qquad
 (G,s):Y\longrightarrow Z\times B
\]

are injective.  Then

\[
 \boxed{
 (GF,sF,r):X\longrightarrow Z\times B\times A
 \text{ is injective}.}
 \tag{98.1}
\]

Indeed, equality of the first two coordinates reconstructs `F(x)` by the
second completion, and the last coordinate then reconstructs `x` by the
first.  Iteration gives an ordered residual tower for every finite chain of
jointly conservative shadows.  Rebracketing the product changes no
information, but its outer-to-inner filtration records the order of
reconstruction.

This theorem is general at the set-valued level.  It does **not** say that a
minimal residual is canonical, natural, or coherently transportable.  For a
finite map, the least residual alphabet has cardinality

\[
 \max_y |F^{-1}(y)|,
 \tag{98.2}
\]

but choosing a numbering inside every fibre can break symmetry.  Likewise,
three individually bijective chart transports may have a nonzero triangle
defect.  Reconstruction, naturality, and higher coherence are therefore
three distinct gates:

\[
 \boxed{
 \text{sufficient residual}
 \;<\;
 \text{natural residual transport}
 \;<\;
 \text{coherent residual descent}.}
 \tag{98.3}
\]

Theory 97 established the first gate for one target change.  Theory 98 proves
that those repairs compose and isolates the extra data required by the next
two gates.

## 2. The derivation complex needs incidence, not only equality

A grammar production is a typed hyperedge: several input occurrences meet
in one output occurrence.  Folding a length-two derivation to its start and
end rule can make two paths look parallel even when their intermediate values
enter different input slots.  The old shell

\[
 P\to Q_1\to R,
 \qquad
 P\to Q_2\to R
 \tag{98.4}
\]

therefore has three possible geometries.

1. **Sibling-observer cell.**  Two observers `o_1,o_2` are evaluated on one
   carrier occurrence `c` and jointly enter `R`.  The higher cell retains
   `(c,o_1(c),o_2(c))`; it does not assert `o_1(c)=o_2(c)`.
2. **Comparison or naturality cell.**  The two constructions have a typed
   comparison on one carrier, such as a completion isomorphism or a
   reflection-natural Hessian square.
3. **Nested dependency triangle.**  One intermediate is used to construct
   the other, and the terminal production deliberately consumes both.  The
   skipped dependency edge, rather than an equality between the two routes,
   fills the rank-two incidence.

An occurrence identifier is load-bearing.  Sort equality permits a terminal
rule to consume independently produced values; it does not prove that the
values observe one object.  Once one carrier identifier and the terminal
input slots are retained, restriction of the joint packet recovers both
spokes.  This gives the guarded **addressed-incidence principle**:

\[
 \boxed{
 \text{same occurrence} + \text{typed observer restrictions}
 \Longrightarrow \text{a rank-skipping incidence cell},
 }
 \tag{98.5}
\]

where the cell type records sibling, comparison, naturality, or nested
dependency geometry.  Formula (98.5) is not a new equality axiom.  It is the
correct higher geometry of a multi-input production.

## 3. The finite Wave III theorem

On the frozen Wave III laboratories, the following statements hold
simultaneously.

1. **Residual completion composes but coherence is independent.**  The
   general proof of (98.1) is backed by 1,618 clean finite reconstruction
   panels.  All 430 finite maps in the minimality census attain (98.2).  A
   free `C2` action obstructs naturality of a trivially acted-on residual,
   and a three-chart `C2` atlas has nonzero triangle defect despite every
   edge being bijective.

2. **The Work2 unit--exchange boundary has a universal relative completion,
   not a source-native filler.**  None of the fourteen exact boundaries is
   the boundary of an admitted source generator.  Adjoining one addressed
   `UX(a,s)` generator per boundary gives

   \[
   \mathbb Z^{14}\xrightarrow{I_{14}}\mathbb Z^{14},
   \tag{98.6}
   \]

   which kills exactly the designated relative obstruction.  One schema has
   fourteen occurrences; compressing the three intersection strata to three
   cells leaves rank eleven.  Right contexts act strictly on the free
   extension, and cancellation proves that all 42 inherited and 126 nested
   context panels preserve both the address and the native-realization
   residual.

3. **The bounded pipe/multi-cluster charts form a strict metric groupoid.**
   The thirty pipe classes have 241 level-at-most-three prefix charts.  The
   211 selected-to-alternate spans preserve and reflect every pipe flip.
   All 2,581 ordered chart transitions and 33,175 triples obey identity,
   inverse, and cocycle laws.  All 386 chartwise witness pairs preserve flip
   distance.

4. **Incidence geometry explains exactly when metric data survives.**  In
   the standard incidence-vector realization, every prefix is constant and
   every variable suffix is an orthogonal coordinate inclusion.  Hence all
   241 centered Gram matrices agree: lengths, angles, affine ranks, and
   Gram-determinant squared volumes are preserved.  For a general ambient
   metric `M`, the lost datum is the quadratic residual

   \[
   \mathcal E_c=(i_c^*M-I)|_{V_w}.
   \tag{98.7}
   \]

   A position-weighted hostile metric makes all 386 nontrivial length
   residuals positive.  Combinatorial isometry alone is therefore
   insufficient; metric preservation is a pullback condition on the fibre
   difference space.

5. **Stable factorization carries associahedral proof coherence.**  Separated
   Coxeter alphabets identify the proof fibre of
   `u direct-sum v direct-sum w` with three-way shuffles.  Both nested shuffle
   constructions map to the same addressed word, giving a canonical
   associator.  Eighty bounded panels pass, and the two routes around the
   four-block associahedral pentagon agree on all 24 addressed words.  The
   ordinary Schubert failures remain frozen.

6. **The SR/ETP realization reaches the next coherence rank and the failed
   direct-sum comparison becomes an exact link theorem.**  There are 673
   mixed degree-four Koszul cells whose signed boundaries satisfy `d^2=0`;
   pure factor faces are load-bearing in the `(1,3)` and `(3,1)` strata.  All
   512 three-block joins have the same addressed external product under both
   parenthesizations, and all 4,096 tricolour degree-three cells close.  In
   the type-`A7` triangular word,

   \[
   \operatorname{lk}_U\Delta(Q_8,t_{u\oplus v})
   \cong
   \Delta(Q_4,t_v)*\Delta(Q_4,t_u).
   \tag{98.8}
   \]

   All 13,440 comparisons pass.  Fifty-six of 64 links are proper and eight
   stars exhaust the carrier, so the former global equality is repaired as a
   link/star sector rather than revived unchanged.

7. **Nonlinear EML branches form a graded addressed residual tower.**  For

   \[
   N_n(x,y)=e^x-\Log(e^x-\log y-2\pi i n),
   \]

   transitions satisfy the action cocycle and commute with truncation at
   every total order zero through four.  The audit checks 900 orderwise
   equations and corrects the old local display to

   \[
   \partial_{yy}N_n=-\frac1{y^2A}+\frac1{y^2A^2},
   \qquad A=e^x-\log y-2\pi i n.
   \tag{98.9}
   \]

   Giving the two nested logarithms addresses `(n,m)` yields a flat `Z^2`
   action.  The outer deck changes only order zero; the inner deck acts
   nonlinearly through every tested layer.  The codiagonal `(n,m)->n+m` is
   not conservative because `(1,-1)` acts nontrivially.  Thus nested fold
   means composition of addressed transition cells, not addition of branch
   counters.

8. **BGP reflection has a general rank residual and a sharp braid boundary.**
   For a source map `A:V->W`, double heart reflection returns `im(A)` and is
   an involution exactly when `A` is injective.  The derived packet keeps

   \[
   H^{-1}=\ker A,
   \qquad H^0=\operatorname{coker}A,
   \qquad
   \dim H^0-\dim H^{-1}=\dim W-\dim V.
   \tag{98.10}
   \]

   All 46 bounded strata pass; ten are heart involutions and 36 retain a
   kernel residual.  The `A4` root action satisfies involutions,
   nonadjacent commutations, and adjacent braid identities on `K0`, but no
   adjacent braid pair is admissible in one common evolving heart chart.  A
   derived change of heart and a natural comparison remain additional data.

9. **EML and BGP meet on an actual carrier, not a rank analogy.**  The
   nonlinear EML tangent complex

   \[
   \mathbb C^2\xrightarrow{dN_n}\mathbb C
   \tag{98.11}
   \]

   is used literally as the outgoing map of a source-fork representation.
   On all twenty guarded carriers, the BGP derived kernel is the tangent line
   to the EML level set.  Outer branch change leaves the tangent complex
   fixed; inner branch change moves its projective kernel.  Adding a
   quadratic term with zero first jet shows that this bridge stops at first
   order.

10. **Addressed HDAG witness fibrations compose; bare nerves do not.**  For a
    witness map `p:Y->X`, the refined family is `p^{-1}(W_i)`.  Preimage
    commutes with intersections and with further preimages, so a surjective
    refinement preserves the whole nerve.  A bare nerve loses witness
    identities and multiplicities.  Across arities three through seven, all
    195 binary parenthesizations correctly retain the empty total
    intersection, whereas replacing children by Boolean inhabitation creates
    195 false fillers.

11. **All eleven historical shells become useful after their geometry is
    typed.**  Six same-carrier constructions from Works 2087--2089 are
    independently confirmed.  `SH026` and `SH039` gain sibling-observer
    cells.  `SH040`, `SH041`, and `SH044` gain nested dependency triangles
    after the skipped `P314->P315` or `P315->P345` edge is restored.  All
    eleven are guarded by one occurrence identifier.  No sibling outputs are
    equated, no unguarded synthesis production is promoted, and the
    `SH046/047` analytic prism interior remains absent.

12. **Reflective search improves resolution without acquiring authority.**
    The full surviving corpus of eleven shells and sixteen schemas was
    reranked answer-blind using thirteen Wave III capabilities.  Independent
    reconstruction strengthens four old guarded instances, promotes four new
    ones, and leaves eight exact near-misses.  Fifteen warning-free Lean 4.33
    theorems formalize the stable mechanisms.  Search scores occur in none of
    the adjudication arguments.

## 4. Consequences for the unified lineages

Wave III does more than add results to adjacent subjects.  It identifies a
common mechanism that each lineage realizes differently.

- The **fold** is an information-bearing map with an ordered fibre.  Its
  fibres may be residual labels, shuffle histories, chart addresses, branch
  sheets, derived kernels, or joint witnesses.  Nested folds compose only
  when the corresponding fibre data are composed rather than discarded.
- The **poly complex** supplies literal incidence, links, stars, chain
  boundaries, Gram forms, and dependency cells.  It is now both a semantic
  carrier and a geometry of proof incidence.
- **Factorization** is no longer only scalar multiplication.  Its stable
  proof fibre has shuffle associators and a pentagon, while its subword
  realization is a parabolic link.  The ordinary failure locates the exact
  ambient information stabilization forgets.
- **ETP** realizes the same external product as higher Koszul cells.  The
  fourth boundary and three-block associator show that factorization
  coherence and chain coherence are parallel structures with distinct proof
  species.
- **EML** becomes a local-system-valued computational object with a graded
  jet residual tower.  Its nested branches give one of the cleanest examples
  of why attachment addresses cannot be collapsed to a scalar label.
- **Object-per-dimension** gains a relative interpretation.  A new dimension
  may hold an obstruction, a transition, a comparison, a dependency edge,
  or a coherence among transformations.  The dimension is determined by the
  first observer that fails, not by a universal assignment of one operation
  to each absolute cell dimension.
- The **Work2 topology** supplies the strongest native-versus-free control:
  a boundary can be exact, context-natural, and universally fillable in an
  enlarged target while still lacking a source-native 3-cell.
- The **Coxeter/cluster geometry** now carries both a strict transition
  groupoid and a metric residual.  This makes lengths, angles, and volumes
  first-class transported observers rather than decorative embeddings.
- **BGP and HDAG** provide two complementary residual species: homology in a
  two-term tangent/reflection complex and homology of a missing joint-witness
  nerve.  Both explain why decategorified endpoint agreement is insufficient.

The common picture is

\[
 \boxed{
 \text{fold a rich carrier}
 \;\Rightarrow\;
 \text{retain an ordered residual tower}
 \;\Rightarrow\;
 \text{transport it on addressed overlaps}
 \;\Rightarrow\;
 \text{attach the correctly typed higher incidence/coherence cell}.}
 \tag{98.12}
\]

## 5. Reflectivity after Wave III

The global relation complex now distinguishes twenty relative coordinates,
including tower stage, shell kind, occurrence, metric model, jet order,
witness map, and dependency depth.  This changes what heuristic reflection
can see.

An old endpoint shell can now be routed toward:

- an equality proof when the composites really have one codomain;
- a comparison cell when a natural isomorphism is supplied;
- a sibling-observer incidence when two outputs jointly describe one object;
- a nested triangle when one input depends on another;
- or an obstruction cell when the carrier, occurrence, or interior is absent.

All alternatives and hostile controls remain in the proof forest.  Search may
use the new cell types to generate candidates and may use residual coordinates
as a homological sieve.  It still cannot create a carrier identifier,
analytic estimate, source-native generator, or proof authority.

The persistent grammar has 961 productions.  The global relation complex has
1,008 nodes, 2,102 edges, 2,319 higher cells, 1,262 residual signatures, and
21,719 retained proof routes.  Wave III adds 18,759 routes, including every
13,440 subword-link comparison and every answer-blind review disposition.

## 6. Exact boundary and next frontier

Theory 98 does not provide:

1. natural coherent residual transport in an arbitrary target;
2. a source-native Work2 unit--exchange 3-cell;
3. an unbounded or canonical convex multi-cluster realization;
4. ordinary Schubert direct-sum factorization;
5. a convergent infinite EML jet tower or global scalar branch;
6. a derived adjacent BGP braid comparison;
7. an analytic filler for the comparison prism;
8. a finite trace/Beck--Chevalley carrier for `R07`, the relational quotient
   required by `R09`, or the principal p-adic coordinate required by `R11`;
9. a complete presentation of all semantic equalities; or
10. a proof that the twenty-coordinate atlas is final.

The strongest successor should therefore do both things suggested by the
retrospective: deepen the newly exposed incidence/coherence mechanism and use
it to reopen the remaining rule list.  In particular, it should construct
one genuine trace/base-change square, one derived BGP change-of-heart braid
cell, and one natural residual 2-cocycle comparison, then ask whether the
addressed-incidence grammar generates new cross-lineage candidates.  That is
more valuable than clearing candidates by vocabulary alone.

The durable advance is that loss, transport, and higher incidence now compose
in one typed calculus while remaining distinguishable.  The project can
therefore deepen a relation and finish a retrospective list in the same
campaign whenever the deeper relation supplies the missing carrier geometry.

> **Freeze evidence, not ontology.**

