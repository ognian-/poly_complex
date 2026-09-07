# Theory 87 — stratified extension geometry and dependent deformation packets

Status: proved in the universal dimension-\((1,1)\) \(A_2\) family, the
ordered \(\overline M_{0,4}\) nodal charts, the Euclidean node and declared
graph metrics, and finite orthogonal Jordan products stated below. No ambient
Kähler conjecture is claimed globally. Date: 2026-09-07.

## 1. One coefficient supports several inequivalent geometries

Let

\[
 M_u=(k\xrightarrow{u}k)
\tag{87.1}
\]

be the universal dimension-\((1,1)\) representation of the quiver
\(1\to2\). The gauge group \(\mathbb G_m^2\) acts by

\[
 (g_1,g_2)\cdot u=g_2ug_1^{-1}.
\tag{87.2}
\]

### Theorem 1 (equivariant normal--Ext--Rees bridge)

The quotient stack \([\mathbb A^1/\mathbb G_m^2]\) has a closed split
stratum and an open nonsplit stratum. Their stabilizers are respectively
\(\mathbb G_m^2\) and the diagonal \(\mathbb G_m\). At \(u\), its tangent
complex is

\[
 [k^2\xrightarrow{[-u\;u]}k].
\tag{87.3}
\]

Consequently

\[
 (\dim\operatorname{End}M_u,
   \dim\operatorname{Ext}^1(M_u,M_u))
 =
 \begin{cases}
 (2,1),&u=0,\\
 (1,0),&u\ne0.
 \end{cases}
\tag{87.4}
\]

At the split point, the universal Kodaira--Spencer map is an equivariant
line isomorphism

\[
 N_0\mathbb A^1_u
 \xrightarrow{\sim}
 \operatorname{Ext}^1(S_1,S_2),
 \qquad a\partial_u\longmapsto a\delta,
\tag{87.5}
\]

with character \(g_2g_1^{-1}\). The line map is intrinsic to the universal
family; the displayed scalar requires frames for both lines.

Given a discretely valued lift \(u=a\pi^n\), an integral lattice, and a
relative scale \(s\), the same coefficient has three Rees outcomes:

\[
 n-s
 \begin{cases}
 >0 &: \text{the reduction is split and the arrow is hidden},\\
 =0 &: \text{the initial coefficient }\bar a\text{ survives},\\
 <0 &: \text{the proposed lattice is not integral}.
 \end{cases}
\tag{87.6}
\]

Thus normal deformation, the Ext class, and the `Core` initial form are exact
observers of one explicit coefficient family. A derivative has not been
identified with a valuation.

## 2. Cross-ratio branching supplies the attachment geometry

For an ordered four-line configuration in rank two, let \(\chi\) be its
cross-ratio. The three boundary coordinates

\[
 q_0=\chi,\qquad q_1=1-\chi,\qquad q_\infty=1/\chi
\tag{87.7}
\]

tropicalize to the three-ray \(M_{0,4}\) tripod. At each ray attach the
miniversal node

\[
 xy=q_i.
\tag{87.8}
\]

Its Jacobian algebra is

\[
 k[x,y]/(xy,x,y)\cong k,
\tag{87.9}
\]

so the boundary normal is its rank-one \(T^1\) smoothing space. Under branch
rescaling \((x,y)\mapsto(ax,by)\), the parameter transforms as
\(q_i\mapsto abq_i\).

### Theorem 2 (ordered nodal--extension atlas)

Fix the orientation \(1\to2\). The comparison between a boundary normal
\(N_i\) and \(\operatorname{Ext}^1(S_1,S_2)\) is the principal torsor

\[
 \operatorname{Isom}
 (N_i,\operatorname{Ext}^1(S_1,S_2)).
\tag{87.10}
\]

After choosing \(\lambda\) in this torsor, the sewn coefficient is

\[
 u=\lambda q_i.
\tag{87.11}
\]

If vertex frames change by \((g_1,g_2)\) and branch frames by \((a,b)\),
then

\[
 \lambda'
 =\frac{g_2/g_1}{ab}\lambda.
\tag{87.12}
\]

This law makes (87.11) covariant. Chart derivatives and contragredient torsor
transitions obey the triple-overlap Cech cocycle. Ordinary local monodromy of
the line is trivial, while a logarithmic lift retains winding in \(\mathbb Z\).

There is no preferred scalar \(\lambda\). Moreover, the full six-value
cross-ratio symmetry cannot act inside one fixed abelian \(A_2\) heart:
orientation reversal asks for the reverse Ext space, whose dimension is zero.
A derived reflection atlas is a viable future carrier, but its full
\(S_4\)-coherence is not part of this theorem.

## 3. The common object is dependent, not universal

Define a `StratifiedDeformationPacket`

\[
 \mathfrak D=
 (B,D,G,K,N,T^1,\operatorname{KS},E,\mathcal F,\lambda,
 u,\mathcal R,\Gamma,\rho,\mathcal O,\mathcal E,
 \mathcal C,\mathcal M,R,\Pi).
\tag{87.13}
\]

