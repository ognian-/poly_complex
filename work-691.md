# Work 691 — Cellular distortion assembles through incidence

Status: complete. Date: 2026-09-01.

Let

\[
C_1\xrightarrow{d}C_0,
\qquad
D_1\xrightarrow{e}D_0
\]

be metric two-term chain complexes and let (F=(F_1,F_0)) satisfy

\[
F_0d=eF_1.
\]

Write the degreewise distortion forms as

\[
\Delta_k=F_k^{\mathsf T}H_kF_k-G_k.
\]

Then the graph/Sobolev energy has the exact distortion law

\[
\boxed{
E_D(F_1x)-E_C(x)
=x^{\mathsf T}\bigl(\Delta_1+d^{\mathsf T}\Delta_0d\bigr)x.}
\tag{691.1}

The degree-zero defect is not merely adjacent metadata: incidence transports
it into degree one.  This is a concrete metric gain for object per dimension.

The executable exact panel is
[`apoly/cellular_distortion_transport.py`](apoly/cellular_distortion_transport.py),
with archive
[`evidence/cellular-distortion-transport-v1.json`](evidence/cellular-distortion-transport-v1.json).

## Hodge transport

When (F_0,F_1) are invertible and the source metrics are the pullbacks

\[
G_k'=F_k^{\mathsf T}H_kF_k=G_k+\Delta_k,
\]

the adjoints satisfy

\[
e^{\dagger}F_0=F_1d^{\dagger}.
\]

Consequently both cellular Hodge operators intertwine:

\[
F_0(dd^{\dagger})=(ee^{\dagger})F_0,
\qquad
F_1(d^{\dagger}d)=(e^{\dagger}e)F_1.
\tag{691.2}

Thirty frozen rational chain isomorphisms verify the chain square, adjoint,
and both Hodge equations, together with 150 independent energy evaluations.
Every corresponding standard-unit-metric comparison fails somewhere.  The
metric must be transported; the chain map alone does not preserve Hodge
geometry.

## Boundary response and Morse reduction

For a path of (n) unit-conductance edges, eliminating its (n-1) interior
vertices gives the exact endpoint response

\[
L_{\partial}
=\frac1n
\begin{pmatrix}1&-1\\-1&1\end{pmatrix}.
\tag{691.3}

The bounded panel verifies this for (2\le n\le8).  Replacing the path by a
new unit edge produces the nonzero defect

\[
\Delta_n
=\left(1-\frac1n\right)
\begin{pmatrix}1&-1\\-1&1\end{pmatrix}.
\tag{691.4}

Assigning the surviving edge conductance (1/n) makes the boundary-response
defect vanish and preserves endpoint resistance (n).  This makes the
division of labour exact:

- Morse reduction supplies the surviving incidence;
- Schur/Kron reduction supplies its effective metric;
- the distortion form records the error if a preferred presentation metric
  is imposed instead.

Series composition is also exact:

\[
\frac{(1/m)(1/n)}{1/m+1/n}=\frac1{m+n},
\]

verified for all 36 pairs (1\le m,n\le6).

## Boundaries retained

Boundary response preserves minimized boundary energy and effective
resistance.  It does not preserve the full Laplacian spectrum: the fine path
and its two-vertex response even have different dimensions.  Likewise, a
real Hodge operator does not by itself detect integral torsion.  These remain
separate ETP and coefficient-sensitive observers.

## Reproduction

```bash
python apoly/cellular_distortion_transport.py
```

Frozen report digest:

```text
9396318957b77ac4145725adea62ba25f66c4615103106757a55359c9bf4cdbc
```
