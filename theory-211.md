# Theory 211 — Recursive cap forests, collision homology, and native rank-four completion

Theory211 follows the three open mechanisms isolated by Theory210 instead of
treating “stabilization” as one undifferentiated problem.  It produces one
all-size theorem, one decisive obstruction, and one unexpectedly effective
higher completion:

1. East's ballot tuples carry an all-size rooted cap forest.
2. The natural occurrence-to-incidence fold has a non-acyclic collision
   kernel, so the former collision-contraction premise is false without new
   cells.
3. Honest four-cubes and theta prisms kill almost all of the large relative
   (H_3) defect; the survivors are integral mixed cube–theta classes.

The central finite result is

\[
\boxed{
(14,103,1065,5653)
\xrightarrow{\text{native }d_4}
(2,1,20,10)
}
\]

for the relative (H_3) ranks of (TL_5,TL_6,TL_7,TL_8).  The primitive
(H_2\cong\mathbb Z) class from Theory210 is unchanged.

## 1. The all-size cap forest

Write (T_{n,k}) for the decreasing East tuples

\[
x=(x_1>\cdots>x_k),\qquad x_i\le n-2i+1.
\]

The two-strand cap sends

\[
T_{n,k}\longrightarrow T_{n+2,k+1},
\qquad
x\longmapsto(n+1,x).
\]

Theory211 equips the target with the parent operation

\[
(y_1,y_2,\ldots)\longmapsto(y_1+1,y_2,\ldots)
\quad(y_1<n+1).
\]

This is valid for every admissible (n,k): strict decrease is preserved,
the first-coordinate bound remains valid, and the rank function

\[
d(y)=n+1-y_1
\]

drops by one.  Its roots are precisely the tuples with (y_1=n+1), and
deleting that coordinate gives the inverse bijection with (T_{n,k}).
Thus

\[
\boxed{T_{n+2,k+1}\text{ is a rooted forest whose roots are the cap image of }T_{n,k}.}
\]

This is a symbolic all-size theorem, not a finite-pattern extrapolation.
Seventy-seven extended tuple clients through (n=16) independently check
the implementation.

For (TL_3) through (TL_8), every non-root parent step on either factor is
also realized by a native Temperley–Lieb action: the required zero-based
generator index is the old largest coordinate.  That second statement has
finite diagrammatic authority; Theory211 does not silently promote it to all
ranks.

## 2. Cap-compatible one-sided factors

Theory210 fixed the lexicographically first factor at every rank.  Theory211
instead fixes factors recursively along the cap forest:

| (n) | cap-recursive factor |
|---:|---:|
| 3 | (()) |
| 4 | (()) |
| 5 | ((4)) |
| 6 | ((5)) |
| 7 | ((6,4)) |
| 8 | ((7,5)) |

Both left and right one-sided relative complexes still satisfy

\[
H_1\cong\mathbb Z,
\qquad H_2=0
\]

through (TL_8).  Higher coherence remains independent: the (TL_8)
one-sided client already has (b_3=3).

Every finite cap map through (6\to8) admits an explicit integral lift in
degree three, and the resulting formal mapping cones are acyclic through
degree two.  The lifts become highly nonlocal: their maximum supports are

\[
0, 1, 78, 86
\]

for (3\to5,4\to6,5\to7,6\to8).  They are therefore retained as algebraic
boundary lifts, not reclassified as native cell maps.  The cap forest has
solved the object recursion; an all-size cellular unit matching remains the
precise induction horn.

Exact evidence is in
[`theory211-recursive.json`](theory211-recursive.json).

## 3. The fine occurrence complex

Theory211 replaces the informal phrase “collision fold” with an explicit
chain map.  Before folding, it retains:

- directed generator occurrences in degree one;
- individual commuting-square witnesses in degree two;
- occurrence cubes and every incidence-compatible higher witness in degree
  three.

A directed occurrence maps with sign to its unoriented incidence edge, and
an addressed square witness maps with the induced orientation to its native
diamond.  These maps commute with all constructed boundaries.

For each signed fibre, choosing one base occurrence gives a unit integral
kernel basis

\[
e_j-\frac{s_j}{s_0}e_0,
\qquad s_j,s_0\in\{\pm1\}.
\]

Changing the base changes only the gauge, not the kernel.

The exact kernel homology is:

| (n) | ((b_0,b_1,b_2,b_3)) of the collision kernel |
|---:|---:|
| 3 | ((0,2,0,0)) |
| 4 | ((0,1,1,0)) |
| 5 | ((0,8,7,12)) |
| 6 | ((0,4,1,134)) |
| 7 | ((0,18,16,2832)) |

Consequently the naïve collision kernel is not contractible.  This refutes,
for the natural occurrence carrier, one of Theory210's two proposed
all-rank premises.  It does not refute the factor-product intuition.  It
identifies the missing structure:

1. witness-identification two-cells must span collision (H_1);
2. compatible three-cells must then kill the surviving collision (H_2);
3. fine theta lifts must be constructed rather than inferred from their
   folded incidence image.

The two one-sided (H_1) ranks and the native (H_2) rank remain one, so the
external-product shadow is numerically compatible, but it is not yet a
chain-level descent theorem.

Exact evidence is in
[`theory211-collision.json`](theory211-collision.json).

## 4. The first honest native rank-four receiver

Theory211 constructs two rank-four cell families.

### Four-cubes

