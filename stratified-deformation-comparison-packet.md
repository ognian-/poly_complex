# Stratified deformation comparison packet

Status: proved for the sewn ordered-node/\(A_2\)/valued/metric laboratory.
Date: 2026-09-07.

## 1. The dependent record

A `StratifiedDeformationPacket` is the typed record

\[
 \mathfrak D=(B,D,G,K,N,T^1,\operatorname{KS},E,\mathcal F,\lambda,
 u,\mathcal R,\Gamma,\rho,\mathcal O,\mathcal E,\mathcal C,
 \mathcal M,R,\Pi).
\tag{SDP.1}
\]

Its fields are a base and boundary stratum; symmetry group and refined
carrier; normal and deformation spaces; Kodaira--Spencer map; Ext object;
framing torsor and optional section; coefficient; Rees ledger; ordered scale
group and visibility; typed observer; metric energy; Cech coherence;
monodromy; retained residual; and proof provenance. Later instances may have
higher-rank or partially defined fields; the types and guards cannot be
discarded.

## 2. Exact realization in the common laboratory

### Theorem 5 (sewn stratified extension comparison)

Fix an ordered boundary chart of \(\overline M_{0,4}\), an orientation
\(1\to2\), and a point \(\lambda\) of the normal--Ext framing torsor. Then

\[
 N_i\xrightarrow{\operatorname{KS}_{\rm node}}T^1_{xy}
 \quad\text{and}\quad
 N_i\xrightarrow{\lambda}N_0\mathbb A^1_u
 \xrightarrow{\operatorname{KS}_{A_2}}
 \operatorname{Ext}^1(S_1,S_2)
\tag{SDP.2}
\]

are isomorphisms of lines and send \(dq_i\) to \(\lambda\delta\). The sewn
coefficient is \(u=\lambda q_i\). From this coefficient there are exact,
separately typed maps to:

1. its Rees initial form and `Core` visibility wall;
2. the Newton wall of \(q-xy\);
3. its \(A_2\) norm moment and optional based matrix response;
4. the conical smoothing energy and balanced phase fibre; and
5. the Archimedean ordered visibility coordinate and Jordan/product-flow
   compactification.

The three chart derivatives make (SDP.2) Cech coherent; logarithmic winding
is retained in \(\mathcal M\). Every forgetting map carries the coefficient,
Ext class, framing, and branch/observer tag in \(R\). Thus the common square
is lossless even when `Core`, scalar moment, or metric boundary is not.

This is a pullback construction over one coefficient family, not an
identification of its analytic, valued, categorical, or metric observers.

## 3. The rank-one bridge is not universal

For the cusp \(f=y^2-x^3\) in characteristic zero,

\[
 T^1_f\cong k[x,y]/(f,\partial_xf,\partial_yf)
 \cong k[x]/(x^2),
\tag{SDP.3}
\]

which has dimension two. It cannot be isomorphic to the one-dimensional
\(A_2\) Ext line. Independently, reversing the simple assignment in one
fixed \(1\to2\) heart produces a zero-dimensional reverse Ext space.

Hence there is no universal rank-one normal--Ext torsor covering even these
nearby deformation problems. The dependent packet survives: it permits a
higher-rank Kodaira--Spencer map, obstruction space, or empty isomorphism
torsor. What is theorem-level is the exact sewn node/\(A_2\) instance, not a
universal equivalence between normal cones and Ext groups.

This closes X1 positively and X2 by a sharp rank obstruction.

> **Freeze evidence, not ontology.**
