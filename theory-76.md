# Theory 76 — Singular oriented-grove relations and excess-aware folds

Status: promoted scoped theory. Date: 2026-09-05.

## 1. The response graph is only one chart

Let \(U\) be a finite-dimensional boundary space over a field \(K\), let
\(X\) be an internal space, and consider a symmetric block

\[
L=\begin{bmatrix}D&B^*\\ B&M\end{bmatrix},
\qquad D=D^*,\quad M=M^*.
\]

When \(M\) is invertible, eliminating \(x\in X\) gives the familiar response
matrix \(D-B^*M^{-1}B\).  Theory 76 removes the invertibility assumption.  Its
central carrier is

\[
\mathcal R_U(L)=
\{(u,j):\exists x,\ Mx+Bu=0,\ j=Du+B^*x\}
\subset U\oplus U^*.
\tag{76.1}
\]

The response matrix is the affine graph chart of this object where projection
to \(U\) is invertible.  Poles, proper domains, multivalued currents, and
floating gauges are boundary strata of the same relation, not exceptional
matrix values.

## 2. Visible and silent singularities are different

Put

\[
M_{\rm vis}=B^*(\ker M),
\qquad
H=\ker M\cap\ker B^*.
\tag{76.2}
\]

Then

\[
\operatorname{Mul}(\mathcal R)=M_{\rm vis},
\qquad
\operatorname{Dom}(\mathcal R)=M_{\rm vis}^{\perp}.
\tag{76.3}
\]

Thus \(M_{\rm vis}\) is visible at the boundary as current ambiguity and
restricts the admissible potentials.  In contrast, \(H\) is the fibre of the
map from internal witnesses \((u,x)\) to the boundary pair \((u,j)\).  It can
change determinant presentations and factor histories while leaving the
boundary relation unchanged.

This separation is indispensable.  A positive floating component usually
contributes only \(H\); a signed coupled zero mode may contribute
\(M_{\rm vis}\).  Quotienting the former is valid with its determinant line
retained.  Quotienting the latter would change the boundary semantics.

## 3. The relation is Lagrangian without a pivot

For witnesses \((u,x)\) and \((v,y)\), the standard symplectic pairing on
\(U\oplus U^*\) satisfies

\[
\begin{aligned}
\omega((u,j),(v,k))
 &=u^TB^*y-v^TB^*x\\
 &=(Bu)^Ty-(Bv)^Tx\\
 &=-(Mx)^Ty+(My)^Tx=0.
\end{aligned}
\tag{76.4}
\]

The witness space is \(\ker[B\;M]\), and its kernel over the boundary is
\(H\).  Transpose rank equality gives

\[
\dim\ker[B\;M]-\dim H=\dim U.
\tag{76.5}
\]

Hence \(\mathcal R_U(L)\) is a Lagrangian linear relation over \(K\).  This is
the pivot-free extension of the Theory 75 Lagrangian graph
\(\operatorname{rowspan}[I\mid\Lambda]\).

A chosen generalized inverse is not a substitute.  For a signed star with
\(M=0\) and \(B=(-1,1)\), different generalized inverses give different
full-domain graph matrices.  The true relation has a one-dimensional
potential domain and a one-dimensional current multivalue; both candidate
graphs are wrong.

## 4. Ordered bordered minors carry the effective determinant line

For selected potential columns \(P\) and current columns \(Q\), with
\(|P|+|Q|=\dim U\), define the ordered coordinate

\[
p_{P,Q}=\epsilon(P,Q)
\det\begin{bmatrix}
M&B_Q\\
B^*_{\bar P}&D_{\bar P,Q}
\end{bmatrix}.
\tag{76.6}
\]

The shuffle sign \(\epsilon(P,Q)\) is structural.  If \(H=0\), the full
packet \(p=(p_{P,Q})\) is nonzero and is, projectively, the Plucker packet of
\(\mathcal R_U(L)\):

\[
[p]=[\wedge^{\dim U}\mathcal R_U(L)].
\tag{76.7}
\]

If \(H\ne0\), every bordered determinant vanishes because a silent vector is
in every bordered left kernel.  This is the exact base locus of the raw
packet.  Quotienting \(H\), with the line \(\det H\) retained, restores the
effective packet.  Different complements scale its representative but not
its projective relation.

