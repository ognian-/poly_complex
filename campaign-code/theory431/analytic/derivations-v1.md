# Theory431 analytic receiver-local derivations

This advisory packet is based on the root-admitted Theory431 opening, with the
25 analytic tests, 1450 literal bindings, 415 source consumers, 2501 discovery
consumers and three discussion consumers retained. All 184 completed local
operands are inputs. Root alone adjudicates atlas changes. The nine producers
below are mathematical families; propagated consumer rows have zero independent
execution credit. There are no new native constructors or Lean proofs.

## Actual DGR maps: cross traces, integral transfer periods and Prym polarization

The root's new exact maps are indispensable actual inputs. Put

    C: xi^6=f(lambda), f=(9g/4)lambda^3-9h lambda^2-6lambda,
    kappa=4/(9g),  E_kappa: Y^2=X^3-kappa.

For a root r of 4g^2r^4+16ghr^3-12gr^2-3, set b=4r/3,
d^2=4(r+h/g), 2de=3b^2+8/(3g), e^2=b^3. The exceptional d=0
chart uses e^2=b^3 rather than dividing by d. The maps are
X=(lambda+b)/xi^2, Y=(d lambda+e)/xi^3. Their degree is three.
Their pulled-back differential omega=dX/(2Y) is

    (9g/4)(-d lambda+2db-3e)d lambda/(6xi^5).

These are actual rational functions and differentials, not decimal fits.
The root's universal certificate verifies the identities and source smoothness
requires g(3h^2+2g) != 0. The analytic code reconstructs the exact algebraic
choices and checks the identities again as necessary inputs to a new trace.

Write the differential coefficient of map i as a_i+c_i lambda. Over the i-th
target function field, lambda satisfies

    P_i(lambda)=(lambda+b_i)^3-X^3 f(lambda)=0.

Consequently the cross trace T_ij=Tr_pi_i(pi_j^*omega)/omega equals the sum
of (a_j+c_j lambda)/(a_i+c_i lambda) over the three roots. For c_i != 0,
set v=-a_i/c_i and obtain the exact rational expression

    T_ij=3c_j/c_i -(a_j-c_j a_i/c_i) P_i'(v)/(c_i P_i(v)).

For c_i=0 use the coefficient identity sum(lambda)=-P_i[2]/P_i[3].
The result is exactly constant in X, as required for a holomorphic differential
on an elliptic curve. All four frozen fibers (h,g)=(1,1),(2,5),(1,-2),(0,1)
have diagonal entries 3 and off-diagonal entries +/-sqrt(-3). Their full
four-by-four matrices have rank two, satisfy T*=T and T^2=6T. These exact
computational statements do not assert a universal four-map sign convention.
For every pair in those fibers the determinant is 6.

Choose the principal algebraic sixth root q of kappa. It is positive real for
g>0, and has argument pi/6 for g<0. The actual isomorphism E_1 -> E_kappa is
(x,y) -> (q^2x,q^3y), so its differential is q^-1 dx/(2y). The primary beta
and reflection formulas, with the already proved actual arc normalization, give

    Omega=Gamma(1/6)Gamma(1/2)/(3Gamma(2/3)),
    integral_delta0 omega=Omega*zeta6/q,
    integral_delta1 omega=-Omega/q.

For the integral transferred cycle C_i,a=pi_i^!delta_a,

    integral_C_i,a pi_j^*omega = T_ij integral_delta_a omega.

This constructs actual integral transfer cycles and their periods. It is not
a coordinate expression in the old C or original-poly homology basis. Variance
matters: the endomorphism pi_i* pi_j^! acts on the elliptic differential by
T_ji. The code uses H=T^transpose for the homology Gram convention. In the
delta basis, sqrt(-3) acts as [[1,-2],[2,-1]]. Combining H with the elliptic
intersection form gives, for the first pair at h=g=1,

    [[ 0, 3, 2,-1],
     [-3, 0,-1, 2],
     [-2, 1, 0, 3],
     [ 1,-2,-3, 0]].

Its Smith factors are 1,1,6,6. The checked changed fiber includes d=0 and a
negative kappa, retaining both the exceptional chart and the sixth-root phase.

