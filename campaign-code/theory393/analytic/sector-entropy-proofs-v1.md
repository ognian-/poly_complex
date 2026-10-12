# Theory393 numerical sector and initial entropy layer

Advisory receiver-local derivations; automatic_promotions=0. The receiver is the
same smooth three-torus geometric Laplacian A, normalized volume mu, and literal
Psi used in the selected Theory392 proof. This does not construct an original
E81/core/state map from a different algebra. Finite matrix amplifications of this
receiver are allowed. Unsupplied noncommuting generator factors are not inserted.

## Numerical complete sector on the actual geometry (34)

Write a=4/3. The literal exponent has Levy measure

    nu(ds)=(1/(2s)) integral_0^infinity exp(-x-a*x²*s) dx ds.

Compare it with nu0(ds)=exp(-a*s)/(2s)ds, whose exponent is
Psi0(lambda)=log(1+3lambda/4)/2. Frullani's identity and Tonelli applied to absolute
values give

    ||nu-nu0||TV <= integral exp(-x)|log x|dx
                 <= 1+integral_1^infinity x exp(-x)dx = 1+2/e <2.

This uses absolute values before averaging: it is valid even though the signed
integrand changes sign at x=1. Consequently the norm-convergent integral
B=integral(I-exp(-sA))(nu-nu0)(ds) has norm at most4 on every matrix amplification.
It commutes with the functional calculus of A and Psi(A)=Psi0(A)+B.

For z=x+iy, x>0, Gamma subordination gives

    (1+3A/4)^(-z/2)=1/Gamma(z/2)
       integral_0^infinity s^(z/2-1)exp(-s) exp(-3sA/4)ds.

The integral has cb norm at most Gamma(x/2)/|Gamma(z/2)|. The Euler product yields,
for X>0,

    Gamma(X)/|Gamma(X+iY)|
      = sqrt(1+Y²/X²) product_(n>=1)sqrt(1+Y²/(n+X)²)
      <= sqrt(1+Y²/X²) exp(pi² Y²/12).

Thus on |arg z|<=3pi/8 and |z|<=6,

    ||exp(-z Psi(A))||cb <= sec(3pi/8) exp(4|z|+pi²|z|²/48)
                        <3 exp(32)<10^15.

The identity with exp(-zB) first follows for positive times and then by analytic
continuation from the displayed absolutely convergent Gamma integral. It needs
no numerical constant from an unquantified complex Gaussian estimate.

Here is a fully numerical large-time estimate, using the actual metric rather
than an L2 assertion about the infinity norm. Put M=3724/3721<2. The normalized
volume density w relative to normalized flat Haar measure lies in[1/M,M]; the
inverse metric lies between M^-1 I and I. For R>=1, flat Fourier truncation gives

    y=||f||_(2,mu)^2 <=27 M³ R³ ||f||_(1,mu)^2+M³ R^-2 E_A(f).

Indeed there are at most(2R+1)^3<=27R³ lattice points in the cube, every Fourier
coefficient is at most M||f||_(1,mu), and the omitted frequencies have squared
length>R². Volume and inverse-metric comparison bound flat gradient energy by
M²E_A. If y>=432||f||1², select R=(y/(432||f||1²))^(1/3); otherwise use E_A+y.
In both cases

    y^(5/3)<=1024(E_A(f)+y)||f||1^(4/3),

because16*432^(2/3)<1024. Integrating the energy differential for exp(-t(A+I))
gives ||exp(-tA)||_(1->2)<=exp(t)(768/t)^(3/4). Using contraction after time1,

    ||exp(-tA)||_(1->2)<=e*768^(3/4)(1+t^(-3/4)), t>0.

For the literal subordinator S_2, use Psi(lambda)>=c0+(1/2)loglambda on lambda>=1,
where c0=EulerGamma+(1/2)log(3/4)>0, and exp(-2Psi)<=1 on[0,1]. Then

    E S_2^(-3/4)
      <=[4/3+4]/Gamma(3/4)<32/3.