The twenty fields record the base, boundary stratum, symmetry, refined
carrier, normal and deformation spaces, Kodaira--Spencer map, Ext object,
framing torsor and optional section, coefficient, Rees ledger, ordered scale,
visibility, typed observer, metric energy, Cech coherence, monodromy,
retained residual, and proof provenance.

### Theorem 3 (sewn dependent comparison)

In the ordered node/\(A_2\) laboratory, after the guards in Theorem 2 are
fixed, the two composites

\[
 N_i\xrightarrow{\operatorname{KS}_{\rm node}}T^1_{xy},
 \qquad
 N_i\xrightarrow{\lambda}N_0\mathbb A^1_u
 \xrightarrow{\operatorname{KS}_{A_2}}
 \operatorname{Ext}^1(S_1,S_2)
\tag{87.14}
\]

are line isomorphisms and send \(dq_i\) to the corresponding framed
generator \(\lambda\delta\). From \(u=\lambda q_i\), separately typed exact
maps reach the Rees initial form, Newton face, \(A_2\) moment, conical nodal
energy, and Archimedean metric visibility. Their Cech and logarithmic data
remain in the packet, so forgetting an observer need not forget the
coefficient, Ext class, or attachment history.

The dependence is essential. For the cusp \(y^2-x^3\) in characteristic
zero,

\[
 T^1\cong k[x]/(x^2)
\tag{87.15}
\]

has dimension two. Orientation reversal in the fixed \(A_2\) heart instead
produces an Ext space of dimension zero. Therefore there is no universal
rank-one normal--Ext torsor even across these nearby examples. The packet
generalizes by allowing higher-rank maps, obstruction spaces, and empty
isomorphism torsors; it does not generalize by declaring all fields equal.

## 4. The node has a conical metric and a ladder of observers

On the fibre \(xy=q\), put \(r=|x|^2\). Then

\[
 |x|^2+|y|^2
 =r+\frac{|q|^2}{r}
 =2|q|+\frac{(r-|q|)^2}{r}.
\tag{87.16}
\]

Hence

\[
 \min_{xy=q}(|x|^2+|y|^2)=2|q|.
\tag{87.17}
\]

For \(q\ne0\), the balanced minimizers form a phase circle. At zero this
circle collapses, the minimum has opposite one-sided slopes, and an optimal
radial lift is only Holder-\(1/2\). The missing information is therefore a
boundary cone plus a phase fibre, not an ordinary Hessian.

The graph-adapted potential

\[
 \Psi_\tau(x,y,q)
 =|x|^2+|y|^2+\tau|q-xy|^2,
 \qquad \tau>0,
\tag{87.18}
\]

is globally strictly plurisubharmonic and pulls back to
\(|x|^2+|y|^2\) on the relation graph. Its normalized moment map pulls back
exactly as well. The identity-coordinate potential instead retains the
extra residual \(|xy|^2\).

Moment response has strictly increasing information levels. A central
one-object scalar lift is blind. The \(A_2\) arrow moment sees radial size
but loses phase and winding. A chosen noncommutative lift

\[
 Q_c(q)=\begin{pmatrix}q&c\\0&0\end{pmatrix}
\tag{87.19}
\]

has baseline-subtracted response

\[
 R_c(q)=
 \begin{pmatrix}0&\bar q c\\\bar c q&0\end{pmatrix}.
\tag{87.20}
\]

The framed matrix recovers \(q\); its spectrum recovers only \(|q|\).
Neither is canonical because \(c\), basis, size, and baseline are choices.

## 5. Poly, factorization, ETP, EML, and fold meet at one relation

The binomial relation \(q-xy\) has a three-stratum Newton fan:

\[
 w_q<w_x+w_y,\qquad
 w_q>w_x+w_y,\qquad
 w_q=w_x+w_y.
\tag{87.21}
\]

The two chambers select monomial initial forms and the wall retains the full
binomial. This is simultaneously a polynomial relation cell, a factorization
fibre, and a Rees-style visibility test.

It also supplies typed operation ports. ETP reads \((x,y)\mapsto q\) as a
relational constructor with a deformation and overlap cell. EML can replace
the multiplication subterm by a guarded macro while preserving branch,
domain, DAG, and provenance fields. Neither claim identifies EML evaluation
with Ext or valuation data.

The resulting relative fold is

\[
 \operatorname{Fact}(q)\longrightarrow q
 \longrightarrow
 \{\text{moment, `Core`, metric visibility}\}.
\tag{87.22}
\]

It remains lossless only by retaining, in order, the phase fibre, sewing
frame, Ext class, initial form, and logarithmic winding. Its natural
object-per-dimension address is the multi-rank

\[
 (r_{\rm codim},r_{\rm Ext},r_{\rm nerve},r_{\rm response}).
\tag{87.23}
\]

These ranks are independent coordinates. Stack isotropy may occupy degree
\(-1\), Ext degree \(1\), Cech coherence nerve degree \(2\), while metric
visibility and mass have response orders one and two.

## 6. Metric invisibility has a global tractable flow sector

For a one-loop Jordan block, retain the positive visibility coordinate
\(\beta\) and \(z=x+iy\) with \(y>0\). Its exact equation is

