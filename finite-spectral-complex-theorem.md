# Finite spectral-complex theorem

Status: proved finite theorem with explicit reconstruction boundary. Date:
2026-09-10.

## Theorem

Let `K` be a finite typed collection of objects and let `R` be any selected
symmetric family of positive-length relations between them. Relations may be
ordinary graph edges, face-poset covers, or declared rank-skipping
attachments. Form

\[
A_K=\mathbb C^K,
\qquad
H_K=\mathbb C^K\oplus\bigoplus_{\{x,y\}\in R}\mathbb C^2_{xy},
\]

represent functions by their object labels, and put one inverse-length flip
on each relation block. Then `(A_K,H_K,D_K,Gamma_K)` is a faithful even finite
spectral triple and

\[
\boxed{d_{D_K}(x,y)=d_R(x,y)}
\tag{2752.1}
\]

as an extended metric on pure states. The right side is positive weighted
shortest-path distance, including `+infinity` across components.

If a finite group acts by typed length-preserving automorphisms, it acts
unitarily and covariantly on the triple. Action plus orbit tables reconstructs
the full labelled object; restriction to the invariant algebra instead gives
the quotient-relation metric.

## The two-operator principle

The metric flag operator and the signed cellular Hodge--Dirac are not two
presentations of one finite matrix:

\[
\begin{array}{c|c|c}
&\text{flag metric }D_R&\text{cellular }d+d^\dagger\\
\hline
\text{primitive data}&\text{positive relation lengths}&\text{signed incidence coefficients}\\
\text{square}&\text{local pair weights}&\text{Hodge Laplacian}\\
\text{kernel}&\text{anchor/connection pattern}&\text{cellular homology}\\
\text{main receiver}&\text{Connes path metric}&\text{harmonic topology}
\end{array}
\]

The endpoint-pair construction is the minimal symmetric repair of the absent
scalar edge character. An adapter can carry both operators on a common typed
complex, but forgetting either creates a measured residual.

## Fold principle

Metric closure, orthogonal `PDP` compression, Laplacian Schur reduction, and
Dirac Feshbach reduction are distinct operations. A fold is exact only
relative to a named receiver. In particular, path-to-macro-edge coarsening
transfers the lost length as an attachment receipt; it is not obtained by
compressing the pair blocks.

## Evidence boundary

Nine independent receipts cover 2,313 connected and 981 disconnected graph-
weight panels, 22,563 connected pure-state pairs, 1,188 ranked simplex cell
pairs, 42 equivariant panels, scalar-action and isospectral no-go controls,
and exact series/parallel/Feshbach separators.

The theorem supplies a native finite spectral sector. It does not prove a
positive metric dimension, regularity, orientability, a cyclic fundamental
class, or Connes reconstruction. Those remain the next typed ranks.

Aggregate evidence is in
[`evidence/Finite-spectral-complex-theorem-v1.json`](evidence/Finite-spectral-complex-theorem-v1.json).

> **Freeze evidence, not ontology.**
