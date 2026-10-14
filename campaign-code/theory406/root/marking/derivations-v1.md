# Theory406: actual conic equations to the original integral marking

This calculation identifies an actual divisor, rather than choosing an abstract
isometry between two copies of E8(-2). It consumes the completed Theory405
original lattice, correspondence C, kernel and projector. It does not reopen
their existence. The coefficient embedding is part of the receiver.

## The surface, divisor and a legal source adapter

Put P(t,z)=tz(t²-z²)(t²-4z²), and S=(V²+u⁶-P=0) in P(1,1,1,3).
The literal ordered conic index3 (section index4) is
R=(u²+A(t,z),V-B(t,z)), where B²-A³=P, with exactly the coefficient
polynomials in the Theory402 section record. Its coefficient field has degree16;
the chosen c factor is linear. We declare the complex embedding in which g is
the smallest positive real root of its literal polynomial. The old4177 Hensel
label does not itself specify this embedding. A joint comparison of all eight
old Hensel-labelled branches is not claimed.

The existing geometric conic calculation proves smoothness, saturation,
multiplicity1, h.R=2 and R²=-2. The opposite sheet R' satisfies R+R'=2h.
Thus d=R-h has square-4, is anti-invariant under tau:(t,u,V)->(t,-u,-V),
and lies integrally in the original anti8 lattice. This existence and integrality
precede numerical calculation. The compact boundary curves are individually
tau-invariant; the inherited anti8 comparison applies.

Villaflor Loyola, arXiv1812.03964v5, Theorem1.2 (intro.tex label15.5.2018.2)
is a theorem about ordinary smooth hypersurfaces. We apply it on the ordinary
sextic Y=(y⁶+u⁶-P=0) in P³, using the degree-three finite map pi:Y->S,
V=y³. Smoothness follows from the six distinct binary roots of P. The inverse
image of R is the complete intersection f1=y³-B, f2=u²+A. With
 g1=y³+B, g2=u⁴-Au²+A²,
we have F=f1g1+f2g2 exactly. Variables are ordered (t,u,z,y); on z=1,
the projective volume form restricts to dt wedge du wedge dy.

Write W=B_t A_z-B_z A_t. Direct polynomial differentiation gives
 det Jac(f1,g1,f2,g2)=36y²u(u²-A)W,
 det Hess(F)=900u⁴y⁴ Hbin,
where Hbin=P_tt P_zz-P_tz². The script checks both identities exactly.
The binary Jacobian quotient in degree8 is one-dimensional. Let rho(Q) be
the coefficient of Hbin modulo (P_t,P_z). It is computed exactly, not by
numerical fitting.

For eta_a,b=Res(t^a u^b z^(6-a-b) Omega_weighted/F_S²), b=1 or3,
a=0,...,3, pullback introduces3y². The source theorem gives the Y period
2pi*i*625*c. Dividing by the finite-map degree3 gives
 integral_R eta_a,1 = 2pi*i*25*rho(t^a z^(5-a) W),
 integral_R eta_a,3 = -2pi*i*25*rho(A t^a z^(3-a) W).
All eight congruences are checked in the full ordinary Jacobian quotient too.
The hyperplane pairs trivially with these primitive residue classes, so these
are also the periods of d. Reversing B negates W and every period; changing
only the sign of A violates containment. The cover trace and source factor625
are indispensable. No weighted-projective version of the source theorem is
assumed.

## Exact reduction and certified transport

