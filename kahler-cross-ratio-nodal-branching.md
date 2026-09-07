# Cross-ratio and nodal branching

Status: active notebook. Date: 2026-09-07.

## 1. The three boundary charts form a tropical tripod

For the ordered cross-ratio convention fixed in Work 1614, set

\[
 q_0=\chi,\qquad q_1=1-\chi,\qquad q_\infty=\chi^{-1}.
\tag{CRN.1}
\]

These vanish at the three boundary points \(0,1,\infty\) of
\(\overline M_{0,4}\cong\mathbb P^1\). On pairwise overlaps,

\[
 q_1=1-q_0,
 \qquad q_\infty=q_0^{-1},
 \qquad q_\infty=(1-q_1)^{-1}.
\tag{CRN.2}
\]

### Proposition 1 (ordered chart and tropical skeleton)

The permutation action on an ordered quadruple generates exactly the six
rational transforms

\[
 \chi,\quad1-\chi,\quad\chi^{-1},\quad(1-\chi)^{-1},
 \quad\frac{\chi}{\chi-1},\quad\frac{\chi-1}{\chi}.
\tag{CRN.3}
\]

Over a non-Archimedean field, near boundary \(i\) the length
\(\ell_i=v(q_i)>0\), while the other boundary parameters are units or have
the reciprocal pole dictated by (CRN.2). Gluing the three half-rays at their
common length-zero point gives the tropical \(M_{0,4}\) tripod. Its ray label
retains which ordered two-two partition degenerates; forgetting the ordering
quotients those labels.

Proof. The transpositions act by \(s(\chi)=1-\chi\) and
\(t(\chi)=1/\chi\). Closing under \(s,t\) gives (CRN.3). The
non-Archimedean ultrametric rule applied to (CRN.2) gives exactly one positive
boundary length in each punctured formal neighborhood. \(\square\)

This refines the earlier projective invariant from a six-value residual to a
three-chart stratified carrier. It still supplies no normal-to-Ext
identification.

## 2. A boundary parameter is the miniversal node smoothing coordinate

Consider the family

\[
 \mathcal X=\{(x,y,q):xy=q\}\longrightarrow\mathbb A^1_q.
\tag{CRN.4}
\]

The central fibre is the union of the two coordinate axes; every nonzero
fibre is smooth.

### Proposition 2 (normal line and local \(T^1\))

For the plane node \(f=xy\), the local first-order deformation space is

\[
 T^1_f\cong k[x,y]/(f,\partial_xf,\partial_yf)
 =k[x,y]/(xy,y,x)\cong k.
\tag{CRN.5}
\]

The Kodaira--Spencer class of (CRN.4) sends \(\partial_q\) to the generator
\(1\in T^1_f\). Thus a cross-ratio boundary parameter \(q_i\) identifies its
normal line with the node's smoothing line after choosing the corresponding
ordered boundary chart.

If branch coordinates change by \(x'=ax\), \(y'=by\), then

\[
 q'=x'y'=abq.
\tag{CRN.6}
\]

Therefore the normal coordinate transforms by the tensor product of the two
branch tangent framings. The line is intrinsic; a nonzero scalar coordinate
is not. Reversing the two branches preserves \(q\), while independent
rescaling retains the product character.

This is only the local deformation of a node. It does not construct the
source's global Lagrangian surgery or impose its phase conditions.

> **Freeze evidence, not ontology.**