Over a general ring this statement needs constant-rank projectivity and
unimodularity guards.  The submodule \(\mathbf Z(0,2)\) is isotropic and has
the same rational span as \(\mathbf Q(0,1)\), but its Fitting/saturation index
is two; it is not a Lagrangian direct summand over \(\mathbf Z\).

## 5. The grove packet is the combinatorial presentation

When \(L\) is a graph Laplacian, Cauchy--Binet expands (76.6) as

\[
p_{P,Q}
=\epsilon(P,Q)
\sum_{|F|=|I|+|Q|}
\det N_{I\cup\bar P,F}
\det N_{I\cup Q,F}
\prod_{e\in F}w_e.
\tag{76.8}
\]

The nonzero incidence-minor pairs are precisely the ordered all-minors
forest configurations.  Consequently

\[
\boxed{
\text{ordered grove packet}
=\text{Cauchy--Binet expansion of the relation determinant line}.}
\tag{76.9}
\]

This identifies the poly, factorization, electrical, and Plucker carriers on
one cell.  The polynomial packet remains meaningful for signed weights, zero
divisors, and singular pivots even where a normalized response coordinate is
undefined.  A floating component annihilates the raw packet but not the
effective boundary relation, exactly as the silent-gauge theorem predicts.

## 6. A DVR separates content, flat relation, and contact

Let \(R\) be a DVR with uniformizer \(t\) and let the generic effective packet
be nonzero.  Define

\[
\delta(p)=\min_I v_t(p_I),
\qquad
p^{\rm prim}=t^{-\delta(p)}p.
\tag{76.10}
\]

Then \(p^{\rm prim}(0)\ne0\), so it defines the flat projective relation.  It
is not generally the relation obtained by substituting \(t=0\) in the block,
nor the one obtained by specializing an unsaturated eliminant.  For
\(M=t^2,B=t,D=0\), these three procedures give respectively

\[
j=0,\qquad 0=0,\qquad j+u=0.
\tag{76.11}
\]

If the vanishing internal block has positive Smith exponents \(a_i\), the
Maslov contact with the vertical chart is

\[
\mu=v_t(\det M)-\delta(p)=\sum_i a_i,
\tag{76.12}
\]

whereas the vertical defect counts the positive \(a_i\).  Contact refines
rank defect, while common determinant content is separate from both.
Ramified base change \(t=s^e\) preserves the flat point and multiplies
positive contact orders by \(e\).

## 7. Relation germs form a genuine infinite filtration

The raw fibre and primitive flat do not determine the deformation germ.
There is a stronger obstruction: no fixed finite response jet does so even
for a one-parameter family of two-leg stars.

For \(k\ge2\), take

\[
a(t)=t,\qquad b_k(t)=t+t^k.
\]

Every member has the same content and primitive flat as the balanced star
\(a=b=t\), while

\[
c_k(t)-\frac t2
=\frac{t^k}{2(2+t^{k-1})}
=\frac14t^k+O(t^{2k-1}).
\tag{76.13}
\]

Thus the two response germs agree through order \(k-1\) and differ at order
\(k\).  For every finite \(r\), choosing \(k>r\) gives distinct relation
germs with identical \(r\)-jets and identical primitive flats:

\[
\boxed{
\text{flat relation}+\text{any fixed finite jet}
\not\Rightarrow\text{relation germ}.}
\tag{76.14}
\]

Finite jets remain useful graded observers.  Exact germ semantics requires a
formal/analytic pro-object, a defining family, or an equivalent complete
invariant; Theory 76 does not collapse that tower prematurely.

## 8. Coisotropic folds are strict; their trajectories are richer

For a set of kept ports \(K\subset U\), impose zero current on the dropped
ports and existentially project their potentials.  This is coisotropic
reduction of \(\mathcal R\).  Direct and staged reductions along
\(U\supset V\supset K\) have the same endpoint relation:

\[
\operatorname{Red}_{U,K}
=\operatorname{Red}_{V,K}\operatorname{Red}_{U,V}.
\tag{76.15}
\]

Their witness spaces retain more.  The kernel sequence gives additive excess

\[
e_{U,K}=e_{U,V}+e_{V,K}
\tag{76.16}
\]

