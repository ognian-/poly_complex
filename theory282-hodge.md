# Theory282 — oriented corner evaluation of the actual affine cycle

ADVISORY receiver-local proof and exact finite census for independent review
and main admission. Baseline `da1eb8ff9b0bdb38f0e3dd9560a8582b238d0802`.
`automatic_promotions=0`. The blind packet was frozen before this work.

With the inherited chamber orientation and the explicit branch `k=1+i`, the
calculation below gives

    n_0=[K_+] . Gamma_0=-1,       n_1=[K_+] . Gamma_1=-1.       (1)

The next two q translates give `+1,+1`. For a different inherited fourth
root `k=(1+i)i^ell`, the pair is respectively

| ell | 0 | 1 | 2 | 3 |
| --- | --- | --- | --- | --- |
| (n_0,n_1) | (-1,-1) | (1,-1) | (1,1) | (-1,1) |

This is an oriented local-degree calculation, not a count of transverse
interior points of the original chamber. Its two indispensable contributions
are the A1 endpoints and the full eight-sheet normalization over `h=0`.
The global geometric reduction is given explicitly before the finite census.
The companion proves only the finite arithmetic, not that global reduction.

## 1. Frozen receiver, raw cycle and signs

Keep exactly

    X: a^2+(b^4-d^4)^2-q^8-h^8+1=0,
    N: q^2=k*u*v, h^8=1+(u^4+v^4)^2,
    nu(u,v,q,h)=(i(v^8-u^8),h*u,h*v,q,h), K=nu(N).

The actual reduced K has its complex fundamental orientation. The finite
normalization has degree one over the generic image. Its `h=0` restriction
has eight distinct, multiplicity-one sheets over the entire curve
`T={b=d=h=0, a^2=q^8-1}`, including both q=0 points. These are necessary
inherited inputs from Theory280, not newly replayed conclusions.

Use the Theory281 compact chain

    Delta: A^2+(B^4+D^4)^2+Q^8+H^8=1, A,B,D,Q,H>=0,
    (a,b,d,q,h)=(i A,e^(pi i/8)B,e^(-pi i/8)D,Q,H),
    Gamma=(1-s_a)(1-s_b)(1-s_d)(1-rho_q)(1-rho_h) Delta.

The orientation is `dB dD dQ dH` on A>0. The finite rational projector e
is unchanged. The already-proved e-invariance of cl(K), its adjoint
inverse-stability and its commutation with rho_q imply

    n_j=[K] . rho_q^j Gamma.                              (2)

Thus the raw integral chain is sufficient. Its h closing factor meets just
the two A1 points h=1 and h=zeta. This does not forget the other six A1
points: they do not lie on this raw chain. Expansion of e would distribute
the equivalent computation over more translates.

## 2. An actual isotopy removes the open corner arcs

Put `eps_b=pi/128`, `eps_d=pi/64`, and let L multiply b,d by
`exp(i eps_b),exp(i eps_d)` and leave a,q,h fixed. Write

    f=q^8+h^8-a^2-(b^4-d^4)^2, so X={f=1}.

Weighted scaling `S_lambda` multiplies a by lambda^4 and b,d,q,h by
lambda. On a neighborhood of the compact chain define

    Psi(z)=S_(f(Lz)^(-1/8))(Lz),                         (3)

using the root continuous from 1. Interpolate both epsilons from zero.
On every raw chamber,

    w=f(Lz)=A^2+(e^(4i eps_b)B^4+e^(4i eps_d)D^4)^2
             +Q^8+H^8

lies in the sector `0<=arg w<=8 eps_d=pi/8` and is nonzero. The same
holds on a sufficiently small neighborhood of the compact chain uniformly
through the interpolation. Formula (3) maps into X, and its inverse is the
corresponding normalized L^-1 map with the continuous root. It is therefore
an isotopy there, not a formal phase change that leaves the hypersurface.
It commutes with every closing map and preserves each zero-coordinate
facet. The deformed chain is still a closed oriented compact cycle.

Write lambda=w^(-1/8). Then `-eps_d<=arg lambda<=0`. On each chamber
the phase comparison in `q^2 h^2=k b d` is an odd multiple of pi/4,
perturbed by at most

    2 eps_d+eps_b+eps_d = 7 pi/128 < pi/4.

