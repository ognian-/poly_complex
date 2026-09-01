# Work 663 — Groupoid transfer is Morita-invariant, not literal

Status: complete. Date: 2026-09-01.

For a finite \(G\)-set \(X\), normalized averaging gives

\[
P_X=\frac1{|G|}\sum_{g\in G}\rho(g).
\]

Over characteristic zero this is the self-adjoint idempotent onto invariant
functions, and

\[
\boxed{\operatorname{tr}(P_X)=|X/G|.}
\tag{63.1}

The action groupoid retains finer information. If an orbit has \(n\) objects
and stabilizer \(H\), choosing connectors identifies its convolution algebra
with

\[
M_n(R[H]).
\tag{63.2}

Changing the presentation can change \(n\), so literal convolution-algebra
isomorphism is too rigid. What survives equivalence is the Morita class:

\[
\boxed{
R[X\mathbin{//}G]
\simeq_{\mathrm{Morita}}
\bigoplus_{[x]\in X/G}R[G_x].}
\tag{63.3}

This is the correct groupoid-level universality boundary.

Groupoid integration supplies a different scalar:

\[
\int_{X//G}1
=\sum_{[x]}\frac1{|G_x|}
=\frac{|X|}{|G|}.
\tag{63.4}

The averaging trace counts components, while groupoid mass weights them by
inverse inertia. Neither should be substituted for the other.

## Exact controls

All 546 previously sealed affine cyclic action groupoids were consumed as
frozen input. Their averaging operators are idempotent and self-adjoint, fix
every orbit indicator, have orbit-constant image, and have trace equal to the
component count. Their arrow counts agree with the matrix-over-stabilizer
block decomposition.

Thirty connected presentation controls compare an \(n\)-object groupoid with
isotropy \(C_h\) to the one-object groupoid \(BC_h\). All have mass \(1/h\)
and Morita core \(R[C_h]\); 24 have different algebra dimensions and hence
explicitly reject literal presentation invariance.

This finite result aligns with the span linearization of
[Baez–Hoffnung–Walker](https://arxiv.org/abs/0908.4305), the representation/
convolution comparison of [Kališnik](https://arxiv.org/abs/0806.1832), and
the Morita result for equivalent groupoids of
[Clark–Sims](https://arxiv.org/abs/1311.3701).

The executable certificate is
[`apoly/finite_groupoid_convolution.py`](apoly/finite_groupoid_convolution.py),
with evidence in
[`evidence/finite-groupoid-convolution-v1.json`](evidence/finite-groupoid-convolution-v1.json).

> **Freeze evidence, not ontology.**