and, after an order is fixed, a determinant-line associator

\[
\det E_{U,K}\cong
\det E_{U,V}\otimes\det E_{V,K}.
\tag{76.17}
\]

This is the singular extension of nested fold coherence.  The endpoint is
strict; the trajectory is a parented higher cell.  Two folds can share the
same endpoint while having different excess, so endpoint equality cannot
construct an ETP proof history.

Over \(\mathbf F_q\), an excess-\(e\) affine trajectory fibre contains
exactly \(q^e\) witnesses.  Counting pushforward therefore has multiplier
\(q^e\), and its unit-normalized filler has weight \(q^{-e}\).  The exponent
is derived from the fibre dimension, not inserted as an analogy.

## 9. Theory 75 coefficient fibres survive after clearing

The seam algebra, deletion, exponent-stratum restriction, formal
differentiation, and coefficient-fibre associator are polynomial statements.
They therefore transport to the cleared ordered packet before division.  If
a common monomial fibre has size \(c\), the two-way unit filler still has
weight \(c^{-1}\), and the ordered \(m\)-way filler still has weight

\[
c^{-(m-1)}.
\tag{76.18}
\]

At a zero normalization, the coefficient fibres and their parent histories
remain present while the probabilistic or response quotient is undefined.
For instance, every binomial fibre of \((x+y)^n\) survives at
\((x,y)=(1,-1)\) although the total is zero.  Noninjective base change can
merge distinct monomial fibres and creates an explicit cross-fibre residual;
it is not covered by the unit-fibre theorem.

## 10. Positive information geometry is stratumwise

On a fixed finite positive support with feature vectors \(X_i\) and weights
\(w_i>0\), the Fisher metric is their covariance.  Its determinant is the
positive affine-basis sum

\[
\det g
=\frac{1}{W^{d+1}}
\sum_{|I|=d+1}
\left(\prod_{i\in I}w_i\right)
\det[1\mid X_i]_{i\in I}^{,2}.
\tag{76.19}
\]

For a valued positive family, the minimum valuation in this basis packet
gives the successive affine-rank flag.  Floating components contribute
constant gauge statistics and hence zero Fisher directions.  This agrees
with \(H\), but it does not identify a signed relation with a probability
model.  Signed basis sums can cancel and formal covariance can be negative.

At a smooth constant-rank Lagrangian point, an intrinsic relation tangent is
a symmetric form even when the graph chart crosses a vertical pole.  A
Kähler interpretation exists on the positive Hermitian monomial chart, with
constant support and complex structure retained.  No unguarded Kähler metric
is attached to arbitrary signed or branch-dependent relations.

## 11. Consequences for the unified lineages

The common singular spine is

\[
\text{cleared poly packet}
\xleftrightarrow{\text{Cauchy--Binet}}
\text{ordered grove packet}
\longrightarrow
\text{Lagrangian relation}
\longrightarrow
\text{trajectory fold}.
\tag{76.20}
\]

Its lineage-specific readings are:

- **poly:** the fraction-free packet is the scalar-extension-stable semantic
  anchor;
- **factorization:** ordered forest terms and coefficient fibres refine one
  determinant-line element;
- **fold:** coisotropic endpoint reduction is strict, while excess and its
  line remember eliminated trajectories;
- **ETP:** a direct/staged equality becomes a proof cell only with its ordered
  witness receipt; endpoint equality alone is insufficient;
- **Work2:** elimination flags retain the permutohedral/history cover that
  terminal relations forget;
- **object-per-dimension:** relation rank, visible defect, silent defect,
  valuation, contact, jet depth, and trajectory excess are independent
  relative dimensions;
- **EML:** an elementary macro can read a relation germ only on a declared
  analytic domain and logarithm branch; its finite jet is not terminal;
- **Kähler/information:** positive fixed-support strata receive metric and
  curvature ports, while signed and moving-support strata retain residuals.

These are adapters among distinct presentations.  Theory 76 does not claim
that all lineages are the same object.

## 12. Reflectivity found a theorem without certifying it

