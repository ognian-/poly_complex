# Literal Fermat quantile and phase maps into the actual original receivers

Advisory written mathematics, following the pinned completed 17 actual
parent-source calls and `constructor-choice-freeze-v1.json`. Root alone
adjudicates. This uses the necessary actual Fermat local chart and original
weighted angular/deck construction as inputs. It adds concrete law/state
maps with explicit loss; neither a heat conjugacy nor an original cubical
poly/EML cochain map follows. Automatic promotions remain zero.

## Original local Fermat chart, measures and endpoint marks

Retain Q=[-1/8,1/8)^6, coordinates z_j=u_j+i v_j, volumeV=1/4096, and
Phi_0(z)=(z1,z2,z3,w), w=(1-sum z_j^3)^(1/3), w(0)=1.
The actual chart is an embedding on this Q and has original full Hermitian
metric H_Q and real-volume density

    J=det H_Q=1+sum |z_j|^4/|w|^4,  1<=J<=U_J=964/961.

Uniform mu_Q is dz/V; nu_Q has density J/E_mu J. These are local priors,
not normalized whole-affine volume. Conditional expectations below are
regular versions on standard Borel spaces, with null fibres harmlessly
marked. Their formulas act on ALL bounded Borel tests.

For any u>0 the original Gamma–GEM law lambda_u has a strictly positive
continuous density f_u on(0,infinity), no atom0 and total mass1. Its CDF F_u
is continuous strictly increasing from0 to1. Define the literal map

    U(z)=4 Re z1+1/2,
    Pi_u(Phi_0(z))=F_u^(-1)(U(z))      for 0<U<1.

At U=0 and at any chart-completion U=1, mark Pi=0; these fibres have mu_Q
and nu_Q mass0. No infinity is introduced as a finite state. The inverse
CDF is continuous on(0,1), so the marked map is Borel and
(Pi_u)_*mu_Q=lambda_u EXACTLY, by the probability integral transform. The
law remains retained input to this chosen map: the geometry does not
intrinsically derive Gamma–GEM.

The actual pushed geometric-volume likelihood is

    d(Pi_*nu_Q)/d lambda_u(x)
       =E_mu[J | U=F_u(x)]/E_mu J.

Thus it lies in[1/U_J,U_J]. The conditional-J numerator is explicitly the
normalized FIVE-coordinate cube integral at
u1=(F_u(x)-1/2)/4; no growing GEM dimension occurs in that observer. For
any common nonnegative Borel k with0<E_mu k<infinity, the normalized
selected priors obey

    d(Pi_*nu_{Q,k})/d(Pi_*mu_{Q,k})
       =E_{mu_{Q,k}}[J|Pi]/E_{mu_{Q,k}}J in[1/U_J,U_J].

The same fixed kernel and normalization are essential. If k=w_a(Pi),
the reference pushed selected law is precisely the retained Gamma-selected
lambda_{u,a}; if k is the Gaussian wedge kernel, it is its pushed actual
cube observation law, not automatically a Gamma-selected law. Noncommon
kernels have no such cancellation.

The inverse-CDF map preserves only one measured coordinate. Where U is
interior its real derivative is

    d Pi/du1=4/f_u(Pi),  d Pi/d(all other five coordinates)=0.

Its rank1 Jacobian is a coarea/submersion operand. It does NOT have a
six-dimensional determinant or a full-tensor inverse. Fresh full-tensor
source pushforward requires a diffeomorphism and therefore cannot be cast
here. The five lost fibre coordinates, chart/cubic sheet, chosen law and
selection must remain in the compiler's retained data if later dispatch
needs them. No period, cellular cup or full geometric heat is reconstructed.

Effective quantile brackets follow from the actual density/CDF certificates.
For computable0<q<1 and tolerance eps>0, positivity implies existence of
rational0<a<b with b-a<eps and F(a)<q<F(b). Enumerate such rational pairs
and refine both outward CDF certificates in dovetailing order until those
strict inequalities certify. This avoids treating a potentially equal
rational midpoint comparison as decidable. Some pair succeeds, so the
unbounded mathematical algorithm terminates. A bounded operational run
returns its ACTUAL bracket and CDF inequalities, or honest unresolved width.
The all-u GEM/CDF proof supplies the general semantics; the new signed-cut
implementation supplies practical one-dimensional finite runs. Neither a
finite bracket nor deterministic arithmetic manufactures random semantics.

