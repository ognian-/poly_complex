# Theory278 — independent review of the affine Milnor and cycle receiver

ADVISORY independent reconstruction at baseline
`56c4207159f7116aa81ad7d44ff27d1cbebd8709`; `automatic_promotions=0`.
The reviewer is distinct from the Hodge/corpus author. Reviewed proof SHA-256
`61f5cbdc30ca2d23f33da5300179bd2df0eb4e984041377a45696c994e6313dc`
and corpus text SHA-256
`65c9ef343a075da0f3ed1de122a11faf81c18e79664b9e2d9ba3848fd584e6f1`.
No author packet, old evidence, authority file or source mirror was edited.

## Verdict

Accept the scoped mathematical arguments: the actual global/local comparison,
the MHS comparison with its genuine algebraic morphism, the H3/H4 ranks,
the six-dimensional actual-cycle symmetry sector, and its two possible
weight-four (2,2) coordinates. The Kloosterman displayed-numerator inconsistency
is independently confirmed in the pinned source with its own node example.
There is no resulting Chow value, period value or standing hard-gate discharge.

The delicate MHS step is valid for this contraction. Section 2 below constructs
its morphism from a closed graph and smooth projection; no nonproper base-change
isomorphism is needed. The topology subsequently proves an isomorphism only
after taking the specified cohomology map. This distinction is essential.

## 1. Exhaustion and global/local topology

The gradient equations of H have a=q=h=0 and either B=b^4-d^4=0 or b=d=0,
the latter already included in B=0. Thus every nonzero fibre is smooth.
The printed rho is proper and its gradient vanishes only at the origin.

I independently reconstructed its constrained critical-point equations.
An active a,q or h forces |lambda|=1/2. If b,d are both active, multiplying
the two equations by b^3,d^3 and cancelling nonzero norms gives
b^4=2lambda bar(B), d^4=-2lambda bar(B). Therefore B is nonzero and
|lambda|=1/4; no a,q,h can then be active. If exactly one of b,d is active,
the magnitude is 1/2. Weighted Euler gives 4rho=8lambda bar(c), so rho/|c|
is exactly 1/2 or 1. The author's examples realize both ratios.

For a fixed R>|c| the normalized negative gradient is well-defined outside
rho<=R. Each point's finite-time flow stays in its own compact band, proving
existence until it hits the boundary; no uniform assertion at infinite time
is required. This gives the deformation retraction. Averaging the metric
over the finite symmetry group preserves rho,H and makes the flow equivariant.

The weighted balls are a cofinal neighborhood basis and the bound is uniform
when 0<|c|<epsilon. It is therefore a genuine local Milnor-fibre comparison
for the actual nonisolated polynomial, not a weighted-homogeneity slogan.
Deleting unused variables proves the same bounds for f and g. No topology
at infinity is silently substituted for a local stalk.

## 2. Constructing the MHS morphism without improper base change

Use unshifted topological-normalization nearby cycles throughout this paragraph;
Saito's perverse normalization differs by the uniform shift [-1]. Let
T=X times A1, let pi:Y -> A1 be the base-changed family, and let m:T -> Y
be the printed algebraic contraction. The source T is smooth. Factor m as

    T --i=graph(m)--> Y times T --p--> Y.

The graph i is a closed immersion because Y is separated; p is smooth
because T is smooth. Give Y times T the function pi p, so this is a
factorization over A1 and its restriction to the graph is pr:T -> A1.

For any bounded mixed-Hodge complex K on Y times T, the adjunction unit
K -> i_* i^* K, followed by nearby cycles and proper commutation for the
closed immersion, gives

    psi_(pi p) K -> i_0* psi_pr i^* K.

Adjunction gives i_0^* psi_(pi p) K -> psi_pr i^* K. Apply this to
K=p^* Q_Y and use smooth-pullback commutation to obtain exactly

    m_0^* psi_pi Q_Y -> psi_pr m^* Q_Y = Q_X.

