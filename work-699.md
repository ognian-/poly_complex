# Work 699 — The Koszul gap is a missing coefficient Hodge cell

Status: complete. Date: 2026-09-01.

Work 69 found an exact gap: the eight associahedral graph cycles map to zero
in the single minimal Koszul-syzygy coordinate.  Adding metric and analytic
observers could have closed that gap, left it mysterious, or revealed why it
exists.  The third outcome occurs.

Every genuine vertex-potential observer remains a coboundary and therefore
vanishes on graph cycles.  The missing polynomial syzygy instead lives in an
oriented two-dimensional **coefficient fibre**.  It is exactly the Hodge
quarter-turn of the two minimal defect generators.

The executable certificate is
[`apoly/koszul_hodge_observer.py`](apoly/koszul_hodge_observer.py),
with archive
[`evidence/koszul-hodge-observer-v1.json`](evidence/koszul-hodge-observer-v1.json).

## Why stacking potentials cannot work

Let (B:C_1\to C_0) be the associahedral incidence matrix and let the columns
of (Z) be a graph-cycle basis.  Since

\[
BZ=0,
\]

every potential (P:C_0\to V), scalar or vector valued, satisfies

\[
\boxed{(PB)Z=0.}
\tag{699.1}
\]

This single identity covers several apparently different failures:

- Work 69's polynomial flip defects are (-PB);
- coordinate displacements in all three (K_5) realizations of Work 693 are
  (PB); and
- the raw EML value differences of Work 698 telescope around their pentagon
  despite all five edges being nonzero.

The exact metric panel gives zero displacement-cycle matrices for GKZ,
Loday, and kinematic coordinates.  Squared edge lengths do produce seven
nonzero signed pairings with the eight selected cycle coordinates, but this
does not evade (699.1): squared length is unchanged rather than negated when
an edge is reversed, so it is not an additive (1)-cochain and is not used
as a chain map.

Thus the old rank-zero map is recovered rather than overwritten:

\[
\mathbb Z^8\longrightarrow R
\quad\text{is still zero, with cokernel rank }1.
\tag{699.2}
\]

## The Hodge–Koszul identity

Put

\[
u=a-1,
\qquad
v=b-1,
\qquad
g=\begin{pmatrix}u\\v\end{pmatrix},
\qquad
J=\begin{pmatrix}0&-1\\1&0\end{pmatrix}.
\]

The minimal Koszul complex is

\[
R\xrightarrow{d_2}R^2\xrightarrow{d_1}R,
\qquad
d_1=\begin{pmatrix}u&v\end{pmatrix},
\quad
d_2=\begin{pmatrix}-v\\u\end{pmatrix}.
\]

But now

\[
\boxed{d_2(1)=Jg=*g.}
\tag{699.3}
\]

Consequently

\[
d_1d_2=g^{\mathsf T}Jg=0,
\qquad
J^2=-I,
\qquad
J^{\mathsf T}J=I,
\qquad
\|d_2(1)\|^2=\|g\|^2.
\tag{699.4}
\]

The formerly invisible generator is therefore the oriented normal to the
defect-generator vector.  It is invisible to constant associahedral
incidence because its boundary has polynomial weights ((-v,u)), not fixed
(0,\pm1) coefficients.

This gives object-per-dimension a concrete job.  A coefficient (2)-cell
carries orientation area; its weighted boundary is the degree-one Koszul
syzygy, whose next boundary is the degree-zero ideal relation.  The old graph
faces do not secretly supply this cell—the coefficient fibre does.

## Covariance and metric distortion

For an arbitrary (2\times2) generator change (A), let

\[
\operatorname{cof}(A)=\det(A)A^{-\mathsf T}
\]

when (A) is invertible; the cofactor is polynomially defined even without
that assumption.  Exact symbolic calculation gives

\[
\boxed{JA=\operatorname{cof}(A)J.}
\tag{699.5}
\]

So defect generators transform covariantly by (A), whereas their Koszul
normal transforms by the cofactor representation.  Naively applying the same
(A) to both commutes with (J) for the identity, a quarter-turn, and a
uniform scale, but fails with rank-two mismatch for a shear, anisotropic
scale, and orientation swap.  The cofactor law is exact in all six cases.

This also connects directly to the metric campaign.  With

\[
\Delta_A=A^{\mathsf T}A-I,
\]

the syzygy-side distortion is

\[
\boxed{
\Delta_{\operatorname{cof}(A)}
=J\Delta_AJ^{-1}.}
\tag{699.6}
\]

Hence generator and syzygy distortions have the same spectrum, and
(det\operatorname{cof}(A)=det A) in dimension two.  The orientation cell
therefore binds the Koszul differential, Hodge duality, volume Jacobian, and
metric distortion without identifying the coefficient-fibre metric with the
Euclidean metric of an associahedron realization.

## Verdict on the old gap

The graph-cycle comparison gap is not closed: it is explained and given a
minimal reopening.

\[
\boxed{
\text{associahedral incidence cycles}
\quad\perp\quad
\text{coefficient-fibre Hodge/Koszul cell}.}
\]

Their direct sum would see both directions, but only if the new cell and its
polynomial boundary are explicitly attached.  This is precisely “freeze
evidence, not ontology”: metrics did not force a false graph-cycle theorem;
they revealed the missing carrier and its exact transformation law.

## Reproduction

```bash
PYTHONPATH="$PWD/apoly" sage -c \
  'import koszul_hodge_observer as m; m.self_check()'
```

Frozen report digest:

```text
894e20634aeb79ecba2aed0d43aeddcae7660ba285aa59400cc84c0044e32aff
```
