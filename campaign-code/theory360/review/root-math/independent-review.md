# Independent root analytic and complex support review

This is an advisory receiver-local reconstruction. The prospective questions
and nine primary input digests were frozen before the checks. The reviewer
does not promote atlas entries. Numerical diagnostics below are kept separate
from the mathematical arguments; positive producer tests were not replayed.

## Original clock and both absolute moment endpoints

Write beta=4x^2/3. Positive logarithmic Tonelli gives

    Psi(a)=integral (1-exp(-at)) nu(t) dt,
    nu(t)=(1/(2t)) integral exp(-x-beta*t) dx.

The bounds nu(t)<=1/(2t) near zero and nu(t)<=C*t^(-3/2) for t>=1
prove the Levy measure condition. There is neither killing nor drift. This
reconstructs the inherited probability-clock premise for the exact continuous
law. It does not replace that law with a stable or atomic clock.

Independently decompose the defining logarithm for large a:

    Psi(a)=.5*log(3a/4)+gamma_E+R(a),
    R(a)=.5*integral exp(-x)*log(1+4x^2/(3a)) dx.

The remainder is positive and at most 4/(3a), using integral x^2 exp(-x)=2.
Consequently F_u(a) is asymptotic to a positive constant times a^(-u/2).
Tonelli's negative-moment identity is finite exactly when 0<s<u/2. In
particular the endpoint s=u/2 has a logarithmically divergent integral.

For small a put b=sqrt(3a)/2. The substitution x=by and the positive identity
log(1+y^(-2))=integral_0^1 2t/(y^2+t^2) dt give an integrable total mass pi.
Dominated convergence proves Psi(a)/sqrt(a) -> pi*sqrt(3)/4. Restricting y
to [0,1] gives the stated lower bound, while dropping exp(-by) gives the
upper bound. For any fixed u>0, 1-F_u(a) is therefore comparable to sqrt(a).
Positive fractional-moment Tonelli yields finite E[S_u^p] precisely for
0<p<1/2. At p=1/2 it diverges logarithmically; monotonicity on S_u>1 then
gives divergence for every larger p, including the mean.

F_u(a)->0 at infinity implies S_u>0 almost surely. Thus absolute convergence
of E[S_u^z] is exactly

    -u/2 < Re(z) < 1/2.

Inside every compact substrip, powers of |log S| are dominated by two
slightly wider real moments. This proves holomorphy there. This statement is
about actual absolute moments, and supplies no continuation or Fox-H formula.

## Contour constants and the unbounded-spectrum operator

The actual Mellin integral is absolutely convergent on 0<c<u/2. Fubini gives
C_u(s)=Gamma(s) E[S_u^(-s)], with no claim that this is a finite Gamma quotient.
In the logarithmic coordinate let g(x)=exp(cx-u*Psi(exp(x))). Define
A=a*Psi'(a), B=a*Psi'(a)+a^2*Psi''(a). Direct differentiation under the
positive defining integral gives

    0<=A<=1/2, 0<=B<=1/8,
    g'=(c-u*A)g, g''=((c-u*A)^2-u*B)g.

Thus K=max(c,u/2-c)^2+u/8 bounds ||g''||_1/C_u(c). The explicit asymptotics
also show g and g' vanish at both endpoints. Two integrations by parts give
|C_u(c+i*t)|<=C_u(c)*min(1,K/t^2). Fourier inversion is consequently absolute,
and the omitted tails have bound a^(-c)*K*C_u(c)/(pi*T). Jensen's gamma_E>=0
and the large-a remainder yield

    C_u(c)<=1/c+(4/3)^(u/2)/(u/2-c).

Rounding u/2 upwards is safe because 4/3>1. The receiver's rational bound
and derivative constant are correct, including fractional time. The exact
u=4,c=1,T=64 coefficient before a^(-c)/pi is 25/384.

For the actual closed-form SNC Laplacian, keep its positive lower gap delta
on Q=I-P0 and its fixed normalized-volume Hilbert realization. Then
||L_Q^(-c-it)||<=delta^(-c). There is also a necessary measurability point:
the map t -> L_Q^(-c-it) is operator-norm continuous, despite unbounded L.
Indeed split its spectrum at R. On [delta,R], log(lambda) is bounded and
the multipliers are uniformly continuous in t. On [R,infinity), the
difference is at most 2R^(-c), uniformly in t. Since c>0, let R grow and
then t vary. The range is therefore separable and strongly Bochner measurable.
Combining this with the L1 contour bound proves norm integrability. Spectral
Fubini gives exactly

    F_u(L)=P0+(1/(2pi*i))*integral C_u(s)*L_Q^(-s) ds.

The positive-part norm tail bound is delta^(-c)*K*C_u(c)/(pi*T). The constant
mode remains eigenvalue1 for every positive u. Hilbert trace class on this
compact dimension-three carrier still requires u>3; neither the clock's
infinite mean nor trace divergence changes the invariant probability state.
No differently weighted diffuse algebra map is supplied by this argument.

