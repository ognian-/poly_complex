# Moment metrics and admissibility in the Kähler comparison nerve

Status: developing. Date: 2026-09-06.

## 1. Rank-skipping frame changes carry a convex metric fibre

Let \(a=(a_1,\ldots,a_n)^T\) be parallel arrows and let \(b=Ta\), where
\(T:\mathbb C^n\hookrightarrow\mathbb C^m\) has full column rank. For a
Hermitian arrow metric \(W\), write

\[
 \mu_W(b)=\sum_{r,q}W_{rq}[b_r,b_q^*].
\tag{KMA.1}
\]

Direct expansion gives

\[
 \mu_W(Ta)=\mu_{T^*WT}(a).
\tag{KMA.2}
\]

Hence the complete metric-repair fibre over \(T\) is

\[
 \mathcal W_T=\{W=W^*>0:T^*WT=I_n\}.
\tag{KMA.3}
\]

### Theorem 5 (rank-skipping metric-repair theorem)

The fibre \(\mathcal W_T\) is nonempty exactly when \(T\) is injective. If
\(T^+=(T^*T)^{-1}T^*\) and \(P=TT^+\), then

\[
 W_0=(T^+)^*T^+,
 \qquad
 W_\lambda=W_0+\lambda(I-P),\quad\lambda>0,
\tag{KMA.4}
\]

satisfy \(T^*W_\lambda T=I\), and \(W_\lambda\) is positive definite.
Moreover \(\mathcal W_T\) is convex and therefore contractible. If \(m=n\),
it consists of the single metric \(T^{-*}T^{-1}\); for \(m>n\), transverse
metric choices remain as genuine fibre data.

*Proof.* Equation (KMA.2) is bilinearity. If \(Tx=0\), then
\(\langle T^*WT x,x\rangle=0\), so (KMA.3) implies injectivity. Conversely,
\(T^+T=I\), which proves the equality for (KMA.4). Its first summand is
positive on \(\operatorname{im}T\), its second on the orthogonal complement.
Convex combinations preserve positivity and the affine constraint. For
square \(T\), multiply the constraint by \(T^{-*}\) and \(T^{-1}\). \(\square\)

This strictly strengthens the finite Gram receipt of Work 902: it identifies
the entire repair moduli and explains the rank-skip. It also fixes the
boundary with the source conjecture. The paper's canonical construction uses
the identity arrow metric. Moving to \(W\in\mathcal W_T\) gives a
metric-decorated extension, not automatically the same unweighted source
presentation.

## 2. The duplicate-arrow holdout fails first at the canonical moment lift

Let \(Q\) have vertices \(1,2\), one arrow \(a:1\to2\), and weight
\(\theta=(-1,1)\). Its canonical moment quotient has

\[
 a^*a=e_1,\qquad aa^*=e_2.
\tag{KMA.5}
\]

Present the same path algebra using arrows \(a,b\) and relation \(b-a=0\).
With the source's unweighted moment sum the quotient instead has

\[
 2a^*a=e_1,\qquad2aa^*=e_2.
\tag{KMA.6}
\]

### Proposition 6 (minimal canonical-lift obstruction)

The evident identification of the presented algebras, which sends the old
arrow to the class of \(a\), has no star-moment lift between (KMA.5) and
(KMA.6). Its relation residual is

\[
 a^*a-e_1=-\tfrac12e_1\ne0.
\tag{KMA.7}
\]

This is the earliest failed observer rung: the underlying algebra and
relation ideal agree, while the canonical moment relation does not.

*Proof.* Equation (KMA.6) forces \(a^*a=\frac12e_1\), giving (KMA.7). The
idempotent is nonzero in the two-dimensional representation
\(a=2^{-1/2}E_{21}\), so the residual is not merely syntactic. \(\square\)