\[
 \beta'=\beta
 \bigl(\arg(z+\beta)-\arg(z-\beta)\bigr).
\tag{87.24}
\]

The argument difference is the negative integral of
\(y/(u^2+y^2)\) from \(x-\beta\) to \(x+\beta\). Every positive solution is
forward-complete, stays positive at finite time, and converges to zero. Its
sharp asymptotics are

\[
 \lim_{t\to\infty}t\beta(t)
 =\frac{|z|^2}{2\operatorname{Im}z},
 \qquad
 \lim_{t\to\infty}t^2(m(\beta(t))-2|z|)
 =\frac{|z|}{4}.
\tag{87.25}
\]

### Theorem 4 (finite orthogonal-product Lyapunov cone)

For any finite orthogonal sum of such blocks with block-diagonal metric, the
closed positive orthant is a Boolean stratified Lyapunov cone. Every open
face is invariant, every active coordinate converges with (87.25), and total
mass is strictly decreasing off the origin. The asymptotic coefficients add
over the active face.

Metric compactification and valued `Core` share the affine ordered character

\[
 \rho(u;s)=\operatorname{ord}(u)-s,
\tag{87.26}
\]

using different ordered groups, thresholds, and observers. Along the metric
flow, the algebraic data \((u,[u],\lambda,q)\) remain fixed. Thus convergence
to metric invisibility is not an algebraic split or a nodal limit.

The first shared-vertex chain exposes the exact boundary. For
\(aE_{12}+bE_{23}\),

\[
 \operatorname{sign}(\beta_1')
 =-\operatorname{sign}(2\beta_1-\beta_2),
 \qquad
 \operatorname{sign}(\beta_2')
 =-\operatorname{sign}(2\beta_2-\beta_1).
\tag{87.27}
\]

Outside \(\beta_1/2<\beta_2<2\beta_1\), a coordinate can grow. This refutes
the product proof in the coupled sector, not global source-mass monotonicity.

## 7. Consequences for the unified lineages

- **Poly and factorization.** A single binomial now controls incidence,
  factor fibres, Newton chambers, Rees visibility, conical energy, and a
  phase residual.
- **ETP.** The operation-per-cell language gains typed relational operations,
  deformations, normals, overlaps, and obstruction-valued outputs rather
  than merely higher-arity magmas.
- **EML.** Uniform syntax gains a guarded nodal macro, branch-aware Cech data,
  and a foldable shared-DAG realization. EML remains an analytic observer,
  not the ontology of the packet.
- **Fold.** Nested and relative folds now preserve five distinct attachment
  residuals and distinguish observer invisibility from object destruction.
- **Object per dimension.** Relative dimension becomes a four-axis rank that
  places deformation, homological, nerve, and response data on different
  attachment levels.
- **Work2 topology.** Quotient isotropy, the tropical tripod, torsors, Cech
  2-cells, winding, a derived orientation boundary, and a Boolean face poset
  form one connected higher carrier.
- **Metrics and dynamics.** Conical cost, Kähler graph repair, moment
  blindness, framed recovery, compactification, and Lyapunov flow become
  different typed maps out of the same coefficient-supported relation.

The unifying statement is not that all these theories compute one invariant.
It is that one refined carrier can support a coherent family of observers,
and a lossless comparison retains their guards and kernels:

\[
 \boxed{
 \text{coefficient family}
 +\text{attachment torsor}
 +\text{typed observers}
 +\text{relative residuals}.}
\tag{87.28}
\]

## 8. Exact frontier

All 26 prospectively frozen targets D1--D5, B1--B6, M1--M6, F1--F6, and
X1--X3 are answered at their stated scope. The following are not consequences:

1. a canonical scalar normal--Ext identification;
2. a universal rank-one deformation theory;
3. full derived \(S_4\)-coherence across oriented hearts;
4. a canonical unweighted nonlinear moment repair;
5. global source-mass monotonicity for shared vertices;
6. arbitrary branched harmonic-path classification;
7. uncoefficiented narrow \(A_2\) surgery; or
8. closure of any of the five ambient source interfaces.

Question 5.18 has the largest new global sector: arbitrary finite orthogonal
rank with exact time asymptotics. Conjectures 3.4, 5.8, and 7.10 gain a common
local laboratory and sharper obstructions. Question 6.24 gains an exact
universal \(A_2\) initial-form residual, not its unrestricted theorem.

## 9. Reflection and publication

Prospectively frozen reflection evaluates seven queries through 21 retained
paths and contributes zero theorem promotions. Thirty-five named proof,
residual, or obstruction productions raise the grammar from 488 to 523. The
global atlas reaches 495 nodes, 1,023 typed incidences, 278 higher cells, and
229 residual signatures while retaining its parent verbatim.

An independent implementation reconstructs five finite seams, 1,218 exact
panels, and 534 direct sign panels without importing campaign mathematics
helpers or replaying historical Works. The next frontier is the smallest
non-product extension geometry: an \(A_3\) shared-vertex chain equipped with
derived boundary transitions and a coupled metric observer.

> **Freeze evidence, not ontology.**
