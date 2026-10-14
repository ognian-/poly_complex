# Theory410 analytic and coefficient derivations

These are advisory results at the pinned Theory409 baseline. The prospective
packet and actual atlas/corpus queries precede constructor selection. All old
qualifications persist. Source-dependent theorems, exact algebra, rigorous Arb
certificates, illustrative floating-point checks and written arguments have
different authority. There is no new Lean proof or native port.

## The actual curve has an algebraic de Rham adapter

Let P(t)=product(t-i-lambda*v_i), v=(0,1/10,-1/10,1/5,0), and
C: v^6=P(t), with the existing sheet convention. All roots are distinct for
|lambda|<=1/10. Its compactification has one point at infinity and genus10.
For q=1,...,5 the q-character of regular differentials on the affine curve
is represented by f(t)dt/v^q. At a branch point v is a uniformizer and
dt/v^q has order5-q>=0. The corresponding regular functions are
h(t)v^(6-q). Their derivatives are

    d(h v^(6-q)) = [h' P +(1-q/6)h P'] dt/v^q.

For h of degree m this polynomial has degree m+4, with nonzero leading
coefficient m+5(1-q/6). Thus polynomial division by these exact derivatives
gives a unique remainder of degree<=3, and no nonzero such remainder is exact.
The invariant character contributes no H1. This proves the twenty-element
algebraic de Rham basis omega(q,j)=t^j dt/v^q, 0<=j<=3. One can also obtain
the character description directly from the coordinate-ring relation
6v^5 dv=P' dt and Bezout(P,P')=1; no unsupported numerical rank is used.

At infinity take a local uniformizer with t~z^-6 and v~z^-5. The order of
omega(q,j) is 5q-6j-7. The holomorphic pairs are
q2:j0; q3:j0,1; q4:j0,1,2; q5:j0,1,2,3, totaling10.
In particular the historical b1 forms have poles at infinity. The b3 forms
((t-2)/2)^j v dt equal ((t-2)/2)^j P dt/v^5 and must be reduced by the
displayed exact derivatives. Four complete reductions, including their
primitive h(t)v, are checked symbolically. A local analytic primitive would
not suffice; these are single-valued regular algebraic primitives. This
instantiates the exactness guard exposed by the elliptic Schwarzian source,
without asserting its elliptic formulas on the genus10 receiver.

