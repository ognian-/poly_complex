# Theory403 analytic receiver constructions

Baseline `6bf1f2d446055afa896370dc20d8a3fed145f769` and the root blind freeze
precede these constructions. The 21 inherited questions and discussion84 are
the questions of the opening inventory. This packet is advisory: written
arguments, exact finite computations and interval certificates have different
authority from native atlas composition or Lean. Automatic promotions are zero.
The many literal/source/discovery consumers share the following proof families;
they are not independent experiments.

## 1. An actual K3 period, its differential equation and arithmetic boundary

On the existing family

    C_a: z^6=t(t²−1)(t²−a²), a>1,

take the positive real cube root on `0<t<1`. Put

    I(a)=integral_0^1 dt/[t(t²−1)(t²−a²)]^(1/3).

The substitution `x=t²` gives

    I(a)=a^(-2/3)/2 B(1/3,2/3) F(a^-2),
    F(z)=2F1(1/3,1/3;1;z).

The Euler identity and differential equation are pinned as exact DLMF formula
files under `sources/`. The receiver substitution is independently derived here,
rather than inferred from a similar spectral Gamma factor. In particular
`B(1/3,2/3)=2pi/sqrt(3)` supplies the normalization.

Let `c_n=((1/3)_n/n!)²`. Then
`c_(n+1)/c_n=(n+1/3)²/(n+1)²<1`. For rational `0<z<1`, the sum through
degree `N−1` has positive remainder at most `c_N z^N/(1−z)`. For derivative
order `j`, the positive term ratio is at most
`z(n+1)/(n+1−j)`, whose maximum over `n>=N` is its value at `N`.
This gives rational enclosures for `F,F',F''` at four changed parameters.
Substitution of the recurrence proves

    z(1−z)F''+(1−5z/3)F'−F/9=0,
    9a(a²−1)I''+3(7a²−3)I'+4aI=0.

The script also checks 80 exact coefficients. These finite checks supplement
the all-degree recurrence proof. On a simply connected nonsingular parameter
domain, the equation plus the initial series specifies this branch. Continuing
across cuts requires the chosen path and monodromy; the real formula does not
erase that information.

The existing closed-cycle marking is retained:
`delta_C=(1−sigma_C)gamma_C`, `sigma_C(z)=zeta6 z`, so its period is
`(1−zeta6^-2)I(a)`. The other factor has period `(2/3)B(1/6,1/2)` with its
existing orientation. Pullback under the existing geometric map gives
`dt/z² wedge dr/v`. Thus this is a genuine K3 two-cycle period. Its nonzero
holomorphic period certifies a transcendental two-cycle, not an algebraic
divisor. The codimension-two graph correspondence is a separate cycle.

Two different reduced rationals of denominator at most `Q` are separated by
at least `1/Q²`. An interval shorter than this admits at most one such rational.
The executable recognition guard enumerates it but refuses to identify an
arbitrary real period with that candidate without a proved rationality and
denominator bound. The same tiny interval around `7/23` also contains
`7/23+sqrt(2)/400000000`; isolation alone cannot certify equality. Exact
identities within the displayed differential module are usable symbolic
certificates. General marked class coordinates still need a comparison and
height/separation theorem. No octic period adapter is inferred.

## 2. The period supplies a concrete geometric normalizer and Fisher metric

Normalize the positive Euler integrand to

    p_z(x)=x^(-2/3)(1−x)^(-1/3)(1−zx)^(-1/3)/(B(1/3,2/3)F(z)).

