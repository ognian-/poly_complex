# Coxeter--Lyapunov incidence observers

Status: active synthesis notebook. Date: 2026-09-07.

## 1. The factorization graph is Kähler and has incidence moment

Introduce the graph residual \(u=c-ba\) and, for \(\tau>0\), the potential

\[
 \Phi_\tau(a,b,c)=|a|^2+|b|^2+\tau|c-ba|^2.
\tag{CLIO.1}
\]

### Theorem 1 (equivariant graph-Kähler pullback)

The polynomial map

\[
 F(a,b,c)=(a,b,u=c-ba)
\tag{CLIO.2}
\]

is a holomorphic automorphism with inverse
\((a,b,u)\mapsto(a,b,u+ba)\). Therefore (CLIO.1) is the pullback of the
weighted Euclidean potential
\(|a|^2+|b|^2+\tau|u|^2\), and its Levi form is positive definite
everywhere. Its determinant is \(\tau|\det dF|^2=\tau\).

The vertex torus acts with weights

\[
 w_a=(-1,1,0),\quad w_b=(0,-1,1),\quad
 w_u=w_c=(-1,0,1)=w_a+w_b.
\tag{CLIO.3}
\]

Up to the conventional additive constant, its moment map is

\[
 \mu=|a|^2w_a+|b|^2w_b+\tau|u|^2w_u.
\tag{CLIO.4}
\]

On the factorization graph \(u=0\), this becomes

\[
 \mu=B(|a|^2,|b|^2)^T,
\tag{CLIO.5}
\]

exactly the curvature incidence used by the flow theorem.

The observer hierarchy is strict. The relation residual \(u\) detects
off-graph error; the moment map detects the two edge norms on a path; the
scalar potential keeps only their sum on the graph. None records the two
arrow phases or chosen KS generators. The mixed Hessian of \(ba\), rather
than the scalar moment, retains the split composite response.

## 2. Curvature incidence is a relative fold with \(H_1\) residual

For any finite graph with standard chain inner products, write
\(B=\partial_1:C_1\to C_0\). The Hodge splitting is

\[
 C_1=\operatorname{im}B^T\oplus\ker B.
\tag{CLIO.6}
\]

### Theorem 2 (lossless incidence fold)

Let \(P_H\) be orthogonal projection onto \(\ker B\) and
\(L=BB^T\). Then

\[
 \mathcal F_B:C_1\longrightarrow
 \operatorname{im}B\oplus\ker B,\qquad
 \beta\longmapsto(B\beta,P_H\beta)
\tag{CLIO.7}
\]

is an isomorphism, with inverse

\[
 (r,h)\longmapsto B^TL^+r+h.
\tag{CLIO.8}
\]

Proof. \(B\) restricts to an isomorphism
\(\operatorname{im}B^T\to\operatorname{im}B\), whose inverse is
\(B^TL^+\). The second component is the identity on the complementary
kernel. \(\square\)

For a path, \(\ker B=0\), so curvature is already lossless and

\[
 \beta_e=-\sum_{v\le e}r_v.
\tag{CLIO.9}
\]

For an \(n\)-cycle, \(\ker B=\mathbb R\mathbf1\), so one additionally keeps
the mean edge weight. This static harmonic coordinate reconstructs the
present state. Along the nonlinear flow, the conserved product—and hence
the geometric mean—selects the final point on the same harmonic ray; mean
and geometric mean must not be conflated.

The relative fold packet

\[
 (B\beta,\ P_H\beta,\ \operatorname{supp}\beta,\
 \prod_{\text{full cycles}}\beta_e)
\tag{CLIO.10}
\]

therefore preserves curvature, attachment topology, static fibre position,
and dynamical asymptote. An ordinary incidence fold keeps only \(B\beta\)
and loses exactly its \(H_1\) fibre.

> **Freeze evidence, not ontology.**