## Square phase density and the actual weighted/deck state

For one uniform square[-a,a)^2, choose Arg in[-pi,pi), Arg(0)=0. Along
angle phi the radius is0<=rho<a/max(|cos phi|,|sin phi|). Integrating
rho d rho and dividing by4a^2 gives angular Lebesgue density
1/[8 max(cos^2 phi,sin^2 phi)]. Relative to normalized Haar d phi/(2pi),

    p_square(phi)=pi/[4 max(cos^2 phi,sin^2 phi)].

It integrates to1 by this exact polar change of variables, and lies in
[pi/4,pi/2]. At axis/origin seams the Borel marks change no state. The three
independent square coordinates have density
p(theta)=product_j p_square(2pi theta_j) relative to Haar on T^3, so

    (pi/4)^3 <=p<= (pi/2)^3 <(11/7)^3.

The original RECEIVER is K=T^3 x C3, not Haar with a scalar reset. Its
metric volume is mu_r(theta), normalized by Z_r=integral mu_r dtheta, with

    1<=mu_r<=D_r=1+C_r^2/2,
    C_r^2=3r^2/(1-3r)^2,   0<r<1/3.

The normalized branch reference is mu_r dtheta/(3 Z_r), and the actual
von Neumann algebra is M=L-infinity(K) crossed C3^4. Its canonical faithful
trace is tau(sum_s f_s lambda_s)=integral_K f_0 d tau_K. The original joint
heat fixes the full 81-dimensional displacement algebra C[C3^4], and its
fixed expectation is

    E(sum_s f_s lambda_s)=sum_s (integral_K f_s d tau_K)lambda_s.

Every displacement coefficient is retained. Primitivity is not asserted.

The literal original Phi_0 cube is ANCHORED to branchk=0. Push its three
phases to(theta,k=0), and extend its classical state to M through the normal
canonical coefficient-zero expectation C0:M->L-infinity(K). The pushed
geometric-volume state has actual positive density against tau

    h_anch(theta,k)=3*1_{k=0}*Z_r*p(theta)/mu_r(theta)
                         *E_mu[J|Arg=zangle]/E_mu J.

It is normalized, bounded and defines omega(X)=tau(h_anch X). It need not
be invariant under deck translations or central in M; positivity follows
from positive trace density, not centrality. The bound is

    omega<=M_anch tau,
    M_anch=3 U_J D_r (11/7)^3.

For the uniform cube omit U_J. If the producer explicitly adds an independent
uniform branchk, equivalently chooses equal priors on the three actual
local sheets Phi_k=(z1,z2,z3,zeta^k w), the factor3 disappears. This changed
producer is a useful alternate, and is NOT silently substituted for the
original anchored prior.

For every s!=0, tau(h lambda_s)=0, while tau(h)=1. Consequently

    omega composed E=tau,   omega<=M_anch(omega composed E).

This proves the previously missing order operand on the ACTUAL original
weighted graph/crossed receiver. It does not replace E by a scalar algebra:
E still has81 coefficients; the particular produced state evaluates the
nonzero displacement coefficients to zero.

Let N be any von Neumann ancillary algebra with any separately supplied
normal state eta. Tensoring positive functionals gives

    omega tensor eta <=M_anch(tau tensor eta),
    (omega tensor eta) composed(E tensor id)=tau tensor eta.

This applies to arbitrary normal eta without a tracial-density assumption.
It does not claim every entangled normal state has this uniform order; a
separate supplied order inequality is required for that larger class.
The existing order-bounded normal ancillary clock approximation theorem
therefore applies with this concrete M: for actual clock-law TV discrepancy
at most e in[0,1], its entropy error is bounded by

    e log M + h_2(e),

and initial relative entropy is at most log M. Normal/non-normal, finite
initial entropy, optimal rate and native full test class remain distinct.
Original clock subordination uses its unchanged independent time law.

## An explicit reference-preserving normal UCP map, with its changed input

The map

    T_avg(X)(z)=(1/3)sum_k C0(X)(Arg z1,Arg z2,Arg z3,k)

