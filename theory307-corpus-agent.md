# Theory307 source/adapter advisory

Status: source audit after the independently frozen blind packet.
`automatic_promotions=0`. This document changes neither the blind packet
nor any atlas, grammar, receiver proof or API.

Baseline: `0babea95b68e7fe89f9d30822aa42ebd320e68b2`.
Pinned source: Anne Larsen, *Fourier duality on compactified Prym
fibrations*, arXiv:2609.31604v1, read only at
`../poly-assist/sources/arxiv/2609.31604v1/source/main.tex`.
SHA-256:
`24b4cc69754b913bd8d21679d640fd46b58e2a5d15abcc725835b3ea38c49df8`.
Line anchors below refer to those TeX bytes. This is a targeted coefficient,
domain, composition and realization audit, not a replay of every geometric
proof in the paper. The inherited goodness certificate is
`theory306-prym.md/json`; its geometry remains an input.

## 1. Conclusion and novelty boundary

No unavoidable nonrational coefficient was found for the actual exponent-two
receiver. The full singular tau construction, including localization
inverse, has a rational form on the chosen finite quotient presentations.
Consequently the *explicit source cycles*, not arbitrary unspecified complex
projectors, have rational preimages. Polynomial Chow identities transfer
faithfully. The good-fibration and singular-inertia guards below remain
essential.

The paper already states a motivic decomposition of
`R pi_* Q_M` in its introduction (222–223) and rational perverse truncation
formulas in its main theorem (1355–1358). Conversely it explicitly defines
relative Chow correspondences with complex coefficients (1041–1042), and
defines realization in the complex constructible category (1067–1082).
Thus this campaign should claim an explicit receiver-local coefficient
audit and construction compatible with the stated source theorem, not the
first rational motivic decomposition, nor a correction of a source error
inferred merely from its notation.

Everything geometric stays over C: B=A1_C, the genus-two curve, the five
points zeta^5=1, the Prym and the sheaves. Rational *cycle coefficients* do
not require those points or sheaves to descend to a Q-model.

## 2. Rational singular tau, without a smooth-kernel shortcut

For every chosen quotient chart [Z/H], use H a product, subgroup or quotient
of Gamma=(Z/2)^4; all these groups have exponent at most two. Products over
the scheme B have the corresponding product action, with B acted on
trivially. In particular the P and inverse-P charts use Gamma on one factor,
their convolutions use products of Gamma, and fixed-sector charts restrict
these actions. The alternative [Jbar/J(C)] presentation need not be used
for this coefficient audit.

The source's finite quotient hypotheses are quasiprojective complex Z and
finite abelian H (263–267), not smooth Z. Its K0 is coherent-sheaf K-theory,
so the following also applies to singular relative products.

1. **Representation projection.** For each g in H,
   epsilon_g=|H|^-1 sum_chi chi(g)^-1 [chi] lies in R(H)_Q.
   All character values are signs; R(H)_Q is the product of |H| copies of Q.
   Multiplication by epsilon_g is the rational projection pi_g.
   Its C-extension is exactly the source's pi at 438–450.

2. **Localization inverse.** The fixed-locus proper pushforward
   i_(g*) between these epsilon_g summands is Q-linear and extends to
   the source's localization isomorphism. Since C is faithfully flat over
   Q, kernel and cokernel vanish already over Q, even for infinite
   dimensional K-groups. Its unique inverse is therefore Q-linear and
   C-extension-compatible. This proves rationality of the *singular*
   inverse used in tau; it does not assume a vector-bundle formula for P.
   The source itself states fixed-point localization at 341–349, and
   explains the inverse through an equivariant smooth ambient embedding
   at 346–374.

3. **Eigenvalue reweighting.** On Z^g the g-action on a coherent
   equivariant sheaf splits into plus and minus eigensheaves. The source's
   rho_g becomes [F_+]-[F_-], an integral signed operation on classes.
   Its transport from the g summand to the identity summand is exactly
   453–464; no new root of unity is inserted.

