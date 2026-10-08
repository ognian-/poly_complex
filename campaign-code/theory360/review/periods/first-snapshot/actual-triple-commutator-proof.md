# Actual triple Pochhammer cycles, complete rational rank and regular-form periods

Advisory receiver-local derivation, `automatic_promotions=0`. The inherited
Theory358 marked phase equivalence and Theory359 primitive rank44 family are
inputs, not repeated claims. First-origin chronology is frozen in
`early-rank84-freeze.json`; this construction was derived before fresh corpus
reading or a conditioned search proposal. Independent reconstruction is pending.

## Literal carrier and closed cube-root lift

Let X be the exact open threefold `1+sum(z_i^3)=0`, every z_i nonzero.
The map from three copies of C minus{0,1} is

    w1=-t1,
    w2=-(1-t1)t2,
    w3=-(1-t1)(1-t2)t3,
    w4=-(1-t1)(1-t2)(1-t3).

Their sum is exactly -1. This is an open chart of the pair of pants, with
additional partial-sum hyperplanes excluded. Put c=(1/2)^(1/3)>0,
zeta=exp(2pi*i/3), eta=exp(pi*i/3), e(t)=exp(2pi*i*t),
a(t)=exp(2pi*i*t/3), h(t)=(2-e(t))^(1/3) in the positive sector. The latter
is analytic on the whole closed meridian, since Re(2-e)>=1. The positive
commutator around0 then1 has four root pairs (A,B,A inverse,B inverse):

    A:         (a_j,b_j)=(c*a(t),        c*h(t)),
    B:         (a_j,b_j)=(zeta*c*h(t),   c*a(t)),
    A inverse: (a_j,b_j)=(c*a(1-t),      zeta*c*h(1-t)),
    B inverse: (a_j,b_j)=(c*h(1-t),      c*a(1-t)).

Each pair satisfies a_j^3+b_j^3=1 and both are nonzero. All four seams
agree, including the closing seam. Thus the three independent parameters
are three genuine S1 loops, not three relative intervals. Define

    z1=eta*a1,
    z2=eta*b1*a2,
    z3=eta*b1*b2*a3,
    z4=eta*b1*b2*b3.

This is a literal piecewise smooth map T3 -> X, oriented by the three
positive commutator parameters. It has64 cubical parameter pieces. Every
coordinate is nonzero everywhere and the defining equation is an exact
product identity. Multiplying the four z_i by independent zeta sheet
powers, and permuting all five homogeneous coordinates, preserves the
actual projective open Fermat carrier. Division by the new Z0 is legitimate
because every coordinate is nonzero. These are actual cycles even for
infinity-resonant characters. No monodromy inverse is used.

## Phase corridor, auxiliary filling and marked integral column

Measure phases in units of one third turn. On each A edge, the a phase is
exactly t and the b phase lies within1/12 of an integer; on B the roles
reverse. This follows from |arg(2-e)|<=pi/6. Reverse edges have the same
corridors. Contract each transverse phase to its integer value, fixing
seams. Each resulting root loop is the positive boundary of [0,1]^2 in its
(a,b) phase plane. The affine phase image is, before reduction modulo3,

    (1/2,1/2,1/2,1/2) + L(x1,y1,x2,y2,x3,y3),
    L(x,y)=(x1, y1+x2, y1+y2+x3, y1+y2+y3).

This homotopy avoids every deleted phase center. If its first coordinate
were integral, the first root loop must lie on an A edge: a B edge keeps
x1 within1/12 of an integer, incompatible with half-integer x1. Then y1
is within1/12 of an integer. Integrality of the second coordinate forces
the second loop onto A (a B transverse phase is within1/12 of an integer,
whereas the required x2 is within1/12 of a half-integer). Now y1+y2 is
within1/6 of an integer. The third coordinate similarly forces loop3 onto
A, since1/6+1/12<1/2. The last coordinate is consequently within1/4 of a
half-integer, and cannot be integral. This contradiction proves the whole
phase homotopy avoids centers. It is a phase homotopy, not an actual-X
isotopy; composing the same radial retraction retains the marked homology
class.

For a transverse intersection computation translate this phase chain by
`delta=(1,2,4,8)/100`. The same inequalities, with these small offsets,
keep its boundary away from centers. Fill the first positive square by its
disk, leaving the other two square boundaries. This auxiliary four-chain
exists in the full phase torus, not in X and not as an original C4 cell.
On each of16 products of a square disk and two edges, its affine map is
linear with nonsingular4x4 matrix. Solving for integral centers gives16
intersections, exactly checked in `generic-phase-probe.json`, with local
degrees the actual oriented determinants. Several intersections cancel at
the same center. The remaining four attachment coefficients are

    B_(0,0,0,0) - B_(0,0,1,1)
    - B_(0,1,1,1) + B_(0,1,2,2).