Consequently every intersection with K still has `QH=BD=0`. For H>0,
one has Q=0 and B=0 or D=0. On D=Q=0, put
`x=B^8,y=H^8,z=A^2`, `x+y+z=1`, and `v=e^(8i eps_b)`.
The necessary K equation `a=i(1-h^8)` gives, after squaring,

    v*x*(z+v*x)=z*y.                                    (4)

For x>0 the left side has strictly positive imaginary part: both
`sin(8 eps_b)` and `sin(16 eps_b)` are positive. Thus (4) is impossible
unless x=0 and zy=0. The B=Q=0 case is the same with eps_d. It retains
only the A1 endpoint and the q=0 endpoint on T, not an interior arc.
At H=0 the FULL normalization forces B=D=0, so the only remaining
positive-dimensional intersection is the original compact chain on T.
In particular the phase isotopy leaves exactly the T chains and the two
raw A1 points. No open chamber solution has been discarded as a proxy
for an intersection multiplicity.

## 3. A compact b translation on X resolves the whole T stratum

Take a small tubular neighborhood of the compact intersection with T,
disjoint from the A1 neighborhoods. On T, the pair
`(F_a,F_q)=(2a,-8q^7)` never vanishes simultaneously. A smooth right
inverse of this pair gives a tangent vector field which increases b in
the positive real direction, fixes d,h, and compensates in a,q. Its
compensation is of order b^7,d^4 b^3 because `F_b=8b^3(b^4-d^4)`.
Choose it to compensate only in a near q=0, where a is nonzero.
With a compact cutoff equal to one on a smaller neighborhood of the
entire T intersection, its small-time flow Phi_epsilon is an ambient
isotopy of X. Near the q=0 endpoints it has the exact form

    b -> b+epsilon, d,q,h fixed,
    a -> the nearby root preserving F=0.                 (5)

Away from those endpoint charts the change in a,q on the T-centered
epsilon-scale is O(epsilon^8). Standard compactness permits nested tubes
and sufficiently small positive epsilon: outside these tubes the preceding
chain and K were disjoint, so no new intersections appear there.

Here is the actual full-stratum exclusion inside the tube. On a compact
subarc of T away from `a=i,q=0`, every normalization branch has nonzero v
with limiting argument

    arg v=pi/8 + ell*pi/4,

since `v^8=(a-i)^2/4` is negative real on the raw T arc. In contrast,
on every deformed chamber with D,H positive,

    arg(d/h)=-pi/8+n*pi/2-s*pi/4+eps_d,

independently of lambda. Their difference is an integral multiple of pi/4
plus eps_d, so it is bounded away from zero. For a small enough tube and
flow time they cannot agree. Hence there is no such intersection. If H=0,
actual K requires b=d=0, whereas `b=lambda e^(pi i/8+i eps_b+i m pi/2)B
+epsilon` cannot vanish: neither b ray points in the negative-real
direction, uniformly for lambda near 1. This also excludes the entire
neighborhood of `a=-i,q=0`, where v remains nonzero. Both q=0 endpoints
have therefore been examined; one has zero contribution for this pushoff.

Near `a=i,q=0`, all eight distinct sheets have

    u_ell=e^(i(pi/8+ell*pi/4)), ell=0,...,7,
    u=u_ell+O(q^8,h^8), v=q^2/(k*u),
    b=h*u, d=h*q^2/(k*u).                               (6)

They are smooth multiplicity-one branches. On a chamber with Q,H positive,
the phase comparison in `d=h*q^2/(k*u)` is again an integral multiple of
pi/4 plus eps_d, up to an arbitrarily small error. Thus Q=0; then D=0.
The alternative H=0 was excluded above. The remaining equation on each
sheet is, to first order in B,H, exactly

    e^(i beta_m) B-u_ell e^(i s*pi/4) H=-epsilon,
    beta_m=pi/8+eps_b+m*pi/2.                           (7)

