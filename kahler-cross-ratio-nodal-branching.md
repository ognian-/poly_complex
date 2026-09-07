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

## 3. Normal-to-Ext attachment is a torsor, not a preferred scalar

Let \(N_i\) be the normal line to boundary \(i\) in the ordered
\(\overline M_{0,4}\) chart, and let
\(E=\operatorname{Ext}^1(S_1,S_2)\). Define

\[
 \mathcal F_i=\operatorname{Isom}_k(N_i,E).
\tag{CRN.7}
\]

### Theorem 3 (guarded framing torsor)

For each ordered boundary ray and chosen \(A_2\) orientation,
\(\mathcal F_i\) is a principal \(k^\times\)-torsor. A point of it is exactly
a nonzero sewing law

\[
 u=\lambda q_i.
\tag{CRN.8}
\]

The two Kodaira--Spencer maps then give the commutative span

\[
 T_{0}\mathbb A^1_{q_i}\xrightarrow{\operatorname{KS}_{\rm node}}T^1_{xy}
 \qquad\text{and}\qquad
 T_{0}\mathbb A^1_u\xrightarrow{\operatorname{KS}_{A_2}}E,
\tag{CRN.9}
\]

with \(dq_i\mapsto\lambda\delta\) after sewing.

Under branch frames \(x'=ax,y'=by\) and vertex frames
\(u'=(g_2/g_1)u\),

\[
 \lambda'=\frac{g_2/g_1}{ab}\lambda.
\tag{CRN.10}
\]

This character is nontrivial. Hence there is no nonzero scalar \(\lambda\)
fixed by all independent frame changes, so the data admits no canonical
scalar section without an additional normalization. The torsor and its
change law are intrinsic to the pair of lines.

The guards are: ordered boundary ray, oriented quiver, node branch
trivializations when a scalar is displayed, vertex trivializations when an
Ext generator is displayed, and a nonzero sewing coefficient. Forgetting a
guard does not destroy the relation; it moves it to the corresponding
quotient torsor.

## 4. Full permutation symmetry requires an orientation-changing chart

The \(S_4\)-action on ordered lines factors through the six cross-ratio
transforms, each occurring with the four-element Klein kernel. The nodal
equation itself is symmetric under swapping its two branches. The attachment
to a *fixed* oriented \(A_2\) category is not.

### Proposition 4 (fixed-abelian permutation obstruction)

For \(Q_+=(1\to2)\),

\[
 \dim\operatorname{Ext}^1_{Q_+}(S_1,S_2)=1,
 \qquad
 \dim\operatorname{Ext}^1_{Q_+}(S_2,S_1)=0.
\tag{CRN.11}
\]

Consequently, any permutation that exchanges the two node branches *and*
their assignments to \(S_1,S_2\) cannot lift to an automorphism of the
normal--Ext torsor within \(\operatorname{Rep}(Q_+)\): it would require an
isomorphism between spaces of dimensions one and zero. Thus the full ordered
\(S_4\)-symmetry is sharply obstructed in one fixed abelian chart.

The minimal reopening is orientation-tagged. Introduce
\(Q_-=(2\to1)\), for which
\(\operatorname{Ext}^1_{Q_-}(S_2,S_1)\cong k\), and use the standard
derived reflection equivalence

\[
 D^b\operatorname{Rep}(Q_+)\simeq D^b\operatorname{Rep}(Q_-)
\tag{CRN.12}
\]

as a transition between charts. This is a typed derived adapter, not an
abelian equality and not yet a coherent \(S_4\)-action. The obstruction
closes the fixed-category target; constructing all derived coherence cells
remains a future strengthening.

## 5. Chart derivatives close, while logarithmic monodromy remains

On the common open stratum, differentiating (CRN.2) gives

\[
 \frac{dq_1}{dq_0}=-1,
 \qquad
 \frac{dq_\infty}{dq_0}=-q_0^{-2},
 \qquad
 \frac{dq_\infty}{dq_1}=(1-q_1)^{-2}.
\tag{CRN.13}
\]

### Proposition 5 (first Cech coherence and residual monodromy)

The transition derivatives satisfy the exact triple-overlap cocycle

\[
 \frac{dq_\infty}{dq_1}\frac{dq_1}{dq_0}
 =\frac{dq_\infty}{dq_0}.
\tag{CRN.14}
\]

Consequently, if \(du=\lambda_i,dq_i\), the framing-torsor coordinates
transform contragrediently and also close:

\[
 \lambda_1=-\lambda_0,
 \qquad
 \lambda_\infty=-q_0^2\lambda_0
 =(1-q_1)^2\lambda_1.
\tag{CRN.15}
\]

The algebraic normal line and its torsor have trivial monodromy around a
puncture. The logarithmic lift does not: for a loop of winding \(w\),

\[
 \log q\longmapsto\log q+2\pi i w,
 \qquad
 \frac{1}{2\pi i}\oint\frac{dq}{q}=w\in\mathbb Z.
\tag{CRN.16}
\]

This integer is invariant under \(q'=q\,h(q)\) with \(h(0)\ne0\), because
\(d\log h\) has zero residue. Thus the first higher cell has a closed
ordinary Cech face and a separately typed logarithmic monodromy residual.
The scalar normal coordinate cannot see the residual, and no derived
orientation coherence is inferred from it.

> **Freeze evidence, not ontology.**
