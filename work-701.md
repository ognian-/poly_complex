# Work 701 — Reflection finds a rooted affine window and an orientation lift

Status: complete. Date: 2026-09-01.

A fixed typed query grammar was applied to literal rows already frozen by
Works 693, 694, 697, and 699.  The search surfaced six candidates but ingested
none.  A separate implementation, importing no search code, reconstructed
the finite panels and checked the two algebraic candidates over generic
polynomial rings.  All six survived: four as bounded associahedral theorems
and two as generic two-dimensional Hodge/conformal theorems.

Candidate generation is in
[`apoly/reflective_observer_candidates.py`](apoly/reflective_observer_candidates.py),
with archive
[`evidence/reflective-observer-candidates-v1.json`](evidence/reflective-observer-candidates-v1.json).
Independent checking is in
[`apoly/reflective_observer_checker.py`](apoly/reflective_observer_checker.py),
with archive
[`evidence/reflective-observer-checker-v1.json`](evidence/reflective-observer-checker-v1.json).

## The five-facet rooted affine window

For a diagonal (d=(i,j)), Work 694 orders the two cut polygons.  The second
factor has size

\[
q=n-(j-i)+1.
\]

Across all 84 comparisons, and for each of GKZ, Loday, and kinematic
coordinates independently, the checker finds the exact biconditional

\[
\boxed{
\text{canonical labelled facet map is affine}
\iff q\le4
\iff j-i\ge n-3.}
\tag{701.1}
\]

For every (n=5,6,7), this selects exactly five diagonals:

\[
W_n={
(0,n-3),(0,n-2),(1,n-2),(1,n-1),(2,n-1)
}.
\tag{701.2}

The family-independence is new.  The three realizations disagree strongly on
metric defects, edge profiles, and isometries, yet they share the same affine
attachment gate.  This points to their common rooted interval/triangulation
placement frame rather than to Euclidean coincidence.

The asymmetry is informative.  A facet with factor sizes ((3,5)) fails while
the reversed ((5,3)) attachment succeeds.  “Contains an ear” is therefore
too coarse; the ear's attachment side and rooted placement matter.

This remains a bounded theorem.  Equation (701.1) is not promoted beyond the
three tested polygon sizes, but it gives a sharply posed all-(n) conjecture
and a likely induction target through chosen-ear embeddings.

## The symmetry intersection

For (n=6,7), the stabilizer of (W_n) inside (D_n) has order two.  Fresh
dihedral reconstruction shows that this is exactly the stabilizer retained
by each full Euclidean metric realization:

```text
affine window: 2
GKZ metric:    2
Loday metric:  2
kinematic:     2
```

At (n=5), all five facets happen to be affine, so their set has full
order-ten symmetry while each Euclidean metric already has stabilizer two.
The symmetry intersection therefore becomes visible only when facet
dimension reaches two.

Canonical residues behave oppositely.  For every (n=4,ldots,7), they exist
on all diagonals and their labelled set has full stabilizer (2n).  Hence the
same associahedron carries a precise symmetry filtration:

\[
\boxed{
\text{canonical boundary recursion: }D_n
\quad\longrightarrow\quad
\text{rooted affine/metric placement: }C_2.}
\tag{701.3}
\]

This is a concrete instance of the witnessed-fold distinction between
content and placement.  The boundary operation is dihedrally uniform; the
selected realization chart remembers a root.

## Hodge transport detects the orientation forgotten by Gram data

Let

\[
A=\begin{pmatrix}a&b\\c&d\end{pmatrix},
\qquad
J=\begin{pmatrix}0&-1\\1&0\end{pmatrix}.
\]

The independent checker solves the generic commutator ideals:

\[
JA=AJ
\iff c=-b, d=a,
\tag{701.4}
\]

and

\[
JA=-AJ
\iff c=b, d=-a.
\tag{701.5}
\]

These are the orientation-preserving and orientation-reversing real
conformal components.  Exact primary decomposition of the conformal ideal
finds those two planes plus one complex isotropic component; the latter has
no nonzero real point.

Parameterize the two real components by

\[
P(p,q)=
\begin{pmatrix}p&-q\\q&p\end{pmatrix},
\qquad
R(p,q)=
\begin{pmatrix}p&q\\q&-p\end{pmatrix}.
\]

Then

\[
P^{\mathsf T}P
=R^{\mathsf T}R
=(p^2+q^2)I,
\tag{701.6}
\]

so both have exactly the same pullback Gram and distortion form.  But

\[
\begin{array}{c|cc}
&P&R\\\hline
\det&+(p^2+q^2)&-(p^2+q^2)\\
\operatorname{cof}&P&-R\\
\text{Hodge relation}&JP=PJ&JR=-RJ.
\end{array}
\tag{701.7}
\]

Thus Work 690's Gram reconstruction is complete for metric geometry but not
for orientation.  The Hodge/cofactor adapter adds exactly the missing sign.
For an orientation-preserving conformal map, generator and syzygy fibres may
use the same action.  For an orientation-reversing conformal map, the
syzygy-side action acquires a minus sign.  For a general nonconformal map,
the full cofactor action from Work 699 is required.

## Consequences and reopening

Reflection did more than confirm prior claims:

- it found a family-independent rooted affine window hidden in 84 rows;
- it linked that window to the exact symmetry lost by Euclidean realization;
- it showed canonical residue factorization lives above that symmetry loss;
- and it identified orientation as the precise datum that Hodge/cofactor
  transport restores beyond the Gram packet.

The strongest next mathematical reopening is an all-(n) proof or
counterexample for (701.1) in each realization family, with chosen-ear maps
used as induction adapters.  The strongest structural reopening is an
orientation-enriched distortion packet in which the cofactor representation
is carried beside the Gram cocycle.

## Reproduction

```bash
PYTHONPATH="$PWD/apoly" python -c \
  'import reflective_observer_candidates as m; m.self_check()'

PYTHONPATH="$PWD/apoly" sage -c \
  'import reflective_observer_checker as m; m.self_check()'
```

Frozen report digests:

```text
candidate search  cfb07830e08e6a944940ae66efb8cccd3d95c337637633be4d9e802484b5239c
independent check 15bd6d033801c1ad009a8eece5117b2ffa099d0c17d774f173ef04151ff0cce0
```
