# Work 551 — Presentation-matrix and free-resolution synthesis

Status: complete. Date: 2026-08-31.

## Outcome

Theory, Ledger, and Atlas 38 promote a nine-part scoped theorem family.  The
rank-two carrier has

\[
\pi_1=\mathbb Z,
\qquad\pi_2^{\mathrm{open}}
=\mathbb Z[z,z^{-1}]S_1\oplus\mathbb Z[z,z^{-1}]S_2,
\]

and both spherical generators survive Peiffer quotienting with their full
deck action.

Three legal contraction routes agree on the full typed resolution data:
bases, Laurent matrices, coefficient syzygies, actual (4)-cells,
basepoints, deck translates, and orientation involution.

## Two complementary resolutions

For nonzero (p),

\[
P_p=p\begin{pmatrix}1&0&1\\0&1&1\end{pmatrix}
\]

has kernel (R(-1,-1,1)), cokernel ((R/(p))^2), and Fitting ideals
((p^2),(p)).  Its actual (4)-cell gives a length-two free presentation.

For (q=z-1),

\[
H=\begin{pmatrix}2&q&0\\0&2&q\end{pmatrix},
\qquad s=(q^2,-2q,4)^T,
\]

has kernel (Rs) and determinantal support

\[
\operatorname{Supp}(\operatorname{coker}H)=V(2,z-1).
\]

This is the campaign's first essential non-Bézout, codimension-two
arithmetic–monodromy support.

## Specialization and homotopy consequence

Principal action specialization gives

\[
H_3=(\ker p(T))^2,
\qquad H_2=(\operatorname{coker}p(T))^2.
\]

Mixed ordinary augmentation instead creates

\[
(H_4,H_3,H_2)=\left(0,\mathbb Z/4,(\mathbb Z/2)^2\right),
\]

and the residue fiber at characteristic (2,z=1) has dimensions
((1,3,2)).  These are explicit nonflat base-change defects.

The actual (4)-cells kill cellular (H_3), but Whitehead's exact sequence
then gives

\[
\pi_3\cong\Gamma(\pi_2).
\]

For principal (p=2), this proves (pi_3\ne0) despite cellular (H_3=0).
For Laurent-unit (p), the universal cover is contractible and the complex
is a (K(\mathbb Z,1)).  For the mixed module, computing
(Gamma(\operatorname{coker}H)) is the central successor problem.

## Unification consequence

- poly attachments become matrices with determinantal invariants;
- fold becomes semilinear transport of a resolution fragment;
- ETP gains independent ambiguities, higher identifications, and a
  coherence among them;
- EML/action gains coupled matrix filters and stable-alternative systems;
- factorization, primes, valuations, and roots meet in Fitting support;
- object-per-dimension is realized by the (2/3/4)-cell resolution
  hierarchy;
- crossed-complex data reaches the Whitehead quadratic boundary.

Nine nonreflection panels prevent ontology collapse.

## Attacks, reopening, and publication

Thirty-six boundary attacks preserve the scoped theorems.  One constructive
boundary is retained: v4 accepts an isolated object, so v5 should add
component declarations and component-indexed identity bases.  V4 and all
predecessor evidence remain unchanged.

A standard-library reconstruction rederives twenty decisive results from
nine sealed archives without importing or replaying campaign modules.

The publication set is:

- `theory-38.md`;
- `theorem-ledger-38.json` with 38 dependency-resolved records;
- `presentation-matrix-resolution-atlas.md`;
- additive sections in `typed-complex.md` and
  `operation-fold-geometry.md`;
- `apoly/multiple_filler_resolution_capstone.py`, a read-only seal.

The capstone seals thirteen committed Works 538–550, 37 frozen artifacts,
three publications, two living updates, 38 ledger records, nine promoted
theorems, 36 attacks in 14 categories, 13 observers, nine nonreflections,
seven field fibers, and twenty independent reconstructions.

~~~text
report  Coh_poly/work551-multiple-filler-resolution-capstone/v1
digest  08cac9dcc190798e529421c08764b12efe390a3d3d8e1059a869c288f44615f5
~~~

> **Freeze evidence, not ontology.**