The elementary lower bound Gamma(3/4)>=integral_0^1 t^-1/4(1-t)dt=16/21>1/2
is sufficient. Subordination therefore gives ||T_2||_(1->2)=||T_2||_(2->infinity)
less than10000. If |z|>=6 in the declared sector, Re z>2. The scalar kernel of
T_z=T_2 T_(z-2) has row L2 norm at most the row L2 norm of T_2, by nonnegative
selfadjoint spectral calculus; its row L1 norm is at most10000 since mu(M)=1.
Taking matrix norms under the scalar kernel integral proves the identical
infinity/cb bound independently of matrix size. This step avoids an erroneous
identification of operator-valued L2 and normalized Hilbert-Schmidt norms.

Combining both regions gives the explicit bound M_(3pi/8)=10^15. The admitted
rotated Laplace proof then gives K_(pi/4)<=10^15/sin(pi/8)<3*10^15. The normal
extension and weak-star resolvent use the same closed-L1-subspace identity-theorem
argument as the selected392 proof; that proof is consumed, not replayed as a
new finding. These are deliberately conservative constants, not sharp estimates.
The Coulhon--Sikora and Gomilko--Tomilov applications remain valid qualitative
inputs; this new direct quantitative route checks the literal exponent as well.

## Cusp tail decomposition and integrated initial layer (35)

Let g be the actual nonnegative critical one-coordinate cusp, with a fixed
positive floor and the fixed faithful matrix factor R (which need not commute
with the reference sigma). Its local singularity is
1/[r(log(1/r))^p], 2<p<=3. Smooth monotone caps g_N may be selected to agree with
g outside r<2 exp(-N), retain a fixed floor, increase to g, and satisfy the
inherited Dirichlet estimate E_A(g_N)<=C exp(3N). The cap convention is part of
the approximation: arbitrary unrelated oscillatory cutoffs are excluded.
Set Z_N=Tr integral g_N R, rho_N=g_N R/Z_N, and use the analogous rho for g.
Additional fixed bounded positive summands may be retained in every cap; the
same differences remain positive. All constants below may depend on the fixed
finite matrix amplification and reference; no uniformity over unbounded initial
ancilla families is claimed.

For N>=M, write exactly

    a=Z_M/Z_N, e=1-a,
    rho_N=a rho_M+e eta_NM,
    eta_NM=(g_N-g_M)R/(Z_N-Z_M).

The floor bounds all Z_N away from zero. Integrating in u=log(1/r) gives cusp
mass tail O(M^(1-p)) and entropy tail O(M^(2-p)); at p=3 these are O(M^-2) and
O(M^-1). Indeed g log g dr =u^-p(u-p logu)du, bounded above by u^(1-p)du for
large u. The actual smooth volume density and fixed matrix factors change only
finite constants. It follows uniformly in N>=M that

    e D(eta_NM||sigma)+h2(e)+e D(rho_M||sigma)<=C M^(2-p).

The normalization term e log(1/e) is included here; it cannot be discarded.
The same estimate applies to the limit N=infinity.

For any sigma-preserving normal channel S, entropy contraction and the exact
mixing bounds

    a D(Srho_M||sigma)+e D(Seta||sigma)-h2(e)
      <=D(Srho_N||sigma)
      <=a D(Srho_M||sigma)+e D(Seta||sigma)

therefore imply

    sup_(t>=0,N>=M)|D(T_t rho_N||sigma)-D(T_t rho_M||sigma)|
      <= C M^(2-p).                                           (1)

This proves endpoint entropy convergence uniformly in time. Its input is the
channel data-processing inequality and binary mixing inequality, not the desired
entropy dissipation equality. Noncommutation with sigma is permitted. With a
bounded smooth cap, L1 differentiability and the positive floor give

    D(rho_M)-D(T_tau rho_M)<=C tau (1+M) exp(3M).

Combining with(1), and setting M=(1/6)log(1/tau) for sufficiently small tau,
proves the uniform initial entropy-drop bound

    sup_N[D(rho_N)-D(T_tau rho_N)]
      <=C[(log(1/tau))^(2-p)+sqrt(tau)(1+log(1/tau))].          (2)

For the finitely many caps N<M, the same smooth cap estimate has a smaller
exponential bound, so the displayed supremum genuinely includes all N.

