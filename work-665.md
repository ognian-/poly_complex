# Work 665 — The profinite cylinder commutant is a completed kernel algebra

Status: complete. Date: 2026-09-01.

Let

\[
G=\varprojlim_n G_n
\]

be a profinite group with finite quotients. Its locally constant observables
are

\[
C_{\mathrm{lc}}(G)=\varinjlim_n\operatorname{Fun}(G_n,R).
\]

If an operator \(T\) commutes with translations, it preserves each finite-
level subspace: a function invariant under an open subgroup remains invariant
under that subgroup after applying \(T\). Work 658 therefore supplies a
unique kernel \(\nu_n\in R[G_n]\) at every level. Compatibility of the
restrictions forces

\[
(\pi_{m,n})_*\nu_m=\nu_n.
\]

Conversely, any such compatible kernel family defines a well-defined
equivariant operator on cylinder functions. Hence

\[
\boxed{
\operatorname{End}_G(C_{\mathrm{lc}}(G))
\cong
\varprojlim_n R[G_n]^{\mathrm{op}}.}
\tag{65.1}

This is the exact profinite form of regular convolution universality. The
right side is the cylinder completed group algebra
\(R[[G]]_{\mathrm{cyl}}\).

Every continuous character factors through a finite quotient. Its transfer
multiplier is stable under refinement because Fourier evaluation commutes
with kernel pushforward.

## Distribution, measure, and analysis remain separated

A compatible kernel family is algebraically a cylinder distribution.
Positivity and mass one make it a cylinder probability measure. Uniform
variation bounds and completion to operators on \(C(G)\) or \(L^2(G)\)
require additional analysis.

Thus equation (65.1) does not claim universality for arbitrary bounded
Fourier multipliers, oscillatory distributions, or path-integral limits.

## Controls

The \(2\)- and \(3\)-power towers were extended through depth six. Four
formula families—identity, unit shift, nearest-neighbour, and Haar—extend at
every depth; three additional signed families per prime are explicitly only
bounded controls. Across 84 kernel levels and 210 quotient bonds, every
kernel pushforward, transfer/pullback intertwiner, and 4,557 continuous-
character multiplier comparisons succeeds. The levels contain 1,218
continuous finite characters in total.

The Haar sector retains the cylinder integration proved in Work 650 and its
reference on compatible Haar systems, while no analytic completion is
silently imported.

The executable certificate is
[`apoly/profinite_transfer_completion.py`](apoly/profinite_transfer_completion.py),
with evidence in
[`evidence/profinite-transfer-completion-v1.json`](evidence/profinite-transfer-completion-v1.json).

> **Freeze evidence, not ontology.**