4. **Edidin–Graham step.** The source defines tauEG with target CH_Q
   at 390–397, and explicitly states its identity-localized rational
   isomorphism at 467–469. Hence tau_Q=tauEG_Q rho_Q i_*^-1 pi_Q
   C-extends to the complete stacky tau of 471–475.
   Source 387–388 supplies rational proper pushforward also for
   nonrepresentable maps; its group-order denominators are rational.

No finite-dimensional or smoothness assumption is needed for the faithful
scalar-extension argument itself. What matters is that the map being
inverted is already defined over Q and that its C-extension is the pinned
isomorphism. It would be invalid to infer a rational map from a merely
unspecified complex inverse or projector.

## 3. Genuine kernels, virtual Todd classes and compositions

The source's Proposition GS (1258–1262) supplies an honest coherent
P on M^vee times_B M, flat over both factors, and the actual derived inverse
P^-1=RHom(P^T,pi_B^*A)[dim pi]. These give integral coherent-K0 classes
before coefficient extension. For this receiver dim pi=2. No gerbe twist,
projective representation or fractional Chern root is introduced by hand.
The source's proof of genuine descent and its cocycle is 1930–1949.

For a moving g-eigenbundle V, every eigenvalue is -1. The denominator in
the stacky Todd construction is, under the splitting principle,
product_j(1+exp(-x_j)), with constant term 2^rank(V).
Its inverse has rational coefficients; negative virtual classes use the
group-homomorphism extension at 495–514. Fixed parts use ordinary rational
Todd series. On each bounded Chow degree, these formal inverses are finite
when applied to cycles. This does not establish integral or Z[1/2]
coefficients: factorial and ordinary Todd denominators remain.

Keep the source's exact virtual classes and signs from 1331–1337 in the
definitions of G and G^-1. In particular a virtual tangent class on a
singular lci product is not replaced by an ordinary tangent bundle.
The finite degree extractions and sums in 1338–1346 remain rational.

Relative composition (1040–1045) is proper pushforward of refined
intersection along the smooth middle receiver's diagonal. All operations
are Q-linear and commute with coefficient extension. Therefore injection
CH(-)_Q -> CH(-)_Q tensor_Q C transfers the source's inverse, Fourier
vanishing, cumulative idempotence, cross-character orthogonality,
complement and small-diagonal identities, after the explicit cycles have
been constructed over Q.

**Do not erase the inertia guard.** Source 552–565 requires a representable
regular embedding sitting in a suitable equidimensional Cartesian square
with smooth ambient stacks and equal codimension. Its formula uses the
ambient (Ie)^!, not an arbitrary (If)^!. Source 1429–1432 gives precisely a
case where the inertia of the regular embedding is not regular. The needed
composition setup is the diagonal factorization and smooth ambient
construction in 582–610; source 2537 says to use the absolute-product
ambient spaces for multiple compositions. The inherited M smoothness,
B smoothness, flatness and smooth/flat inertia-over-IB hypotheses are not
optional. Rational descent preserves this construction; it does not extend
its domain.

The Adams separation in 2487–2492 uses only integer powers and a rational
Vandermonde argument. Cross-character separation in 2017–2023 can use a
ratio -1 and divide by 2 here. Neither step forces a nonrational scalar.

## 4. Rational realization and exact nodal degrees

The rational group-average
e_kappa=(1/16) sum_alpha kappa(alpha)^-1 [Graph(sigma_alpha)]
is a rational character projector. It does not by itself construct the
perverse projectors. Nor does equality of its realization with the full
Fourier sector prove equality of those Chow correspondences.

The source's cycle/Borel–Moore/constructible correspondence at 1063–1082
uses proper pushforward and refined Gysin compatibilities that retain
rational coefficients. For finite-dimensional constructible Q-complexes,
extension to C is faithful, conservative and perverse-t-exact: the
support/cosupport conditions are unchanged. Once a rational idempotent is
constructed, the source's complex characterization identifies its rational
image as the characterwise perverse truncation. One does not descend an
arbitrary complex splitting by assertion.

For eta=eta_zeta, inherit the actual finite-support complex
K_eta = i_zeta* RΓ(E_zeta,Q)[-2], with Tate twist (-1) when keeping Hodge
structures. This rational form follows from the rational normalization
sequence and the sign projector, not from the complex Betti counts alone.
Its central dimensions are (0,0,1,2,1) in degrees d=0,...,4.
Point sheaves are perverse in degree zero, so the summand in cohomological
degree d has perverse degree d. Since the source convention (1091–1094,
1355–1358) is p<=k+b and b=1, the condition is **d<=k+1**.

