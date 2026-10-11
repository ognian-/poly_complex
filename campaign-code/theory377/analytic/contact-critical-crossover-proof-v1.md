# Joint critical-time and contact-collapse limit

Theory377 advisory, independently derived from the admitted full contact spectrum
and original whole clock. No native map or source compactness theorem is imported.
All signs, n copies and the geometric trace (not a normalized probability prior)
are retained. Fix ell>0; let h tend to infinity and 3<u<=4.

Write a=u/2, delta=u-3 and

 Psi(lambda)=1/2 log(3lambda/4)+gamma+J(3lambda/4),
 J(v)=1/2 integral_0^infinity exp(-t)log(1+t^2/v)dt,
 0<J(v)<=1/v, c_u=exp(-u gamma)(4/3)^(u/2).

This follows directly by separating the logarithm in the original definition;
log(1+x)<=x and integral exp(-t)t^2dt=2 prove the bound. Thus
q_u(lambda)=c_u lambda^(-a)exp[-u J(3lambda/4)].
The actual central eigenvalues are
lambda_(n,j)=pi^2 h n^2+(2pi n/h)(2j+1), n>=1,j>=0,
with multiplicity 2n. Define Z_c as their q_u trace, including every copy.

## Uniform central trace, including u down to 3

Put f_(n,u)(v)=(pi^2 n^2+4pi n v)^(-a), Delta=h^(-2).
The uncorrected central trace divided by h^(2-a) is
c_u sum_(n>=1)2n Delta sum_(j>=0)f_(n,u)((j+1/2)Delta).
For every positive decreasing f, the sum of the absolute cell quadrature
errors is at most Delta f(0), by telescoping upper and lower rectangles.
The exact integral is

 integral_0^infinity f_(n,u)(v)dv
 = (pi^2 n^2)^(1-a)/(4pi n(a-1)).

Consequently put

 C_c(u)=c_u*pi^(1-u)/(u-2)*zeta(u-2),
 e_(h,u)=2(u-2)zeta(u-1)/(pi*h^2*zeta(u-2)),
 d_(h,u)=4u/(3pi^2*h).

Then

 |Z_c/(h^(2-a) C_c(u))-1| <= e_(h,u)+d_(h,u)(1+e_(h,u)).       (1)

Indeed the midpoint absolute error is
2c_u*pi^(-u)*h^(-2)*zeta(u-1), whose ratio to C_c is e.
Every lambda_(n,j)>=pi^2 h, so 0<=1-exp[-uJ]<=d.
For 3<u<=4, zeta(u-1)<=zeta(2), zeta(u-2)>=1, u-2<=2;
hence these bounds are uniform, even though C_c itself diverges at u=3.
The trace is infinite at u<=3 (with u>2) by the same two-sided comparison;
there is no normal trace-normalized state exactly at u=3.

## Toral trace with uniformity in the changing exponent

The toral eigenvalues are (4pi^2/h)(ell^-2 k^2+ell^2 l^2), k,l in Z.
Its trace Z_t satisfies uniformly for u in [3,4]

 Z_t/h -> C_t(u)=(1/(4pi)) integral_0^infinity exp[-u Psi(s)]ds. (2)

To justify uniformity rather than exchange unproved limits, set
F_u(x,y)=q_u(4pi^2(ell^-2 x^2+ell^2 y^2)). The lattice mesh is h^-1/2.
On any compact rectangle the family F_u, 3<=u<=4, is uniformly continuous:
Psi is continuous at zero and elsewhere, and u ranges over a compact set.
The Riemann sums on that rectangle therefore converge uniformly. Outside a
large rectangle, q_u<=q_3 and the separated-log formula bounds q_3(lambda)
by C lambda^-3/2 for lambda>=1. Lattice annuli contain O_ell(m) points and
have O(m^-3) envelope; summing them bounds the normalized tail uniformly
by O_ell(1/R). The integral tail has the same bound. Compact convergence
followed by R->infinity proves (2). Linear scaling by diag(ell^-1,ell)
has determinant one; radial integration yields the stated constant. It is
strictly positive, finite and continuous at u=3 by dominated convergence.
This result fixes ell. Uniformity over ell->0 or infinity is not claimed.

## A nonzero-mass crossover absent at fixed clock time

Suppose delta=u-3 tends to zero and delta sqrt(h)->kappa in [0,infinity].
The integral bounds for the decreasing function x^(-1-delta) give
1/delta<=zeta(1+delta)<=1+1/delta, hence delta*zeta(1+delta)->1.
Combining (1),(2),

 Z_c/Z_t ~ [c_3/(pi^2 C_t(3))] * h^(-1/2-delta/2)/delta.

For finite kappa, delta log h->0. Set K=c_3/(pi^2 C_t(3))>0. Then

 Z_c/(Z_c+Z_t) -> K/(K+kappa),                            (3)

with value 1 at kappa=0 and 0 at kappa=infinity. For the last case,
h^-delta/2<=1 proves the ratio tends to zero directly. Thus fixed u=4
mass loss does not extend uniformly to the critical joint limit. This is
a fresh positive mass-retention regime, not a contradiction of the fixed-u
result. At every finite h, u must still be strictly greater than 3.

## Full conditional labels, moving logarithmic n, and copy marks

Define a comparison probability on (n,sign,copy,v) with n-mass
n^(-1-delta)/zeta(1+delta), fair sign, uniform copy in {1,...,n}, and
independent W with density (a-1)(1+W)^(-a), W>=0; set v=pi*n*W/4.
Binning v into [j/h^2,(j+1)/h^2) retains all discrete labels. The actual
central-conditioned law differs in TV from this binned comparison by at
most d_(h,u)(1+e_(h,u))+e_(h,u), by normalizing the same positive measures
as in (1). The reverse kernel samples v inside its named bin with its
comparison density. The equality of TV after this spreading is exact
because binning recovers the full discrete label.

For every x>0, integral bounds on the zeta tail show
P(delta log n>x)->exp(-x). This is an Exp(1) limit for delta log n.
Furthermore n tends to infinity in probability, so the retained copy/n
converges weakly to Uniform[0,1], independently of the limiting sign,
Exp(1) coordinate, and W. As u->3, W has limiting density
(1/2)(1+W)^(-3/2); Scheffe's lemma gives TV for this last scalar law.
The copy assertion is weak convergence, NOT TV from a discrete to a
continuous variable. The full label comparison at finite h used the explicit
binning/reverse kernels and therefore has a legitimate TV statement.

The resulting disjoint-sector normal probability models are actual diagonal
abelian comparisons. No fixed B(H) normal-state limit, whole noncommutative
heat intertwiner, Kähler/RCD hypothesis, integral-period functor, original
E81/RDIC map or native execution follows. The escaping n-coordinate must
be rescaled; any fixed finite-n central projector still has asymptotically
zero conditional mass despite the nonzero total central mass in (3).
