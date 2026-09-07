# Theory 88 — Coxeter–Lyapunov incidence geometry and topology-selected attractors

Status: proved for the universal scalar dimension-`(1,1,1)` `A3` family,
its labeled cross-ratio/root comparison, diagonal positive metrics on finite
loop-free partial shifts, and the graph potential stated below. No arbitrary
branching-flow theorem, complete derived Coxeter action, or ambient Kähler
conjecture is claimed. Date: 2026-09-07.

## 1. The two-arrow family has a character-split deformation geometry

Let

\[
 M_{a,b}=(k\xrightarrow{a}k\xrightarrow{b}k)
\tag{88.1}
\]

be the universal scalar representation of the equioriented `A3` quiver. The
gauge torus acts by

\[
 (g_1,g_2,g_3)\cdot(a,b)
 =\left(\frac{g_2}{g_1}a,\frac{g_3}{g_2}b\right).
\tag{88.2}
\]

For a support with `s` nonzero arrows, the infinitesimal orbit map is

\[
 d_0=
 \begin{pmatrix}
 -a&a&0\\
 0&-b&b
 \end{pmatrix}:k^3\longrightarrow k^2.
\tag{88.3}
\]

### Theorem 1 (stack, Ext, and second response)

The quotient stack has exactly four support strata. On the stratum with
`s` nonzero arrows,

\[
 \operatorname{Stab}(M_{a,b})\cong\mathbb G_m^{\,3-s},
 \qquad
 \dim\operatorname{End}M_{a,b}=3-s,
 \qquad
 \dim\operatorname{Ext}^1(M_{a,b},M_{a,b})=2-s.
\tag{88.4}
\]

At the split origin the universal Kodaira–Spencer map is intrinsically the
character decomposition

\[
 T_0\mathbb A^2
 \xrightarrow{\sim}
 \operatorname{Ext}^1(S_1,S_2)_{\chi_{12}}
 \oplus
 \operatorname{Ext}^1(S_2,S_3)_{\chi_{23}},
\tag{88.5}
\]

where `χ12=g2/g1` and `χ23=g3/g2`. Displaying this as the identity matrix
requires two frames and hence a `Gm^2` torsor. Forgetting the characters and
remembering only a two-dimensional vector space enlarges the ambiguity to
`GL2`; that is a lossy observer, not additional symmetry of the family.

The length-two path coordinate

\[
 c=ba
\tag{88.6}
\]

has zero first derivative at the origin but nondegenerate mixed Hessian

\[
 dc|_0=0,
 \qquad
 \operatorname{Hess}_0(c)=
 \begin{pmatrix}0&1\\1&0\end{pmatrix}.
\tag{88.7}
\]

Thus the individual arrows occur at response order one and their composite
first occurs at order two. This is the first exact example in the project
where object-per-dimension must distinguish Ext degree from response order.

Give `a` and `b` independent Rees orders. The composite has bidegree `(1,1)`.
For the graph relation

\[
 r=c-ba,
\tag{88.8}
\]

the initial form is selected by comparing `wc` with `wa+wb`: the two open
chambers retain `c` or `ba`, and the wall retains `c-ba`. The polynomial
`c-ba` is prime because its quotient is `k[a,b]`, while its zero-output fibre
`c=0` is the reducible divisor `V(a)∪V(b)`. Prime graph and reducible factor
fibre are therefore compatible, not contradictory.

## 2. Cross-ratio symmetry has a faithful root lift and a history kernel

Permuting four ordered points transforms a cross-ratio `x` among

\[
 x,\quad x^{-1},\quad1-x,\quad(1-x)^{-1},
 \quad\frac{x}{x-1},\quad\frac{x-1}{x}.
\tag{88.9}
\]

### Theorem 2 (quotient tower and Coxeter cells)

The resulting action factors as

\[
 S_4\longrightarrow S_4/V_4\cong S_3,
\tag{88.10}
\]

with Klein-four kernel. It is not faithful on label history. The same
permutation action on the root lattice

\[
 A_3=\{(n_1,n_2,n_3,n_4)\in\mathbb Z^4:
 n_1+n_2+n_3+n_4=0\}
\tag{88.11}
\]

is faithful, permutes all twelve signed roots, and is represented in the
simple-root basis by 24 distinct unimodular matrices. The adjacent
transpositions satisfy