This is **not** a counterexample to Conjecture 5.8. The noncanonical map
\(a_{\rm old}\mapsto\sqrt2a_{\rm dup}\) is a star-isomorphism of the moment
quotients, and the metric repair \(W=\frac12I_2\) makes the identity-induced
map descend. The fixture separates three questions that must not be merged:

1. canonical lift of a fixed algebra identification (fails);
2. existence of some abstract star-isomorphism (holds here); and
3. functoriality after retaining the arrow metric (holds here).

## 3. Star-isomorphisms reflect the whole positive representation fibre

For a unital star-algebra \(B\) with distinguished vertex idempotents, let
\(\operatorname{Rep}^+(B)\) denote its admitted Hilbert star-representations:
the idempotents act as the prescribed orthogonal projections, and any named
nondegeneracy or dimension-vector guard is imposed explicitly.

### Theorem 7 (positive-representation pullback)

If \(\beta:B\overset\sim\to C\) is a unital star-isomorphism carrying every
distinguished idempotent and guard, then

\[
 \beta^*: \operatorname{Rep}^+(C)\longrightarrow
             \operatorname{Rep}^+(B),\qquad
 \rho\longmapsto\rho\beta
\tag{KMA.8}
\]

is an equivalence with inverse \((\beta^{-1})^*\). It preserves Hilbert
space, direct sums, unitary intertwiners, kernels, dimensions at vertices,
and the algebraic positive cone \(\sum x^*x\). In particular it both
preserves and reflects admissibility.

*Proof.* Precomposition preserves star, multiplication, the unit, and the
named idempotents. The two pullbacks compose to the identity. All listed
structures are computed after evaluation, and
\(\beta(\sum x_j^*x_j)=\sum\beta(x_j)^*\beta(x_j)\). \(\square\)

For a one-way star-homomorphism only pullback is automatic. Its image of
representations may be a proper subfibre, so positivity/admissibility
reflection and norm equality cannot be inferred from contractivity. This is
the categorical reason an inverse, rather than just a comparison arrow, is
required at the next observer rung.

## 4. The admissibility square is controlled by the relation kernel

Let \(F_P\twoheadrightarrow B_P=F_P/K_P\) be the free doubled star-algebra
quotient, including relation, adjoint, and moment generators. A proposed
free comparison \(\widetilde\beta:F_P\to F_{P'}\) descends precisely when
\(\widetilde\beta(K_P)\subseteq K_{P'}\). With an inverse lift it induces a
star-isomorphism precisely when

\[
 \widetilde\beta(K_P)=K_{P'}.
\tag{KMA.9}
\]

### Theorem 8 (star-moment Beck--Chevalley criterion)

Under (KMA.9), the square of quotient maps and free lifts is bicartesian in
the generated star-isomorphism sector, and its contravariant square of
admitted representation fibres is cartesian. Equivalently,

\[
 \rho K_{P'}=0
 \quad\Longleftrightarrow\quad
 (\rho\widetilde\beta)K_P=0.
\tag{KMA.10}
\]

If all named guards are transported, positivity and admissibility obey the
same exact square. At a finite linearized observer, an invertible transport
\(L\) satisfies

\[
 (LC)^\circ=L^{-*}C^\circ,
\tag{KMA.11}
\]

so polar obstruction witnesses transfer both ways. For only
\(L(C)\subseteq C'\), polar inclusion reverses and reflection is unavailable.

*Proof.* The quotient universal property proves (KMA.9); applying it to the
inverse proves equality and bicartesianness. Representations of a quotient
are exactly free representations annihilating its kernel, giving (KMA.10)
and Theorem 7. Equation (KMA.11) follows by substituting \(L^{-1}x\) in the
defining pairing inequality of the polar. \(\square\)

The four strict moves satisfy (KMA.9). Rank-skipping frames satisfy it in the
metric-decorated category after choosing \(W\in\mathcal W_T\). The
unweighted duplicate-arrow holdout fails (KMA.9) at its moment generator.
This single criterion therefore routes success and failure without changing
their ontology.

> **Freeze evidence, not ontology.**
