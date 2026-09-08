# Theory 99 -- natural correspondences and the kernels of totalization

Status: scoped unified theorem for Works 2093--2116. Date: 2026-09-08.

## 1. The carrier that the endpoint shadow was missing

The common object exposed by this campaign is not a scalar operation and not
one absolute cell dimension.  It is a typed correspondence

\[
 A\xleftarrow{\ell}W\xrightarrow r B                       \tag{99.1}
\]

together with a declared observer or totalizer `Z`.  The apex `W` retains
the witnesses forgotten by `Z(W)`.  The useful relative ranks are

| relative rank | datum |
|---:|---|
| 0 | typed input or output boundary |
| 1 | witness apex and its two legs |
| 2 | comparison of apices compatible with the legs |
| 3 | coherence among comparisons |

Composition at rank one is pullback.  Rank two retains the witness bijection,
chain map, natural transformation, or transport arrow that justifies a
comparison.  Rank three retains associativity, an interchanger, a Bianchi
cell, or another coherence.  The ambient category is part of the type: a
finite-set span, an action-groupoid span, a derived zigzag, and a
metric-framed tangent map are not silently interchangeable.

For an observer `Z`, define its automorphism kernel on a carrier by

\[
 \operatorname{Iso}_Z(W)
 =\ker\!\left(\operatorname{Aut}(W)
      \longrightarrow\operatorname{Aut}(Z(W))\right).     \tag{99.2}
\]

This is the exact part of the emerging **totalizer-kernel principle**:
observer-invisible automorphisms are closed under composition, and a fold is
not conservative merely because its observed value is unchanged.  A
residual `rho` repairs the loss on a declared class when `(Z,rho)` is jointly
conservative.  Formula (99.2) does not assert that all totalizers have the
same kernel, or that automorphism blindness is their only possible loss.

## 2. Natural residuals are local systems with curvature

Let chart `i` carry a finite residual fibre `F_i` and let

\[
 T_{ij}:F_i\longrightarrow F_j
\]

be a bijective transport on an oriented base edge.  These data form a
functor on the path groupoid.  Extending it across a filled triangle requires

\[
 T_{jk}T_{ij}=T_{ik}.
\]

The exact defect based at `i` is

\[
 \boxed{\kappa_{ijk}=T_{ik}^{-1}T_{jk}T_{ij}.}            \tag{99.3}
\]

Under a change of fibre frames `u_i`, edge transports become

\[
 T'_{ij}=u_jT_{ij}u_i^{-1},
\]

and therefore