\[
 s_i^2=1,
 \qquad s_1s_3=s_3s_1,
 \qquad s_is_{i+1}s_i=s_{i+1}s_is_{i+1}.
\tag{88.12}
\]

These identities give exact rank-two Coxeter higher cells. If `D8` denotes
the stabilizer of one unordered boundary pairing, there is a further tower

\[
 S_4\;(24)
 \longrightarrow S_4/V_4\;(6)
 \longrightarrow S_4/D_8\;(3),
\tag{88.13}
\]

whose successive fibres have sizes four and two. It separates label history,
cross-ratio chart, and boundary pairing.

The Artin projection `B4→S4` leaves the pure braid group `P4` as a genuine
history residual. For example, `σ_i^2` acts trivially in `S4` but has
exponent sum two. Coxeter 2-cells therefore do not fill all braid histories.

For an oriented hereditary `A3` heart, the six positive roots name the six
interval indecomposables and negative roots may be represented by shifts.
Reflection functors generally change the orientation of the heart. This
gives a guarded root/heart adapter, not an action inside one fixed heart.
Moreover `Id` and the double shift have the same action on `K0`, so equality
of root-lattice matrices cannot certify functor-level derived coherence.

## 3. Incidence is the exact scalar curvature of every partial shift

Let a finite directed graph support a weighted adjacency `T` with at most one
nonzero entry in every row and column. Such a loop-free partial shift is a
disjoint union of directed paths and directed cycles. Write

\[
 \beta_e=|T_e|^2>0,
 \qquad r=B\beta,
\tag{88.14}
\]

for the oriented incidence matrix `B`. Sparsity gives

\[
 [T^*,T]=\operatorname{diag}(B\beta).
\tag{88.15}
\]

Fix `z=x+iy` with `y>0`, and set

\[
 \theta_v=\arg(z+r_v),
 \qquad
 \gamma_v=\cos\theta_v,
 \qquad
 m(\beta)=\sum_v|z+r_v|.
\tag{88.16}
\]

Consider the positive flow

\[
 (\log\beta)'=B^T\theta.
\tag{88.17}
\]

### Theorem 3 (incidence mass law)

Along every such solution,

\[
 \boxed{
 m'(\beta)
 =\sum_e\beta_e
 (B^T\gamma)_e(B^T\theta)_e\le0.}
\tag{88.18}
\]

Indeed, `γ=cos θ` and cosine is strictly decreasing on `(0,π)`, so the two
endpoint differences have opposite signs. Equality on an active edge forces
equal endpoint phases and hence equal endpoint curvatures.

For the two-edge `A3` chain, coordinate derivatives change sign on

\[
 2\beta_1=\beta_2,
 \qquad
 \beta_1=2\beta_2.
\tag{88.19}
\]

A coordinate can grow outside the central chamber, yet (88.18) stays strict.
This resolves the sign-wall obstruction left by Theory 87: coordinatewise
monotonicity was the wrong Lyapunov demand.

Every nonnegative `A3` trajectory is global and converges to zero. In the
positive interior, with `L=|z|`,

\[
 \frac{\beta_1}{\beta_2}\to1,
 \qquad
 t\beta_i\to\frac{L^2}{y},
 \qquad
 t^2(m-3L)\to L.
\tag{88.20}
\]

On either invariant axis the corresponding constants are

\[
 t\beta\to\frac{L^2}{2y},
 \qquad
 t^2(m-3L)\to\frac L4.
\tag{88.21}
\]

Thus the interior genuinely couples and self-balances; it is not the product
of two one-arrow asymptotics.

## 4. Graph topology selects the stationary geometry

### Theorem 4 (path–cycle component theorem)

For every finite directed path, `B` is injective, mass sublevels are compact,
and (88.17) converges globally to zero. For a positive directed `n`-cycle,

\[
 \ker B=\mathbb R\mathbf1\cong H_1(C_n;\mathbb R),
\tag{88.22}
\]

and

\[
 \frac d{dt}\log\prod_e\beta_e
 =\mathbf1^TB^T\theta=0.
\tag{88.23}
\]

Consequently

\[
 \beta(t)\longrightarrow
 \left(\prod_e\beta_e(0)\right)^{1/n}\mathbf1.
\tag{88.24}
\]