Here is the additional written polarization argument, for root review. C has
genus four by Riemann--Hurwitz. Its old maps to E2:eta^2=f(lambda) and
E3:zeta^3=f(lambda), eta=xi^3 and zeta=xi^2, have prime degrees three and two
and are branched (total ramification six). Their Picard pullbacks are injective:
a nonzero kernel line bundle has order dividing that prime by the norm map;
its trivialization after pullback factors C through a connected etale cyclic
cover of E of that degree. Degrees would force C to be that genus-one cover,
contradicting genus four. The deck action xi -> zeta6 xi restricts to -1 on
the first embedded elliptic curve and to an order-three automorphism on the
second. Their intersection is zero because (1+zeta3), or its conjugate, is a
unit. The same character equation makes their cross-polarization map zero.
Their product is therefore embedded with polarization diag(3,2), type(1,6).

In a principally polarized abelian variety, the polarization kernels on an
abelian subvariety and its connected orthogonal complement are the same finite
intersection group with opposite discriminant pairings. Thus the two-dimensional
Prym complement P has restricted type(1,6), with polarization degree36. The new
elliptic images lie in P: their forms have primitive order-six character, while
the two old elliptic factors have order-two and order-three characters. A new
pair has independent differential rows, hence gives an isogeny E_kappa^2 -> P.
Its pulled-back polarization has Hermitian determinant6 and degree36. Since
pullback polarization degree equals (degree of isogeny)^2 times36, the isogeny
has degree one. This proves an isomorphism for each independently checked pair,
provided root accepts the stated standard Picard/orthogonal-complement argument.
The surface line bundle O(D) is a distinct polarization until compared explicitly.

This does not construct original surface coordinates, old deleted-divisor maps,
a primitive CM15 factor, or the order-minus60 doubled CM15 tensor direction.
The existing exact CM3 scale and the new Prym comparison cannot fill those maps.
The full98 C49 marking remains a separate root producer unless explicitly frozen.

## Principal-complex selected-period continuation and inverse disks

Keep the exact scalar J_k(t)=E_beta[(1+t u)^(-a)], with a=1/8,
b=k/8, c=(k+5)/8, k=1,2. The measure is Beta(b,5/8), not uniform Cantor.
For t0>0 and z with |z|<1+t0, expand the actual integrand. Its coefficients are

    c_n=(-1)^n(a)_n(b)_n/(n!(c)_n)
        * 2F1(a+n,b+n;c+n;-t0).

The positive measure and |u/(1+t0u)|<=1/(1+t0), together with
(a)_n/n!<=1, give the absolute remainder q^(N+1)/(1-q), q=|z|/(1+t0).
This proves complex continuation on the marked principal branch, independently
of the held-out hypergeometric evaluation. It extends the prior real P1
continuation; it does not relabel complex moments as an original Gauss--Manin map.

For n>=2 the binomial coefficients are bounded by c2=a(a+1)/2. On |z|=r,
the nonlinear remainder is at most c2*q^2/(1-q), and the derivative variation
is at most c2*(2q-q^2)/((1+t0)(1-q)^2). Both are explicitly certified.
If m=|J'(t0)| and m*r exceeds the nonlinear remainder, every observation in
the resulting disk around J(t0) has exactly one inverse in |t-t0|<r by Rouche.
The stricter derivative-variation inequality also proves univalence by
integrating the derivative on a line segment. The two current inputs use actual
sectors1,2 and distinct complex displacements, with exact error bounds.

A separate changed-input base-map probe compares the Euler cover's four branch
cross-ratio -1/t with the actual cyclic quotient's ordered ratio r1/r2, where
r1,r2=-sqrt(1+t)+/-sqrt(t). Their sixfold Mobius orbits disagree at the tested
parameters. This rules out only degree-one identification of these branch
configurations. It preserves the earlier directional genus obstruction and
leaves quadratic base changes, correspondences and Jacobian-factor maps open.

## Signed Hankel inversion beyond alpha=1