The native origin of center k is k-1 modulo3, exactly as in Theory359.
A small sphere around each transverse intersection has the determinant
orientation. Removing these balls from the filling and applying the
boundary relation identifies the outer T3 class with the displayed signed
sum of positive linking spheres. No fourth cell is added to the original
receiver; B_v is its retained attachment three-cycle. The chosen global
phase lift also proves that its four torus coordinates vanish.

For a projective permutation the affine phase matrix and linking degree
are precisely the inherited integral L_perm and det(L_perm):
`B_v -> det(L_perm)*B_(L_perm(v+1)-1)`. Four sheets translate native origins.
The exact native chain closes by the actual degree3 boundary, and all84
coordinates are computed with the original omitted-root convention.

One ordered chart has rank36 over all81 deck translates, and adds12 to
rank44. This is an important failed simplification: a single ordered chart
loses intermediate-sum resonances. Projective reorderings, including a
change of affine constant coordinate, repair them. The bounded exact scan
finds40 additional independent actual columns reaching rank84. Their
selected integral lattice has Smith factors1^77,3,3,9^5: full rational rank
is not integral saturation. The whole-family index is computed separately.

## Global Laurent residue forms and exact period formula

For integers a0,...,a4 with sum a_i=3 define the homogeneous rational
residue of `(prod Z_i^(a_i-1))*Omega_projective/F`. On the open carrier all
coordinate denominators are invertible. In chart Z0=1 it is

    omega_a = (1/3) z1^(a1-1) z2^(a2-1) z3^(a3-1)
                       z4^(a4-3) dz1 wedge dz2 wedge dz3.

It is a global regular algebraic3-form on X, hence closed. Under a coordinate
permutation p it pulls back with sign(p) and permuted exponents a_(p(i)).
Its deck character is (a1,...,a4) modulo3; this is a complete marking, not
an implicit character-to-integral-lattice identification.

On the identity ordered chart the integrand factors as

    -eta^(a1+a2+a3+a4)/81
    * t1^(a1/3-1)(1-t1)^((a2+a3+a4)/3-1) dt1
    * t2^(a2/3-1)(1-t2)^((a3+a4)/3-1) dt2
    * t3^(a3/3-1)(1-t3)^(a4/3-1) dt3.

For the written positive commutator let

    J(alpha)=(exp(2pi*i*alpha)-1)*Gamma(alpha),
    P(alpha,beta)=-J(alpha)*J(beta)/Gamma(alpha+beta).

Initially this is the convergent Beta-collapse formula for positive real
parts. The actual contour stays away from0,1, so the contour integral is
entire in both exponents. Each Gamma pole at a nonpositive integer is
cancelled by its monodromy zero, with exact limit
`J(-m)=2pi*i*(-1)^m/m!`; a positive integer gives J=0. The reciprocal Gamma
factor is entire and is zero at nonpositive integers. Analytic continuation
therefore gives the stated formula for every integer-third exponent here.
This retains meridian residues instead of discarding a zero monodromy.

The complete period is the displayed scalar times
`P(a1/3,(a2+a3+a4)/3)*P(a2/3,(a3+a4)/3)*P(a3/3,a4/3)`.
Permutations and sheets give their explicit orientation and character
factors. Fubini is legitimate on the compact piecewise smooth contour.

Exact Gamma recurrence reduces each period to a Q(zeta3) coefficient times
`Gamma(1/3)^p Gamma(2/3)^q`. The identity
`2pi*i=(zeta-zeta^2)*Gamma(1/3)*Gamma(2/3)` handles the residue limits.
For all80 nontrivial affine characters choose a1,...,a4 in{0,1,2} and
`a0=3-sum a_i`. A fresh9600-case check over every projective permutation
shows that each row is nonzero somewhere, and that its analytic period
divided by the exact native Fourier value has the same Gamma monomial and
cyclotomic coefficient on every nonzero column. Zero patterns agree too.
Thus these are80 actual detecting algebraic forms, rather than source
Gamma values attached to guessed native columns. The Fourier coefficient
uses the center convention `(v+1)` and is independent of the root because
nontrivial characters annihilate the all81-center relation.

Four trivial-character logarithmic3-forms, with the existing primitive
boundary tori, supply the four torus directions. Their periods on these
commutator T3 maps are zero because all four coordinate winding classes
are zero. Full rank and the inherited phase comparison then make the80
residue forms plus4 logarithmic forms a de Rham basis over C; integral
weight/deck extensions are not thereby split.

## Guards and residuals

The complete actual rank84 cycle advance is distinct from a native integral
basis or a chosen inverse of the full comparison, which still require their
index and explicit combination certificates. The80+4 form basis is distinct
from the inherited44 specific forms: their actual cross-evaluations are
computed in a separate compatibility packet. Integral MHS, extension and
full deck action remain separate. No characteristic-zero surface on cubic329,
rational CM surface/divisor map, marked KS correspondence, standing octic
Hodge cycle, or benchmark discharge is inferred. The geometric compiler
receives actual compact-parameter cycles, oriented integral chains, regular
forms and closed-contour Beta/residue rules; its target correspondence gates
remain unchanged.