The full nonnegative ray is stationary. If a cycle has a zero edge, its
positive support breaks into paths and converges to zero. Componentwise,

\[
 \operatorname{Stat}(T)
 =\ker B\cap\mathbb R_{\ge0}^{E}
 \cong\mathbb R_{\ge0}^{\,b_1}.
\tag{88.25}
\]

This is an exact topology-to-dynamics statement: closing a path creates an
`H1` coordinate, changes a point attractor into a cone, and requires a
conserved geometric mean to choose the limiting point.

There is also a general linear fold behind it. Let `PH` be orthogonal
projection to `ker B`. For every finite incidence matrix,

\[
 \mathcal F_B:\beta\longmapsto(B\beta,P_H\beta)
\tag{88.26}
\]

is injective. If two inputs have the same image, their difference lies both
in `ker B` and its orthogonal complement. On a forest the second coordinate
vanishes; on a cycle it is the harmonic circulation. The static projection
records an arithmetic mean, while the nonlinear flow preserves a product and
selects a geometric mean. The distinction is a typed dynamic residual.

## 5. Branching is the sharp boundary of scalar incidence

The partial-shift guard cannot be silently dropped. For the two-arm star

\[
 T=aE_{12}+bE_{13},
 \qquad p=|a|^2,\ q=|b|^2,
\tag{88.27}
\]

one obtains

\[
 [T^*,T]=
 \begin{pmatrix}
 -(p+q)&0&0\\
 0&p&\bar a b\\
 0&\bar b a&q
 \end{pmatrix}.
\tag{88.28}
\]

The incidence shadow retains only the diagonal. If both arms are live, the
off-diagonal term changes spectral data; for example the trace-square gap
between the full curvature and its diagonal shadow is

\[
 2pq>0.
\tag{88.29}
\]

With one live arm the term vanishes and incidence is exact again. This is a
sharp obstruction, not evidence against a branching theorem. It says that
any such theorem must use full matrix curvature, a nonabelian moment, or an
equivalent phase-sensitive residual. No scalar function of `Bβ` alone can
reconstruct (88.28).

## 6. The relation graph identifies the Kähler and incidence observers

Introduce an output coordinate and the potential

\[
 \Phi_\tau(a,b,c)
 =|a|^2+|b|^2+\tau|c-ba|^2,
 \qquad\tau>0.
\tag{88.30}
\]

The triangular polynomial automorphism

\[
 (a,b,c)\longleftrightarrow(a,b,u=c-ba)
\tag{88.31}
\]

shows that `Φτ` is the pullback of a flat strictly plurisubharmonic potential.
On the relation graph `u=0`, it becomes `|a|²+|b|²`.

The arrow weights for the vertex torus are

\[
 w_a=(-1,1,0),
 \qquad w_b=(0,-1,1),
 \qquad w_u=w_a+w_b=(-1,0,1).
\tag{88.32}
\]

Hence the graph moment restricts exactly to

\[
 \mu|_{u=0}
 =|a|^2w_a+|b|^2w_b
 =B(|a|^2,|b|^2).
\tag{88.33}
\]

Equations (88.15), (88.18), and (88.33) identify a common incidence carrier
for commutator curvature, torus moment, and mass dissipation. They do not
identify their codomains: the moment, curvature matrix, scalar mass, and
factorization relation remain separately typed observers.

## 7. The common object is a dependent seven-region packet

The earned carrier has 44 fields grouped into seven dependent regions:

\[
 \begin{array}{c|l}
 \text{region}&\text{representative fields}\\ \hline
 \text{algebraic}&(a,b,c),\ (c-ba),\ \text{factor order and components}\\
 \text{deformation}&\text{stack stratum, stabilizer, tangent, Ext, KS, response}\\
 \text{filtered}&\text{lattice, two orders, Core initials, Newton face}\\
 \text{symmetry}&\text{labels, cross-ratio, roots, Coxeter cells, braid, heart}\\
 \text{topological}&B,\ C_1,\ C_0,\ H_1,\ \text{support and attachments}\\
 \text{metric/dynamic}&\Phi,\mu,z,m,\text{flow, dissipation, asymptotics}\\
 \text{adapters}&\text{poly, factorization, ETP, EML, fold, rank, Core, Work2}.
 \end{array}
\tag{88.34}
\]

