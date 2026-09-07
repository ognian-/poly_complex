# Stratified extension geometry source and model contract

Status: frozen. Date: 2026-09-07.

This contract inherits the five source interfaces and all 29 obligations from
the [Kähler comparison-nerve source contract](kahler-comparison-nerve-source-contract.md),
which is pinned to Haiden--Katzarkov--Kontsevich--Pandit,
*Towards Categorical Kähler Geometry*, arXiv:2609.00978v1.  This campaign
changes no source wording and closes no ambient conjecture at entry.

## 1. The \(A_2\) convention

Let \(Q=(1\to2)\), and let \(S_i\) be the simple at vertex \(i\).  The
one-parameter family

\[
 M_u=(k\xrightarrow{u}k),\qquad u\in k,
\tag{SM.1}
\]

has \(M_0=S_1\oplus S_2\), while every \(u\ne0\) is isomorphic to the
indecomposable \(M_1\) and realizes

\[
 0\longrightarrow S_2\longrightarrow M_u\longrightarrow S_1
 \longrightarrow0.
\tag{SM.2}
\]

With this orientation, \(\operatorname{Ext}^1(S_1,S_2)\cong k\), and the
class of (SM.2) is the scalar \(u\) after choosing the displayed vertex
bases.

The gauge group \(G=\mathbb G_m^2\) acts by
\((g_1,g_2)\cdot u=g_2ug_1^{-1}\).  Infinitesimally, the quotient-stack
tangent complex is

\[
 k^2\xrightarrow{\ d_u\ }k,
 \qquad d_u(\xi_1,\xi_2)=u(\xi_2-\xi_1),
\tag{SM.3}
\]

in degrees \((-1,0)\).  Thus \(H^{-1}=\operatorname{End}(M_u)\) and
\(H^0=\operatorname{Ext}^1(M_u,M_u)\) in this hereditary example.  The
normal line at \(u=0\) is not identified with any other one-dimensional line
without an explicit framing.

## 2. Valued convention

For valued checks, \(K\) is discretely valued with valuation
\(v:K^\times\to\mathbb Z\), uniformizer \(\pi\), valuation ring \(K^\circ\),
and residue field \(\widetilde K\).  A relative logarithmic scale \(s\)
replaces the arrow valuation by \(v(u)-s\).  It is nonexpanding when this is
nonnegative, invisible in the reduction when positive, and visible through
its initial form when zero.  These statements concern the explicit family
(SM.1); they do not identify valuation with a complex derivative.

## 3. Four-line and nodal conventions

For an ordered transverse quadruple \((v_1,v_2,v_3,v_4)\) in \(k^2\), use

\[
 \chi=\frac{\det(v_1,v_3)\det(v_2,v_4)}
 {\det(v_1,v_4)\det(v_2,v_3)}.
\tag{SM.4}
\]

The compactified ordered moduli curve is modeled by
\(\overline M_{0,4}\cong\mathbb P^1\), with boundary values
\(\chi\in\{0,1,\infty\}\).  Local parameters are
\(q_0=\chi\), \(q_1=1-\chi\), and \(q_\infty=1/\chi\).
Their tropical skeleton is a tripod.  A boundary node is tested only through

\[
 xy=q.
\tag{SM.5}
\]

The parameter \(q\) frames the normal line.  Rescaling the two branches sends
\(q\mapsto abq\), so a normal/Ext comparison, if it exists, must retain its
change-of-framing law.

## 4. Metric, moment, and flow conventions

The nodal fibre initially carries the Euclidean cost \(|x|^2+|y|^2\).  The
ambient graph model uses

\[
 \Phi_\tau(x,y,q)=|x|^2+|y|^2+|q|^2+
 \tau|q-xy|^2,\qquad \tau>0.
\tag{SM.6}
\]

It is a decorated relation-penalty model, not the source's canonical
unweighted moment construction.  Any matrix lift of \(q\) is recorded as a
framing choice.

The flow laboratory is exactly the one-loop Jordan block and finite
orthogonal products already licensed by the source-flow formula.  The
algebraic arrow \(u\) remains fixed while its metric visibility changes.
No product calculation licenses a coupled-matrix theorem.

## 5. Typed adapters and authority

Factorization, ETP, EML, fold, object-per-dimension, Rees, metric, and source
interfaces may share a carrier only through explicit adapters.  Observer
names, coefficient theories, and guards remain attached.  Finite checks and
reflection have witness authority only; the source paper and named proofs
control mathematical promotion.  No historical Work is replayed.

> **Freeze evidence, not ontology.**
