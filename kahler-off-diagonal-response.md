# Off-diagonal response at the Kähler split locus

Status: developing bounded-theorem notebook. Date: 2026-09-06.

## 1. The commutator has an exact two-jet

Fix a Hermitian metric \(h\), write \(*\) for its adjoint, and put

\[
 T_\varepsilon=T_0+\varepsilon N,
 \qquad C(T)=[T^*,T]=T^*T-TT^*.
\]

Direct expansion gives the identity

\[
 \boxed{
 C(T_\varepsilon)=C(T_0)+\varepsilon L_{T_0}(N)
                    +\varepsilon^2Q(N),}
\tag{ODR.1}
\]

\[
 L_{T_0}(N)=[T_0^*,N]+[N^*,T_0],
 \qquad Q(N)=[N^*,N].
\tag{ODR.2}
\]

There are no higher terms. All three coefficients are self-adjoint and
traceless. If \(T_0\) preserves a declared block decomposition and \(N\) is
strictly off-diagonal, then \(C(T_0)\) and \(Q(N)\) are block diagonal while
\(L_{T_0}(N)\) is block off-diagonal. Thus the first response crosses the
two attachment blocks and the second response returns to them. A relative
fold must retain both coefficients; retaining only \(N\) loses its observer
order.

For the real two-dimensional fixture

\[
 T_0=\begin{pmatrix}p&0\\0&q\end{pmatrix},\qquad
 N=nE_{12},
\]

one obtains

\[
 C(T_\varepsilon)=
 \begin{pmatrix}
  -\varepsilon^2n^2&\varepsilon n(p-q)\\
  \varepsilon n(p-q)&\varepsilon^2n^2
 \end{pmatrix}.
\tag{ODR.3}
\]

The response begins linearly when \(p\ne q\), but only quadratically on the
scalar stratum \(p=q\). This rank jump is intrinsic to the chosen observer;
it is not permission to call the coupling absent. If the metric itself
depends on \(\varepsilon\), its adjoint response supplies additional terms,
so (ODR.1) is explicitly a fixed-metric theorem.

> **Freeze evidence, not ontology.**