Every comparison names its guards, map, residual, and proof receipt. Five
hostile packets are rejected: a cycle without `H1`, branching reduced to
incidence, `K0` treated as derived coherence, EML released without sheets,
and a Core initial form without a lattice.

The corresponding object-per-dimension address has at least six independent
rank kinds:

\[
 (r_{\rm stack},r_{\rm chain},r_{\rm Ext},r_{\rm response},
   r_{\rm Rees},r_{\rm rewrite}).
\tag{88.35}
\]

Relative attachment, not absolute dimension, tells which semantic data a
cell preserves. A Coxeter 2-cell, a second response, an `H1` class, and a
codimension-two Rees face may share a displayed rank without becoming the
same kind of object.

## 8. Consequences for the unified lineages

- **Polynomial complex.** The prime graph `c-ba`, its reducible zero fibre,
  mixed Hessian, and three-face Newton fan now share a certified carrier.
- **Factorization.** Ordered composition, zero-fibre branches, Rees order,
  and graph normal are simultaneously visible without erasing units or
  factor order.
- **ETP.** A sorted relation cell can carry composable arrows, output,
  Coxeter comparison cells, proof attachments, and obstruction outputs.
- **EML.** A guarded multiplication macro can occupy the same operation port
  while retaining domain, sheets, DAG sharing, and expansion provenance.
  It does not evaluate Ext, Rees, or Coxeter data.
- **Fold.** Incidence becomes lossless after adjoining its homology fibre;
  factor, label, and braid histories remain additional relative residuals.
- **Object per dimension.** Stack degree, chain degree, Ext degree, response
  order, Rees codimension, and rewrite dimension coexist and interact by
  adapters rather than equality.
- **Work2 topology.** Chain boundaries, cycle homology, Coxeter fillers, and
  unfilled braid histories are literal cells in one higher carrier.
- **Core.** Independent arrow walls and their intersection distinguish
  coordinate initials from the composite initial.
- **Kähler/dynamics.** Graph moment equals incidence curvature and source mass
  is globally Lyapunov on the maximal proved sparse class; live branching
  demands matrix functional calculus.

The unification is therefore a relation among observers of one arranged
complex, not a claim that every lineage computes one invariant:

\[
 \boxed{
 \text{deformation characters}
 +\text{faithful symmetry lift}
 +\text{incidence residual transfer}
 +\text{topology-selected dynamics}.}
\tag{88.36}
\]

## 9. Source consequences and exact frontier

All 30 prospectively frozen campaign targets close. The main direct source
advance is bounded but substantial: all five declared obligations of
Question 5.18 hold for finite loop-free partial shifts with diagonal positive
metric and a common upper-half-plane central parameter. The result includes
global flow control, not merely a sign computation.

The other source interfaces gain machinery rather than closure:

1. Conjecture 3.4 gains a signed-root/changing-heart obstruction coordinate;
2. Conjecture 5.8 gains a presentation-sensitive graph/moment observer;
3. Question 6.24 gains a rank-two Rees/Core/Ext test bed; and
4. Conjecture 7.10 gains the `24→6→3` cover and explicit heart-history data.

All five ambient interfaces remain open. In particular, Theory 88 does not
prove arbitrary narrow surgery, arbitrary presentation independence,
branching source-flow control, general nonsplit harmonic norms, or global
apartment change.

## 10. Reflection, promotion, and the next intersection

Eight prospectively frozen reflection queries retain 24 paths through all 15
allowed operations and promote no theorem. Thirty-eight native proof,
residual, or obstruction productions grow the persistent grammar from 523 to
561. The global atlas reaches 535 nodes, 1,092 edges, 306 higher cells, and
253 residual signatures. An independent implementation reconstructs five
finite seams through 1,896 panels without importing a campaign mathematics
helper or replaying historical Works.

The sharp next intersection is already visible. Changing the orientation of
an `A3` heart by a simple reflection turns a chain-like partial shift into a
fork-like branching operator. On one side scalar incidence proves the
Lyapunov theorem; on the other the matrix term `conjugate(a)b` appears. A
reflection-covariant matrix moment/Lyapunov atlas would therefore attack the
branching source question and derived Coxeter coherence through the same
minimal carrier. This is the recommended successor, with higher rank held
back until the `A3` transition itself is understood.

> **Freeze evidence, not ontology.**