For `q_z=x/(1−zx)`, differentiation gives

    score_z=(q_z−E_z q_z)/3,
    E_z q_z=3F'/F, E_z q_z²=(9/4)F''/F,
    g_zz=Var_z(q_z)/9=F''/(4F)−(F'/F)²>0.

Strict positivity follows because the density is positive and `q_z` is
nonconstant. Four rational parameters receive rigorous positive interval
certificates. In parameter `a`, `g_aa=4a^-6 g_zz`. This is a Fisher metric of
this particular geometric integral representation, not a claimed canonical
metric independent of representation. The period line also has norm `|I(a)|²`
and log derivative `I'/I` on the nonzero chart. The actual 85-mark
object/Work2 map, the rank-eight ruled symbol metric and its divisor extension
still require explicit comparisons. Root's genuine D-period Haar adapter is
compatible as another marked product factor; its weighted-density commutator
prevents substituting unweighted Haar means.

## 3. Whole-law Mellin information and a supplied identifiable objective

Use the completed positive perpetuity from the pinned
James–Roynette–Yor Proposition1.6 mechanism:
`X=A(X'+K)`, `A=U^(1/alpha)`, `K=bE/Y^r`, `Y~Gamma(k,1)` with the stated
independence. On the exact absolute strip `1−alpha<Re(s)<1+k/r`,

    (alpha+s−1)M_X(s)=alpha E[(X+K)^(s−1)].

This is a convolution functional relation, not a gamma product. For
`0<q<min(1,k/r)`, the nonnegative Laplace fractional-moment identity gives

    E X^q=alpha/Gamma(1−q) integral t^(-q−1)L_X(t)(1−L_K(t))dt.

For integers `n<k/r`, expanding the sum gives

    n m_n=alpha sum_(j=1)^n binomial(n,j)m_(n−j)E K^j,
    cumulant_n=alpha(n−1)!b^n Gamma(k−rn)/Gamma(k).

Three finite-mean Gamma-power branches check these recurrences exactly.
Already their first moments distinguish the jump from the whole law. The
original `k/r=1/2` still has no first moment.

For fixed `alpha,k,r`, write `theta=log b`. At positive observation times
`t_i` and weights `w_i`, supply the explicit objective

    J(theta)=sum_i w_i(L_theta(t_i)−L_theta0(t_i))².

With `q=t exp(theta)/(Y^r+t exp(theta))`,
`dtheta logL=−alpha E q<0` and
`dtheta²logL=−alpha E q(1−q)`, bounded by `alpha/4` in absolute value.
Therefore every summand of `J'` has the sign of `theta−theta0`; the sole
stationary point is the strict global minimum at `theta0`. Also
`|L'|<=alpha`, `|L''|<=alpha²+alpha/4`, uniformly. This is a concrete
one-parameter objective, not a solution of the unspecified general constrained
RKHS problem.

For the *source* observation `G=Y^r/b`, direct density differentiation gives
scores `(k−Y)/r` and `logY−psi(k)`. Its Fisher matrix is
`[[k/r²,−1/r],[−1/r,psi1(k)]]`; integral comparison of the positive trigamma
series proves `k psi1(k)>1`. The exact series bounds are executed at three
integer shapes. Observing the perpetuity is a different statistical experiment;
its information is not silently identified with this source matrix.

## 4. Original rates distinguish entropy from the production domain

Let `E_n` be the actual nested binary filtration and `beta_n` its increasing
unbounded original Gamma rates. Choose increasing `n_j` with
`beta_(n_j)>=2^(3j)` and set

    rho=1+sum_(j>=1)2^(-j−2) r_(n_j).

The Rademachers are orthogonal martingale differences. Absolute convergence
gives `3/4<=rho<=5/4`, while its energy exceeds
`sum_j 2^(j−4)=infinity`. On this bounded interval the divided difference of
the logarithm is at least `4/5`. Applying the completed weighted Jeffreys
identity proves infinite initial production despite bounded density and finite
entropy. This uses the actual unbounded rate sequence, not an arbitrary
replacement clock.

There is also a positive result. For `m<=rho<=M`, positivity preserves these
bounds for `rho_t=exp(−tA)rho`. The log divided difference is at most `1/m`,
so `J(rho_t,E_n rho_t)<=m^-1||rho_t−E_n rho_t||²_2`. Tonelli and the actual
spectral decomposition imply

    sum_(n>=N)(beta_(n+1)−beta_n)J(rho_t,E_n rho_t)
    <=m^-1 sum_(k>N)beta_k exp(−2t beta_k)||D_k rho||²_2.

This tends to zero uniformly for `t>=delta>0`, bounded by
`m^-1||rho−1||² sup_(x>=beta_(N+1)) x exp(−2delta x)`. Thus the bounded
faithful class has an actual positive-time production domain. All finite-entropy
states outside every `Lp`, moving supports and unverified expectation transport
remain outside this proof. It gives no sharp complete Gross constant.

## 5. Actual Heisenberg spin geometry and prescribed-force seams

For the actual positive orthonormal frame `[X,Y]=Z`, Koszul yields
`nabla_X Y=Z/2`, `nabla_Y X=−Z/2`,
`nabla_X Z=nabla_Z X=−Y/2`, and
`nabla_Y Z=nabla_Z Y=X/2`. With `c_j=−i sigma_j`, the spin connection is
`nabla_i^S=X_i+(1/4)sum Gamma_ijk c_j c_k`. Exact matrix multiplication gives

    D_geo=D0−1/4,
    D_geo²=(Px²+Py²+Pz²)I+sigma3 Pz−D0/2+1/16.

Independent Koszul curvature gives `Ric=diag(−1/2,−1/2,1/2)` and scalar
curvature `−1/2`. On constant spinors, the Bochner term is `3/16`, agreeing
with Lichnerowicz after adding `Scal/4=−1/8`.

The pinned Ammann–Bär primary paper supplies the global spin-equivariant
spectral decomposition; its conventions agree after the specified Clifford
orientation. On the compact quotient, the selfadjoint domain is `H1` spinors
and the square domain is `H2`. For charge `z=2pi n`, the unpaired eigenvalue
is `−|z|−1/4`, and the pairs are
`−1/4 +/-sqrt(z²+2|z|ell)`, `ell>=1`. Their squared-heat contribution is

    2exp[−t(z²+2|z|ell+1/16)]cosh[(t/2)sqrt(z²+2|z|ell)].

Nine charge-level examples are checked with intervals. Other spin structures
and covers require their own equivariance. The old commuting-torus source
does not justify dropping this connection correction.

For the literal strip-force lift `F=xY`, the full cellwise rough vector
Laplacian is `(x/2)Y−Z`; adding Ricci gives the Hodge Laplacian `−Z`.
Across the compact seam, `F(x+1)−F(x)=Y`. Periodic sawtooth interpretation
adds `delta'_seam Y−(1−delta_seam)Z`. Moreover `dy` is harmonic and the
Haar pairing of sawtooth `x dy` with `dy` is `1/2`. Hence the stationary
compact Hodge equation has no solution for this uncentered forcing; a forced
heat solution has harmonic component `t/2`. This says nothing against an
original strip problem with appropriate boundary data. Those boundaries,
pressure, the twelve initialized tubes and physical observation remain required.

## 6. Genuine finite h-transform and its reference defect

For the existing killed kernel
`Q=[[8/15,4/15],[6/25,9/25]]`, use the reversible state
`nu=(9/19,10/19)`. Its positive Perron eigenvalue is
`lambda=(67+sqrt(1609))/150`. The Perron projection applied to `1` gives
the actual positive `h`; then

    P=H^-1 QH/lambda,
    pi_i=nu_i h_i²/nu(h²),
    H^-1[(I−Q)−(1−lambda)I]H=lambda(I−P).

Everything is exact in `Q(sqrt(1609))`. Both finite operators have their full
two-dimensional closed domain and their own displayed reversible state. The
factor `lambda` is part of the continuous-time clock.

Let `E_h` be the `L2(nu)` projection onto `h`. Then `E_h H=H E_pi`.
Replacing it by the constant expectation `E_nu` gives a rank-two defect.
The unitary `H/sqrt(nu(h²))` sends `1` to a normalized `h`, not to `1`.
This fills the actual source h-transform operands while exposing the precise
normalization obstruction. It does not identify the infinite PB cylinder
generator or original H/E81 expectation.

A separate positive finite-band channel is available conditionally: given
bounded trace-orthonormal selfadjoint source eigenoperators `e_i` and bounded
matching real star eigenfunctions `psi_i`, choose
`epsilon sum ||e_i|| ||psi_i||<=1`. The positive density
`K_x=1+epsilon sum psi_i(x)e_i` defines normal UCP
`Phi(f)(x)=tau(K_x f)`. It preserves states and intertwines the two heats
exactly on the retained spectral band. Its state-adjoint return is
`E_scalar+epsilon² Pi_e`, so omitted modes and the old extra zero-mode kernel
are lost. The actual first-star supremum bound is checked; the Pauli matrix
fixture verifies positivity only. A literal bounded eigenoperator of the
original AF source is still needed for that original instantiation. Root's
new Bratteli algebra does not inherit the old AF heat by similarity of names.

## 7. Perfection is a concrete changed receiver with a derived defect

For `R=F3[e]/e10`, Frobenius cubed kills every positive power of `e`, so
`colim_F R=F3`. This direct perfection avoids claiming that the missing
inverse-Frobenius root exists in `R`. But
`L_R/F3=[R --e9-->R]` has two nine-dimensional cohomology groups. The cone
of its map to `L_F3/F3=0` shifts these to degrees `−2,−1`.
After derived base change, the differential is zero and transitivity gives
one copy of `F3` in each of degrees `−2,−1` of `L_F3/R`.

The alternating `e,e9` free resolution of `F3` is exact over `R`. Tensoring
it with `F3` annihilates every differential, proving
`Tor_i^R(F3,F3)=F3` for every `i>=0`. Thus ordinary tensor after perfection
discards an unbounded derived defect. These finite discrete maps are continuous;
they are not the original solid/Ainf inverse system. The peer's actual
de Rham–Witt V-classes are a different useful producer, not negated or resolved
by this cotangent calculation.

## 8. Nonconstant angular variation, finite NPT continuation and native clocks

The finite pinching/reset receiver is continued by six new simultaneous
nine-direction rational steps, recomputing gradients at each point. Every step
has strict quotient decrease, positive spectral floor and a negative partial
transpose eigenvalue. These points lie outside the previous tiny exclusion box.
This remains a finite receiver, not the full angular problem.

On the original smooth compact metric carrier use the actual spectral operator
`B=Psi(A_geom+c)−Psi(c)` entrywise plus the unchanged bounded pinching operator.
For a real smooth mean-zero `f` and Hermitian `T`, the family
`rho_s=exp(isfT)A exp(−isfT)` has
`H=if[T,A]`, `K=−f²[T,[T,A]]` and
`LH=i(Bf)[T,A]+f Lp(i[T,A])` on the common smooth core. Differentiating the
fixed-reference quotient twice gives the complete formula in
`angular-continuation-output-v1.json`, including the spatial term
`2E_B(f,f)Tr(H0 Dlog_A[H0])`. Mean zero removes first-order integrals.
The remaining actual geometric energy and full marked state comparison are
explicit operands; a finite NPT improvement does not provide them.

The original Beta(3,3) forward CDF can be written without signed cancellation:
for `t=p/(p+d)`, its numerator is `10p³d²+5p4d+p5` and denominator `(p+d)^5`.
The peer's literal finite-machine binary-to-unary encoder, unary add/multiply
and actual comparator execute three such event tapes, including the strict
`t3=4/9` boundary rejection. Primitive inputs are preserved. Their host-level
composition is not yet a single original seven-rule program with shared
addresses. The output-size cost is exponential in input bit length.

The total two-leg error request `1/1000` is explicitly allocated as `1/2000`
per leg, retaining the total failure probability `1/10000`. The inherited
exact planner then supplies 163 terms, 96 ternary digits and 129 root bits.
The large unary implementation of that schedule is not asserted to have run.

Finally, the actual stopped `A=3/2,b=0` CIR in `z=2sqrt(x)` has conditioned
generator `dzz−2/(B−z)dz` on fixed `0<a<z<B`. Solving its two inhomogeneous
zero-parameter equations gives

    E tau_a=((B−a)²−(B−z)²)/6,
    E integral dt/X_t=4[(B+z)/(B−z)log(z/B)
                       −(B+a)/(B−a)log(a/B)].

The first stays finite as `a->0`; the second diverges like `4log(1/a)`.
Thus physical duration and angular clock remain distinct even after exact
stopped calculations. Multiplication of the source event mass `20/81` by a
lower-exit probability requires an explicitly supplied independent path/history
product. It is not an original physical initialization theorem.
