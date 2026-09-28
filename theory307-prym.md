# Theory307 — rational coefficients and repaired boundary projectors

Main mathematical argument, subject to the separately recorded independent
review. Baseline `0babea95b68e7fe89f9d30822aa42ebd320e68b2`.
Automatic promotions are zero. All geometry below stays over C.

## 1. Receiver and source authority

Use the actual all-affine-line family of Theory306: the whole compactified
norm kernel for the double cover of `C: y²=x⁵−1` given by `x=z²+a`, with
`Gamma=J(C)[2]=(Z/2)^4`. Theory306 established its good-fibration guards,
including the five nodal parameters and characterwise support. Those are
inherited inputs, not consequences of the calculations here.

The primary source is *Fourier duality on compactified Prym fibrations*,
[arXiv:2609.31604v1](https://arxiv.org/abs/2609.31604v1), read-only mirrored at
`../poly-assist/sources/arxiv/2609.31604v1/source/main.tex`, SHA256
`24b4cc69754b913bd8d21679d640fd46b58e2a5d15abcc725835b3ea38c49df8`.
Its deep Fourier-vanishing and projector theorems remain source-scoped.

This is an explicit coefficient audit and receiver-local construction, not a
claim to have discovered rational motivic decomposition first: the source
already uses `R pi_* Q_M` in its introduction and realization theorem, while
its correspondence convention at lines 1041–1042 and realization definitions
at 1067–1082 use complex coefficients. We make the rational construction
explicit for this exponent-two case and retain every geometric prerequisite.

## 2. Rational singular tau, not only a smooth Chern formula

Let `[X/G]` be a nice quotient in the source's sense: X quasiprojective over
C, possibly singular, with G finite elementary abelian of exponent two.
The rational representation ring splits as

    R(G)_Q = Q[G-dual] = product_(g in G) Q,
    epsilon_g = (1/|G|) sum_chi chi(g)^(-1) [chi].

All character values are ±1, so each epsilon is rational. Orthogonality follows
by summing a nontrivial sign character over G, pairing terms by multiplication
with an element on which it equals −1. Thus the decomposition into local
representation-ring factors is defined over Q, not merely over C.

On each g-fixed sector define rho_g by `[F_+]+[F_-] -> [F_+]−[F_-]`.
Eigensheaves exist for coherent sheaves as well as vector bundles because
`(1±g)/2` are sheaf endomorphism idempotents on the fixed locus. This is a
rational operation on coherent K-groups; it sends the g-local factor to the
identity-local factor.

The localized pushforward from the fixed locus is a Q-linear map before
choosing its inverse. After tensoring with C it is the source's Thomason
localization isomorphism (lines 339–349, 447–450). A Q-linear map that becomes
an isomorphism after this faithfully flat scalar extension was already an
isomorphism: its kernel and cokernel tensor to zero. Therefore its inverse
is Q-linear and commutes with coefficient extension. No smoothness of X is
inserted here, and no ordinary pullback to a singular fixed locus replaces
this inverse pushforward.

The Edidin–Graham tau at the identity-local factor is already rational in
the source (lines 390–397, 467–469). Consequently the full singular composite

    tau_Q = tauEG_Q o rho_Q o (iota_*)^(-1) o pi_Q

is defined over Q and becomes precisely the source's tau after coefficient
extension. Products, subgroups, and all quotient presentations used for our
Prym products remain exponent two; `M^dual=[M/Gamma]` supplies a finite
quotient presentation even though an alternative description uses J(C).

This retains an important singular guard. Source tau-properties(e), lines
552–565, uses a smooth ambient Cartesian square and `(I e)^!`. The inertia
map of a regular embedding need not itself be regular; a naive `(I f)^!`
may not exist. We preserve that ambient refined-Gysin construction and all
its hypotheses. Its rational maps extend to the given complex maps, so the
source's identities descend by injectivity, not by inventing a new pullback.

## 3. Todd factors, kernels and correspondence identities

The source's P and P-inverse are honest coherent/derived kernels on the
indicated quotient products (lines 1258–1262). Their classes begin in integral
coherent K-theory. There is no unverified projective character or ±i multiplier.
On a moving bundle the only nontrivial eigenvalue is −1, so the relevant
denominator is

    product_j (1 + exp(−x_j)).

Its constant term is a nonzero power of 2. In the finite Chow grading used by
the source, its inverse has rational coefficients; virtual bundles are handled
by the same multiplicative inverses. The fixed Todd factor has the ordinary
rational series. This does NOT mean coefficients in Z[1/2]: e.g. the fixed
Todd series contains x²/12 and the moving inverse contains −x³/48.

Define G_Q and G_Q^inverse by the exact tau/Todd formulas of source lines
1331–1346, retaining the specified virtual tangent classes, component ranks
and degree shifts. Degree extraction, exterior product, proper pushforward,
the supplied refined Gysin maps and finite sums are rational and commute
with coefficient extension. Thus these are specified rational preimages of
the explicit source cycles, not a descent guess for unspecified complex
projectors.

For any relevant Chow group A, the map `A_Q -> A_Q tensor_Q C` is injective.
The source's Fourier inverse/vanishing relations and its polynomial projector,
complement and small-diagonal identities therefore hold for these rational
preimages: each difference is a rational Chow class whose scalar extension
is zero. In particular the cumulative `p_(gamma,k), q_(gamma,k)` are rational
relative Chow projectors with the source's orthogonality and complement
properties. Their rational realization has the same character/perverse
truncation images: coefficient extension is faithful and perverse t-exact,
and the source's realization comparison applies to the same explicit cycles.

This argument inherits the source's geometric theorem rather than proving
Fourier vanishing anew. It does not prove that arbitrary complex projectors
descend, change the field of definition of the varieties, establish an octic
correspondence, or prove the Hodge conjecture.

## 4. A named boundary character and its exact grading

At a nodal parameter a=ζ with ζ⁵=1, put eta=`O_C(P_ζ−infinity)` and
`kappa(g)=Weil(eta,g)`. Theory306 gives the eta-character contribution to
central cohomology

    degrees d=0,1,2,3,4: (0,0,1,2,1).

It is supported on the point ζ, not on the whole base. A sheaf supported at
a point is perverse in degree zero, so its ordinary H^d contribution has
perverse degree d, not d+1. The source truncation bound is `k+dim B=k+1`.
Thus p_eta,1 keeps H², p_eta,2 keeps H² and H³, and p_eta,3 keeps all three
nonzero degrees. p_eta,0 has zero realization. The q_eta,k truncations keep
d≥k+1. Confusing point-support and full-base shifts gives the wrong boundary
projectors and is retained as a hostile control.

More is available in Chow. Here h=2, h_eta=1, b_eta=0, d_eta=1. The eta
fibre products have dimension 3, while G_eta,0 and its inverse would lie in
Chow dimension 4; both are zero. Set

    A_i = G_eta,i o G_eta,4−i^inverse,   i=1,2,3,
    P1=A1, P2=A1+A2, E=A1+A2+A3.

No other index contributes. Source same-character Fourier vanishing gives
`A_i A_j=0` for i>j. Total Fourier inversion and cross-character vanishing
give `E A_i=A_i E=A_i`. Hence E,P1,P2 are idempotent and `P2 P1=P1`.

## 5. Why subtraction fails, and the native correction

Neither cumulative idempotence nor the one-sided relation forces raw A2 to
be a projector. The rational matrices

    A1=[[1,0],[0,0]], A2=[[0,b],[0,0]], A3=[[0,−b],[0,1]]

sum to I, have `A_i A_j=0` for i>j, and all cumulative sums are idempotent.
For b≠0, however, A2 is a nonzero nilpotent. A homological realization can
hide precisely such a discrepancy. We do not silently subtract projectors.

In any ring, assume E,P1,P2 are idempotents, `E Pi=Pi E=Pi`, and
`P2 P1=P1`. Then define

    D1=P1,
    D2=(E−P1)P2 = P2−P1 P2,
    D3=E−D1−D2.

Direct multiplication gives `D2²=D2`, `P1 D2=D2 P1=0`. All these elements
belong to the E-corner. Therefore D3 is also idempotent, annihilates D1,D2
on both sides, and their sum is E. This is an exact correction in the
correspondence ring; it does not use nilpotence of a homologically trivial
ideal. The cumulative repaired projector D1+D2 need not equal P2, although
their images agree in every ordinary representation: P2 fixes that repaired
image and the repaired projector fixes im(P2).

Apply the construction to the rational P1,P2,E above. It supplies three
orthogonal rational relative Chow projectors in the eta-corner. Their
realizations have ranks 1,2,1 in degrees 2,3,4 respectively. Indeed the entire
eta summand is supported on ζ. The closed-point pushforward is fully faithful
on the constructible derived category, and complexes of Q-vector spaces have no maps
between unequal cohomological degrees. The given cumulative realizations
are the corresponding truncations, so the correction isolates their three
successive graded pieces. This argument does not assert raw differences
were Chow-idempotent or that the initial cumulative projectors commute.

## 6. Ordinary group projector is a different exact construction

Independently, the actual Gamma action gives

    e_kappa = (1/16) sum_(g in Gamma) kappa(g)^(-1) [Graph(g)]

as a rational relative Chow projector by the group law and sign-character
orthogonality. Transpose/inverse conventions agree here because g=g^−1.
It has the same characterwise realization as E. **We do not infer E=e_kappa
in Chow merely from that fact.** Such an identification requires an actual
equivariance/correspondence argument and is a useful successor frontier.
Neither e_kappa nor its numerical rank alone supplies the perverse splitting.

The finite commuting-involution API and triangular-repair API implement the
corresponding exact algebra on literal rational matrices. They do not accept
a paper ID or Chow receipt as a matrix, and their tests do not certify the
geometric theorem. Geometric, source-scoped, computational and selective
formal authority remain separate.

## 7. Bounded consequences

The concrete coefficient obstruction and the noncommuting-projector defect
now have specified constructive responses on this receiver. This supplies
rational cycle correspondences and an explicit graded boundary motive, not
a universal algebraic-cycle producer. Remaining gates include exact comparison
with graph averaging in Chow, an actual octic/Prym correspondence, global
Hodge spanning, integral coefficients and stronger multiplicative splittings.
The source's perverse multiplicativity identity is retained over Q; it is not
silently upgraded to multiplicativity of every chosen repaired graded split.