For the original k1,r2,b3/4 Thorin law, the primary GGC paper gives
f_alpha(x)=x^(alpha-1)g(x)/Gamma(alpha), with g positive and completely monotone.
It does not imply that f_alpha itself is completely monotone for alpha>1.
The actual negative-axis boundary has a=sqrt(3t/4),

    F_G(t)=1-exp(-a),
    A(t)=2log(a)-exp(-a)Ei(a)+exp(a)E1(a)+2EulerGamma.

Contour deformation of the original Laplace transform gives

    f_alpha(x)=pi^-1 integral_0^infinity exp(-xt-alpha*A(t))
                                      sin(pi*alpha*F_G(t)) dt.

For x>0 the cut integral and its x derivatives converge absolutely. The
small-circle contribution vanishes; the transform's polynomial large-argument
behavior and exponential factor justify the large contour for alpha>1.
Differentiation inserts -t. For alpha>1 the sine changes sign: it first
vanishes at a=-log(1-1/alpha). Explicit negative sine witnesses reject the old
positive-integrand shortcut. In particular the density derivative can be positive.

For 0<a<=1/4, the retained elementary Ein estimates give |A|<3 and
|sin(pi alpha F_G)|<=pi alpha a. With dt=(8a/3)da this bounds the omitted
j-th moment near zero by

    (8/3)alpha(4/3)^j exp(3alpha) delta^(2j+3)/(2j+3), j=0,1.

For a>=2, A>=2log(a)+2gamma-1, so |sin|<=1 gives far tails

    exp(alpha(1-2gamma))(3T/4)^(-alpha) exp(-xT)/pi
      * [1/x, T/x+1/x^2].

All errors are added symmetrically. Certified quadrature is split into short
subintervals to avoid excessively wide complex-ball neighborhoods; the failed
large-segment development run is retained. Independent high-precision de Hoog
Bromwich inversion is a separate numerical reconstruction, not interval authority.
The expected alpha2,x1/8 derivative is positive; the old alpha<=1 monotone
score claim is expressly inapplicable. Whole complex Fox-H continuation,
normalization cost and all81 Fisher/RKHS observation maps remain open.

## Finite-dimensional nonfaithful support and actual noncentral blocks

Let rho_t be a finite-dimensional analytic CPTP semigroup orbit, sigma a faithful
invariant state, P the support of rho and K=1-P. Define

    ell=Tr(K L_*rho)>=0.

Analytic Hermitian perturbation provides nonnegative eigenvalue branches for
small t>=0. Positive initial eigenvalues have smooth logarithms. Kernel branches
of first order contribute c*t*log(t), and their first coefficients sum to ell.
Branches of order at least two have entropy derivative tending to zero. Therefore
D(rho_t||sigma) has a finite right derivative exactly when ell=0. If ell>0,

    D(rho_t||sigma)=D(rho||sigma)+ell*t*log(t)+O(t),
    EP(rho_t)=ell*log(1/t)+O(1).

The statement concerns right derivatives, with restriction to the support if
an eigenvalue remains identically zero. It is not a general unbounded log-domain
theorem. Faithfulness is an actual hypothesis of the source's production formula.

New actual81 states keep every PF diagonal weight pi_i, replace a three- or
four-index block by vv*, v_i=sqrt(pi_i), and keep the tail identity. They are
noncentral and have active kernel dimension at least two. The head/DX generator
has zero diagonal variation and offdiagonal rate
lambda_ij=(G_ii+G_jj)/2+(D_i-D_j)^2/2. Hence exactly

    ell=2*sum_(i<j)lambda_ij*pi_i*pi_j / sum_(i in S)pi_i >0.

This is checked in the actual quadratic PF field, with an outward positive
interval. The initial entropy is finite. rho_e=(1-e)rho+e sigma preserves the
actual conditional marginal and trace; Lrho_e=(1-e)Lrho. Its production is
ell*log(1/e)+O(1). Thus production need not converge finitely under this perfectly
valid fixed-marginal regularization. High-precision diagonalization corroborates
the limit; the exact coefficient and written perturbation argument supply authority.
Ordinary trace uses rho; normalized M81 trace uses r=81rho, including perturbations.

## Full degree-one cable rates and all hidden initial data

The operator is the actual H=d d*+W, W(x)=1/4-1/[4(1+x)^2], on324 edges.
Its form domain is the direct sum of edge H1 spaces, with independent endpoints,
and vertex term ||D_endpoint f||^2. The associated H2 operator domain has the
endpoint-flux derivative conditions from this form. It is not old d d* alone.