is normal UCP: canonical C0, finite branch averaging and the Borel pullback
are normal positive unital maps; phase absolute continuity ensures normality
on equivalence classes. Its input reference must be stated. Define the
ACTUAL normalized tilted cube state

    d sigma_Q/d mu_Q(z)=mu_r(Arg z)/(Z_r*p(Arg z)).

The polar identity proves total mass1 and T_avg,* sigma_Q=tau exactly.
Thus this concrete T_avg is reference-preserving between these declared
states and extends with id_N to any normal ancillary algebra. The tilt is
bounded above and below by the displayed p,mu,Z bounds. Original cube
uniform/volume states are controlled perturbations, not this new reference.
For the anchored map T_0(X)=C0(X)(Arg z,0), no cube reference can push to
uniformbranch tau; its anchored order proof above is the correct receiver.
Neither T_avg nor T_0 intertwines geometric heat by construction. A genuine
original cubical-poly/RDIC generator, metric-domain or cochain adapter remains
an independent registered producer. A concrete normal-state/reference map
is narrower than those broader parent completion tests.

## Selection and the actual Gaussian event

For a common Borel selection k, pushed phase likelihoods compare by the
conditional-J formula above. Relative to UNSELECTED tau, a state with
0<l<=k<=h has order bound multiplied by h/l. The existing Fermat Gaussian
wedge k=1/4+arcsin rho/(2pi) has |rho|<1/7. The elementary estimate
arcsin(1/7)<=1/sqrt(48)<1/6, pi>3 gives

    2/9<k<5/18,   h/l=5/4.

This gives a finite rational anchored selected bound5M_anch/4 with no
uncertified event normalizer in the ORDER estimate. The selected state's
actual normalizer remains A_Q=integral k d mu_Q (or volume-weighted variant),
with the explicit bracket[2/9,5/18], and its full normalized functional is
retained. Common-selection comparison and fixed-heat order use different
reference measures and are not conflated.

There is a second useful selected order path that does not assume a
pointwise positive weight floor. Use the actual independent Gamma(a=1)
selection weight w(Pi)=1-exp(-Pi) on the SAME cube prior and original
quantile map. Its unweighted cube mass is exactly

    A=E_Q w(Pi)=1-exp(-u Psi(1))>0.

For the original volume-weighted, anchored producer the actual normal
density is

    h_Gamma=3*1_k0*Z*p/mu * E_Q[J w(Pi)|phase]/E_Q[J w(Pi)].

Since1<=J<=U, 0<=w<=1 and E_Q[Jw]>=A, its numerator is at mostU.
Consequently omega_Gamma<=M_anch/A*tau and omega_Gamma E=tau, retaining
all81 fixed coefficients. This tensors with any separately supplied
normal ancillary state. The saved Psi/normalizer certificate gives a
strict positive rational lower bound forA and hence an actual finite
rational upper bound for the order constant. This mass argument is
distinct from the h/l pointwise-weight argument: w has no positive
pointwise floor and A must never be supplied as such a floor.

This is the actual selected normal state obtained from a declared common
cube/Gamma-event kernel. Its clock marginal under volume weighting retains
the conditional-J tilt; the unweighted marginal is the unchanged selected
clock law. Clock time and angular state remain correlated on one cube,
so this selection result still supplies no independent heat-time producer
or semigroup conjugacy.

## Independence and cosine hostile controls

Using the SAME cube draw for Pi and phases is correlated: apart from null
axes, U>1/2 iff Re z1>0 iff cos Arg z1>0. Thus their joint event mass is1/2,
whereas the independent product mass is1/4. An independent product copy of
Q (or independently supplied random primitive) is mandatory before treating
Pi as an independent heat time for the phase state. The finite exact receipt
checks1/2!=1/4; deterministic arithmetic has no stochastic authority by itself.

For the one-square scalar cosine coordinate x=cos phi, the pushed Lebesgue
density on(-1,1) is

    1/[4 max(x^2,1-x^2) sqrt(1-x^2)].

Its ratio to the normalized arcsine law is pi/[4 max(x^2,1-x^2)]. The two
inverse angle branches and endpoints are retained. This provides a genuine
pushed cosine probability observer, not autonomous scalar geometric heat.
The exact fullmetric nonlumpability proof below shows why the original
weighted angular heat cannot be reconstructed from that scalar coordinate.
Global EML operation closure, inverse-chart seam histories and original
poly response maps therefore remain pending beyond this state/law adapter.
