# Theory331 — an actual residual surface and six effective Chow divisors

Keep the unchanged smooth cubic X and scroll S of Theory329/330. The old
smoothness certificate is an inherited necessary input, not replayed. Put
q1=x0x2-x1², q2=x0x4-x1x3, q3=x1x4-x2x3; J=(q1,q2,q3).
The cone Sigma=V(J) in P5 is the integral degree-three cone over S, with
vertex [0:0:0:0:0:1]. Its scroll ideal is unchanged. Let L=V(x0,x1).

## Native factorization supplies a new geometric representative

The identities x0q3=x1q2-x3q1 and x1q3=x2q2-x4q1 give

`(q1,q2)=J intersect (x0,x1)`.

For completeness, if aq1+bq2+cq3 lies in (x0,x1), then modulo that prime
ideal the domain polynomial ring has c*x2*x3=0, so c lies in (x0,x1).
The displayed syzygies then put the element in (q1,q2). Both components
are prime and generically distinct; their fundamental multiplicities are1.
This is an ideal identity, not an inferred equality of face-vector counts.

Write the literal inherited cubic as F=F0+x5Q, F0=F|x5=0. Its coefficients
give F0 in J. Q is the emitted quadratic in `theory331-geometry-cas.json`.
On Sigma the actual equation F is therefore x5Q. Neither factor vanishes
identically, and Q does not vanish identically on S. It follows that the
fundamental effective cycle of X intersect Sigma is `[S]+[U]`, where

`U=V(J,Q)` in P5.

U is an actual projective surface cycle of degree6, not an entered class
coordinate. Its possibly singular/reducible fundamental components retain
their scheme multiplicities; we do not assert smoothness or irreducibility.
Let V=X intersect L be the actual degree-three linear-section cycle.
The complete-intersection surface cycle Z=X intersect V(q1,q2) satisfies

`[Z]=[S]+[U]+[V]`, `degree(Z)=12`.

All intersections are proper. Exact rational Groebner identities, Hilbert
polynomials/degrees and numerator/denominator dimension guards independently
check the stated native equations. Their extension to C preserves these
ideal identities and Hilbert polynomials. No generic-fibre Hodge literature
is substituted for this actual X.

## Effective rational-equivalence data, not injectivity alone

Write Zij=X intersect V(xi,xj), Wi=X intersect V(xi), and Wq=X intersect
V(q2). These are actual fundamental cycles with their scheme coefficients.
The following degree-zero rational functions give principal divisors:

| Carrier three-cycle | Function | Divisor cycle |
|---|---|---|
| Wq | q1/(x0*x2) | S+U+V - WqH0 - WqH2 |
| W0 | q2/(x1*x3) | WqH0 - Z01 - Z03 |
| W2 | q2/(x1*x3) | WqH2 - Z12 - Z23 |
| W0 | x3/x2 | Z03 - Z02 |
| W2 | x1/x0 | Z12 - Z02 |
| W2 | x3/x0 | Z23 - Z02 |

Each function is restricted to each integral component of its carrier,
weighted by the carrier's fundamental multiplicity. Principal divisor means
normalization followed by proper pushforward when needed. No numerator or
denominator vanishes identically on a component: the exact dimension guards
certify proper Cartier cuts; the last three coordinate guards are also
directly checked against F restricted to the linear carrier. The middle
W0 function is the constant -1, since q2=-x1x3 there; its zero divisor records
the actual reducible cut WqH0=Z01+Z03 rather than discarding the component.

Summing these six emitted functions gives precisely

`sum div(f_i) = [S]+[U]-3[Z02]`.

Thus `[U]=3h²-[S]` in **integral** CH²(X), via a native rational-equivalence
certificate. This does not rely on source-scoped rational cycle-class
injectivity. The certificate is explicit functions and carrier equations,
not an enumeration of every normalization component or a triangulated
five-chain; those stronger emissions remain distinct tasks.

The exact algebraic intersection Gram of h²,S,U is

`[[3,3,6],[3,7,2],[6,2,16]]`.

Its rank is2, and the relation (-3,1,1) is integral. The primitive part of U
is the negative of S-h². U really is a new nonlinear effective representative,
but **not a new independent Hodge direction**. The Theory330 Chow projector
acts as the identity on its class. The ability to discover/construct a new
subvariety must remain distinguished from enlarging the target span.

## Guards and scope

Retain the same cubic, ordered minors, exceptional component L, divisor
multiplicities, integer coefficients, actual fundamental carriers and all
six functions. Erasing L gives a degree9 cycle instead of degree12 and
invalidates the effective certificate. Replacing the full target by two
pairings remains rejected. Generic target exhaustion, arbitrary rational
equivalence production, a finite trace triangulation and the standing octic
lift remain open. This is main-written constructive geometry, independently
checked ideal arithmetic, not a new claim of worldwide theorem novelty.
`automatic_promotions=0`.