| k | ranks of p_eta,k in d=(0,1,2,3,4) | ranks of q_eta,k |
|---|---|---|
| 0 | (0,0,0,0,0) | (0,0,1,2,1) |
| 1 | (0,0,1,0,0) | (0,0,1,2,1) |
| 2 | (0,0,1,2,0) | (0,0,0,2,1) |
| 3 | (0,0,1,2,1) | (0,0,0,0,1) |
| 4 | (0,0,1,2,1) | (0,0,0,0,0) |

The realization jumps have ranks 1,2,1 at k=1,2,3, not k=2,3,4.
This also matches the source's normalization shift d_gamma=1 and
k-d_gamma in 2204–2216.

There is a useful Chow dimension check. Here (b,h)=(1,2) and
(b_eta,h_eta,d_eta)=(0,1,1). Each mixed fixed-sector product has dimension
3. Its G_eta,i and Ginv_eta,i classes lie in CH_(4-i). Thus both
i=0 components vanish. In
A_i=G_eta,i circ Ginv_eta,4-i only i=1,2,3 can contribute.
The cumulative projectors stabilize at E=p_eta,3; p_eta,0=0 already
as a Chow correspondence, not only after realization.

## 5. Same-character coherence: raw differences versus a justified repair

The main agent correctly challenged any inference that the A_i themselves
are Chow projectors. A targeted search of the pinned source found
same-character Fourier vanishing only for i+j<2h (2466–2471).
For these A_i this gives A_i A_j=0 when i>j. Source 2501–2516 proves
cumulative projectors and complementary q's, not reverse-order nested
compatibility. The rational matrix example

    A0=[[1,0],[0,0]], A1=[[0,1],[0,0]], A2=[[0,-1],[0,1]]

sums to I, has all cumulative sums idempotent and A_i A_j=0 for i>j,
but A1 is nonzero nilpotent. This supplied skeptical control was
independently checked in audited Python. For k<l the residual
R_kl=p_k p_l-p_k is exactly the missing reverse-nesting condition;
(p_l-p_k)^2-(p_l-p_k)=-R_kl. Raw differences remain unasserted.

There is nevertheless a valid separate triangular construction, proposed by
the main agent and source-premise-audited here. Put P1=p_eta,1,
P2=p_eta,2 and E=p_eta,3. One-sided Fourier vanishing gives P2P1=P1.
The total degree-zero inverse identity and cross-character Chow vanishing
give EPi=PiE=Pi. Consequently

    D1=P1,
    D2=(E-P1)P2,
    D3=E-P1-D2

are pairwise orthogonal idempotents summing to E.
Indeed D2^2=D2 by P2P1=P1; D1D2=D2D1=0; D3 is the complement of
D1+D2 in the E-corner. This is not a proof that D2=P2-P1.
Their realizations isolate d=2,3,4 with ranks 1,2,1: the finite-support
constructible category is the derived category of point vector spaces,
with no cross-degree maps. The metric lane independently checks the
abstract algebra; this packet only audits its source/geometric premises.
No multiplicativity of this splitting is inferred.

## 6. Historical/orthogonal guard and reopening conditions

The same pinned source's historical comparison at 235–236 distinguishes
the LSV/Huishi connected-identity Prym setup from its whole norm kernel.
Here the normalization kernel has two elliptic torsors. Replacing it with
its identity component would discard the eta sector being constructed.
This historical warning is source-scoped; the cited external papers were
not separately read or downloaded. A transfer from a connected dualizable
abelian-fibration theorem needs a native comparison retaining the component
group and stack dual before it can reopen this receiver.

A second coefficient falsifier is available directly from the source's
finite Fourier example (1636–1649): replace C2 by C3. Then the individual
nonidentity character/evaluation idempotents use third roots of unity,
and R(C3)_Q=Q times Q(zeta3), not Q^3. Rational combinations of conjugate
sectors may survive, but the present sign-by-sign argument must be reopened.
Likewise characteristic two, integral coefficients, nonreduced curve
fibres, ramified smoothing, omitted stabilizers, a singular total M or a
non-flat inertia-over-IB map require new work.

