# Sharp whole-clock joint scalar reset on the marked free group and flat torus

Advisory receiver-local proof, Theory376. Root adjudication is required;
automatic_promotions=0. The carrier is exactly
M=L(F570) spatial-tensor L-infinity(T4), with its canonical product trace,
the declared 570-generator word length, and the flat unit-period metric I4.
The clock is the ORIGINAL whole positive subordinator, not a finite atom fit:

    Psi(lambda)=1/2 integral_0^infinity e^(-t) log(1+3lambda/(4t²)) dt,
    E[e^(-lambda S_u)]=e^(-u Psi(lambda)), u>0.

Let k_s(theta) be the normalized T4 heat density with Fourier coefficients
exp(-4pi²s|n|²). Put theta_*=(1/2,1/2,1/2,1/2), q=1139, and

    beta(r)=(1-r²)/(1+sqrt(q)r)²,
    a_u=E[beta(e^(-S_u)) k_(S_u)(theta_*)].                 (1)

Then a_u is the EXACT largest c for which

    Q_u-c tau(.)1 is completely positive,
    Q_u=e^(-u Psi(L_word+A_T4)).                           (2)

The residual divided by 1-a_u is normal, unital, trace preserving and CP.
This is an optimal scalar reset coefficient, not an optimal relative entropy,
complete MLSI or fixed-B conditional reset coefficient. In particular the
same-reference entropy consequence has reference rho_N tensor1, where rho_N
is the same input ancillary marginal, rather than an arbitrarily fixed state
or the earlier coefficient-fixed-B expectation.

## Frozen question, source input, and inherited prerequisites

The question/proposal was frozen in question-proposal-freeze-v1.json before
the current query or new primary reading. The inherited Theory375 all-positive
tree Gram proof provides the sharp BASE word floor beta(r), including r above
the reduced coefficient-state threshold. It is used as an input, not replayed.
The new issue is sharpness after WHOLE common-clock integration.

Haagerup--Knudby, arXiv:1304.5763v2, Section2 and Theorem3.1, verifies the
radial recurrence and the full group C*-state viewpoint. The proof below
derives the needed spectral-measure identity directly from that recurrence;
it does not import an unverified complementary-series decomposition.
NIST DLMF20.5.3 supplies the theta product used for the common toral minimum.
Sources are pinned in primary-exposure-v1.json. Their hypotheses do not
authorize a change of metric, free marking or trace.

## A common negative-edge detector for every word state

Write d=q+1, A=sum_(|g|=1)u_g in the UNIVERSAL group C* algebra, and
X_n=sum_(|g|=n)u_g. The polynomial recurrence is

    A X_0=X_1, A X_1=X_2+d,
    A X_n=X_(n+1)+q X_(n-1) for n>=2.

Let Phi_r be the state determined by Phi_r(u_g)=r^|g|, 0<r<1, and
let nu_r be its scalar spectral measure on C*(A). Let nu_0 be the canonical
trace spectral measure of A. All measures may be regarded as measures on
[-d,d], since ||A||_universal<=d. The inherited reduced operator proof gives
support(nu_0) subset [-2sqrt(q),2sqrt(q)] and both spectral endpoints in its
support (faithfulness of the reduced trace is essential here).

For D_r(x)=1+qr²-rx, direct recurrence calculation gives

    Phi_r(D_r(A))=1-r²,
    Phi_r(D_r(A)X_n)=0, n>=1.

Since X_n form a polynomial basis and nu_0(X_n)=delta_(n0), polynomial
density in C([-d,d]) yields the exact equality of finite signed measures

    D_r(x) nu_r(dx)=(1-r²) nu_0(dx).                     (3)

In particular on ANY negative interval,

    nu_r(dx)=f_r(x)nu_0(dx),
    f_r(x)=(1-r²)/(1+qr²-rx).                           (4)

Every measure contribution outside the reduced support can occur only at
lambda_r=qr+1/r>0. Therefore one and the same continuous negative-edge
localizer kills that contribution for EVERY r. No interchange of separately
chosen pointwise minimizers occurs.

For completeness, if r>q^(-1/2), set b=(qr)^(-1)<q^(-1/2). The inherited
bounded normal density at b and D_r=qr²D_b show that the mass of the reduced
part is q(1-r²)/(q²r²-1). Thus

    nu_r=f_r nu_0 + [(q+1)(qr²-1)/(q²r²-1)] delta_(lambda_r).

At r=q^(-1/2) the positive-edge endpoint singularity is integrable with
respect to nu_0 and the mass of the absolutely continuous part is one;
the inherited L1 endpoint result supplies this only optional boundary
description. The principal proof requires only (3) on x<0.

## A common toral minimum and a domination neighborhood