Four pairwise commuting active operations are admitted only when all sixteen
vertices exist and all eight three-cube facets are registered.  Their facet
orientations are solved from incidence, and every boundary satisfies

\[
d_3d_4=0
\]

over (mathbb Z).

### Theta prisms

A directed theta cell may be transported across one active operation.  A
prism is registered only when both theta ends and all three cube side facets
exist.  Hence its five-facet boundary is native, not a formal filler inferred
from a vanishing observer.

The resulting profiles are:

| (n) | four-cubes | theta prisms | (operatorname{rk}d_4) | old (b_3) | new (b_3) | (b_4) |
|---:|---:|---:|---:|---:|---:|---:|
| 3 | 0 | 0 | 0 | 0 | 0 | 0 |
| 4 | 0 | 0 | 0 | 0 | 0 | 0 |
| 5 | 8 | 4 | 12 | 14 | 2 | 0 |
| 6 | 96 | 28 | 102 | 103 | 1 | 22 |
| 7 | 1233 | 164 | 1045 | 1065 | 20 | 352 |
| 8 | 8163 | 908 | 5643 | 5653 | 10 | 3428 |

Theta prisms are essential: they add boundary rank beyond the four-cubes in
every nontrivial client.

For (TL_5) through (TL_7), exact dependency reduction constructs a basis
of every surviving (H_3) class.  Every representative is integral, has only
(pm1) coefficients, and uses both cube and theta three-cells.  Therefore
the remaining constructor cannot be found by merely adding more cells of one
existing family.  It must couple commuting-cube and witness-collision
geometry.

The residual sequence

\[
(2,1,20,10)
\]

has a striking finite parity pattern: odd/even values differ by two and each
observed tower grows by ten.  Because the available degree-three cap lift is
non-native, this is frozen as a search coordinate, not claimed as a
recurrence theorem.

The nonzero (H_4) values record relations among native four-cells and open a
separate rank-five frontier.

Exact cell registries and residual representatives are in
[`theory211-four-cell.json`](theory211-four-cell.json).

## 5. Consequences for the unified lineages

Work2 now has six distinct effectivity stages: combinatorial forest, native
parent action, signed fold, collision contraction, native higher filler, and
formal attachment.  The collision obstruction and the successful native
four-cells demonstrate why these stages cannot be merged.

Object-per-dimension gains five independent ranks: tuple depth (t), chain
degree (q), occurrence-kernel degree (o), Jones through-rank (r), and
coherence rank (c).  A (q=3) cycle can be a native boundary in one
(c=4) receiver, a mixed residual in another, or merely freely fillable.

The fold line now has actual kernel homology rather than a prose loss label.
The correct response to information loss is augmentation of the fine carrier,
not further quotienting.

Poly/factorization gains its first all-size rooted geometry on East
coordinates.  The forest is theorem-producing, while its lift from objects
to incidence cells remains explicitly open.

ETP and folded EML receive a stronger transfer guard: a recursive carrier
must supply not just parent syntax, but native parent actions, occurrence
multiplicity, collision witnesses, and higher attachments.  Similar-looking
trees are insufficient.

Sixteen first-class coordinates, seven guarded adapters, and seven ranked
search routes are recorded in
[`theory211-propagation.json`](theory211-propagation.json).

## 6. Formalization, search, and publication

Three Lean modules formalize the stable kernels:

- largest-coordinate depth, termination, root uniqueness, and retained
  payload of the cap forest;
- signed fibre differences and restriction of boundaries to a fold kernel;
- the implication from explicit contraction data to vanishing low homology;
- native rank-four boundaries as cycles;
- odd/even induction under a genuine native step;
- positive (H_3) residual as an obstruction to strict completion;
- separation of combinatorial, native, contraction, and formal-attachment
  authorities.

The default build exports 182 declarations from these modules with no
project axioms, placeholders, unsafe definitions, or native-decision
shortcuts.

The campaign appends:

- 192 Work/evidence receipts in six validated phases;
- 16 executable, proposal-gated grammar schemas;
- 16 typed coordinates;
- native higher cells for the cap forest, collision kernel, rank-four
  completion, and mixed residual;
- 10 ranked successor routes and their unresolved residuals.

All outputs reconstruct from the pinned Theory210 grammar and atlas, with no
historical Work replay and no automatic theorem promotion.  Publication
details are in
[`theory211-publication-panel.json`](theory211-publication-panel.json).

## 7. Ranked successor frontier

The highest-value continuation is now sharply determined:

1. **Mixed cube–theta four-cells.** Cluster the unit residual supports and
   infer incidence-complete native constructors spanning
   ((2,1,20,10)).
2. **Collision witness augmentation.** Build two-cells meeting the exact
   collision-(H_1) lower bounds, then coherent three-cells and an explicit
   homotopy.
3. **Uniform one-sided unit matching.** Lift the all-size cap forest through
   degrees one and two to prove arbitrary-rank one-sided exactness.
4. **Parity residual recurrence.** Seek a native explanation of the observed
   factor-ten pattern.
5. **Rank-five completion.** Classify the large (H_4) syzygies among native
   four-cells.

The main conceptual change is that the frontier is no longer “prove more
coherence.”  It is the interaction of two explicitly measured losses:

\[
\boxed{
\text{occurrence collision}
\quad\times\quad
\text{cube–theta mixed higher attachment}.
}
\]

That interaction is now available to both rigorous manual work and guarded
reflective search.

