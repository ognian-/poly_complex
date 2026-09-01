# Work 668 — Quadratic transfer is part of a finite Weil package

Status: complete. Date: 2026-09-01.

For a discriminant quadratic module \((A,b,q)\), let

\[
(Sf)(x)=|A|^{-1/2}\sum_y e^{-2\pi i b(x,y)}f(y),
\qquad
(Tf)(x)=e^{\pi i q(x)}f(x).
\]

The perfect pairing and quadratic refinement give

\[
S^2=J,\qquad S^4=1,\qquad
(ST)^3=\gamma(q)S^2,
\tag{68.1}
\]

where \(Jf(x)=f(-x)\) and

\[
\gamma(q)=|A|^{-1/2}\sum_xe^{\pi i q(x)}.
\]

Since \(|\gamma(q)|=1\), these are the projective modular relations of the
finite Weil package. In the 120 positive-definite even rank-two lattice
sources, \(\gamma(q)=i\), as predicted by the signature form of Milgram's
formula.

## The transfer is no longer isolated

Let \(C_w\) be convolution by \(w(x)=e^{\pi iq(x)}\), and let
\(G(q)=\sum_xw(x)\). Completion of the square now becomes the operator
identity

\[
\boxed{S C_w S^{-1}=G(q)T^{-1}.}
\tag{68.2}

Thus the unitary quadratic transfer from Work 647 is a Fourier conjugate of
the inverse phase operator. Action, spectrum, and transfer are three views of
one finite Weil representation rather than disconnected observations.

The canonical scalar \(q\)-isometries also give an averaging projector. It is
self-adjoint, idempotent, and commutes with \(S,T,C_w\) in every panel. This
is a genuine source-derived arithmetic correspondence, although only the
scalar subgroup—not the full isometry group—was computed.

## Factorization boundary

The entire Weil package is determined by the Gram/discriminant form. It is
therefore constant on every integral embedding fibre with fixed Gram and
cannot distinguish the embedding collisions found in Work 649. It enriches
the semantics of the Gram object but does not improve its reflection power.

A classical Hecke algebra would require declared correspondences between
different arithmetic objects. Isometry averaging on one discriminant module
does not supply those correspondences, so “Hecke” remains an explicit future
candidate rather than a promotion.

The certificate verifies 92,266 Fourier entries, 120 projective modular
relations, 120 transfer/phase conjugacies, 120 isometry projectors, and the
bounded factorization intersection. The finite Weil formulas are consistent
with [Strömberg's construction](https://arxiv.org/abs/1108.0202), while the
discriminant-form boundary remains grounded in
[Nikulin](https://doi.org/10.1070/IM1980v014n01ABEH001060).

The executable certificate is
[`apoly/arithmetic_weil_transfer.py`](apoly/arithmetic_weil_transfer.py),
with evidence in
[`evidence/arithmetic-Weil-transfer-v1.json`](evidence/arithmetic-Weil-transfer-v1.json).

> **Freeze evidence, not ontology.**