For u=(H+s)^-1 f, positivity gives ||u||<=||f||/s. On each edge,
u''=(W+s)u-f, so ||u''||<=C_s||f||, C_s=2+1/(4s). Edgewise nodal interpolation
I_h preserves every endpoint, hence has zero vertex defect. Elementary 1D
interpolation gives ||(u-I_hu)'||<=h||u''|| and ||u-I_hu||<=h^2||u''||.
Galerkin orthogonality and the same estimate for the dual solution give

    ||(H+s)^-1 - i_h(H_h+s)^-1 P_h||
       <= C_s^2 h^2 [1+(s+1/4)h^2].

This is full operator norm, not merely fixed-rank compression. The former
potential step approximation would dominate at O(h); instead use the exact
rational linear interpolant W_h. Since W is concave and |W''|<=3/2,
0<=W-W_h<=3h^2/16. Its local P1 mass entries are exact integrals of rational
cubics, and it adds at most3h^2/(16s^2) to the resolvent error. Every actual edge
length is retained; the estimate is uniform over all324 edges.

For time t and m backward-Euler steps, put s=m/t. Spectral calculus gives

    ||exp(-tH)-(I+tH/m)^(-m)|| <= eta,
    eta=max(t^2 L^2/(2m),(1+tL/m)^(-m)).

For lambda<=L this follows from x-log(1+x)<=x^2/2 and Lipschitz continuity of
exp on the negative real line; for lambda>L use monotonicity of both multipliers.
Telescoping m contractions then bounds the full semigroup difference by

    2eta + m*s*delta_h(s),

where delta_h includes spatial and potential errors above. The minimum with2 is
also valid by contraction. Taking m~h^(-1/2), L=m^(1/4)/t proves convergence
with an explicit, deliberately conservative rate. Compressing by the fixed four-
edge L2 projection cannot enlarge the error. The initial datum is every full f,
including Qf, so no hidden-memory forcing is discarded. This controls retained
trajectories; it does not claim a rate for derivatives of the memory kernel.
The disjoint-positive edge-cone obstruction, normal CP/PF and Work2 energy
comparisons and physical-clock map remain separate.

## Actual NPT family: stationary boundary and strict positive excess

Keep the original M27 directsum M27 reference with q=2/5, dephasing rate17/10
and reset rate1. The strict-NPT A_delta family from430 is used with new positive
values delta and new corner weights. Its joint reference is recomputed as
(q diagA,(1-q)diagA). Let

    D_C(w)=w log(w/q)+(1-w)log((1-w)/(1-q)),
    P_C(w)=(w-q)log(w(1-q)/(q(1-w))), Q_C=P_C/D_C.

The exact derivative numerator is P_C' D_C-P_C D_C'. Outward arithmetic gives
opposite signs at0.4998624708 and0.4998624709 and a positive Q_C'' on that
interval. Thus it contains exactly one local stationary point. Its boundary
ratio is approximately1.98650314760606638; the displayed positive-delta actual
NPT witness has ratio1.98650314761474655. These are upper bounds, not global minima.

For u=delta/2, put h(u)=(1+u)log(1+u)+(1-u)log(1-u). Its positive even series
shows u h'(u)>2h(u) for u>0. Thus the dephasing contribution has production/
entropy ratio at least2, and its rate-weighted ratio exceeds17/5. The complete
product-family quotient is an entropy-weighted average of Q_C and that number.
At the displayed weights Q_C<2, so every positive delta has strictly larger
ratio than its own PPT boundary limit. This proves the restricted fixed-weight
infimum and nonattainment within this actual family, while leaving all other
NPT components and the unrestricted sharp bound open. Source alpha units divide
EP/D by two; the inherited complete lower bound alpha>=1/2 is unchanged.

## Fresh-prefix inverse Gamma and Beta construction

DLMF's positive incomplete-Gamma series gives

    P(a,x)=exp(-x)x^a/Gamma(a+1) * sum_(j>=0) x^j/(a+1)_j.