In one dimension put a=exp(-4pi²s). The heat density is

    theta_3(pi theta,a)
      =product_(m>=1)(1-a^(2m))
        (1+2a^(2m-1)cos(2pi theta)+a^(4m-2)).

Every factor is positive and increases with cos(2pi theta). Uniform
convergence for each fixed 0<a<1 gives its minimum at theta=1/2. The product
over four coordinates proves k_s(theta)>=k_s(theta_*)>0 for every s>0.

Choose a small closed neighborhood V of theta_* disjoint from the toral
identity. Gaussian periodization gives

    sup_(theta in V,0<s<=1) k_s(theta)<infinity;

indeed each nearest-image term is bounded by C s^(-2)exp(-c/s), and the
remaining image sum has a uniform Gaussian tail. For s>=1 the uniformly
convergent Fourier series is bounded by its value at s=1,theta=0. Thus
sup_(s>0,theta in V)k_s(theta)<infinity. On x<0, 0<=f_r(x)<=1 for
0<=r<=1; on a compact negative interval it is jointly continuous including
r=0 and r=1. Hence dominated convergence proves that

    H_u(x,theta)=E[f_(e^(-S_u))(x) k_(S_u)(theta)]         (5)

is continuous near (-2sqrt(q),theta_*).

## Upper bound from actual common localizers

The group F570 x Z4 has full-C* state Phi_u with coefficients
exp(-u Psi(|g|+4pi²|n|²)). On the commutative algebra generated by A and the
four central unitaries, its measure is the probability mixture of
nu_(e^(-s)) tensor k_s(theta)dtheta. Equations (3)--(5) say that on a
negative x neighborhood its density relative to nu_0 tensor Haar is H_u.

Let F_delta be a nonzero continuous function supported in a delta
neighborhood of -2sqrt(q), contained in x<0, and let G_delta be a nonzero
continuous function supported in a delta neighborhood of theta_*. Choose
them so their squared product has positive nu_0 tensor Haar integral.
The ratio

    Phi_u(|F_delta(A)G_delta(U)|²)
        / tau(|F_delta(A)G_delta(U)|²)

is an average of H_u on that neighborhood. It tends, as delta decreases to
zero, to H_u(-2sqrt(q),theta_*)=a_u. Continuous functional calculus is on the
UNIVERSAL spectral interval; polynomial/trigonometric approximation there
produces actual finite group-polynomial tests with the same limiting ratio.
Approximating only in reduced norm would be invalid because Phi_u need not
extend to the reduced C* algebra.

If Q_u-c tau(.)1 were CP, its coefficient function
phi_u-c delta_e would be positive definite, so Phi_u-c tau is positive on
all finite group-polynomial squares and consequently on their universal
C* closure. Each displayed ratio must then be >=c. Letting delta tend to
zero gives c<=a_u.

Conversely, the inherited word reset and the toral density lower bound
tensor to a positive-definite residual with scalar coefficient
beta(e^(-s))k_s(theta_*). Their whole probability average is positive
definite. Its multiplier on the reduced group von Neumann algebra is
normal CP, by the standard PD GNS compression construction. This proves
Q_u-a_u tau CP and establishes both directions of (2).

The actual clock has S_u>0 almost surely because Psi(lambda) tends to
infinity. Thus a_u>0. Also a_u<1 for finite u because beta(r)<1 for every
r>0, so the normalized residual is well-defined.

## Reference guards, hostiles, and remaining questions

For a finite-tracial ancilla N and normal rho, the complete same-marginal
inequality is D((Id_N tensor Q_u)rho || rho_N tensor1)
<= (1-a_u)D(rho || rho_N tensor1), in the extended-value sense. Data
processing and convexity supply this lower contraction bound; optimality
of c in a CP decomposition does NOT prove optimality of the entropy ratio.

The old bounded-reduced-coefficient-state obstruction remains: the new
proof uses full-C* states only as tests of multiplier CP, not as normal
states on L(F570). The absence of a bounded reduced extension is compatible
with a normal UCP multiplier and with a positive scalar reset coefficient.
The universal/reduced distinction is also an explicit hostile control.

The common toral minimum is proved here only for the declared product flat
metric (or a stated product diagonal metric with the corresponding factors).
An arbitrary full variable metric, an original81 state/E81/core diagram,
Nielsen change of generators, an initialized infinite recorder, and a
physical RDIC adapter require their own maps. A changed Fourier completion
or atomic clock fit cannot be substituted into (1) unnoticed.

No numerical evaluation of a_u or entropy optimum is claimed. A rigorous
effective evaluator for the original law can be attached separately to the
bounded continuous integrand in (1). The formula is already a whole-law
exact characterization, rather than a bounded-event estimate.
