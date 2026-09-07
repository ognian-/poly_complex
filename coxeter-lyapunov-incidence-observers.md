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

## 3. Nine typed ports meet without collapsing observers

### Proposition 3 (primary six-lineage adapter matrix)

The \(A_3\) carrier exposes the following exact primary ports.

| lineage | exact map | guard | retained residual |
|---|---|---|---|
| poly | \(c-ba=0\), with coordinate algebra \(k[a,b,c]/(c-ba)\cong k[a,b]\) | commutative declared coefficient ring | ideal certificate and occurrence history |
| factorization | the path \(1\to2\to3\) composes to \(c=ba\); \(V(ba)=V(a)\cup V(b)\) | labeled ordered factors | units, factor order, and Newton face |
| ETP | “Mul(a,b;c)” is a sorted two-input/one-output relation cell | typed ports and substitution law | syntax, attachment, and syzygy histories |
| EML_op | a certified guarded multiplication macro releases to the same partial analytic map | common domain, log sheets, macro receipt | branch packet and expansion provenance |
| relative fold | \(\beta\mapsto(B\beta,P_H\beta)\) and \((a,b)\mapsto ba\) | declared observer and fibre coordinates | \(H_1\), factor fibre, and attachment data |
| object-per-dimension | assign the carrier its native degree vector below | rank kind and chart supplied | no forced equality among dimensions |

The EML_op row reuses the already certified multiplication macro; it does
not expand it or infer a branch-free global term.

The object-per-dimension profile is now concrete:

\[
 \begin{array}{c|c}
 \text{rank kind}&\text{native occupants}\\ \hline
 \text{stack degree }-1&\operatorname{End},\text{ stabilizer}\\
 \text{chain degree }0,1&r=B\beta,\ \beta\text{ and }H_1\\
 \text{Ext degree }1&\delta_{12},\delta_{23}\\
 \text{response order }1,2&dc,\operatorname{Hess}(ba)\\
 \text{Rees codimension }1,2&\text{coordinate walls, double wall}\\
 \text{rewrite dimension }1,2&\text{Coxeter words, relation cells}
 \end{array}
\tag{CLIO.11}
\]

Three explicit satellite observers attach to these six:

| observer | reading | residual |
|---|---|---|
| valued Core | arrow initials on coordinate walls; composite on the double wall | effective orders and invalid chambers |
| Work2 topology | \(C_1\xrightarrow{B}C_0\), \(H_1\), Coxeter paths, and declared two-cells | coefficient type and unfilled histories |
| graph Kähler | \(\Phi_\tau\), \(\mu=B\beta\), and normal relation error \(u\) | phase, framing, and full matrix curvature |

Every row is a map from a specified carrier to its own target type. Equal
readings create a comparison cospan, not an untyped identification.

## 4. The common object is a dependent packet

### Definition 4 (Coxeter--Lyapunov packet)

A **CoxeterLyapunovPacket** is not a flat tuple of always-present values. It
has a mandatory typed spine

\[
 (\text{carrier},\text{scope},\text{interfaces},
 \text{guards},\text{maps},\text{residuals},\text{proof receipts})
\tag{CLIO.12}
\]

and seven dependent regions:

1. algebraic relation, composite, polynomial, and factor data;
2. quotient-stack, tangent, Ext, KS, and response data;
3. lattice, Rees, Core, and Newton data;
4. labels, cross ratio, roots, Coxeter cells, and braid history;
5. incidence, chain homology, support, and attachment data;
6. Kähler potential, moment, mass, flow, and asymptotic data;
7. ETP, EML_op, fold, rank, Core, and Work2 adapter data.

Each region exists only under its declared guard. In particular:

\[
\begin{array}{rcl}
\text{lossless incidence on }b_1>0&\Rightarrow&H_1\text{ field present},\\
\text{source-flow theorem}&\Rightarrow&\text{partial shift and }y>0,\\
\text{derived coherence}&\Rightarrow&\text{functors and natural cells},\\
\text{EML release}&\Rightarrow&\text{domain, sheets, macro receipt},\\
\text{Core initial form}&\Rightarrow&\text{integral lattice and orders}.
\end{array}
\tag{CLIO.13}
\]

### Proposition 4 (universality boundary)

The packet validates the full \(A_3\) path instance and its guarded
subpackets. Four hostile flattenings fail independently:

- a cycle packet without \(H_1\) loses an incidence fibre;
- a branching star cannot mark diagonal incidence as exact;
- a root matrix cannot mark derived coherence without categorical cells;
- an EML_op macro cannot release without domain and branch data.

Thus the schema is universal as an extensible envelope, not as a universal
mathematical representation. Its dependencies are part of the theorem.

> **Freeze evidence, not ontology.**