Coefficients are exact rationals. Once x/(a+j+1)<1 the remaining terms have an
explicit geometric bound. A certified ball prefactor gives outward CDF intervals.
A finite binary prefix specifies every possible U in its dyadic interval. Starting
at x=1, double the upper bracket until its CDF lower bound exceeds the U upper
bound, then bisect. Comparisons shrink only when justified for the entire prefix.
An ambiguous comparison returns nested REFINE and retains all history. Two
independent Gamma enclosures give a Beta interval by X/(X+Y), using monotonicity
in each coordinate and the primary beta-Gamma law. Actual changed Gamma and
Beta requests execute this construction; source IDs, consumed prefixes and the
first unread tail index are returned explicitly.

For the uncapped written algorithm, a<=8 implies E exp(X/2)=2^a<=256, hence
Pr(X>2^k)<=256 exp(-2^(k-1)). At output grid2^-n and x<=2^k there are at most
2^(k+n) deterministic CDF thresholds. A union bound for prefix ambiguity gives
at most2^(k+n+2-m), including a separately scheduled comparable CDF rounding
budget. Add the upper-tail bound and choose k=floor(m/2): every polynomial
moment of the required bit precision is finite. This avoids invalid conditioning
on a threshold already chosen using that same U. It does not prove total
special-function arithmetic complexity. The unused tails remain fair and mutually
independent only under the explicit fresh-iid-source hypothesis; string source
IDs alone do not establish physical independence.

Public limits are shapes1/8..8, prefix lengths16..160, output grids4..16,
upper bracket128,4096 series terms and40 bisections. The old4308..96-bit service
is unchanged. The new finite-prefix checker is separately callable, with genuine
REFINE cases; the arbitrary-precision written algorithm and physical/native
sampler are separate authority levels.

## Finite root detector lift and a nonroot differential

Read2610.05892, determinant specialization lemma lines346--373 and point/thickness
control lines551--568. Its A_inf geometry is not imported. Instead construct the
actual elementary perfect complex

    [A --(T-3)^e1(T-6)^e2--> A], A=Z_(3)[T]_(3,T), e1+e2=4.

Its two distinct horizontal prime valuations are e1,e2; after T=0 the sole
minor is81 times a3-adic unit. The derived specialization has only H0=Z_3/81.
The canonical identification sends27 to the actual existing weight-one root
lognormalform detector class27, which is nonzero, killed by3, and restricts to0
mod27. This gives a literal perfect lift and target map for that detector, with
new multiplicities[2,2] and[1,3]. Erasing thickness gives vertical length2 and
fails to recover this target. The source mechanism is one-degree minor valuation,
not an Euler-characteristic analogy.

For the actual ring F3[t,d]/d^N, N28..30, compare u=1+d^27 t^k with k prime to3.
Since d^54=0,

    dlog(u)=k d^27 t^(k-1) dt != 0

already at Witt length1. The dd coefficient is zero in characteristic3. In
contrast the completed root family1+d^27 h(t)^27 has zero ordinary differential.
This exact nonroot test prevents extending the root-family F/R/V/d formulas by
silently replacing arbitrary coefficients by27th powers. The detector map is
one-way nonzero evidence. A comparison of this chosen perfect complex with the
full singular crystalline/Nygaard complex, original95/AS3/polarization data and
solid derived inverse-limit tensor maps is still missing.

## Common-time endpoints exclude the full stationary linear-y stream ansatz

The original twelve endpoint paths include equal initial radii with different
required terminal radii at the same time. For every stationary stream
psi=B(r)y+C(r), with original density rho=r, one has dr/dt=B(r)/r independently
of y. Analytic B on r>0 gives unique scalar initial-value solutions. Equal
initial radii therefore remain equal at every common time, contradicting those
literal terminal pairs. The exact rational differences are checked for all
pairs and two selected changed pairs.

This excludes the entire curved stationary linear-y ansatz, including the
completed local eight-parameter force-compatible family. It is stronger than
430's obstruction for the particular affine paths and weaker than a no-go for
arbitrary stationary fields. Nonlinear y dependence, higher coordinates, global
pressure/boundary constraints and actual physical iid clock remain open. The
completed time-dependent all12 kinematic construction remains available.