The global atlas was extended by 23 nodes, 50 adapters, 12 higher cells, and
11 residual species before search.  The successor grammar added 23
proof-backed and five candidate-only productions with occurrence receipts.
Its held-out constructor pass found second-, third-, and fourth-jet
separators while preserving exact swap, parallel, and wire controls.

Search promoted nothing.  Independent reconstruction found the identity
(76.13), proved it for all \(k\ge2\), and only then admitted (76.14).  This is
the intended self-catalytic loop:

\[
\text{proved chart}
\to\text{candidate visibility}
\to\text{native proof/attack}
\to\text{larger proved chart}.
\tag{76.21}
\]

All \(2^5\) subsets of determinant-line, valuation, saturation, orientation,
and Fitting observers were tested on a designed obligation basis.  Only the
full five-observer stack covers that basis, and the higher-jet tower remains
orthogonal to all five.

## 13. Exact boundaries of the theory

Theory 76 does **not** assert:

1. a canonical response matrix at a singular pivot;
2. a nonzero raw bordered packet in the presence of silent gauge;
3. equality of raw, unsaturated, and flat special fibres;
4. arc-independent limits or finite-jet classification of germs;
5. trajectory equality from endpoint equality;
6. unguarded Lagrangian direct-summand claims over arbitrary rings;
7. probability, Fisher, or Kähler semantics for signed or zero-mass packets;
8. branch-free EML transport;
9. injective coefficient-fibre transport under every base change;
10. theorem authority for atlas connectivity, grammar execution, or search
    score.

Each failure has a retained witness and a typed residual.  These are active
interfaces for future work, not permanently frozen dead ends.

## 14. Scoped synthesis theorem

For finite-dimensional symmetric block data over a field, the pivot-free
boundary behavior (76.1) is Lagrangian, with visible multivalue and silent
witness fibre given by (76.2)--(76.3).  Its effective determinant line has
the ordered bordered presentation (76.6)--(76.7); for graph Laplacians this
is the ordered grove expansion (76.8).  Over a guarded DVR, primitive
valuation gives the flat relation and contact filtration
(76.10)--(76.12), but no fixed finite jet determines every germ by
(76.13)--(76.14).  Coisotropic boundary folds compose strictly at their
endpoints and associatively in their ordered excess determinant lines by
(76.15)--(76.17).  Cleared Theory 75 coefficient fibres transport before
normalization, and positive fixed-support strata carry the Fisher basis
geometry (76.19).

Equivalently,

\[
\boxed{
\begin{aligned}
\text{singular oriented-grove fold}
=\;&\text{Lagrangian boundary relation}\\
 &+\text{effective determinant/grove line}\\
 &+\text{valued flat and germ filtration}\\
 &+\text{parented trajectory excess}\\
 &+\text{guarded coefficient and information transport}.
\end{aligned}}
\tag{76.22}
\]

Forgetting any displayed summand is a typed observer with a demonstrated
kernel.  This is the promoted content of Theory 76.

## 15. Successor frontier

The next high-value object is the **derived formal relation fold**.  The
two-term witness complex should retain \(M_{\rm vis}\), \(H\), trajectory
excess, and their determinant line as homology rather than parallel metadata.
Derived fibre products should turn nested excess into an excess-intersection
formula, while the inverse system of relation jets should replace every
fixed truncation by a formal arc object:

\[
\mathcal R^{(0)}\leftarrow\mathcal R^{(1)}\leftarrow\cdots
\leftarrow\widehat{\mathcal R}.
\tag{76.23}
\]

That campaign should test three mutually informative ports: Tor/Fitting and
coefficient fibres; microlocal or shifted-symplectic composition; and
completion/condensed-perfectoid descent.  Path-integral stationary-phase and
Kähler applications may enter through the resulting determinant and Hessian
lines, not by analogy.

The governing research statement remains

\[
\boxed{
\text{freeze the proved relation, its guards, and its residuals;
keep the surrounding ontology open.}}
\tag{76.24}
\]

The theorem ledger is
[`theorem-ledger-76.json`](theorem-ledger-76.json), the global chart is
[`singular-oriented-grove-relation-atlas.md`](singular-oriented-grove-relation-atlas.md),
and the independent proof gate is
[`singular-oriented-grove-independent-review.md`](singular-oriented-grove-independent-review.md).

> **Freeze evidence, not ontology.**
