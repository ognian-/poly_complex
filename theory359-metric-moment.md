# Actual local period geometry, full metric and original Gamma clock

Root receiver-local adjudication. The prospective questions are frozen in
`campaign-code/theory359/root-prospective.json`. These constructions live on
an actual compact period torus inside the marked affine carrier. They do not
supply its full global metric, its retained object law, a named RDIC map or a
standing categorical benchmark. Computational, written and formal authority
are recorded separately; automatic promotions remain zero.

Retain X={1+z1^3+z2^3+z3^3+z4^3=0} in (C*)^4. Choose three finite normal
indices I, their increasing order, a positive rational epsilon with
3epsilon^3<1, and a root eta with eta^3=-1. Write

    q_i=epsilon exp(2pi i theta_i), h=1+sum q_i^3,
    z_remaining=eta h^(1/3), Re(h)>0, principal cube root.

This is a smooth embedded actual T3, with the specified branch and coordinate
order. Nonzero q_i and Re(h)>0 keep every coordinate nonzero. These are the
same physical period carriers used by the SNC comparison; a homeomorphism or
phase retraction is not used to invent a metric.

## Full ambient logarithmic metric

Pull back sum |dlog z_i|^2. Since dlog z_remaining=sum w_i dlog q_i,
w_i=q_i^3/h, its full normalized Gram tensor is

    G=(2pi)^2 H, H_ij=delta_ij+Re(w_i conjugate(w_j)),
    H=I+u u^t+v v^t, u=Re(w), v=Im(w).

The native constructor retains every off-diagonal entry and its exact inverse,
not just a Jacobian determinant. On the supplied grid theta_i=k_i/12, q_i^3
and h are rational Gaussian numbers; all entries of H and H^-1 are rational.
Mixed phases give a rank-two perturbation and a nonconstant volume density.
Equal phases give rank one. Neither case is substituted for the other.

Put c=3epsilon^6/(1-3epsilon^3)^2 and M=1+c/2. Uniformly on this entire torus,

    I <= H <= (1+c)I,
    det H=(1+|u|^2)(1+|v|^2)-(u.v)^2,
    1 <= mu=sqrt(det H) <= M.

Indeed |h|>=1-3epsilon^3 and |w|^2<=c. The positive perturbation has rank
at most two; if its eigenvalues are a,b, then a+b<=c and
(1+a)(1+b)<= (1+c/2)^2. This proves the volume bound independently of an
exact sampled determinant. The inverse is uniformly elliptic.

The normalized actual volume state is tau_g(f)=integral f mu/integral mu.
Its closed nonnegative Dirichlet form has domain H1(T3), with

    E_g(f)=(2pi)^(-2) integral <H^-1 grad f,grad f> mu / Z,
    Z=integral mu, L=-(2pi)^(-2)mu^-1 div(mu H^-1 grad).

Smooth coefficients and uniform ellipticity give the self-adjoint Laplace
operator domain H2 on this compact boundary-free carrier. Integration by
parts proves conservation of the state; the form is Markov because truncation
decreases pointwise gradient energy. The zero sector consists of constants.
Z is an actual retained integral, not a falsely computed rational scalar.

For the flat physical torus metric (2pi)^2 I, the eigenvalues are |n|^2 and
the first positive eigenvalue is1. Form and norm comparison and min-max give

    lambda_flat/((1+c)M) <= lambda_g <= M lambda_flat.

For the gap one may also directly use Var_g(f)<=M Var_flat(f)/Z and
E_g(f)>=E_flat(f)/(Z(1+c)). This proves gap>=1/((1+c)M), retaining the
weighted mean and normalized state. Multiplication by sqrt(mu/Z) is a Hilbert
unitary to flat measure, but sends the constant function1 (the zero-mode vector) to sqrt(mu/Z).
It is not a unital trace-preserving algebra map and does not supply the named
RDIC adapter. This is a new retained trace/zero-sector facet.

## Original Gamma clock, trace threshold and Mellin strip

Keep the original clock, rather than change its law:

    Psi(a)=1/2 integral_0^infinity exp(-x) log(1+3a/(4x^2)) dx.

For a>0, an exact factorization under the integral gives

    Psi(a)=1/2 log(3a/4)+EulerGamma+R(a),
    R(a)=1/2 integral exp(-x) log(1+4x^2/(3a)) dx,
    0<R(a)<=4/(3a).

