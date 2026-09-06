# Theory 84 — Section-curved admissibility and the binary grove frontier

Status: proved for normalized sections of linear category extensions,
finite-dimensional rational polyhedral admissibility, the stated receiver,
presentation, ETP, and guarded EML realizations, and matroidal generalized
marked groves; locally proved but globally open on the selected painted
analytic family. Date: 2026-09-06.

## 1. Sections carry curvature, not automatic functoriality

Let \(q:\mathcal E\to\mathcal B\) be an identity-on-objects surjective
\(R\)-linear functor, let \(I=\ker q\), and choose a normalized linear
section \(s\). The vertical two-cochain

\[
 \kappa_s(g,f)=s(g)s(f)-s(gf)\in I
\tag{84.1}
\]

vanishes exactly when \(s\) is functorial. Associativity forces the exact
Bianchi cell

\[
 \kappa_s(hg,f)+\kappa_s(h,g)s(f)
 =\kappa_s(h,gf)+s(h)\kappa_s(g,f).
\tag{84.2}
\]

For a normalized vertical one-cochain \(a\), the changed section \(s+a\)
has curvature

\[
 \boxed{\kappa_{s+a}=\kappa_s+\delta_sa+a\smile a.}
\tag{84.3}
\]

The quadratic term is necessary whenever \(I^2\ne0\); an exact truncated-
polynomial control leaves a nonzero \(t^4\) if it is deleted. Only the
square-zero sector reduces (84.3) to ordinary additive cohomology.

Left and right whiskering by \(s\) are themselves curved:

\[
 L_hL_g-L_{hg}=\kappa_s(h,g)(-),\qquad
 R_eR_f-R_{fe}=(-)\kappa_s(f,e),
\tag{84.4}
\]

while their mixed square commutes. Thus the general coefficient object is a
curved system. It becomes a section-independent natural system when
\(I^2=0\), and becomes a genuine local system on the separately guarded
invertible abelian or strict-action sector. In a nonabelian groupoid
extension, transport composes up to the inner automorphism of the factor
set, so an outer action plus factor data is the honest output.

## 2. Admissibility has a covariant/contravariant transport calculus

For a finite rational vector space \(V\) with finitely generated cone \(C\),
a positive map \(A:(V,C)\to(W,D)\) transports feasible points forward and
pulls \(D\) back to \(A^{-1}D\). With

\[
 C^\vee=\{\phi:\phi(C)\ge0\},
\]

one has

\[
 (AC)^\vee=\{y:A^\vee y\in C^\vee\},
\qquad
 b\notin A(C)\Longleftrightarrow
 \exists y\;(A^\vee y\in C^\vee,\ \langle y,b\rangle<0).
\tag{84.5}
\]

Hence primal values are covariant and obstruction witnesses are
contravariant. After dual norms are chosen, normalized witness strength
satisfies

\[
 \mu(A^\vee y;x)\ge \mu(y;Ax)/\|A^\vee\|.
\tag{84.6}
\]

No numerical margin is intrinsic without its norm.

For a commuting square, fine admissible pushforward is always contained in
coarse admissible pullback. Equality holds for cartesian squares and is
stable under nested base change. A noncartesian comparison has a genuine
Beck--Chevalley defect: the strict inclusion

\[
 A'(p^{-1}C)\subsetneq q^{-1}(A(C))
\tag{84.7}
\]

and the reverse polar inclusion retain both a missing primal lift and an
extra fine witness. The positive fold
\((x_1,x_2)\mapsto x_1+x_2\) sends \((-1,2)\) into the positive ray, so a
positive fold need not reflect admissibility.

This proves that existence, chosen lifting, section curvature, and
information retained by the parent history are distinct ranks.

## 3. Native realizations share a shape without sharing values

The section calculus has independent, non-metaphorical realizations.

- A prescribed-marginal receiver has zero-marginal circulation curvature.
  A \(2\times3\times2\) selector is nonflat, and a positive \(2\times2\)
  gauge has an essential quadratic term. Its curvature is not itself an
  admissible receiver.