For the Gauss--Manin connection put N=-(q/6)t^j P_lambda and
B=t^j P_lambda/P' modulo P. Then A=(N+(q/6)BP')/P is polynomial and

    partial_lambda omega(q,j)
      = (A-B')dt/v^q + d(B/v^q).

The apparent branch poles on the right cancel in this identity; meromorphic
second-kind representatives are allowed for compact de Rham cohomology.
Twenty exact polynomial identities yield five rational4x4 connection blocks.
Their denominators are supported on the discriminant. Three rational
specializations preserve the identity. The declared ordered chamber never
meets a discriminant zero. Dropping the exact term fails the identity.

The existing integral cycles delta(i,k)=e(i,k)-e(i,k+1) have fixed upper-bank
sheet labels. At rootj, the outgoing right halfedgek has angle
(4-j)pi/6+2pik/6 in the complex v coordinate; the left halfedgek has angle
(5-j)pi/6+2pik/6. Thus their counterclockwise order is right0,left0,
right1,left1,..., with absent end halfedges omitted. For two zero-sum
outgoing flows a,b, separating arcs in this oriented vertex disk gives
half sum_(h<k)(a_h b_k-a_k b_h). On summing over vertices the two shared-edge
half contributions combine integrally. This is the usual transverse
push-off intersection: each pair of crossing chords contributes its
oriented sign, while common endpoint contributions have half weight.
The resulting actual20x20 matrix is skew, integral, determinant1 and
deck invariant. This is a basis-matched ribbon computation; it does not
silently import a historical Pham matrix. Reversing complex orientation
negates it. The integral peer independently checks polarization variance.

There are actual quotient maps (t,v)->(t,v^3) to y²=P (degree3, genus2), and
(t,v)->(t,v²) to w³=P (degree2, genus4). Their pulled-back characters are
q3 and q2/q4 respectively. On the actual integral deck matrix D their
rational projectors are (I+D²+D⁴)/3 and (I+D³)/2. The complement has rank8
and satisfies D²-D+I=0. The denominators are retained: these rational
projectors are not integral splittings. This executes finite-quotient
de Rham invariants from source2609.26768 on actual algebraic maps.

The entire q5 character is holomorphic, of dimension4, and its conjugate
q1 character is antiholomorphic. Consequently every rational D-stable
subspace supported on these primitive sixth-root characters is a Hodge
substructure. The integral peer supplies the exact rank4 Work2 pullback
and checks its character support. The restriction of the curve's rational
polarization is nondegenerate and positive: on a real Hodge subspace,
E(x,Jx)>0 for x!=0. Its dual gives a complex abelian quotient of the curve
Jacobian. On this subspace J=(2D-I)/sqrt3, with the sign fixed by the actual
holomorphic character. The primitive rational factor is of uniform CM
type over Q(zeta6), hence isogenous to E_zeta^4; the rank4 quotient is
isogenous to E_zeta². A surjective integral quotient and the peer's actual
target lattice can sharpen the target isomorphism, but that extra marking
is peer evidence rather than inferred here.

This Hodge conclusion is special to the pure primitive character. It does
not apply to arbitrary q2/q4 or q3 subspaces, whose Hodge filtrations are
mixed. A non-CM Eplus factor cannot be supplied by the CM quotient. If its
literal map factors through w=v², its holomorphic pullback lies in q2/q4;
the actual formula must select that line. Explicit quotient equations,
integral induced polarization/degree, period normalization and the map to
the surface full134 marking remain separate obligations.

## A substantially larger bounded-observer chart

Use the literal original parameters alpha=5/2,b=3/4,k=1,r=2 and sheared
coordinates (A,B,k,r)=(logalpha,logb+gamma*r,k,r). The four features are
F_c=log L(c), c=1/4,1/2,1,2. Their old certified Jacobian J0 is consumed
without replay. Put t=logY, z=bc/Y^r, g=z/(1+z), h=g(1-g), ell=log(1+z),
and v=t+gamma. At the center, after factoring alpha times the exponential
Y density, the symmetric Hessian matrix is

    [-ell, -g,       -v ell,                    v g;
     -g,   -h,       -v g,                      v h;
     -v ell,-v g,    -(v²-pi²/6)ell,             v²g;
      v g,  v h,      v²g,                     -v²h].

Arb integrates every entry in t from log(10^-40) to log160. At zero the
common bound100(1+|logY|³) suffices; its elementary integrated tail is
added to each entry. At infinity the density is e^-Y and the same bound
is dominated by100(1+Y³); its incomplete-Gamma tail is also added.
The four Hessians are then preconditioned by J0^-1 before absolute values
are taken. The resulting induced bound is K<134, far smaller than a
bound obtained by multiplying unrelated operator norms.

Every third partial derivative is bounded by H3=100000 on the enclosing
box alpha in[2,3], b in[1/2,1], k in[9/10,11/10], r in[19/10,21/10].
Here 1/Gamma(k)<2, |psi(k)|<2, psi1(k)<3, |psi2(k)|<4 by recurrence and
the positive polygamma series. Derivatives of log(1+z) through order3
are bounded by1 except the undifferentiated logarithm. For0<Y<1 put
u=-logY: an envelope for every derivative is

    12 Y^(-1/10) [(u+2)^3+9(u+2)+4](2+3u).

ForY>=1 a sufficient envelope is
24e^-Y[(Y+2)^3+9(Y+2)+4]. The former integrates by
integral_0^1Y^(-1/10)|logY|^j=j!/(9/10)^(j+1), and the latter by factorial
tails. Their sum is below100000. These deliberately loose bounds include
the Euler shear, every alpha derivative and all mixed k/r derivatives.

On the coordinate cube rho=1/400000, Taylor's theorem for J gives

    ||J0^-1(J(theta)-J0)||inf <= K rho+32||J0^-1||inf H3 rho²
                             <0.085351.

The entire cube is inside the displayed positive parameter box, including
b=exp(B-gamma*r). Integrating along segments in the convex coordinate cube
proves injectivity and the inverse Lipschitz bound<4648 for log-observers.
The actual bounded L(c) have the corresponding bound divided by their
positive minimum on this compact cube. It can be certified using the old
center values and J/H bounds; no zero-valued observer is admitted. This
radius is680160000000 times the old explicit radius, but remains a local
four-parameter theorem. General finite observers still depend on BOTH K
and epsilon, and the unrestricted fixed-window instability is unchanged.

## Genuine density inversion and selected scores

For the original clock L_u(s)=exp(-uPsi(s)), with
Psi(s)=1/2 E log(1+(3/4)s/Y²), Y exponential, let m=u/2. In Re(s)>=0,
for s=a-it and t>0,

    Re Psi(a-it)>=1/2 log((3/4)t)+gamma,
    |L_u(a-it)|<=(4/3)^m exp(-u gamma)t^-m.

The first inequality is pointwise from |1+(3/4)(a-it)/Y²|>=(3/4)t/Y²
and ElogY=-gamma. Thus for m>j+1 the tilted characteristic function and
its jth derivative integrand are absolutely integrable. Fourier inversion
of the finite measure e^-ax mu(dx), with fixed a=1/8, gives

    f_u^(j)(x)=1/pi Re integral_0^infinity (a-it)^j
                            exp((a-it)x)L_u(a-it)dt.

ForT>=a the omitted tail is at most
exp(ax)2^(j/2)(4/3)^m exp(-u gamma)T^(j+1-m)/(pi(m-j-1)).
The original analytic Ci/Si expression for Psi is evaluated only in the
right half-plane. Arb integration uses short subsegments, an explicit
analytic-domain rejection and the proved tail. The service returns a
certificate only when the full interval radius meets the request. Work
budget or interval overestimation can reject an otherwise valid mathematical
input; this is a bounded algorithm, not a total global inverse transform.
Two changed requests produce actual density and derivative enclosures.

For integer incomplete-Gamma shapes a=1,2, the genuine selection weights
are1-e^-x and1-(1+x)e^-x. Their normalizations are
Z1=1-L_u(1), Z2=1-L_u(1)+L_u'(1). Consequently p=w_a f/Z_a and
score=w_a'/w_a+f'/f, using a verified positive denominator. Actual requests
(u,a,x)=(10,1,1),(12,2,3/2) have certified normalization, density and score.
This does not replace the selected law by a finite Gamma law.

Historical checking recovered an already completed input: Theory365's
tv-sampling-channel-proof-v1.md proves geometric total variation for the
original GEM truncations and every selected shape a>0, together with
normal-channel cb/ancillary bounds. The present work only supplies new
effective normalizations and term counts for that theorem. Generic TV is
removed from operative missing-predicate shorthand; exact finite native
arithmetic, arbitrary-a effective normalization and stronger requested
density/Mellin domains remain. The original finite Gamma/Fox-H exclusion
is likewise a completed input with no rediscovery credit.

For retained Poisson perpetuities, finite rational prefix intervals now
execute actual -log and U^(2/u) computations at u=1,2,4. With
z=(1-U)/(1+U), the positive atanh series has remainder
2z^(2N+1)/((2N+1)(1-z²)). Rational bisection handles square roots.
Monotonic interval propagation gives finite-sum enclosures, preserving
every supplied ternary prefix and unread tail. The Poisson-perpetuity
fractional tail and GEM total-variation coupling remain different.
Finite arithmetic traces do not themselves lower variable loops into the
native seven-rule machine or supply the same-path physical CIR clock.

## A smooth completely positive alternative and coherent entropy

Let H>=0 be the actual geometric Friedrichs operator, with the retained
form domain, and S_e=exp(-eH). For the actual sharp representation pi of
M81 define

    Phi_e(A)=S_e pi(A) S_e+tr81(A)(I-S_e²).

Both summands are completely positive (the second is scalar preparation),
their sum is unital, and Phi_e converges strongly to pi as e->0. Spectral
calculus gives ||H^(1/2)S_e||<=1/sqrt(2e exp(1)); also I-S_e² preserves
D(H^(1/2)) and is a contraction there. Therefore Phi_e preserves the
actual form domain for every e>0. Where that domain is the original H1,
this is a genuine H1-preserving CP comparison. No uniform e derivative
bound or multiplicative approximation is asserted. Three small spectral
examples illustrate positive Choi matrices and nonzero multiplicative
defects; the actual receiver theorem follows from the operator proof,
not from those examples. Generic state drift is explicit, so the exact
killed-PF modular square is not silently transferred to these channels.

For the actual nonnested diagonal-head generator
G0=(I-EA)+(3/2)(I-EBmod3), use its full matrix-unit jump extension, with
offdiagonal rates qij=-Gij. Every entry of q² is strictly positive: the
two source partitions have all six intersections nonempty, and a two-jump
route connects every pair (including returns). Let dmax=max Gii and
eta=min(q²)ij/pi_j. The Dyson terms with exactly two jumps are rank-one
Kraus channels. The no-jump factors are bounded below by exp(-dmax t),
so their sum contains the completely positive replacer

    T_t >=_CP c_t E_sigma, c_t=t² exp(-dmax t) eta/2,
    E_sigma,*rho=sigma Tr(rho), sigma=diag(pi).

This CP order, unlike scalar diagonal minorization alone, survives arbitrary
finite ancillas and coherent inputs. On the ancilla marginal support,
c_t sigma tensor rho_A <=rho_t<=C sigma tensor rho_A with
C=81/minpi. The upper bound uses rho<=81 I tensor rho_A. Operator
monotonicity of log bounds log rho_t-log(sigma tensor rho_A) between
log c_t and log C. The Schrödinger jump generator has trace norm at most
2dmax on states, including ancillas, so the head entropy production is
bounded by2dmax log(C/c_t). Positivity of production follows by relative
entropy data processing. The independent actual Gamma hierarchy commutes
with this head and with its conditional expectations, retaining the
tail bound Ent_initial/t. Finite-cylinder truncation and lower
semicontinuity give finite positive-time production and integrated
dissipation. No arbitrary infinite-factor differentiability or LF570
Gross constant is inferred. This G0 receiver is distinct from the killed
PF407 generator, its geometric density and its shifted subordinate clock.

The actual fixed rho_delta boundary embedding has a sharper action
obstruction. On its strict ordered K0 group rho_delta=(1-delta)I+delta nu
is a rational linear automorphism. Equivariance for the original boundary
generator forces beta=rho_delta alpha rho_delta^-1. Thus

    beta f=alpha f+delta/(1-delta)(nu(alpha f)-nu(f)).

For f=eta+1_[a], the already computed measure difference is-1/6. With
delta=1/5, eta=1/100, f is strictly positive but beta f takes the value
-19/600. Hence beta is not positive. No AF automorphism extending this
particular embedded action exists, even after dropping trace preservation.
This does not rule out changed embeddings or enlarged receivers.

The actual54-state NPT center also receives a different, nonisospectral
dephasing path. Its only nonscalar partial-transpose blocks are the two
explicit3x3 matrices with negative offdiagonal entries scaled by h.
After positive diagonal normalization, positivity is equivalent to
h times the Perron eigenvalue being<=1. Each determinant has a unique
root in(0,1); the smaller root is the full PPT boundary. Algebraic root
isolation and strict rational samples on either side certify the boundary.
All full entropy, reset and pinching contributions are recomputed. This
is a path-specific boundary, not a global constrained optimum.

## Intrinsic Nygaard precision reaches a derived comparison

Consume the canonical restricted PD basis e(q,n), 0<=q<10, q inZ[1/3],
and phi(e)=3^n u(q,n)e(T(q,n)), with u a3-adic unit. For intrinsic basis
b_i(q,n)=3^max(i-n,0)e(q,n),

    phi_i(b_i)=3^max(n-i,0)u(q,n)e(T(q,n)).

At coefficient modulus3^a this has kernel coordinate divisibility
3^max(a-max(n-i,0),0). The code checks360 changed intrinsic inputs.
In the graded quotient N^i/N^(i+1), exactly n<=i survive. Their index map
T(q,n)=(3q-10j,3n+j), j=floor(3q/10), gives a bijection onto n'<3(i+1).
The inverse is j=n' mod3, n=floor(n'/3), q=(q'+10j)/3. Unit coefficients
are explicitly inverted mod3 in324 changed cases. This identifies the
graded quotient with the actual conjugate filtration Fil_conj_i(E/3).

The actual A=F3[x^(1/3^infinity)]/(x10) is quasiregular semiperfect:
its pinned A-flat is perfect Phat and the actual kernel(x10) is regular.
BMS2's theorem labelled theorem_structure_Acrys therefore gives the
canonical phi- and Nygaard-compatible derived de Rham--Witt comparison
E=A_crys(A) ~= LW Omega_A. These are verified source hypotheses on the
actual receiver, supplemented by explicit filtered coordinates. This
is not the ordinary Witt ring W(A), whose torsion obstruction remains,
and not an implemented original-source cochain or full Galois/K_n/solid
map. The old81e1 ambient-zero/divided-Frobenius54e3 example remains a
hostile control against computing from an ambient quotient. The actual
AS3 crystalline marking is still not selected by matching these
coefficient modules. Any semilinear extension must preserve Frobenius
twist; an additive Z3 inverse is not W(F_(3^d))-linear.

## Final watched polarization input

The integral peer independently reconstructs the twenty-cycle ribbon form.
Using cohomology cup matrix minus its inverse, the actual rank4 pullback has
polarization elementary divisors(2,12), with its two elliptic components of
degrees6 and12. The positive Hodge metric has leading minors12,108,864,5184.
This is stronger marked evidence than an abstract CM isogeny type. It still
does not give polynomial Eomega quotient equations or the compilerA marking.
The exact peer artifact and separate verification are pinned in the watched
receipt; its producer credit is not counted twice.