\[
 \boxed{\kappa'_{ijk}=u_i\kappa_{ijk}u_i^{-1}.}          \tag{99.4}
\]

Thus the representative is gauge-dependent while its conjugacy class and
fixed-point data are intrinsic.  Four vertices obey the nonabelian Bianchi
law

\[
 \kappa_{ikl}\kappa_{ijk}
 =\kappa_{ijl}\bigl(T_{ij}^{-1}\kappa_{jkl}T_{ij}\bigr). \tag{99.5}
\]

The finite `S_3` audit verifies (99.5) on 1,119,744 panels.  A nonidentity
`kappa` on a filled simplex is curvature (indeed a nonabelian coboundary in
this presentation), not automatically a nontrivial cohomology class.  On an
unfilled loop it is holonomy and no filler equation requires it to vanish.

A spanning-tree gauge makes every tree edge the identity.  Each chord is
then exactly the holonomy of its fundamental cycle.  The conjugacy-invariant
displacement

\[
 \mathcal E(T)=\sum_{e\notin\tau}
   \#\{a:T'_e(a)\ne a\}                                  \tag{99.6}
\]

is a genuine metric observable of residual curvature.  It supplies a
necessary-and-sufficient filler criterion for a declared cycle: its boundary
transport extends as a flat 2-cell exactly when the holonomy is the identity.
It diagnoses a missing Work2 filler but does not create a source-native one.

Dependent towers are not products.  If an outer address `b` transports by
`beta_ij` and its inner fibre transports by `alpha_ij[b]`, then

\[
 T_{ij}(b,a)=\bigl(\beta_{ij}(b),\alpha_{ij}[b](a)\bigr). \tag{99.7}
\]

Composition uses the transported intermediate address.  The total fibre is
the Grothendieck dependent sum `Sigma_b A_b`; replacing it by a Cartesian
product erases the outer action on the inner carrier.

## 3. Finite trace is witness-preserving pull--push

For a finite map `p:X->S` and weights in a commutative additive object,

\[
 (p_!\varphi)(s)=\sum_{x\in p^{-1}(s)}\varphi(x).         \tag{99.8}
\]

The relevant carrier is the addressed fibre, not only the sum.  In a
pullback square, the Beck--Chevalley comparison is the literal bijection of
witness fibres.  A merely commutative square can agree after summation while
failing this gate.

For composable finite maps `X ->^p S ->^r B`, the canonical equivalence

\[
 \{x:r(p(x))=b\}
 \cong
 \coprod_{s:r(s)=b}\{x:p(x)=s\}                         \tag{99.9}
\]

proves Fubini.  The same fibre gives the projection formula, and replacing
coefficients by finite jets proves coefficientwise jet transport.  The jet
result requires a fixed finite fibre; a parameter-dependent fibre needs a
stratified correspondence.

More symmetrically, a finite correspondence is (99.1).  Its multiplicity
matrix is

\[
 M_W(b,a)=\#\{w:\ell(w)=a,\ r(w)=b\}.
\]

Pullback composition gives

\[
 \boxed{M_{W\times_BV}=M_VM_W,}                         \tag{99.10}
\]

but the middle-address bijection, not matrix arithmetic, is the proof.
This is the literal carrier shared with composed HDAG witness refinements.
A new bounded factorization instance uses factor pairs `(a,b)` as the apex
and their product as a leg; the divisor-count function is its multiplicity
shadow.  Equal products therefore retain distinct factor witnesses.

For group actions, an orbit-to-target assignment descends as a function
exactly when it is orbit-constant.  Without that guard it is naturally a
relation retaining representatives.  Duality reverses the span and
transposes its Boolean or multiplicity matrix; it need not produce an inverse
function.  Equivariant pullbacks survive in action groupoids, whereas coarse
orbit sets do not preserve even the free `C_2` pullback control.

Transport and trace have an exact interchanger.  If `u_X` and `u_S` are
permutations, then

\[
 P_pU_X=U_SP_p
 \quad\Longleftrightarrow\quad
 p\,u_X=u_Sp.                                            \tag{99.11}
\]

The same equation says that `u_X` restricts to a bijection
`p^{-1}(s) -> p^{-1}(u_Ss)`.  Over a fixed `p`, trace has vertical isotropy

\[
 \boxed{\operatorname{Iso}_{p_!}(X)
       \cong\prod_{s\in S}S_{|p^{-1}(s)|}.}              \tag{99.12}
\]

Consequently a triangle can have nontrivial vertical curvature while every
fibre sum remains unchanged.  The holonomy displacement (99.6) detects what
the scalar trace forgets.

## 4. The `A2` braid is a natural shifted cell

Explicit cone and fibre reflection functors on the derived arrow category
give two adjacent three-step routes.  They are not equal without a shift.
For every finite-dimensional arrow `f:A->B`, both routes admit canonical
quasi-isomorphisms through the reversal complex:

\[
 \mathbb L_{121}(f)
 \xrightarrow{\sim}\operatorname{rev}(f)[1]
 \xrightarrow{\sim}\mathbb R_{212}(f)[2].               \tag{99.13}
\]

The block maps commute with every morphism square `vf=f'u`, so localization
gives the natural comparison

\[
 \boxed{\mathbb L_{121}\cong\mathbb R_{212}[2].}         \tag{99.14}
\]

This is a genuine derived/change-of-heart result, not a `K0` shadow.  The
unshifted statement is false already on a simple object, whose two images
occupy degrees `-1` and `+1`.  In the root orbit category `D^b(A_2)/[2]`, the
central residual is identified with the identity and (99.14) becomes an
unshifted cell.  This explicit calculation is consistent with the standard
derived BGP reflection equivalences; see [Zhu, Lemma 2.1](https://arxiv.org/html/math/0511380#S2).

Extension by zero from an adjacent full `A2` subquiver is exact, fully
faithful, and extension-closed.  Hence (99.14) embeds in the parabolically
supported sector of a larger type-`A` quiver.  A nonzero outside incident
arrow changes the cone and remains the exact obstruction to an ambient braid
promotion.

The EML bridge is also literal.  At a noncritical branch panel, write the
derivative as a covector

\[
 f_n=dN_n:\mathbb C^2\longrightarrow\mathbb C.
\]

An ordered Hermitian transverse/kernel frame `F_n` defines

\[
 U_{nm}=F_m
 \begin{pmatrix}\|f_n\|/\|f_m\|&0\\0&1\end{pmatrix}F_n^*. \tag{99.15}
\]

Then

\[
 f_mU_{nm}=f_n,
 \qquad U_{nm}\ker f_n=\ker f_m,
 \qquad U_{m\ell}U_{nm}=U_{n\ell}.                      \tag{99.16}
\]

Thus EML branch charts carry a flat metric-framed first-jet connection, and
naturality transports the shifted BGP cell along it.  The construction is
not intrinsic without the frame and does not classify second jets or
nonlinear germs.

## 5. The scoped Natural Correspondence theorem

The preceding results assemble into the following statement.

> **Natural Correspondence theorem (finite and guarded-derived form).**
> In the finite-set, finite-action-groupoid, finite-dimensional derived
> `A2`, and noncritical metric-framed EML carriers constructed in Works
> 2095--2110, computation and comparison factor through the four relative
> ranks of the typed correspondence envelope.  Rank-one composition is
> witnessed by pullback, dependent sum, or localized chain composition;
> rank-two naturality is witnessed by fibre bijections, equivariant span
> maps, quasi-isomorphism zigzags, or frame intertwiners; and rank-three
> coherence is witnessed by associators, interchangers, cocycle/Bianchi
> cells, or naturality squares.  Every declared totalizer preserves these
> cells exactly under its stated guard, and its invisible automorphisms or
> residual shifts remain explicit rather than being promoted to equality.

The theorem is deliberately plural about ambient categories.  Its universal
content is the typed interface and observer-kernel discipline.  Its
mathematical content comes from the native theorem in each receiver.  A
shared diagram shape alone is never an identification.

## 6. Consequences for the formerly separate lineages

- **Fold.**  A fold is now a totalizer plus its kernel and residual
  completion.  Relative and nested folds preserve addresses by dependent
  sum; scalar collapse is only one observer.  Work2 filler search becomes a
  holonomy-vanishing problem, and HDAG fold composition becomes pullback of
  witness apices.
- **Poly complex.**  Its strongest role is incidence: boundaries,
  correspondences, comparisons, and coherences occupy relative ranks.  A
  polyhedral cell can store commuting transformations without identifying
  their intermediate values.  Metric holonomy supplies geometry even when
  a scalar invariant is constant.
- **ETP and factorization.**  Products are supplemented by addressed factor
  apices, multiplicity shadows, and the previously constructed Koszul and
  associahedral proof fibres.  The new correspondence bridge explains how
  factor counts, stable proof histories, and HDAG witnesses can share
  pullback composition without becoming the same algebra.
- **EML.**  A uniform operation tree now has branch local systems, finite
  jets, and a flat first-order metric connection.  Its fold can share DAG
  subexpressions while the deck/frame kernel records what an evaluated jet
  forgets.
- **Object-per-dimension.**  It gains its first stable portable semantics:
  use attachment-relative dimension for boundary, witness, comparison, and
  coherence, and keep the operation as a decoration.  This survives changes
  from sets to relations, complexes, and tangent spaces.
- **Work2 topology.**  The native-versus-free boundary remains decisive.
  Holonomy says when a flat filler could exist; only the source grammar can
  say whether that filler is native.
- **BGP/Coxeter.**  The old Weyl-group equality lifts to an actual natural
  derived cell with a central `[2]` residual.  Parabolic support is a relative
  address; outside incidence is the next base-change problem.
- **Metrics.**  Two independently useful structures now exist: intrinsic
  conjugacy/displacement data of residual holonomy and the guarded Hermitian
  connection between EML kernel lines.  They are compatible with folding
  precisely when their addressed transports are retained.

## 7. What reflection discovered and what it did not

Sixteen interfaces were frozen before search.  The answer-blind pass retained
946 admissible routes through twenty capability packets and the prior
961-production grammar.  Independent reconstruction, without scores,
confirmed four old `R07/R09` instances, admitted six new guarded or general
bridges, sharpened two criteria/interface principles, and kept four
`R03/R11` controls open.

Eighteen warning-free Lean 4.33 theorems formalize the stable finite spine.
The persistent grammar now has 995 productions.  The global relation complex
has 1,064 nodes, 2,190 edges, 2,395 higher cells, 1,321 residual signatures,
and 22,733 retained proof routes.  Every query has a freeze edge distinct
from its adjudication edge; all heuristic paths remain searchable but carry
no promotion authority.

The search therefore succeeded in the intended sense.  It made the
totalizer-kernel pattern visible and routed several literal constructions.
It did not prove a theorem, erase a hostile control, or close an analytic or
p-adic carrier by analogy.

## 8. Exact boundary

Theory 99 does not provide:

1. one category in which all correspondence species are literally equal;
2. a universal classification of all losses of an arbitrary totalizer;
3. an effective analytic orbit-factorization carrier for `R03`;
4. a principal p-adic logarithmic coordinate and domain-preserving fold for
   `R11`;
5. source-native Work2 fillers merely from vanishing boundary holonomy;
6. an ambient BGP braid across nonzero outside incidence;
7. an intrinsic, frame-independent EML connection beyond first jets;
8. completed, analytic, or derived trace theorems beyond finite fibres;
9. unshifted equality of the BGP routes in `D^b(A_2)`; or
10. completeness of the 995-production grammar.

These are open interfaces, not declarations of impossibility.

## 9. Successor frontier

The highest-value successor is an **Observer-Isotropy and Relative Kan
Frontier**.  It should first axiomatize kernels of typed totalizers and their
jointly conservative residual completions.  It should then use that calculus
in four deliberately different laboratories:

1. build an action-groupoid/sheaf orbit-factorization candidate for `R03` and
   separate local effectivity from monodromy;
2. construct principal-unit p-adic logarithm charts for `R11` and identify
   folds that preserve their domains;
3. compare Work2 holonomy-zero boundaries with the source-native filler
   registry; and
4. treat outside BGP incidence by relative Kan extension, recollement, or an
   explicit cone base-change cell.

A fifth lane should seek a projective or higher-jet replacement for the
chosen Hermitian EML frame.  A prospective grammar pass should occur only
after these native carriers or exact obstructions exist.

> **Freeze evidence, not ontology.**  Theory 99 promotes a correspondence
> interface and a family of exact kernels.  It leaves every unsupported
> identification available for future repair rather than hiding it behind a
> universal slogan.