All determinants in (7) are nonzero, and its right side is not on a cone
edge. Every positive solution persists uniquely as an actual intersection
by the implicit-function theorem after scaling B,H by epsilon; there are
no other sufficiently small solutions. Here the higher terms are O(epsilon^9).
The normal degree at this point is the degree of

    (D,Q) -> e^(i delta_n) D-e^(i gamma_(ell,s,r)) Q^2,
    delta_n=-pi/8+eps_d+n*pi/2,
    gamma_(ell,s,r)=(s-ell+2r)*pi/4-3pi/8,               (8)

up to positive magnitudes and arbitrarily small angle errors. The rays in
(8) do not coincide. Hence its zero is isolated and its oriented local
degree is stable under the actual higher-order terms. This accounts for
every one of the eight normalization sheets, not merely a degree-eight
exceptional incidence class.

The orientation is also explicit. Near a=i the chamber coordinates are
`(B,D,Q,H)` with the stated positive orientation. Regrouping them as
`(B,H,D,Q)` has positive sign. The two holomorphic normal equations are
`b-u h` and `d-h q^2/(k u)`, in that order. Thus the local intersection
degree is the product of the signed two-dimensional degrees in (7),(8),
times the closing coefficient `(-1)^(m+n+r'+s)`, where r'=0,1 is the
q closing bit and the actual q ray is `r=j+r'`.

## 4. The A1 endpoint is a weighted isolated local degree

Near either raw endpoint h=zeta^s, s=0,1, X has holomorphic coordinates
`(a,b,d,q)`. The SAME K is locally the complete intersection

    q^2-k*h^(-2)*b*d=0,
    a-i*h^(-8)*(d^8-b^8)=0.                            (9)

No extra component from these equations occurs near the endpoint: in
u=b/h,v=d/h the extraneous factor `(u^4-v^4)^2-1` is a unit there.
The a closing factor joins its positive and negative rays into the full
imaginary a line. Give its real parameter the name A, now ranging through
R. The local orientation is `dA dB dD dQ`: indeed
`dB dD dQ dH=(-H_A)dA dB dD dQ` and `-H_A>0` on the
positive A branch, with the negative branch corrected by the closing sign.

After the phase isotopy, the leading weighted equations are

    F1=alpha Q^2-beta B D,
    F2=i A-i(e^(8i eps_b)B^8-e^(8i eps_d)D^8),
    alpha=e^(i r*pi/2),
    arg beta=pi/4+(m+n-s)*pi/2+eps_b+eps_d.              (10)

Here B,D,Q have weight 1 and A has weight 8. All omitted terms have
strictly larger relevant weighted degree. The leading zero is isolated
on the glued real cone: F1=0 forces Q=BD=0 by the same odd-phase gap;
`Re F2=sin(8eps_b)B^8-sin(8eps_d)D^8` then forces B=D=0,
and `Im F2` forces A=0. Compactness of the link gives a zero-free
weighted sphere for the homotopy removing higher terms. Thus (10) has
the actual oriented local intersection degree of (9).

To evaluate it, take a small generic F1 target of argument pi/8 and set
both real components of F2 to zero. The real equation fixes `D=c B`
with c positive. The imaginary equation determines A with no sign
restriction. The remaining positive-cone problem has columns
`alpha,-beta` and variables `Q^2,c B^2`. Direct differentiation in the
source order `(A,B,D,Q)` and target order
`(Re F1,Im F1,Re F2,Im F2)` gives

    sign Jacobian = sign det_R(alpha,-beta).            (11)

For clarity, the 3x3 determinant in B,D,Q has sign
`det(alpha,beta)`, and moving the A column past those three columns
contributes -1. Positive radial derivatives contribute no additional sign.
The closing coefficient is `(-1)^(m+n+r'+s)`, not `(-1)^r` if j is odd.
This distinction is essential when testing the q translates.

## 5. Exact signed-cone census, with reproducible angle data

For noncollinear rays of arguments a,b and a target argument t, let
C(a,b;t) be the signed positive-cone degree. If

    d=sign sin(b-a), x=sign sin(b-t), y=sign sin(t-a),