- Ordered-word sections of \(F_r\to\mathbb Z^r\) have nonabelian
  presentation curvature. Abelianization is a fold whose vertical word
  retains lost attachment order.
- Secondary loop-intertwining and equivariant ETP operation-lift defects
  are degree-one derivations, whereas section factor curvature has degree
  two. The Theory 82 ETP gauge fibre remains
  \(\operatorname{Hom}(H\otimes H,H)\); no geometric operation is thereby
  selected.
- A guarded logarithm macrosection of the exponential cover has integer
  branch carry. Branch changes act by coboundary, and arithmetic carry
  transports exactly to logarithmic carry over roots of unity. Raw EML is
  neither made associative nor globally single-valued.

For receivers, curvature has a direct metric response. If
\(R_W=I-T_W^*T_W\), its exact linear--quadratic gauge change corrects the
difference between canonical-fold information loss and the sum of losses on
the retained parent history. On the native control, the curvature response
is \(-2D/9\) and moves \(D/2\) to \(5D/18\). Thus section curvature, fold,
and metric information meet in one exact comparison square without being
identified.

## 4. Marked groves have a universal binary reduction

Allow a marked network to carry a boundary-label map that may become
noninjective after contraction. With labels retained on quotient vertices,
its polynomial obeys, for every edge,

\[
 P_N=P_{N\setminus e}+x_eP_{N/e},
\tag{84.8}
\]

including loops, parallel edges, label collisions, and coloops. Matroidal
generalized marked-grove supports are minor-closed. The 215 positive
determinant representations inherited from Theory 83 are in fact totally
unimodular and remain constructive under every single-edge minor.

A finite reduction proves that \(U_{2,4}\) is not a generalized
marked-grove matroid: every realization would occur among 6,073,950 exact
graph--boundary panels, and none does. By the excluded-minor criterion,

\[
 \boxed{\text{every matroidal generalized marked grove is binary}.}
\tag{84.9}
\]

The regularity and half-plane-property frontier therefore contracts to two
minors:

\[
 \boxed{
 M\text{ regular}\Longleftrightarrow
 M\text{ has HPP}\Longleftrightarrow
 M\text{ has WHPP}\Longleftrightarrow
 M\text{ has no }F_7,F_7^*\text{ minor}}
\tag{84.10}
\]

for a matroidal generalized marked-grove support \(M\). The HPP/WHPP
equivalence uses the matched regular-matroid stability theorem recorded in
the [source addendum](marked-grove-fano-source-addendum.md); it is not
inferred from the finite corpus.

The prospective 48-recipe census separates cleanly: 24 supports fail basis
exchange, while all 24 matroids are binary, \(F_7,F_7^*\)-free, regular, and
HPP. The smallest negative support \(G18\) has the direct Rayleigh witness

\[
 \Delta_{0,2}(-\mathbf1)=-3.
\tag{84.11}
\]

The universal question remains whether \(F_7\) or \(F_7^*\) can occur as a
minor of a generalized marked-grove matroid. No absence theorem is claimed.

## 5. The painted horn is narrower, but remains a horn

The actual painted audit separates three carriers: exact-graph ends on the
torus, the affine quadrilateral corner, and the still-unconstructed
universal collared family. On all 24 actual endpoint Hessian blocks,

\[
 \|F^{-1}\|\le\tfrac12,\qquad
 \|B\|\le\tfrac92,\qquad
 \|F^{-1}C\|\le\tfrac58,\qquad
 \operatorname{gap}(S)\ge\tfrac78.
\tag{84.12}
\]

The permitted perturbation retains a positive Schur lower bound. Therefore
an actual near-kernel cannot be caused by an endpoint Hessian; it must
localize to splice, matching, collar, or corner transport.

At the affine corner, the one-scale chart
\(\sigma=\varepsilon\tau\) leaves an inverse of size \(1/r\). The nested
coordinate

\[
 \zeta=\varepsilon r\tau
\tag{84.13}
\]