On z=1, eta=-t^a u^b dx wedge du/(4V³). Let alpha=(b-2)/6 and
omega_j,b=x^j u^b dx wedge du/V. Analytic continuation of the beta integral
gives B((b+1)/6,-1/2)/B((b+1)/6,1/2)=-2alpha. Set
 r=((x-2)^a/(alpha*f')) mod f,
 p=((x-2)^a-alpha*r*f')/f-r', f=product_(j=0)^4(x-j).
The exact polynomial identity (x-2)^a=(p+r')f+alpha*r*f' implies
 integral eta_a,b=(alpha/2) sum_j p_j integral omega_j,b.
This is reduction on the closed twisted cycles, not an assertion that the
singular affine integrand is integrable without continuation.

We independently construct the b1 and b3 Gauss-Manin systems on the unchanged
literal Theory396 root path a_j(tau)=(1-tau)j+tau*zeta5^j. For each j,
 r_j=(x^j*f_tau*(f_x)^(-1)) mod f,
 p_j=(alpha*(x^j*f_tau-r_j*f_x)-r_j'*f)/f.
Each remainder is exactly zero and degree at most3. The column of periods
satisfies P'=A P. Root differences stay nonzero on the real path; the inherited
root-separation proof and disc denominator tests are retained.

At tau=1 use U=exp(pi*i/6)u and W=iV. The physical phase for omega_j,b is
exp(pi*i*(2-b)/6). The simplex normalization is
B3((j+1)/5,(b+1)/6,1/2)/30, multiplied by the literal fifth-root difference,
(b+1)-power sixth-root difference and signed sheet factor-2. These are the
same original Pham conventions as the pinned Theory404/405 calculation,
with the new character exponents derived explicitly.

Version1, order192 with768-bit balls, produced enclosures too wide to separate
the determinant; it is retained as a failed precision attempt. Version2 uses
1024-bit complex balls,512 steps and Taylor order352. Each step bounds the
analytic matrix ODE on a disc of radius four times the step, adds the Cauchy
remainder exp(Mr)*(1/4)^(N+1)/(1-1/4) to every matrix entry, and propagates
all interval errors. Both final determinants exclude zero. The bounds certify
the declared path and ordinary arithmetic; there is no formal Lean proof.

Four b1 complex residue periods give an eight-by-eight real comparison on the
literal anti8 basis. Its determinant is enclosed near0.0005100201565 and excludes
zero. Solving for the actual conic period functional isolates the unique vector
 (0,0,-1,0,-1,0,0,0).
Its original16 coordinates are
 (0,0,0,0,-1,0,0,-1,-1,0,0,-1,0,0,0,0).
The exact Gram square is-4. All b1 residuals contain zero; the independently
transported b3 system supplies a separate consistency test. Uniqueness follows
from the certified nonsingular comparison and independently existing integral
divisor. Residual containment alone would not prove equality without these
existence and uniqueness inputs. C kills this vector because it lies in the
previously proved anti kernel.

## Geometric continuation and boundaries

The actual automorphisms sigma:(t,u,z,V)->(t,zeta3*u,z,V),
g:(t,u,z,V)->(-t,i*u,z,-i*V), and
h:(t,u,z,V)->(2z,sqrt2*u,t,2sqrt2*V) preserve S. Their action on conic equations is
sigma:(A,B)->(zeta3²A,B), g:(A,B)->(-A(-t,z),-iB(-t,z)),
h:(A,B)->(2A(z,t/2),2sqrt2 B(z,t/2)). These formulas retain exact coefficients.
The first conic's24 actual images span a saturated rank4 sublattice, not all8.
This is a concrete partial construction and reopening trigger for additional
coefficient embeddings, not a negative theorem about the full orbit of all
conics. The separate adaptive orbit receipt records any further result.

The historical unspecified anti-Poincare orientation is still unspecified.
The declared conic sheet now has an actual oriented original column, so it can
serve as the comparison datum when that historical convention is supplied.
The full ordered18 divisors, invariant NS directions, integral compact gluing,
full original134 input adapter and compatible family continuation remain.
The completed original64 transverse ideal adapter remains valid on its existing
fixed rho18 receiver. No general Hodge theorem, degree bound for arbitrary
cycles, special84 original-marking adapter or infinite-family theorem follows.

## The extended orbit and executable divisor equations

The adaptive second probe realizes all coefficient embeddings of the two
degree16 section families, followed by the same exact geometric maps. It finds
96 distinct original anti vectors, each with square−4 and both character tests.
Their96-by8 matrix has Smith invariants all1. Thus their span is the full
integral original anti8, rather than merely a finite-index rational span. The
independent review reconstructs this Smith calculation.

The catalog separately checks B²−A³=P universally for both families modulo
c³−g² and the literal g polynomial. The conic discriminant is c² times a
nonzero element of the degree16 field, so every declared embedding is smooth.
Expanded polynomial ideal generators retain the exact g root order/isolating
rectangle, c branch and i/sqrt2/zeta3 choices. These are explicit complex
algebraic coefficients, not the old common4177 Hensel branch declaration.

An exact integer96-by8 right inverse converts every original anti8 lattice
vector to an integral signed sum of these R−h classes. The callable constructor
accepts bounded rational original16 coordinates, takes the exact anti projector,
and emits the conic ideals together with the retained hyperplane correction
−sum(coefficients)h. It reports the original invariant residual explicitly.
Only a zero residual certifies the whole requested class. An integral anti
input has integral output coefficients; a general integral input can have a
half-integral anti projection. The catalog's hyperplane z=0 has its two reduced
boundary components, each multiplicity1. No arbitrary NS completion or
full134 original-coordinate construction is inferred.

A new exact geometric successor lead is the twelve branch-line divisors
(t−a z,V∓i u³), including the boundary members, with a in{0,±1,±2}. They
are tau-invariant and sigma-invariant. They target the compact sigma-invariant
NS6, including the affine sigma-invariant rank4 OUTSIDE the original
K=ker(1+sigma+sigma²). They cannot supply the distinct missing tau-plus
algebraic rank4 INSIDE K, which is sigma-noninvariant. Differences of same-sheet finite branch
lines have cancelling boundary intersections. Their explicit original marking
needs a separate resonant b2/alpha0 or quotient-surface comparison; the
nonresonant alpha-inverse reduction used above is invalid at alpha0. The
quotient coordinates X=V+i u³,Y=V−i u³ satisfy XY=P(t,z), providing an actual
Danielewski/A-type receiver to investigate. This is a new guarded construction
question, not a claim that the remaining invariant marking has been supplied.

The two missing rank4 comparisons must remain separate. For the tau-plus
algebraic4 inside K, test actual divisor producers from resolving the existing
C correspondence or from components of the newly explicit genus-one pencil.
A proposed class must satisfy the original sigma-noninvariant K condition,
tau=+1 and g=−1 before being compared by periods. These are candidate routes,
not assertions that a specified exceptional locus already supplies the classes.
For compact sigma-invariant NS6, investigate the branch-line/quotient route
and its integral gluing to K. Neither subproblem may be silently substituted
for the other.