then C=d when x=y=d, and C=0 otherwise. All queried signs are nonzero.
This is exactly Cramer's rule, not a numerical tolerance test. All angles
below are integer multiples of pi/128. The exact input formulas are:

    A1 columns: 64(j+r'), 163+64(m+n-s); target 16.
    T tangent columns: 17+64m, 144+32(ell+s); target 128.
    T normal columns: -14+64n, 80+32(s-ell+2(j+r')); target 0.

At A1 sum C with coefficient `(-1)^(m+n+r')` and then multiply the
s sheet by `(-1)^s`. At T multiply the tangent sum with coefficients
`(-1)^(m+s)` by the normal sum with coefficients `(-1)^(n+r')`, then
sum all eight ell and both s. The exact companion retains every term.

| q shift j | A1: s=0 before h sign | A1: s=1 before h sign | A1 total | full T total | n_j |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | -1 | 2 | -3 | 2 | -1 |
| 1 | 2 | -1 | 3 | -4 | -1 |
| 2 | -1 | 0 | -1 | 2 | 1 |
| 3 | 0 | -1 | 1 | 0 | 1 |

For an additional compact reconstruction of the full T calculation, its
nonzero aggregated `(ell,s):value` terms are

    j=0: (0,1):1, (1,1):1;
    j=1: (0,1):-1, (1,0):-1, (1,1):-1, (2,0):-1;
    j=2: (1,0):1, (2,0):1;
    j=3: none.

Individual chamber contributions from the other sheets can cancel; those
sheets are included in the full receipt, not discarded before summation.
Omitting T gives `(-3,3,-1,1)`, which violates the inherited relation
`n_(j+2)=-n_j`. Omitting A1 also changes the values. These are strong
hostile controls against a partial corner calculation, not replacements
for the global argument. Orientation reversal negates every total.

For `k=(1+i)i^ell`, the actual cycle is `rho_q^ell K_(1+i)`.
Holomorphic orientation preservation gives
`[K_k].rho_q^j Gamma=n_(j-ell)`, proving the branch table at the start.
The companion also checks it directly by adding `64ell` to the A1 beta
angle and subtracting `64ell` from the T normal second-column angle.

## 6. Consequences inside the inherited affine receiver

Subject to independent review and main admission of the full argument,
(1) evaluates the proper normalization trace, not merely an ambient form
period. In the orientation-normalized Betti lattice and for k=1+i,

    Tr_N nu^* eta_0=Tr_N nu^* eta_1=-1,
    Tr_P p_+^* tilde_eta_0=Tr_P p_+^* tilde_eta_1=-4,
    <cl(j_support*c),eta_0>=<cl(j_support*c),eta_1>=1.     (12)

The lifts and degree-four factor are precisely Theory280's proper map to
U, with the rank-two weight-three boundary ambiguity retained and killed
by proper pullback. No compact current has been pulled back as a singular
distribution, and no explicit U primitive or MHS splitting is claimed.

In particular cl(K) and cl(j_support*c) are nonzero. Rational equivalence
maps to the cycle class on this smooth affine X, so the SAME affine cycles
are nonzero in `CH_2(X)_Q`. Moreover K and rho_q K have pairing vectors
`(-1,-1)` and `(1,-1)`, with determinant 2. Their rational classes span
the already identified two-dimensional Tate summand A. This is a scoped
affine realization of that summand, not algebraicity of all rational
Hodge classes of a smooth projective variety.

Remaining debt is not erased: full support-pushforward kernel, specified
projective endpoint and infinity, second-block transport, and any assertion
beyond this affine summand. All fifteen standing hard gates remain open.

## 7. Authority and validation boundaries

`apoly/theory282_hodge.py` and `theory282-hodge.json` certify exact sine
signs, cone degrees, the four q translates, all four k branches, all eight
normalization sheets and the hostile omission controls. They use no
floating-point operations and import no previous Hodge computation.
The design honestly records that the candidate was found in scratch
before the durable exact-check design; it is not a preregistered prediction.

The central proof obligations are mathematical: (3) is an actual isotopy;
the compactly supported flow (5) exists and no omitted stratum contributes;
the exact analytic branches have the stated multiplicities; the IFT and
weighted-link homotopies identify the local degrees; and the orientation
bookkeeping is correct. A finite census alone does not prove these facts.
Independent reconstruction and main receiver-local adjudication are required
before authoritative admission. No formal topological kernel is claimed.
