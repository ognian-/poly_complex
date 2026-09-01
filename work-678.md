# Work 678 — Polyhedral response and metric-aware reduction

Status: complete. Date: 2026-09-01.

The poly complex supplies the first non-tautological realization of the
residual metric fold.  If a positive-semidefinite cellular operator is split
into retained cells \(B\) and interior cells \(I\), then

\[
L_{\mathrm{eff}}
=L_{BB}-L_{BI}L_{II}^{-1}L_{IB}
\tag{678.1}
\]

when the interior block is invertible, with Work 677's harmonic version when
it is not.  For every retained value \(u\),

\[
u^{\mathsf T}L_{\mathrm{eff}}u
=\min_v
\begin{pmatrix}u\\v\end{pmatrix}^{\!\mathsf T}
L
\begin{pmatrix}u\\v\end{pmatrix}.
\tag{678.2}
\]

Thus (678.1) preserves the energy response seen at the retained cells.  On
graph Laplacians it is the exact Dirichlet-to-Neumann/Kron response and
preserves every effective resistance between retained vertices.

## Morse and metric folds are complementary

A path of \(n\) unit edges can be reduced by live unit-pivot Morse
cancellations to one incidence column

\[
\begin{pmatrix}-1\\1\end{pmatrix}.
\]

The topology and chain incidence are exact, but a unit metric on that coarse
edge has resistance one.  The source path has resistance \(n\), and its
effective conductance is \(1/n\).  The Schur response transfers precisely
that conductance to the coarse edge.

For the four-edge control:

```text
Morse coarse incidence       (-1,1)
unit coarse resistance       1
source/effective resistance  4
transferred conductance      1/4
```

So discrete Morse reduction says which cells may disappear; the residual
metric fold says what response must be attached to the survivors.  Neither
subsumes the other.

## Cellular Hodge transport

Five supplied simplicial complexes verify \(d^2=0\), Hodge-nullity/Betti
agreement, and generalized response reconstruction in every nontrivial
degree.  Under a chain isomorphism \(F\), pulling back the Gram matrix

\[
G'_k=F_k^{\mathsf T}G_kF_k
\]

makes the Hodge operators conjugate exactly.  Replacing \(G'_k\) by the unit
metric changes Hodge moments in explicit controls, recovering Work 616's
presentation boundary in a new cellular corpus.

## Subdivision control

The square-to-two-triangles chain map is exact, but its top map
\(T_2=(1,1)^{\mathsf T}\) satisfies

\[
T_2^{\mathsf T}T_2=2.
\]

The unit Hodge square fails.  In the retained/difference basis
\((1,1),(1,-1)\), the refined top metric splits as

\[
G_{\mathrm{eff}}=(2),\qquad G_V=(2),\qquad A=0.
\]

The factor two is therefore not noise: it is the effective metric of the
coarse cell, while the difference chain is its vertical residual.

The executable construction is
[`apoly/polyhedral_metric_response.py`](apoly/polyhedral_metric_response.py),
with evidence in
[`evidence/polyhedral-metric-response-v1.json`](evidence/polyhedral-metric-response-v1.json).

> **Freeze evidence, not ontology.**