normalizes the mode uniformly unless it belongs to the matching projection.
The fixed flat Cauchy--Riemann model is affine-linear, so its residual and
quadratic remainder vanish exactly; all nonlinear difficulty is now in
varying charts, cutoffs, and collar transport. Endpoint operators satisfy
\(H_{-s}=RH_sR\), and an invariant matching subspace has an orthogonal
projector commuting with reflection.

These are strong local inputs, not a global family theorem. All ten
selected-family leaves remain open and reduce to one five-field constructor:
a norm-continuous collared operator family in the nested charts, an
invariant matching subbundle, uniform coercivity or a normalized near-kernel
sequence, compatible nonlinear Newton data, and the spin/domain character
with twenty determinant transition maps. PA-LIN, PA-NL, PA-Z2, DET5, and
the painted filler remain unauthorized.

## 6. Dual obstructions admit a guarded adapter

Cone separation, cokernel annihilation, quantitative near-cokernels, and
adjoint-switched near-kernels fit one nine-field transport interface.
Exact and near-cokernel witnesses pull back contravariantly; a normalized
near-cokernel of size \(\eta\) forces every right inverse to have norm at
least \(1/\eta\). A near-kernel enters only after switching to the adjoint
variance.

The interface is deliberately nonidentifying. The native Hall witness pulls
back to a nonzero positive functional, while an analytic cokernel witness
pulls back to zero. Positivity and annihilation are different predicates,
and neither licenses a selected-family Fredholm conclusion.

## 7. Prospective reflection gained reach without authority

The sealed 415-production predecessor grammar reached none of 62 target
queries. Eighteen independently proved productions, and only those
productions, reach all 62. The resulting proof forest retains 74 paths in
nine schema charts, compressing 65 repeated instances without deleting an
alternative. Twelve cleanroom attacks and ten prospective reflection
attacks are rejected.

Four genuinely new connections remain review requests rather than
productions:

1. receiver curvature with admissibility transport;
2. grove regularity disposition with polar witnesses;
3. localized painted obstruction with dual-obstruction transport; and
4. Bianchi cells with curved coefficient systems at the next rank.

The promoted global complex has 398 nodes, 879 typed edges, 218 higher
cells, and 177 residual signatures; the grammar has 433 productions. Search
made relations visible. Native proofs and fresh seam-level reconstruction,
not reachability, authorized every addition.

## 8. Unified consequence

Theory 84 upgrades the Theory 83 packet to

\[
 \boxed{
 \mathfrak S=(C_\bullet,\mathcal A,\rho,\det C_\bullet,
 \partial,\Gamma;\ q,s,\kappa_s,\nabla^s,\mathcal O),}
\tag{84.14}
\]

where \(q,s,\kappa_s\) record a compositional lift, \(\nabla^s\) is its
typed curved coefficient transport, and \(\mathcal O\) is a guarded
obstruction-transport interface. This is a schema whose coefficient and
admissibility types vary by lineage, not a claim that all defects have one
value space.

- **Poly and factorization** gain deletion--contraction, constructive TU
  minors, and a universal binary reduction whose live divisor is the
  \(F_7/F_7^*\) frontier.
- **Fold** gains exact transport of primal, polar, quantitative, curvature,
  and information residuals, together with a precise nonreflection defect.
- **ETP and EML** gain native section/cover curvature instances while
  retaining their different degrees, fibres, domains, and branches.
- **Object-per-dimension** gains an existence/choice/curvature/Bianchi
  ladder and a second local/model/family/filler ladder.
- **Metrics** gain an exact receiver response law and a painted localization
  theorem with the nested \(\varepsilon r\) scale.
- **Work2 topology** gains a curved-coefficient Bianchi cell and a sharper
  relative Fredholm obstruction interface, but no unproved analytic fill.
- **Reflection** gains a larger typed chart and four high-value questions
  while remaining outside theorem authority.

The immediate frontiers are therefore structural rather than cosmetic:
construct the receiver curvature--admissibility comparison square; decide
the \(F_7/F_7^*\) generalized-grove realizability problem; and build the one
universal painted five-field constructor. Those three problems test the
same principle from finite, combinatorial, and analytic sides: whether a
local section can transport admissibility without erasing the obstruction
that records its failure.

> **Freeze evidence, not ontology.**
