# Theory 212 — Signed collision cylinders, mixed-shell geometry, and horizontal completion

Theory212 resolves the interaction frontier left by Theory211.  It does not
fill the remaining mixed classes by decree.  Instead, it first repairs the
lossy occurrence-to-incidence fold by an explicit integral cylinder, then
lifts the already-native rank-four cells across that repair, and finally
studies the mixed residuals as addressed geometric shells.

The result separates three mechanisms which previously appeared in the same
homology group:

\[
\boxed{
\text{vertical occurrence collisions}
\;;\;
\text{horizontal mixed shells}
\;;\;
\text{rank-five syzygies}.
}
\]

The vertical part is now explicitly contractible.  The horizontal part is
preserved exactly.  Hence the residual ranks

\[
H_3=(2,1,20),\qquad H_4=(0,22,352)
\]

at \(TL_5,TL_6,TL_7\) are not artifacts of the fold.

## 1. The signed collision cylinder

Let \(F_\bullet\to C_\bullet\) be the signed fold from the fine occurrence
complex to the coarse incidence complex, and let

\[
K_i=\ker(F_i\to C_i).
\]

Theory211 measured nonzero homology in this kernel.  Theory212 augments the
fine carrier rather than quotienting away that information:

\[
A_2=F_2\oplus sK_1,
\qquad
A_3=F_3\oplus sK_2\oplus T_3,
\qquad
A_4=B_4.
\]

Here:

- \(sK_1\) consists of edge-fibre collision prisms;
- \(sK_2\) consists of witness-collision coherences;
- \(T_3\) consists of corrected lifts of coarse theta cells missing from the
  fine fold image;
- \(B_4\) consists of collision barrels.

A chosen lift of a missing theta boundary generally fails to close by an
element of \(K_1\).  Its vertical correction produces an honest cycle.  Once
degree three is surjective, a signed difference \(r\) in a degree-three fold
fibre is not generally closed; its barrel boundary is instead

\[
\boxed{r-h_2d(r)}.
\]

This is the smallest correction compatible with the lower contraction.  On
the resulting kernel, the constructed maps satisfy

\[
dh+hd=\operatorname{id}
\]

on every addressed basis element through degree three.  The barrel columns
are independent, so the new top \(H_4\) also vanishes.  Thus the augmented
fold is an explicit integral homotopy equivalence to the coarse complex in
the constructed range.

The exact finite profiles are:

| client | edge prisms | witness coherences | theta lifts | barrels | cylinder \((b_0,\ldots,b_4)\) |
|---:|---:|---:|---:|---:|---:|
| \(TL_3\) | 2 | 0 | 0 | 0 | \((0,0,1,0,0)\) |
| \(TL_4\) | 3 | 3 | 0 | 0 | \((0,0,1,0,0)\) |
| \(TL_5\) | 42 | 91 | 12 | 62 | \((0,0,1,14,0)\) |
| \(TL_6\) | 88 | 291 | 24 | 340 | \((0,0,1,103,0)\) |
| \(TL_7\) | 722 | 3212 | 144 | 5324 | \((0,0,1,1065,0)\) |

The construction is finite and exact for these clients.  Its algebraic cone
kernel is formalized abstractly, but an arbitrary-rank Temperley--Lieb
instantiation is still a successor problem.

Exact registries and contraction checks are in
[`theory212-collision.json`](theory212-collision.json).

## 2. Native completion commutes with fold repair

Every native four-cube or theta prism from Theory211 has a coarse boundary
cycle \(z\).  A chosen degree-three section can again acquire a vertical
boundary.  Theory212 corrects it by

\[
\boxed{\widetilde z=s_3(z)-h_2d(s_3(z)).}
\]

The correction projects to zero, so \(\widetilde z\) is closed and retains
the declared coarse image.  Combining these horizontal lifts with the
vertical barrels gives the collision/native totalizer:

| client | barrels | lifted cubes | lifted theta prisms | \(\operatorname{rk}d_4\) | totalizer \((b_0,\ldots,b_4)\) |
|---:|---:|---:|---:|---:|---:|
| \(TL_3\) | 0 | 0 | 0 | 0 | \((0,0,1,0,0)\) |
| \(TL_4\) | 0 | 0 | 0 | 0 | \((0,0,1,0,0)\) |
| \(TL_5\) | 62 | 8 | 4 | 74 | \((0,0,1,2,0)\) |
| \(TL_6\) | 340 | 96 | 28 | 442 | \((0,0,1,1,22)\) |
| \(TL_7\) | 5324 | 1233 | 164 | 6369 | \((0,0,1,20,352)\) |

The last column agrees exactly with the Theory211 completed coarse receiver.
This is stronger than a Betti-number coincidence: every lifted boundary is
closed, every image is registered, and the vertical kernel has an explicit
contraction.

It follows that the surviving \(H_4\) ranks \(22\) and \(352\) are entirely
horizontal.  They are relations among native four-cubes and theta prisms,
not unresolved occurrence collisions.  The next rank-five problem is
therefore sharply localized.

Exact evidence is in
[`theory212-completion.json`](theory212-completion.json).

## 3. Residual classes as mixed geometric shells

For every surviving integral \(H_3\) representative, Theory212 retains the
actual cube and theta facets, vertices, shared two-faces, orientation
coefficients, relative/deep faces, connectivity, and support homology.  This
turns a residual vector into an incidence-resolved shell rather than a bare
rank.

The two \(TL_5\) generators already separate decisively:

