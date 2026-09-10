# Commuting spectral and reducible shortcut flow

Status: proved under explicit compatibility guards. Date: 2026-09-10.

## Scalar recovery

For positive scalar path energies (x_1,\ldots,x_\ell), the continuous
strictly decreasing function

\[
f(p)=\prod_i(x_i-p)-p
\]

has one zero in (0<p<\min x_i), with the boundary solution (p=0) if an
edge energy vanishes. Subtracting (p) from every path flow and assigning it
to the shortcut preserves every vertex divergence.

## Compatible commuting operator theorem

Suppose the path energy algebras, transported through the polar partial
isometries, lie in one commutative (C^*)-algebra and the support projections
match. Joint functional calculus applies the scalar root continuously on the
compact joint spectrum. The resulting positive operator (P) obeys

\[
 \prod_i(X_i-P)=P                                      \tag{CS.1}
\]

inside that commutative algebra. Compatible polar transport constructs the
new edges and shortcut, so the scalar divergence proof holds fibrewise. This
covers finite or infinite Hilbert spaces, but the common spectral algebra and
polar compatibility are load-bearing; pairwise commutation at one endpoint is
not enough.

## Reducible finite-dimensional theorem

A polystable module decomposes as

\[
 M\cong\bigoplus_\alpha S_\alpha\otimes\mathbb C^{m_\alpha}
\]

with stable (S_\alpha). Flow each stable block and take the direct sum.
Existence is canonical at the level of the polystable isomorphism class, while
metric choices retain the positive commutant and compact isotropy
(\prod_\alpha U(m_\alpha)). Calling this a unique gauge would erase the
relift stack.

> **Freeze evidence, not ontology.**
