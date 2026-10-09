# Actual three-branch deck crossed product and geometric seam domains

This root derivation follows the frozen actual-deck-crossed-carrier question
and its current-backend retrieval. It consumes the actual full logarithmic
metric of Theory359 and the finite deck Gamma/support construction of
Theory360. Neither result is replayed as new mathematics. Source proximity
does not establish the algebra, state, or domain map below.

## Literal carrier and normalized state

Fix rational epsilon>0 with 3 epsilon^3<1, omega=exp(2 pi i/3), and eta^3=-1.
Use all three actual branches, with theta in (R/Z)^3 and k in Z/3:

    zi = epsilon exp(2 pi i theta_i), i=1,2,3;
    h = 1 + sum zi^3;
    z4 = omega^k eta h^(1/3).

The cube root is the principal branch on Re h>0. These maps embed the
disjoint compact union K=T^3 x C3 in the original affine X. The identity
sum zi^3=-1 is literal. G=C3^4 acts by theta_i -> theta_i+g_i/3 and
k -> k+g4. It acts freely; the fourth coordinate requires all three branches.

The inherited full pullback logarithmic metric G_log=(2 pi)^2 H has
H=I+u u^T+v v^T, where u+i v=(z1^3,z2^3,z3^3)/h. It is independent of k
and invariant under the first three shifts. Put mu=sqrt(det H) and
Z=integral_T3 mu dtheta. The actual normalized probability measure is

    d tau_K(theta,k) = mu(theta) dtheta/(3 Z).

G preserves this measure. No flat-measure substitution or Hilbert-unitary
identification establishes this state: it is the same full metric density.

## Actual matrix units and trace

Take the retained Borel fundamental domain F=[0,1/3)^3 x {0}. Its81 distinct
translates partition K, up to null faces. Each has measure1/81; let nu be
the normalized restriction to F, of density27 mu/Z in its three coordinates.
Use alpha_s f(x)=f(s^{-1}x), and lambda_s f lambda_s^*=alpha_s(f).
The finite von Neumann crossed product

    M=L-infinity(K,tau_K) crossed_alpha G

has elements sum_s f_s lambda_s. Its canonical normalized faithful trace is
tau_M(sum_s f_s lambda_s)=integral_K f_0 d tau_K. Measure invariance proves
the trace identity on Fourier polynomials, which are all the elements here
as a finite Fourier sum; positivity and faithfulness also follow from the
regular representation and its diagonal trace.

Write p_g=1_(gF). Actual operators

    e_g,h = p_g lambda_(g-h) p_h = p_g lambda_(g-h)

satisfy e_g,h e_j,l=delta_h,j e_g,l, e_g,h^*=e_h,g,
sum_g e_g,g=1, and tau_M(e_g,g)=1/81. In particular they define an actual
unital trace-preserving map iota:M81(C)->M. This is not a matrix-unit label
without a producer. Evaluating functions at g y for y in F gives

    M = M81(L-infinity(F,nu)),
    f -> diag(f(g y)), lambda_s -> the regular permutation P_s,
    tau_M(A) = integral_F Tr(A(y))/81 d nu(y).

These formulas also show surjectivity: the e_g,h times arbitrary central
functions supply every measurable matrix entry. The centre is diffuse;
M is not asserted to be a factor. Changing the Borel selector changes the
matrix presentation and retains that choice.

## Finite Gamma, actual fixed algebra, and ancillas

L_deck=sum_(j=1)^4 (2 Id-Ad(lambda_ej)-Ad(lambda_ej)^*) is bounded,
selfadjoint in L2(tau_M), and its heat semigroup is a convex combination of
actual conjugations. Its fixed algebra is the commutant of these lambdas.
Since G is abelian with multiplicity-one regular characters, fibrewise it
is the81-dimensional diagonal character algebra, equivalently C[G].
Thus Fix(L_deck)=L-infinity(F) tensor C[G], not C1. Its expectation is
E=81^(-1) sum_g Ad(lambda_g). The original Psi clock applied to this
bounded generator acts fibrewise on eigenvalues0,3,6,9,12 and agrees
exactly with the finite construction under iota.

Tensor iota with Id_Mn for each finite n>=2, using tau_M tensor Tr/n.
It remains unital, trace preserving and intertwines E, heat and Gamma.
The exact complex rank-one density of Theory360 therefore becomes a
literal density in a diffuse normalized von Neumann algebra on K. Its
expectation support, finite relative entropy, noncommutation, rank81
fibre support and positive-time deck support conclusions transfer through
this *-map. Scalar rank/dimension language refers to the finite fibres,
not to the dimension of the diffuse Hilbert space. The initial deck entropy
production remains infinite and positive-time deck production finite on
that finite support. No universal constant or geometric production follows.