| shell | facets | cube/theta | \(f\)-vector | absolute Betti profile | conclusion |
|---|---:|---:|---:|---:|---|
| small | 8 | 4/4 | \((12,22,18,8)\) | \((1,0,0,1)\) | integral homology three-sphere |
| large | 30 | 26/4 | \((33,81,82,30)\) | \((1,0,4,1)\) | not a regular-cell boundary |

The small shell is a relative pseudomanifold and its colored
facet-incidence automorphism group has order \(24\).  This is strong boundary
evidence, but not filler provenance.  The large shell retains rank-four
\(H_2\), so it fails even the homology-sphere necessity test.

The \(TL_6\) generator is genuinely relative: it has twelve uncancelled deep
boundary faces and relative Betti profile \((0,0,1,1)\).  At \(TL_7\), all
twenty support shells are connected and thirteen pass the relative
pseudomanifold test.  None is automatically promoted to a cell.

The resulting Work2 ladder is now concrete:

1. **observer zero:** a residual representative is a cycle;
2. **free fill:** one may formally attach a generator with that boundary;
3. **boundary admissible:** the small shell passes a necessary homology test;
4. **native fill:** an incidence-complete filler with receiver provenance is
   still absent for every mixed residual shell.

Exact shell data are in
[`theory212-shells.json`](theory212-shells.json).

## 4. Planar contexts explain only part of the parity towers

Cap and cup insertion were tested as chain maps, not inferred from a rank
pattern.  Exactly four extreme corner contexts preserve the full registered
chain complex and every native \(d_4\) cell.

For \(TL_5\to TL_7\), those complete contexts span rank \(8\) of the target
rank \(20\).  Allowing support-local contexts raises the span to \(12\),
leaving a primitive quotient of rank \(8\).  For \(TL_6\to TL_8\), complete
and support-local contexts both span rank \(4\) of \(10\), leaving rank
\(6\).

\[
\boxed{
20=12+8,
\qquad
10=4+6.
}
\]

Thus planar context propagation is real and substantial, but the observed
factor-ten pattern is not mere replication of the lower-rank cores.  The
complements \(8\) and \(6\) are new search targets, retained independently
of basis choices by quotient rank.

## 5. Consequences for the unified lineages

**Fold.**  The collision residual has progressed from a loss label to an
explicit integral resolution.  Fine occurrence information can be retained
while recovering the coarse homotopy type.

**Work2.**  Observer vanishing, free attachment, boundary admissibility, and
native realization are now exercised by distinct exact examples in one
carrier.  A homology sphere is deliberately not conflated with a ball.

**Object per dimension.**  Five axes are independently addressable:
ordinary chain degree \(q\), vertical suspension degree \(v\), relative
stratum flag \(r\), planar context position \(p\), and filler authority
\(a\).  Relative dimension now records both attachment location and the
kind of evidence available there.

**Poly/factorization.**  Cap/cup contexts provide four native corner copies
and exact orbit ranks, while the primitive quotient proves that the residual
does not factor completely through them.

**ETP/EML.**  The cylinder gives a reusable proposal for folded trees and
DAGs: retain signed occurrence fibres, adjoin witness coherences, repair
missing targets, and attach barrels only to corrected closed differences.
This is a guarded adapter, not yet a transfer theorem outside the
Temperley--Lieb receiver.

The campaign adds sixteen first-class coordinates, eight guarded adapters,
sixteen executable schemas, and ten ranked successor routes.  Details are in
[`theory212-propagation.json`](theory212-propagation.json).

## 6. Formalization and publication

Three Lean modules formalize the reusable algebraic kernels:

- the cone contraction in degrees one through three;
- collision-barrel closure and corrected-lift image preservation;
- the strict distinction among observer, free, admissible, and native
  authority;
- primitive-context complements and horizontal \(H_4\) localization;
- the exact totalizer ranks \(74,442,6369\).

The default project build exports 239 declarations with no project axioms,
placeholders, unsafe definitions, or native-decision shortcuts.  The only
reported axioms are the accepted foundational Lean axioms.

The campaign publishes 192 Work/evidence receipts in six semantic phases,
with an independent exact reconstruction of all four main artifacts.  The
append-only grammar and atlas delta validates against pinned Theory211
parents, introduces no historical replay, and performs no automatic
promotion.  Publication details are in
[`theory212-publication-panel.json`](theory212-publication-panel.json).

## 7. Ranked successor frontier

The evidence orders the next campaign as follows:

1. **Horizontal rank-five syzygies.**  Construct native five-cells for the
   \(22\) and \(352\) relations among lifted four-cells.
2. **Small-shell filler provenance.**  Seek an actual four-ball constructor
   for the eight-facet mixed homology sphere.
3. **Primitive context complement.**  Classify the unexplained ranks \(8\)
   and \(6\), rather than fitting the visible factor-ten sequence.
4. **Planar-operadic context theorem.**  Promote the four finite corner maps
   to an all-size native statement.
5. **All-size collision cylinder.**  Instantiate the signed basis-fold
   contraction uniformly in rank.
6. **Shell symmetry and adjacent transfer.**  Decompose mixed residuals under
   oriented context actions, then test guarded ETP/EML, associahedral, and
   Coxeter--Hecke receivers.

The strongest change in viewpoint is therefore:

\[
\boxed{
\text{repair the information-losing fold vertically,}
\quad
\text{then study the surviving geometry horizontally.}
}
\]

Theory212 makes that separation exact, computable, formally reusable, and
available to the global relation atlas without prematurely freezing the
remaining mixed shells into an ontology.