Every arrow here is available in derived algebraic MHM. The only
commutation isomorphisms used are smooth pullback and proper pushforward;
they are recorded, with comparison to Saito's functor, in Tubach,
*Mixed Hodge modules on stacks*, Theorem 4.4.3 and Propositions 4.4.6,
4.4.10. This reference confirms the formalism, not this campaign's
topological isomorphism. [Primary published source](https://www.cambridge.org/core/journals/forum-of-mathematics-sigma/article/mixed-hodge-modules-on-stacks/EA17D66A509792ECFF343C8060554F99).

Since m_0 factors through the origin, its source is the constant complex
V_X, V=i_origin^*psi_pi Q_Y. Adjunction to X -> point gives the author's
V -> RΓ(X,V_X) -> RΓ(X,Q_X). The graph construction realizes the usual
nearby-cycle pullback map on rational complexes. On any compact sublevel
X_R, sufficiently small t sends the whole sublevel into one local Milnor
neighborhood. On a fixed branch over the punctured disk the induced map is
restriction from the local fibre to this scaled sublevel. Both its inclusion
into the local fibre and X_R -> X are homotopy equivalences by Section 1.
Thus the induced global cohomology map is an isomorphism.

The nonproper map m has not been asserted to induce an isomorphism of
nearby-cycle sheaves. The pointwise map V_X -> Q_X need not be one; its
derived global evaluation carries the higher-degree classes. The bounded
mixed-Hodge cohomology morphism has underlying rational isomorphisms, hence
is an MHS isomorphism by conservativity. The finite base change removes the
finite monodromy from the parameter loop while retaining the deck/finite
geometric actions. Those actions commute with the contraction. This proves
the specific missing Hodge bridge rather than inferring it from the flow.

## 3. Source scope, cohomology, and actual-cycle characters

I reread the pinned Saito TeX at Theorem 2.5, Theorem 5.3, Section 5's
filtration formulae, and the Section 3 nearby-cycle construction. The
vanishing-cycle hypothesis is exclusion of nonzero critical values; no
isolated-singularity condition on g is inserted. Constant complexes satisfy
the stated hypothesis by the direct critical-locus calculations.

The reduced cohomology of f is in degree 2 with dimension 49; g=1 consists
of two affine smooth quartics, each genus 3 with four points deleted, so its
reduced H0 has dimension 1 and H1 has dimension 18. The shifted TS tensor
therefore gives reduced H3=49 and H4=882 and no other reduced cohomology.
The global/local bridge is the reason these are statements about X.

The predecessor's full proper correspondence and its -1/8 coefficient were
checked as necessary proof inputs, not redefined. Direct substitutions in
the actual three residual equations show that tau_q,beta,delta exchange
the two surfaces, while sigma,kappa preserve each. Independent polynomial
ideal reductions check all 15 transformed equations. Thus these are genuine
conditions on the same cycle and not merely on its abstract source.

For the quartic, omega_rs extends at d=0 using db=d^3 b^-3 dd. Swapping b,d
gives exactly omega_sr, with no unnoticed minus sign. The simultaneous
eighth-root scaling exchanges the two components and multiplies the form
by zeta8^(r+s-4). On an l-eigenspace the component exchange therefore has
sign zeta8^(l-r-s+4). This reproduces the 12-dimensional diagonal sector.

I formed its entire 12-by-12 swap matrix independently. Its square is the
identity and its (-1)-eigenspace has dimension 6. Including the a-flip,
this is exactly kappa invariance. The surviving modes are 11 at (k,l)=(6,2),
33 at (2,6), and the symmetric 13+31 mode at (4,4), each for j=2,6.
The pushforward/inverse-pullback variance does not alter these sign and
invariance conditions. H3 has no beta-odd sector; this does not imply any
Gysin injectivity.

## 4. Hodge twists, monodromy orientation, and the two-coordinate bound

The Saito source uses exp(-2pi i alpha), -1<alpha<=0. Cohomology local-system
transport is inverse pullback of the geometric transport, so a geometric
eighth-root exponent e corresponds to alpha=e/8-1 for nonzero e, and 0
for e=0. Conversion of the increasing filtered-D-module index to Hodge
degree adds one when alpha+beta<=-1. The three weight cases are precisely
0,1,2 as printed. The beta correction changes comparison scalars but not
these finite semisimple dimensions/types. It cannot be discarded when
an actual period is later evaluated.

As an independent route for f, its Jacobian algebra is C[q,h]/(q^7,h^7),
with spectral sums sigma=1/2+j/8+k/8. This gives Hodge p=floor(3-sigma)
and weight 3 when sigma is integral, otherwise weight 2. This uses the
isolated weighted-Jacobian proposition from the Kloosterman source, not its
incorrect later Hilbert display and not the author's recursive f helper.
Combining with the quartic types and the directly read TS twist gives:

    (j,k;mode)     type      weight
    (2,6;11)      (3,1)       4
    (2,2;33)      (2,2)       4
    (2,4;13+31)   (3,2)       5
    (6,6;11)      (2,2)       4
    (6,2;33)      (1,3)       4
    (6,4;13+31)   (2,3)       5

These are the author's six entries, including conjugation and the Tate-node
control. Distinct finite characters prevent an unmentioned extension from
altering this sector. A codimension-two cycle class is a morphism
Q(-2) -> H4(X,Q), so it can occupy only the two weight-four (2,2) lines.
They form a two-dimensional rational receiver, but neither coordinate has
been computed. The compact genus-9 H1 is pure weight 1 of dimension 18;
the two affine quartics have weight dimensions 12 and 6. That is a genuine
MHS obstruction to replacing one source by the other.

## 5. The orthogonal source's displayed numerator really fails locally

I directly read lines 125–220 of the pinned
`2609.18313v1/source/NodalDef2026.tex` and checked its SHA-256 against the
packet. The displayed Hilbert series has numerator (1-t^m)^n, while the
next sentence gives n Jacobian generators of ordinary degree m-1 and the
following coefficient formula also uses m-1. The normalized grading is
explicit: t-degree equals beta*m. Thus the discrepancy is not explained
by a grading convention or the Saito/Steenbrink shift.

For the source's own node f=x^2+y^2, m=n=2, the Jacobian ideal is (x,y)
over C, so its graded quotient is one-dimensional in degree zero. The
display instead gives (1+t)^2, dimension 4. Replacing m by m-1 in that
numerator gives 1 and agrees with the next sentence and node spectrum.
The correction is confined to that displayed formula. No main deformation
theorem is refuted or imported, and no mirror file was changed. The squared
g has nonisolated critical locus, so the isolated Jacobian proposition
is not applied to g itself.

## 6. Validation boundary and remaining debt

The independent companion `apoly/theory278_hodge_review.py` imports no
author/repository code. It checks weighted Euler, 15 actual residual-ideal
substitutions, the full 12-dimensional swap matrix, six independently
computed Hodge rows, and the node Jacobian basis. All pass. The author's
four unit tests also pass. Neither execution checks analytic flow,
MHM functors, proper pushforward, a period, or Chow groups; the mathematical
arguments above carry those obligations.

The mirror was read only, with no downloads or writes. One additional primary
published reference was browsed to verify the exact nearby-cycle formalism;
it was not added to or managed inside the mirror. Source-scope and review
pins are in the JSON. No author revision is required for the stated claims.
Main alone decides admission. The two literal cycle coordinates, affine
Chow value, full support kernel, projective endpoint and second-block
transport all remain open, as do the fifteen standing hard obligations.
