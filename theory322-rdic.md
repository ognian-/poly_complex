# Theory322 — an actual singular nonharmonic spectrum and unequal-length response

Baseline `389daa08aa5c30bf68e25a483e85b8fb6d722684`. The paired blind
packet `theory322-blind-analysis.md` was frozen before conditioning. This
is a receiver-local written proof, with exact finite companions, not a
formal verification or a benchmark discharge. Automatic promotions = 0.

Two receivers are deliberately distinguished. Sections 1–5 concern a
reducing nonharmonic pair of the **maximal right-cut** power-weight complex.
Sections 6–7 concern a harmonic interface with unequal interval lengths.
Neither computes every two-sided singular extension allowed in Theory321.
The coefficient fibre remains the finite Hilbert space `F=pM_n(C)` in its
fixed standard norm. Its complex dimension `m=rank(p)*n`, normalized
coefficient trace `rank(p)/n`, and the infinite spatial spectrum are different
quantities. All scalar multiplicities below multiply by m upon tensoring.

## 1. A literal reducing pair, with the vertical differential retained

Use the inherited real matrices J and S and projections P0,P1. Write
`Q0=I-P0` and `M=J*J`. Direct multiplication gives

    M=[[7,1,-1],[1,11,-11],[-1,-11,11]],
    M P0=0,  M^2-29M+152Q0=0,  S J=0.

The two nonzero eigenvalues are
`s_±=(29±sqrt(233))/2`, both positive and distinct. For either branch s,
let t be the other root and define the orthogonal rank-one projections

    E_s=(M-t Q0)/(s-t),       G_s=J E_s J*/s.

They satisfy `J E_s=G_s J`, `S G_s=0`; their ranges lie in Q0 and im J.
The exact checker verifies all these identities over Q(sqrt(233)).

On `I=(0,ell)`, `ell>0`, choose exactly the power weight `w=c*x`, `c>0`,
and the maximal cut domain: there is no interface identification with a
left interval and no imposed outer primal trace. The projections E_s,G_s
commute with the connections `partial_x+Q0/x`, `partial_x` and preserve
their maximal domains; they also reduce the vertical arrows and adjoints.
Thus this is an actual reducing subcomplex, not a quotient or the isolated
covariant derivative falsely declared to reduce the full differential.

Choose unit vectors e,f with `J e=sqrt(s) f`, and set `beta=c*sqrt(s)>0`.
In these unitary scalar coordinates the total complex is

    H0=L2(I), H1=L2(I) direct-sum L2(I), H2=L2(I),
    D0 u=(beta*x*u, L u),       L u=u'+u/x,
    D1(a,b)=-a'+beta*x*b.

The sign is Theory321's `(-1)^q`; `D1 D0=0` because
`(beta*x*u)'=beta*x*L u`. The scalar pair is nonharmonic vertically:
`J e` is nonzero. There are two such pairs in the Q0/im J summand.

## 2. Actual first-order domains, not guessed boundary conditions

For the maximal L domain, the equation `L u=f` has exactly the L2 solution

    u(x)=x^-1 integral_0^x t*f(t) dt.                 (1)

A nonzero homogeneous term `C/x` is not L2. Integration by parts applied
to `F(x)=integral_0^x t*f(t)dt` proves
`||F/x^2||_2 <= (2/3)||f||_2`: the lower boundary term vanishes since
`|F(x)|^2/x^3 <= ||f||_(0,x)^2/3`, and the remaining cross term is bounded
by Cauchy–Schwarz. Thus u/x and u' are L2 and u(0)=0. Conversely Hardy's
inequality `||u/x||_2 <= 2||u'||_2` for H1 functions vanishing at zero
(proved by the same integration-by-parts argument) shows

    Dom L={u in H1(I):u(0)=0}.

The formal adjoint is `M1 v=-v'+v/x`. Free primal outer trace forces
`v(ell)=0`; at zero the Green pairing vanishes. More explicitly every
maximal formal-adjoint section with this outer condition is

    v(x)=x integral_x^ell g(t)/t dt,     M1 v=g.