Bounded outcome: rational descent route supported for the inherited
exponent-two good receiver; exact nodal truncation indices fixed; genuine
singular-inertia and coefficient guards retained; raw successive Chow
differences and graph-average equality not silently promoted. No standing
benchmark obligation is discharged. Main-agent adjudication remains the
only promotion boundary.

## 7. Independent review of the main receiver proof

I read the complete 204-line main draft `theory307-prym.md`, SHA-256
`268e83d59d5259dab0e0eba8cc6ebfb274f67fa4a82bc2b209fd896d5a4b31b1`.
No mathematical blocker was found in that pinned draft, conditional on its
explicit inherited goodness and pinned source-theorem inputs. This is a
separate proof audit, not increased authority through agent agreement.

The finite-presentation claim has concrete witnesses, not merely a group
analogy:

- `M^vee times_B M = [M times_B M / Gamma]`, with action on the first
  factor; the inverse-kernel product uses the action on the second factor.
- `r` dual factors use `[M^(times_B r) / Gamma^r]`. Fixed sectors replace
  the corresponding factors by `M^gamma`. Because B has trivial inertia,
  inertia commutes with these fibre products; the sector stacks retain
  their stabilizers instead of taking coarse quotients.
- Absolute products of the smooth M supply smooth ambient charts.
  The source's diagonal factorization uses the diagonal subgroup
  `Gamma -> Gamma times Gamma`, followed by the finite étale quotient map.
  These are again exponent-two presentations. Relative fibre products may
  be singular, which is precisely why the coherent-K0 singular tau is used.

The statement concerns these chosen presentations, not every possible
presentation of the same stack. Source independence of presentation over C,
followed by rational Chow injection, compares rational constructions when
both presentations under comparison have the audited rational construction.
It is not necessary to claim that an arbitrary alternate group presentation
splits over Q. Also `IM^vee -> IB` is flat; `IM^vee -> B` generally is not.
The main draft correctly retains the source's ambient construction rather
than inferring this stronger flatness. Its virtual tangent terms remain the
source's lci/ambient classes.

The faithful-extension proof is sound because both source and target and
the forward localization map are defined over Q *before* inversion. The
idempotent decomposition commutes with extension, so the complex map being
identified is exactly the source localization map. No finite-dimensionality
of K0 or Chow is assumed. At realization level, the rational cycles provide
the rational maps; extension only detects their specified perverse images.
The corrected boundary pieces use exactly the source relations audited in
Section 5, with no hidden use of reverse nesting, homological nilpotence, or
Chow faithfulness of realization.

### Precisely bounded successor: Fourier sector versus graph averaging

The equality `E_eta=e_kappa` is not proved here. Useful source hooks are:

1. The honest descent/cocycle proof at 1930–1949 and normalization in 1254.
2. The theorem-of-square identity for the genuine kernel at 1958–1966.
3. The translation/tensor formulas at 1975–1983 and, already in Chow,
   2006–2015.
4. The inertia eigenvalue identification at 1982, the total Fourier inverse
   identity at 1367–1370, and cross-character Chow vanishing at 2000–2023.

For `beta in Gamma`, define the actual stack line bundle
`L_beta=P|_(M^vee times {beta})`. A promising next check is to establish
`L_beta^tensor2 = L_0 = O` as an **equivariant/stack line-bundle identity**,
using the theorem of square, beta's order two, and the normalized descent.
Any residual base line-bundle twist must be explicitly eliminated, rather
than ignored. The source at 1982 only invokes topological triviality;
that statement alone cannot erase a rational Chow Chern class.

If the stack-level torsion identity is verified, then positive-degree
rational Chern classes vanish and the source translation formula becomes
exact Chow character equivariance. Together with the total diagonal sum,
this would furnish a direct route to `E_eta=e_kappa`. The exact residual
kept open is therefore: certify the normalized stack-level torsion of every
required `L_beta`, then certify its graph-action/eigenvalue identity in
relative Chow with the fixed variance convention. No such new proof was
executed or promoted in this source-reader task.
