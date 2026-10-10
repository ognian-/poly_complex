# Two retained contact/Gamma successor candidates

Root exploratory derivation, October 10, 2026. These candidates refine the
already registered `t368-watch-Gamma-critical-trace-residue` and
`t368-watch-even-line-fibre-square-spin-target` questions. They have not been
admitted as additional Theory368 results, executed native ports, or completed
subtests. Independent reconstruction and explicit carrier conventions are
required. The current publication remains its frozen 48-result snapshot.

Inputs are the exact spectrum and clock in
`../root-contact-full-Gamma-trace-proof-v1.md`, and the degree-one carrier and
projective conventions in
`../publication-supplement-contact-variety-proof-draft-v4.md`. All parameters
below are fixed positive real numbers. Estimates need not be uniform as the
metric degenerates or Ricci time tends to infinity.

## Candidate A: critical trace coefficient without invoking a Weyl theorem

On the existing period-one quotient retain

    g = h ell^2 dx^2 + h ell^-2 dy^2 + (4/h) alpha^2,
    alpha = dc - x dy,   dvol_g = 2 sqrt(h) dx dy dc.

For central index n != 0 the eigenvalues are

    lambda_n,j = pi^2 h n^2 + (2 pi |n|/h)(2j+1),

with multiplicity |n| in each signed sector. If
`M = floor(sqrt(Lambda)/(pi sqrt(h)))`, the number of positive central modes
below Lambda is exactly

    2 sum_(n=1)^M n floor(h Lambda/(4 pi n) - pi h^2 n/4 + 1/2).

The expression inside floor is nonnegative before adding 1/2, so it correctly
gives zero for the last sectors whose ground state exceeds Lambda. Replacing
floor by its argument without the 1/2 makes an error bounded by sum n. Hence

    N_c(Lambda)
      = (h Lambda/(2 pi)) M
        - (pi h^2/2) M(M+1)(2M+1)/6 + O_h(Lambda)
      = sqrt(h)/(3 pi^2) Lambda^(3/2) + O_h(Lambda).

The actual zerocentral ellipse contributes O_(ell,h)(Lambda), so the complete
positive spectral counting function has the same leading coefficient. The
constant eigenfunction is separate and does not affect a pole residue.

The retained exact clock identity is

    Psi(lambda) = (1/2)log(3 lambda/4) + gamma + R(lambda),
    0 < R(lambda) <= 4/(3 lambda).

Thus `exp(-u Psi(lambda)) = C(u) lambda^(-u/2) exp(-u R(lambda))`, with
`C(u)=exp(-u gamma)(3/4)^(-u/2)`. For u in a compact neighborhood to the right
of 3, the remainder changes the trace by a bounded amount: its absolute
contribution is bounded by a constant times sum lambda^(-u/2-1), which
converges already uniformly at u=3 by the displayed counting estimate.
Stieltjes integration of the positive counting function gives the proposed
simple residue

    lim_(u down to 3) (u-3) Tr_L2(N,Haar) exp(-u Psi(H))
      = sqrt(h)/pi^2 exp(-3 gamma) (4/3)^(3/2).

Equivalently it is `Vol_g(N)/(2 pi^2) C(3)`. Haar normalization does not remove
the metric-volume factor from the Hilbert trace. The proposed coefficient is
independent of ell at fixed h, although the actual spectral gap varies with
ell. These are candidate consequences of the exact spectrum, not an
identification of trace with tau_N(1), a time-uniform estimate, an original
81-coefficient RDIC transport, or a nonautonomous Gamma evolution.

Falsifiers/checks: verify the ground-state floor, both signed sectors and
their multiplicities; retain the factor between u and u/2; independently
bound the floor/ellipse remainders and uniform clock remainder. Compare
equal-volume metrics with different ell and different gaps.

## Candidate B: the actual even line changes fibre period and trace

Let `E=E_q` and let the published carrier use the actual degree-one line L.
The fibre map v -> v tensor v defines the holomorphic map

    P(O_E direct-sum L) -> P(O_E direct-sum L^tensor2).

In the source fibre chart it is w -> w^2, in the reciprocal chart it is
z -> z^2, and the target transition is the square of the source transition.
It is ramified at the zero/infinity sections; no unramified projective cover
is inferred. Restricted to the unit-circle bundles it is a degree-two
unramified cover. The target bundle has Chern number 2, not 1. In quotient
coordinates choose

    (a,b,C)(x,y,c') = (x+a,y+b,c'+C+2a y),
    alpha' = dc' - 2x dy,
    F(x,y,c) = (x,y,2c),   F^*alpha' = 2 alpha.

With the target metric chosen as

    g' = h ell^2 dx^2 + h ell^-2 dy^2 + (1/h)(alpha')^2,

the circle-cover map is a local isometry: `F^*g'=g`. This is an explicitly
changed target metric; assigning the old coefficient 4/h to alpha' would
not produce the same statement. Target metric volume is sqrt(h), half the
source volume, and normalized Haar states remain probability states.

The target central n-sector has oscillator multiplicity 2|n| and eigenvalues

    lambda'_n,j = 4 pi^2 h n^2 + (4 pi |n|/h)(2j+1).

It is the even-central-index part of the original spectrum, including exact
multiplicities. The proposed target critical trace residue is therefore half
Candidate A's coefficient; threshold u>3 remains the same. The constant
mode and zerocentral base modes agree. Pullback is an isometric injection
under normalized Haar, with image the fibre-involution invariant functions;
the full Hilbert spaces or traces are not identified by that injection.

For the projectivized even line, the standard relative tangent sequence gives
`c1(TS') = 2 xi +/- 2 pi^*c1(L)` since c1(TE)=0. Either projectivization sign
convention gives w2(TS')=0. Check this on the actual two-chart convention and
sections before admitting a spin target. This does not supply a canonical
spin choice, a Floer functor, an original-chain adapter, or a Hodge cycle in
the CM7/cubic329/Kuga-Satake targets. The compact Kähler and moment forms also
need their actual target line connection and smooth chart checks.

Falsifiers/checks: period one on c and c'; lattice equivariance; central
commutator maps to its square; projective branching versus circle-cover
effectivity; target connection coefficient and metric; the doubled theta
section's divisor and normalization; functorial divisor-cycle comparison
and admissible categorical background. Keep the primitive-fibre degree-one
and previously published degree-sixteen isogeny routes distinct.