The dual Hardy bound `||integral_x^ell g(t)/t dt||_2 <= 2||g||_2`
gives v in H1 with v(0)=v(ell)=0. Conversely every such v lies in the
formal-adjoint domain. Therefore

    Dom L*=H1_0(I),      L*=M1,
    Dom D0=Dom L,
    Dom D1={a in H1(I), b in L2(I)},
    D0*(a,b)=beta*x*a+M1 b,  Dom D0*={a in L2,b in H1_0},
    D1* z=(z',beta*x*z),     Dom D1*=H1_0.

The ordinary trace at zero of b or z is zero; no nonexistent singular
residue or `lim(v/x)` condition has been added. Bounded vertical terms
cannot cancel a distributional derivative failure in these adjoint tests.

On the total Hilbert space define the actual Dirac operator

    H(u,(a,b),z)=(beta*x*a+M1 b,
                  (beta*x*u+z', L u+beta*x*z),
                  -a'+beta*x*b),
    Dom H={u in H1,u(0)=0; a in H1; b,z in H1_0}.    (2)

At beta=0 this is the orthogonal sum of the closed-operator Dirac block
for L and that for the ordinary free-endpoint derivative on a. Testing
coordinates in the Hilbert-adjoint definition proves each block
selfadjoint, as in Theory321. The beta*x terms form a bounded symmetric
multiplication operator. Selfadjointness on the same domain follows
directly by writing `H-it=(I+V(H_0-it)^-1)(H_0-it)` for sufficiently large
real |t|: the first factor has a convergent Neumann inverse, and the
symmetric operator has both nonreal ranges onto. Its graph norm is
equivalent to the displayed H1 product norm by the Hardy bounds and
boundedness of V. Compact H1-to-L2 embedding on the finite interval proves
compact resolvent. This supplies actual selfadjoint domains for the full
selected nonharmonic pair, including its vertical coupling.

## 3. The two scalar squares and the retained middle class

Let `kappa=beta^2=s*c^2`. Direct composition gives

    T_s=D0*D0=L*L+kappa*x^2,
    Dom T_s={u in Dom L: L u in H1_0},
    T_s u=-u''+2*u/x^2+kappa*x^2*u;                 (3)
    T_o=D1 D1*=-z''+kappa*x^2*z,
    Dom T_o=H2(I) intersect H1_0(I).                (4)

The singular endpoint condition is the factor domain in (3), not a
freely chosen Robin condition there. At the regular endpoint it reads
`u'(ell)+u(ell)/ell=0`. Equation (4) is ordinary Dirichlet at both ends.
The middle square has the formal expression

    [[-partial_x^2+kappa*x^2, 2*beta],
     [2*beta, -partial_x^2+kappa*x^2]],

which in particular exhibits why discarding the vertical differential
would lose the actual coupling. No diagonalization that silently changes
the middle domain is used.

L has a bounded inverse onto L2 by (1), so D0 is injective with closed
range. D1 is onto with bounded right inverse
`f -> (-integral_0^x f(t)dt,0)`. If D1(a,b)=0, then

    a(x)=a(0)+beta integral_0^x t*b(t)dt.

Such a pair is in im D0 exactly when a(0)=0: in that case use (1) with
f=b; the converse follows from u(0)=0. Hence reduced and unreduced
cohomology agree and have scalar dimensions `(0,1,0)`. The harmonic
representative of the nonzero class can be specified without guessing a
special function:

    h=(1,0)-D0 T_s^-1(beta*x).                     (5)

It is in ker D1 intersect ker D0*, with first trace h_a(0)=1. Consequently
the kernel of H has dimension one, entirely in total degree one.

The orthogonal decomposition
`H1=im D0 direct-sum span(h) direct-sum im D1*` is complete: the ranges
are closed and the quotient just computed is one-dimensional. If
`T_s u=lambda*u`, `lambda>0`, its partners `D0u/sqrt(lambda)` produce
Dirac eigenvectors at `±sqrt(lambda)`. The same construction using
`T_o z=lambda*z` and `D1*z/sqrt(lambda)` supplies the other partners.
Completeness of the scalar compact-resolvent eigenbases and this
orthogonal decomposition give the **entire spectrum of this pair**:

    spec H={0} union ±sqrt(spec T_s) union ±sqrt(spec T_o).             (6)

Each scalar-square eigenvalue is simple. If the two square spectra
coincide at a value, multiplicities add; disjointness is not asserted.
Tensoring with F multiplies these dimensions by m, not by rank(p)/n.

## 4. Exact entire secular functions for the nonharmonic pair

No floating-point eigenvalue search or unverified special-function
identity is needed. For complex lambda define

    y(x,lambda)=x^2 sum_(j>=0) A_j(lambda) x^(2j),
    z(x,lambda)=x   sum_(j>=0) B_j(lambda) x^(2j),
    A_0=B_0=1, A_-1=B_-1=0,
    A_j=(kappa*A_(j-2)-lambda*A_(j-1))/(2j(2j+3)),
    B_j=(kappa*B_(j-2)-lambda*B_(j-1))/(2j(2j+1)), j>=1.             (7)

Here negative-index terms are zero. The first coefficients are
`A_1=-lambda/10`, `A_2=kappa/28+lambda^2/280`,
`B_1=-lambda/6`, `B_2=kappa/20+lambda^2/120`.
On compact lambda sets the recurrences bound coefficients by `C^j/j!`
for sufficiently large C: after division by the denominator the two
inductive ratios are bounded by `kappa/(4C^2)+|lambda|/(4C)`.
Thus the series and their derivatives converge locally uniformly;
they solve (3),(4) as direct coefficient substitution shows.

The second independent singular solution obtained by reduction of order,
`y(x) integral^x y(t)^-2 dt`, has leading term proportional to x^-1,
whereas y starts with x^2. It is not L2. Hence y spans precisely the
locally L2 singular solutions; the regular z spans the solutions with
z(0)=0. The normalized entire secular functions are therefore

    Delta_s(lambda)=sum_(j>=0)(2j+3) A_j(lambda) ell^(2j),
    Delta_o(lambda)=sum_(j>=0) B_j(lambda) ell^(2j).                 (8)

Their zeros are exactly spec T_s and spec T_o respectively. Every zero
is real and positive, because a zero supplies an actual nonzero eigenvector
of the positive selfadjoint factor operator. They are simple: differentiating
the ODE in lambda gives the Wronskian identity
`(y*dot(y)'-y'*dot(y))'=-y^2`. At a singular eigenvalue,

    y(ell)*ell*Delta_s'(lambda)=-integral_0^ell y(x)^2 dx !=0.

At a regular eigenvalue the corresponding identity gives
`z'(ell)*ell*Delta_o'(lambda)=integral_0^ell z(x)^2 dx !=0`.
The endpoint factors cannot vanish, by uniqueness for the regular-end
ODE. These identities prove simple zeros, not just finite sampled roots.

The executable receiver checks a bounded initial segment of (7), as
polynomials in lambda over Q(sqrt(233)), and emits truncated companions
to (8). **Zeros of a truncated polynomial are not certified eigenvalues.**
The all-series and complete-spectrum authority is the written argument.

## 5. Exact singular calibration and strict eigenvalue response

At kappa=0, `L L*=-partial_x^2` on `H2 intersect H1_0`. Indeed for
v in H1_0 the product is `L M1 v=-v''` distributionally; its factor
domain is equivalent to this H2 Dirichlet domain by the same Hardy
argument. Both L and L* have zero kernel. For `k=n*pi/ell`, `n>=1`,

    v_n=sin(k*x),
    u_n=M1 v_n/k=-cos(k*x)+sin(k*x)/(k*x)

are its paired eigenfunctions; u_n is O(x^2) at zero and satisfies the
actual Robin condition at ell. The positive square spectrum is exactly
`{(n*pi/ell)^2:n>=1}`, and the isolated singular-connection Dirac has
spectrum `±n*pi/ell` with no zero. This is a calibration of L, not a
claim that L alone reduces the vertically coupled complex.

For the actual kappa>0 operators, their n-th eigenvalues obey the strict
two-sided bounds

    (n*pi/ell)^2 < lambda_n(T_s), lambda_n(T_o)
                 < (n*pi/ell)^2+kappa*ell^2.                       (9)

Use the min–max principle on the unchanged closed form domains. Multiplication
by x^2 is strictly between 0 and ell^2 on every nonzero L2 vector; on
each finite-dimensional eigenvector span its Rayleigh quotient has a
strict positive minimum and a strict upper maximum. Applying these
observations to the perturbed lower-n span and the unperturbed lower-n
span gives the strict inequalities. Thus the nonzero gap of this actual
pair is strictly greater than pi/ell; its zero middle class remains.
Changing c genuinely changes the square spectra monotonically. This is
not the weight-independent harmonic spectrum of Theory321.

## 6. Unequal-length harmonic transmission in the fixed metric

Independently choose `ell_-,ell_+,rho>0` and one inherited harmonic
vertical channel q=0 or 1. On the two intervals define A u=u' with
piecewise H1 domain and `u_+(0)=rho*u_-(0)`, free outer traces. Green's
formula gives A*=-partial_x with outer values zero and
`v_-(0)=rho*v_+(0)`. This is the same signed annihilator as Theory321;
the matching is not made isometric by altering the metric.

The Dirac block `[[0,(-1)^q A*],[(-1)^q A,0]]` is selfadjoint with
compact resolvent, one-dimensional kernel, and nonzero eigenvalues
±k where k>0 satisfies

    F(k)=sin(k ell_-)cos(k ell_+)
         +rho^2 cos(k ell_-)sin(k ell_+)=0.                        (10)

This follows from the actual A*A domain: outer Neumann values,
`u_+=rho*u_-`, and `u_-'=rho*u_+'`. Its cosine amplitudes obey
`B cos(k ell_+)=rho A cos(k ell_-)` and
`A sin(k ell_-)+rho B sin(k ell_+)=0`. Their determinant is (10).
No division by either sine or cosine is used, so simultaneous zeros
are retained. Initial-value uniqueness and the positive transmission
factor give a one-dimensional eigenspace. For simplicity of the roots,
take left initial amplitude one and propagate with

    u_+(x)=rho*cos(k ell_-)*cos(kx)
              -(sin(k ell_-)/rho)*sin(kx).

Then `u_+'(ell_+)=-(k/rho)F(k)`. The k-differentiated Wronskian has
derivative `-2k*u^2`; it is unchanged across the interface because the
value and derivative transmission factors are reciprocal. At a positive
root, integration gives
`u_+(ell_+)*F'(k)=2rho*integral |u|^2`, which is nonzero. Thus every
positive zero of F is simple. The eigenbasis is complete by compact
resolvent, not by a finite trigonometric probe.

For rational lengths write `ell_-=m*delta`, `ell_+=n*delta` with coprime
positive integers m,n. At `z=exp(i*k*delta)` the exact Laurent identity is

    4i z^(m+n) F(k)
      =(1+rho^2)z^(2(m+n))+(1-rho^2)z^(2m)
       +(rho^2-1)z^(2n)-(1+rho^2).                                (11)

The checker verifies this polynomial identity. It does not equate all
complex polynomial roots with real spectral frequencies: the spectral
substitution requires |z|=1 and k real, and k=0 is treated as the kernel.
Its finite bound m+n<=64 is an implementation guard, not an analytic
restriction of (10).

## 7. A complete unequal-length family with nonconstant sharp gap

For `ell_-=ell`, `ell_+=2ell`, put t=k*ell. Then

    F(k)=sin(t)*[(1+rho^2)cos(2t)+rho^2].                          (12)

Let `theta=(1/2) arccos(-rho^2/(1+rho^2))`, so
`pi/4<theta<pi/2`. The complete positive frequency set is

    {n*pi/ell:n>=1}
       union {(n*pi+theta)/ell:n>=0}
       union {(n*pi-theta)/ell:n>=1}.                             (13)

Each is simple. The sharp Dirac gap is theta/ell, and

    d theta/d rho = rho/((1+rho^2)*sqrt(1+2rho^2)) >0.             (14)

At rho=1 this recovers pi/(3ell), the free interval of length 3ell;
as rho tends to zero or infinity the gap tends respectively to
pi/(4ell) or pi/(2ell). In contrast equal lengths give the old constant
pi/(2ell) gap. Equations (12)–(14) are an explicit response and hostile
separator for extrapolating the equal-length spectrum.

## 8. Authority, hostiles, and non-claims

`apoly/theory322_rdic.py` accepts literal typed packets, rational nonzero
orthogonal coefficient projections, and precisely the two receivers above.
It verifies the inherited arrows, quadratic-field reducing projections,
power-one guard, finite recurrence identities, and trigonometric Laurent
identities. Tests reject wrong weights, branches, matrices, singular
boundary conditions, metric/measure changes, coefficient/spatial trace
conflation, malformed inputs, out-of-bound companion requests, and extra
claims. The certificate pins proof, code, tests, blind packet and inherited
inputs. It makes no use of numerical root-finding.

No arbitrary power or flat nonharmonic spectrum, two-sided coupled singular
extension, unrestricted total RDIC spectrum, infinite-rank coefficient
transport, solid/perfectoid realization, building action, or rigidity
conclusion follows. The standing Lie/condensed obligations stay open.
The exact new native output is a power-one right-cut nonharmonic spectral
receiver, plus a separate unequal-length harmonic transmission response.
All analysis is independently reconstructible from the displayed operators;
no external theorem or mirrored corpus result is being transported.