The inequality uses log(1+y)<=y and integral x^2 exp(-x)=2; all integrals
in this decomposition converge. This independently reconstructs the fresh
corpus reader's argument. Thus exp(-u Psi(a)) is comparable to a^(-u/2)
for each fixed positive u and a bounded away from0. Psi(0)=0 is retained as
a separate zero sector. Each integrand is a Bernstein function, and the
integral is finite; subordination of the actual Markov heat semigroup gives
a state-preserving positive semigroup on the diffuse commutative algebra
L-infinity(T3,mu/Z), completely positive at every finite amplification.
No optimal complete entropy constant follows from this construction.

The exact infinity-norm shell in Z3 has24k^2+2 lattice points. On this shell
k<=|n|<=sqrt(3)k. The proved two-sided metric comparison therefore reduces
the Hilbert trace test to sum k^(2-u). Consequently

    exp(-u Psi(L)) is Hilbert trace class iff u>3.

At u=3 it diverges logarithmically. More generally Schatten-p membership,
for finite p>=1, holds iff up>3. The constant mode contributes one. The
normalized probability state exists and is conserved for every u>0; this
is distinct from the Hilbert operator trace. The latter value is not
computed by the constructor.

Spectral Sobolev spaces show that this original-clock operator gains exactly
u derivatives, with two-sided high-frequency bounds. It does not smooth to
every spatial derivative order at a fixed positive time. This does not
preclude analytic dependence on time on appropriate operator spaces and
does not prove bounded analytic action on L-infinity.

For its actual positive probability clock S_u, Tonelli gives

    E[S_u^(-s)]=Gamma(s)^(-1) integral a^(s-1) exp(-u Psi(a)) da.

For real s>0, finiteness holds exactly for0<s<u/2. The near-zero integral is
bounded by integral a^(s-1); the infinity bound is the comparison just proved.
There is no clock atom at0, since its Laplace transform tends to0. This
creates an actual Fox-H/Mellin convergence-strip obligation, without claiming
a Fox-H evaluation or replacing the inner clock by a stable/Gamma atom.

## Retained exact local moment geometry

On the actual small punctured-polydisc chart of X, use the local angle
vartheta_i=2pi theta_i in R/(2pi Z), and write q_i=exp(s_i+i vartheta_i).
The theta symbols in the local moment formulas below denote this angle.
Choose omega_log=sum ds_i wedge dtheta_i and the retained primitive
lambda=sum(s_i-log epsilon)dtheta_i. This intrinsic Kahler structure on the
same actual chart differs from the ambient logarithmic tensor above. The
radius torus L is exact for this primitive: lambda|L=0. The chart retracts
to L, so pi2(U,L)=0. Stokes gives area zero to any disk with boundary L;
positivity excludes nonconstant compatible holomorphic disks. The product
tangent framing and constant phase of dlog q1 wedge dlog q2 wedge dlog q3
retain a spin choice and grading.

For the local T3 action qprime_i=exp(i alpha_i)q_i, use i_X omega=dmu and
mu_i=-(s_i-log epsilon). In T*T3 times U^- times U, the graph p=mu has
dimension9 in symplectic dimension18. Pulling back the product primitive
gives sum(p_i+s_i-log epsilon)dalpha_i=0. This proves an actual exact
Lagrangian action correspondence, including sign and retained primitive.
It does not extend this rotation action to the entire affine hypersurface.

A sufficiently small Hamiltonian graph d(sum cos theta_i) in the retained
cotangent neighborhood has eight transverse critical points. Each circle
has two oppositely oriented descending arcs, whose integral boundary signs
cancel. The product Morse differential is zero, with ranks1,3,3,1.
This finite sign computation and no-disk proof do not themselves identify
a Floer complex, supply a closed cyclic correspondence element, or construct
the named global categorical response. Fresh source review explicitly retains
the latter obligations and the continuation/higher-homotopy/support data.

## Validation and continuing questions

`apoly/theory359_metric.py` supplies literal full-tensor, local-moment and
original-Gamma-trace ports. Six meaningful tests check the inverse, nonconstant
metric, radius/coordinate family, rejected scalar/branch/type casts, retained
Morse signs and the exact time boundary. Computational receipts contain new
inputs. `EnvLean/Theory359.lean` checks reusable saturation, positive
superposition and retained diagonal-kernel lemmas; it formalizes neither the
geometric analytic proof nor the native topological maps.

The original full affine metric/retained law/domain/trace, actual marked
global response, complete entropy, infinite non-Hilbert Campanato bridge,
Ricci convergence and Fox-H inversion remain open. These are substantive
same-carrier inputs for their next tests, rather than aliases for those
larger receivers.