## Independent physical orbit reconstruction

Let v_h=alpha*e_(h,0)+i*beta*e_(h+g,0)+gamma*e_(h,1). Its ancillary-one
submatrix, indexed by h, is gamma*I_81. Since gamma>0, these actual 81 vectors
are linearly independent. Their span S is invariant under every translation.
This proves rank(E(rho))=81 directly in physical coordinates, before Fourier
coordinates or a numerical rank decision. The two ancillary columns of v_0
are independent when g!=0 and beta*gamma>0, proving Schmidt rank2.

Their Gram matrix is

    <v_h,v_k>=M if k=h,
              -i*alpha*beta if k=h+g,
              +i*alpha*beta if k=h-g,
              0 otherwise,

with M=alpha^2+beta^2+gamma^2. Finite characters diagonalize this actual
circulant matrix, with eigenvalues M, M+sqrt(3)*alpha*beta and
M-sqrt(3)*alpha*beta, each 27 times. Since E(rho)=(n/M)*V*V*, the claimed
positive spectrum n and n*(1+-sqrt(3)*alpha*beta/M) follows. All are at
least n*((alpha-beta)^2+gamma^2)/M>0. Exact independent character-eigenvector
checks were made on all 81 characters for two distinct amplitude/displacement
families, including n=65537 without constructing an ambient identity.

The nonidentity Gram coefficients imply E(rho)*v_0 has nonzero components
along v_(+-g). Their ancillary-one entries show it cannot be proportional to
v_0. Thus [rho,E(rho)]!=0. This is an actual complex, entangled,
noncommuting density, with ambient rank deficiency retained.

One term in the 81 positive conjugates gives rho<=81*E(rho), so its support
is contained in S. Both relative-entropy logarithms are meaningful on the
required supports even at timezero. The weights of the three positive sigma
eigenvalues in the rho expectation are lambda/(3n); they sum to one. Hence
D(rho||sigma)=log(81n)-sum_lambda lambda/(3n)*log(lambda), as proposed.
Fourier sign conventions exchange the two nonreal character classes but do
not alter this spectrum. The literal negative-exponent Fourier frames retain
the original five Hamming blocks; they do not use a scalar refresh generator.

## Finite jump coefficients and initial entropy boundary

For an actual finite C3 coordinate, heat_t(0)=(1+2e^(-3t))/3 and
heat_t(nonzero)=(1-e^(-3t))/3. On C3^4 these probabilities multiply. For
h!=0, heat_t(h)>0 for t>0, is O(t) near zero and at most1. Thus

    kappa_h=integral heat_t(h)*nu(t) dt

is positive and finite by the Levy bounds above. For every u>0, S_u>0
almost surely, so the original clock mixture assigns positive probability
to all 81 translations. Since the v_h are independent, Gamma_u(rho) is
strictly positive on S and zero on its invariant ambient complement. Its
rank is 81 and its support exactly S. Logs and entropy production are finite
on S at every positive time, since this is a finite matrix algebra.

Let P project on v_0 and Q be S minus that line. The initial derivative is
sum_(h!=0) kappa_h*(U_h*rho*U_h^*-rho). Its Q block A is positive definite:
if a vector in Q annihilates the positive quadratic form, it is orthogonal
to all v_h for h!=0, and to v_0 by definition, so it vanishes. Finite-dimensional
analytic perturbation therefore turns on exactly 80 eigenvalues linearly
with positive first derivatives. The other N-81 ambient zero eigenvalues
remain zero. This is the precise interpretation of the primary proof's
reference to its N-1 initial zero eigenvalues.

With K=Tr(A)/(81n)>0, the new eigenvalues contribute K*u*log(u)+O(u) to
tau(rho_u log rho_u). The sigma term is analytic on S (in fact constant
under the translation expectation). Therefore

    D(rho_u||sigma)=D(rho||sigma)+K*u*log(u)+O(u).

The initial right derivative is -infinity, so initial entropy production
is +infinity. A zero extension of the initial support logarithm is not a
finite derivative certificate; the omitted null eigenvalues cause the wall.
Faithful regularization would change the question. The numerical controls
independently reconstruct the four Hamming-shell jump rates from the actual
Krawtchouk polynomials and original Psi quadrature, and follow five small
times; these diagnose, rather than establish, the analytic conclusion.

## Bounds of this review

No substantive flaw was found in the two scoped root constructions. The
Bochner norm-continuity step above should accompany the operator statement,
and exactly 80 eigenvalues turn on inside S; no ambient-faithfulness claim
is admitted. Native receivers check literal rationals, matrices, projectors
and declared guards. Their infinite production and contour realization
fields depend on these written analytic proofs, not on rational arithmetic
alone. No general complex-density theorem, optimal complete entropy constant,
diffuse limit, Fox-H identification or changed standing benchmark output
is reconstructed. Parent obligations remain pending.
