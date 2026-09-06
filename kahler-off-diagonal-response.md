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

## 2. Source mass sees a positive transverse Hessian

Let \(T_0\) be normal at the fixed metric, so \(C(T_0)=0\), and let
\(z=x+iy\) with \(y>0\). The source mass in this degree-zero block is

\[
 \mathfrak m_z(C)=\operatorname{Tr}
 \sqrt{(xI+C)^2+y^2I}=\operatorname{Tr}f(C),
 \qquad f(u)=\sqrt{(x+u)^2+y^2}.
\tag{ODR.4}
\]

Because \(f''(0)=y^2/|z|^3>0\), (ODR.1), cyclicity of trace, and
\(\operatorname{Tr}L=\operatorname{Tr}Q=0\) give

\[
 \boxed{
 \mathfrak m_z(C(T_\varepsilon))
 =d|z|+\frac{y^2}{2|z|^3}\operatorname{Tr}(L^2)\varepsilon^2
 +O(\varepsilon^3).}
\tag{ODR.5}
\]

If \(L=0\), the next possible term is

\[
 \boxed{
 \mathfrak m_z(C(T_\varepsilon))
 =d|z|+\frac{y^2}{2|z|^3}\operatorname{Tr}(Q^2)\varepsilon^4
 +O(\varepsilon^6).}
\tag{ODR.6}
\]

Consequently every direction with \(L\ne0\), or with \(L=0\) and
\(Q\ne0\), strictly raises mass near the normal split point. If both vanish,
the commutator is identically zero along that direction and this observer is
constant.

For (ODR.3), the quadratic coefficient is

\[
 \frac{y^2n^2(p-q)^2}{|z|^3},
\]

and on \(p=q\) the quartic coefficient is
\(y^2n^4/|z|^3\). Thus the rank jump found in Work 1587 is visible as a
Hessian-to-fourth-jet transition. This proves local convex response at a
fixed metric. It does **not** yet prove that the source metric flow points
down this transverse coordinate.

> **Freeze evidence, not ontology.**