The fresh 2609.21368 channel theorem assumes Fix(Psi)=C1. This condition
fails here. Its shared-ancilla/faithful-state mechanism is a research lead
for a relative-to-E reconstruction, not an imported complete entropy bound.

## Geometric heat on the crossed product

The actual geometric Laplacian L_geo acts separately on the three
branches, with form

    E_geo(f)=(2 pi)^(-2) integral_K <H^(-1)grad f,grad f> d tau_K.

Its scalar form domain is H1 on each branch. Its scalar kernel has three
branch constants. On Fourier coefficients define

    T_geo,t(sum_s f_s lambda_s)=sum_s T_geo,t(f_s) lambda_s.

This is a normal unital completely positive trace-preserving semigroup.
Here is a receiver-local proof of complete positivity, rather than an
unproved crossed-product extension. In the regular representation on
L2(K) tensor C^G, a=sum_s f_s lambda_s has matrix entries
A_r,c(x)=f_(r-c)(r x). Apply the scalar Markov operator entrywise.
At every amplification it is positive because a Markov kernel integrates
positive matrices. Equivariance of T_geo follows from metric and measure
invariance and yields entries (T_geo f_(r-c))(r x), again in this regular
representation of M. The canonical trace and constant functions are
preserved. Strong continuity and the closed selfadjoint generator follow
coefficientwise, since the group is finite.

Fourier coefficients are orthogonal in L2(tau_M), so the closed form is
sum_s E_geo(f_s), with every f_s in the actual scalar H1 domain. Its
Hilbert kernel has dimension3*81=243, represented by coefficient functions
constant on each of the three branches. Ad(lambda_g) commutes with this
semigroup. Thus L_geo and bounded L_deck strongly commute. The joint
L_geo+q L_deck is a genuine Markov generator for q>=0; its kernel for q>0
is span{lambda_s:s in G}, of dimension81. No scalar fixed algebra is created
by adding these particular generators.

## The seam obstruction is an actual domain statement

On the Borel cube, write f_g(y)=f(g y). The scalar H1 domain consists of
H1 functions on each cube with Sobolev traces matching across each face:
the face y_j=1/3 of label g matches y_j=0 of label g+e_j, j=1,2,3.
There is no fourth angular face connecting disconnected branches.
Necessity follows from restrictions of H1 functions; sufficiency follows
by integration by parts, because matched traces cancel all seam boundary
terms and leave L2 weak derivatives. Smooth positive bounded mu and H
give the same Sobolev domain as the flat local coordinates.

p_g jumps across these faces. Its distributional derivative has a nonzero
surface measure, which is not an L2 function. Hence p_g is not in H1,
and the constant-matrix embedding iota does not preserve the geometric
form domain. More exactly, a constant matrix A belongs to that domain iff
for every displacement s its entries A_g,g-s are independent of the first
three coordinates of g, for each fixed g4. This is a243-dimensional linear
subspace. For diagonal matrices it reduces to the three branch constants.
The particular rank-one density includes a nonconstant cell diagonal,
so it fails this geometric domain. Bounded deck Gamma never repairs it at
finite time: its inverse on the finite spectrum is bounded and is a finite
linear combination of the commuting spectral projections, each preserving
the geometric form domain. A repaired output would imply a repaired input.

There is no continuous global section of this covering on a branch. On
fundamental groups its torus part is multiplication by3 on Z^3; a section
would require an integer right inverse, which cannot exist. A measurable
selector is adequate for the trace map and inadequate for a smooth
trivialization. This retained-choice obstruction is not erased by the
finite matrix-unit identities or by an equal Jacobian determinant.

## Original clock does not commute with addition as an algebraic operation

For a,b>0 and c=3/(4x^2)>0,

    log(1+c(a+b)) < log(1+ca)+log(1+cb).

Positive integration gives Psi(a+b)<Psi(a)+Psi(b). Consequently the clock
of the joint generator must use joint spectral calculus; it is not the
sum of separate clocked generators. The strict inequality applies on any
actual simultaneous mode with two positive eigenvalues. Such modes exist:
a nontrivial angular deck-character subspace on the smooth compact torus
is invariant under L_geo, contains nonzero smooth functions, has no
constant scalar mode, and has a positive eigenbasis. Multiplying a member
by lambda_s retains its nontrivial Ad deck character. No plain Fourier
function is asserted to be an eigenfunction of the nonconstant metric.

This supplies an actual poly-to-diffuse algebra/state/deck-Gamma map and
its exact geometric-domain residual. It does not supply the global affine
metric, a diffuse factor construction, a scalar/relative optimal entropy
constant, a Floer realization, or a standing Hodge target.
