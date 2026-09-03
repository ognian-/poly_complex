# Work 949 — a nonsplit perfectoid torsor carries the Catalan comparison

Status: complete. Date: 2026-09-03.

The executable local model is
[apoly/nonsplit_perfectoid_catalan_torsor.py](apoly/nonsplit_perfectoid_catalan_torsor.py),
with evidence in
[evidence/nonsplit-perfectoid-Catalan-torsor-v1.json](evidence/nonsplit-perfectoid-Catalan-torsor-v1.json).

## Result

Let

\[
K=\widehat{\mathbf Q_3(3^{1/3^\infty})}
\]

and let `L/K` be a nontrivial unramified quadratic extension.  Then
`Y=Spa(L,L+) -> X=Spa(K,K+)` is a finite étale Galois `C2`-torsor and hence
a v-cover.  It is nonsplit: a section would induce a `K`-algebra retraction
from the nontrivial field extension `L` to `K`.

The Čech nerve is the `C2` action groupoid, not a globally labelled identity
cover.  On

\[
\widehat M_L=\prod_{k\ge0}Lz^k,
\]

Galois conjugation is genuinely nonidentity.  Catalan convolution commutes
with it because all Catalan coefficients are integers.  Across nine finite
levels, invariants recover exactly `Mhat_K`, the descent cocycle is exact,
and the Reynolds idempotent has the expected image.  Positive-degree `C2`
cohomology vanishes because two is invertible over `K`; a characteristic-two
control retains nonzero `H1` and prevents a coefficient-free claim.

The local action, invariants, and operator descent are proved here.  The
category-valued equivalence is an instance of Anschütz–Mann's sourced
[completed-solid v-descent theorem](https://arxiv.org/abs/2403.01951),
within Scholze's [perfectoid framework](https://arxiv.org/abs/1111.4914).
No global splitting, tilting of addition, or removal of spherical
completeness is claimed.

> **Freeze evidence, not ontology.**
