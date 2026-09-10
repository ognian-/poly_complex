# Spectral-Yoneda oscillation metric

Status: proved on the self-adjoint order-unit space. Date: 2026-09-10.

Let (A) be a unital (C^*)-algebra and let (pi_u) be a faithful universal
representation.  The normalized commutator-probe family is

\[
 \mathcal P(A)=\{(\pi,H,T):T=T^*,\ \|T\|\leq1\},
\qquad
 L_{\rm SY}(a)=\sup_{\mathcal P(A)}\|[T,\pi(a)]\| .       \tag{SY.1}
\]

These are bounded spectral probes, not automatically compact-resolvent
spectral triples.  On (A_{sa}),

\[
 \boxed{L_{\rm SY}(a)=\operatorname{diam}\sigma(a)
       =2\operatorname{dist}(a,\mathbb R1).}               \tag{SY.2}
\]

The upper bound follows after subtracting the spectral midpoint.  For the
lower bound, take approximate unit vectors at the two spectral endpoints in
the universal representation and a self-adjoint contraction exchanging
them.  Thus the kernel is exactly (mathbb R1), and the induced distance on
states is

\[
 d_{\rm SY}(\varphi,\psi)=\tfrac12\|\varphi-\psi\|.         \tag{SY.3}
\]

This is a genuine metric, but for infinite-dimensional (A) it generally
induces the norm topology rather than the weak-star topology and therefore
need not be a compact quantum metric.

## Two exact charts

For (A=\mathbb C^m), (L_{\rm SY}(a)=\max_i a_i-\min_i a_i), witnessed by
the flip between extreme coordinates.  State distance is total variation;
distinct pure states have distance one.

For (A=M_2(\mathbb C)), write

\[
 a=c1+r\cdot\sigma,
 \qquad \rho_n=\tfrac12(1+n\cdot\sigma).
\]

Then (L_{\rm SY}(a)=2|r|), and pure states on the Bloch sphere satisfy

\[
 d_{\rm SY}(\rho_n,\rho_m)=\frac{|n-m|}{2}.                \tag{SY.4}
\]

The commutative chart gives total variation; the matrix chart gives half the
Bloch chord.  The same receiver is therefore not secretly a graph metric.

## No natural compact-resolvent section

A choice of one Dirac (D_\pi) for every representation, natural under
unitary intertwiners and countable direct sums, cannot have compact resolvent
on every nonzero representation.  Indeed,

\[
 D_{\pi^{\oplus\infty}}=D_\pi^{\oplus\infty};
\]

every nonzero singular value of its resolvent occurs with infinite
multiplicity.  Hence the resolvent is not compact.  This is independent of
whether the finite probe is commutative or noncommutative.

The repair is not to select a canonical Dirac.  Keep the Grothendieck
fibration of pointed probes ((\pi,H,T)	o(\pi,H)), with morphisms required
to intertwine both (pi) and (T).  Its total family is jointly faithful,
normalized, and functorially transported by star-isomorphisms, while compact-
resolvent spectral triples remain a guarded subcategory.

> **Freeze evidence, not ontology.**
