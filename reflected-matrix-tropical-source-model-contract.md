# Reflected matrix--tropical source and model contract

Status: frozen. Date: 2026-09-07.

## 1. Source authority

The Kähler source is Haiden--Katzarkov--Kontsevich--Pandit,
[*Towards Categorical Kähler Geometry*](https://arxiv.org/abs/2609.00978v1),
version 1.  Three statements are imported literally in scope:

1. for a degree-zero quiver representation,
   \[
   \Omega_{\rm src}=\sum_{e\in Q_1}[\rho(e)^*,\rho(e)]
      +\sum_{v\in Q_0}z_v\rho(e_v);                         \tag{RMS.1}
   \]
2. the mass and metric flow are
   \[
   m=\operatorname{tr}|\Omega|,\qquad
   h^{-1}\dot h=-\arg\Omega;                               \tag{RMS.2}
   \]
3. BGP reflection at a sink uses the kernel in (5.8), changes the dimension
   vector by the simple-root formula, and identifies the indicated Kähler
   quotients under the hypotheses of Theorem 5.10.

Question 5.18 asks whether (RMS.1--2) decrease mass in general.  The paper
does not identify this flow with any flattened adjacency surrogate, and the
campaign will not do so.

## 2. Four oriented \(A_3\) charts

The vertices are always ordered \((1,2,3)\).  The four orientations are

\[
 1\to2\to3,\quad 1\leftarrow2\leftarrow3,\quad
 1\leftarrow2\to3,\quad 1\to2\leftarrow3.                  \tag{RMS.3}
\]

For an arrow \(e:i\to j\) of amplitude \(x_e\), use the global block
\(R_e=x_eE_{ij}\), the incidence column \(b_e=e_j-e_i\), and
\(\beta_e=|x_e|^2h_i/h_j\).  Then

\[
 [R_e^*,R_e]=\beta_e(E_{jj}-E_{ii}),\qquad
 K_{\rm src}=\sum_e[R_e^*,R_e]=\operatorname{diag}(B\beta).\tag{RMS.4}
\]

For a common \(z=x+iy\), \(y>0\), put

\[
 \Omega_{\rm src}=zI+K_{\rm src},\quad
 \theta=\arg(z\mathbf1+B\beta),\quad
 (\log\beta)'=B^T\theta.                                  \tag{RMS.5}
\]

This is a scalar dimension-\((1,1,1)\) source chart.  Higher vertex ranks,
unequal central parameters, complexes, and arbitrary metrics are outside it.

## 3. Flattened adjacency is a different observer

Let \(T=\sum_eR_e\).  Its curvature is

\[
 K_{\rm flat}=[T^*,T]
 =K_{\rm src}+R_{\rm cross},                               \tag{RMS.6}
\]

\[
 R_{\rm cross}=\sum_{e\ne f}(R_e^*R_f-R_eR_f^*).           \tag{RMS.7}
\]

The cross residual vanishes for either chain and is nonzero for a live fork.
For \(T=aE_{12}+bE_{13}\), it contains \(\bar a b\) and
\(\bar b a\).  This is useful matrix geometry, but it is not the source
curvature (RMS.1).  The typed comparison is

\[
 K_{\rm flat}\longmapsto
 (\operatorname{diag}K_{\rm flat},R_{\rm cross}),          \tag{RMS.8}
\]

with the vertex-idempotent partition retained.

## 4. Reflection boundary

At a sink \(i\), BGP reflection replaces \(E_i\) by the kernel of the incoming
map and hence

\[
 d_i'=-d_i+\sum_{e:j\to i}d_j.                             \tag{RMS.9}
\]

For dimension vector \((1,1,1)\), reflection at the middle of a fork stays
all-ones on the surjective locus; reflection at a chain endpoint produces a
zero-dimensional endpoint.  Root-lattice reflection remains defined in both
cases, but an abelian all-ones chart does not.  Derived reflection may retain
the missing component as a shifted complex.  These three levels are never
identified.

## 5. Valued and tropical convention

Use a non-Archimedean valuation \(\nu:K^\times\to\Gamma\subset\mathbb Q\)
and the minimum convention

\[
 \operatorname{trop}(f)(w)
 =\min_\alpha\bigl(\nu(c_\alpha)+\langle w,\alpha\rangle\bigr).\tag{RMS.10}
\]

The initial form retains every minimizing term together with its residue
coefficient.  A tropical hypersurface requires at least two minimizers after
coefficient cancellation is resolved.  Initial ideals, not just supports,
control ideal-level tropicalization.

The involutive algebraic model starts with independent symbols

\[
 a,A,b,B,\qquad A\rightsquigarrow\bar a,\quad B\rightsquigarrow\bar b,
\tag{RMS.11}
\]

and monomials

\[
 p=aA,\quad q=bB,\quad u=Ab,\quad v=Ba,\quad uv=pq.         \tag{RMS.12}
\]

The involution and positivity are later specializations.  Tropicalization
forgets complex phase; it does not authorize replacing \(u\) by a real norm.

## 6. Authority boundary

Exact symbolic identities, source-scoped analytic proofs, and explicit
counterexamples can promote.  Numerical panels test hostile regions only.
Sage may independently reconstruct Gröbner or polyhedral data, but its output
is evidence rather than ontology.  Search has no theorem authority.  No
historical Work is replayed.

> **Freeze evidence, not ontology.**