For precision about entropy production, on each geometric jump pair x,y define
J(X,Y)=Tr[(X-Y)(log X-log Y)]=D(X||Y)+D(Y||X), with the unnormalized relative
entropies whose linear trace terms cancel. Joint convexity of relative entropy
makes J jointly convex. The receiver here is exactly the no-deck geometric scalar heat kernel tensored
with the identity on a fixed finite matrix algebra. Its reference is normalized
geometric volume tensored with a fixed faithful matrix sigma; it therefore fixes
sigma even when the initial R does not commute with sigma. Symmetry of the scalar
kernel cancels the reference-log terms and gives one half of the integral of J
with its positive kernel weight. This is the bounded regular no-deck identity
used in the selected392 cusp proof. No arbitrary reversible quantum component
is represented by this trace-pair formula. In particular, additional original
deck/quantum factors require their own form identity and are outside this claim. Denote by I_delta the contribution
from subordinator jumps0<s<delta. For bounded regular states the chain rule is
already a proved input. For arbitrary finite-entropy tails, truncate and use
Fatou plus data processing to obtain only the inequality

    integral_0^T I_delta(T_t eta)dt<=D(eta||sigma).              (3)

No full tail equality is needed. For the tail eta choose normalized spectral caps min(eta,K), add a vanishing
faithful floor and then apply a vanishing positive heat smoothing. Their
normalizers tend to1 and their entropies converge by scalar spectral monotone
convergence, the finite reference bound, and the binary mixing estimate. These
are bounded regular initial states for the already constructed full semigroup;
there is no need to replace that semigroup by finite-jump dynamics. At every
fixed positive jump cut, L1 contraction gives convergence of their evolutions.
Fatou for the nonnegative pair integrands, followed by increasing cuts and
lower semicontinuity of endpoint entropy, gives(3). Thus the only dissipative
identity used is the inherited bounded-regular-state identity, and the limiting
tail statement is an inequality. The common
closed form and sigma-preservation are essential guards.

Joint convexity, the exact mixture, and(3) give

    integral_0^T I_delta(T_t rho_N)dt
      <= integral_0^T I_delta(T_t rho_M)dt+ C M^(2-p)
      <= C_T delta exp(3M)+ C M^(2-p).                        (4)

For the second step use nu(s)<=1/(2s), the floor, and the regular-core heat-energy
bound I_delta(rho_M)<=C delta E_A(rho_M). Energy decreases under the commuting
symmetric subordinate evolution. This argument also applies to N<M using its
smaller cap bound. Choose M=(1/6)log(1/delta): the right side tends to zero as
C_T sqrt(delta)+C(log(1/delta))^(2-p), uniformly in N.

Equation(4) is integrated small-jump uniform integrability on[0,T], including the
initial layer. It does not contradict the selected initial-time lower bound
c log2 along delta_N=exp(-N/3): a nonvanishing value at a single time can occupy
a time interval whose length tends to zero. For jump lengths s>=delta, the actual compact heat kernels have a bounded
positive density uniformly in s>=delta on this no-deck receiver. The positive floor bounds negative
logarithms. The evolved caps are bounded by the same space-time envelope
F(t,x)=C T_t(g+1)(x), rather than by the unevolved g(x). Positivity gives this
order bound; the fixed finite reference and channel structure give its matrix
version. Jensen and entropy contraction imply a finite uniform bound on
integral F(t,x)log(1+F(t,x))dmu, while integral F is uniformly bounded. Pair
integrands are therefore dominated in space-time by sums of F(x)log(1+F(x))
and F(x)log(1+F(y)) and their reversals. These are integrable on[0,T]timesMtimesM;
the cross terms use the bounded L1 mass and Jensen bound for log(1+F). This gives
finite-cut convergence by dominated convergence. One can take an almost-everywhere
subsequence from space-time L1 convergence; the unique limiting value then removes
the subsequence. Combining that convergence with(1)
and(4) passes the already proved bounded-cap identity to the critical cusp:

    D(rho||sigma)-D(T_T rho||sigma)=integral_0^T I(T_t rho)dt.

This is a full integrated identity for this declared monotone cusp family and
its fixed finite amplifications. It does not establish pointwise differentiability
at t=0, unrestricted approximation independence, every LlogL initial state, or
an original deck/quantum-component form or E81/core map. Those larger predicates remain open.
