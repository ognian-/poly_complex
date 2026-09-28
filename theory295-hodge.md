# Theory295 — unrestricted surface deformation and a pure-sector separator

Baseline `c4996fefc4a6a92a3be6655652651d16dc997d08`.
This is the geometric-attacker packet, independently derived before fresh
source intake. It uses the actual native cycles and class normalization of
Theory291/293 and the exact marked Hodge germs of Theory294. It does not
infer cycles from Hodge membership. `automatic_promotions=0`.

The direct-surface attempt gives two new, substantially enlarged separators:

1. The **full local embedded-Hilbert incidence germ** through each inherited
   native surface is the corresponding old control line. Arbitrary quadratic
   and quartic coefficients, and all embedded flat deformations with the same
   central surface, do not reach a curved mixed branch.
2. No single complete intersection of **any multidegree** in the Fermat octic
   can have full primitive class equal to a nonzero rational class in
   `span(A,B,C,D)`. This is a full-class statement; the known surfaces have
   those classes only **after** the projector, and are not counterexamples.

Neither statement obstructs a correspondence, a non-CI surface, a projected
CI with different central support, or a smoothing of a signed cycle
representation. The separate Theory295 correspondence packet investigates
exactly such a different producer. These are scope separators for the direct
surface lane, not a claim that the campaign's Hodge target is nonalgebraic.

## 1. The full normal deformation problem

Use `S=C[x0,...,x5]`, `a^4=-2`, `i=zeta8^2`, and the actual central surface

    f1=x2²-a*x0*x3,
    f2=x5²-a*x1*x4,
    f3=U+iV,  U=x0^4+x3^4, V=x1^4+x4^4.

Write `I=(f1,f2,f3)`. The inherited literal containment identity is

    F0=f1*g1+f2*g2+f3*g3,
    g1=-sum_(j=0)^3 (x2²)^(3-j)*(a*x0*x3)^j,
    g2=-sum_(j=0)^3 (x5²)^(3-j)*(a*x1*x4)^j,
    g3=U-iV.

Allow **all** `21+21+126=168` coefficients of the variations of `f1,f2,f3`,
not just diagonal monomials. Quotienting changes of generators gives the
full normal space

    H^0(N_(Z/P5)) = (S/I)_2 ⊕ (S/I)_2 ⊕ (S/I)_4.

The equality uses the actual regular sequence and its arithmetically
Cohen--Macaulay, projectively normal quotient. It is the tangent space of
the ordinary projective Hilbert scheme at this surface, not an arbitrary
selected polynomial subspace. Its map to deformations of the restricted
octic is

    phi(h1,h2,h3)=g1*h1+g2*h2+g3*h3 in (S/I)_8.

A simultaneous base variation `(ds,dt)` is admissible exactly when

    ds*x0^4*x1^4 + dt*x3^4*x4^4 belongs to image(phi).

This follows by differentiating the containment identity with arbitrary
variations of all six factors. Conversely, membership supplies its literal
first-order containment certificate. Thus no assumption about a special
diagonal or fourth-power-linear deformed equation remains.

## 2. Exact image, kernel and full Hilbert germ

Set `J=(f1,g1,f2,g2,f3,g3)`. Reduction by the monic quadratics gives

    g1 = -4*a³*x0³*x3³ mod f1,
    g2 = -4*a³*x1³*x4³ mod f2,

and taking the sum and difference of `f3,g3` gives

    J=(x2²-a*x0*x3, x5²-a*x1*x4,
       x0^4+x3^4, x1^4+x4^4, x0³*x3³, x1³*x4³).       (1)

It is the tensor product of two three-variable Artinian complete
intersections of degrees `(2,4,6)`. For one binary pair, the equations
`u^4+v^4=u³v³=0` force `u=v=0`; the monic quadratic then forces its third
variable to vanish. Hence the six generators have height six and form a
regular sequence. An explicit Gröbner basis for each factor is

    w²-a*u*v, u^4+v^4, u³*v³, v^7,

with leading monomials `w²,u^4,u³v³,v^7`; the nontrivial new relation is
`v³*(u^4+v^4)-u*(u³v³)=v^7`. The remaining S-pairs reduce to zero.
This independently supplies the exact standard-monomial checker.

The Hilbert series are

    H_(S/I)=(1-z²)²*(1-z^4)/(1-z)^6,
    H_(S/J)=(1-z²)²*(1-z^4)²*(1-z^6)²/(1-z)^6.

Consequently

    dim(S/I)_2=19, dim(S/I)_4=84, dim(S/I)_8=404,
    dim(S/J)_8=282.

The image of phi is exactly `(J/I)_8`, so its rank is `404-282=122`.
Its domain has dimension `2*19+84=122`. Thus phi is injective and

    H^0(N_(Z/X0))=0.                                      (2)

This is genuine infinitesimal rigidity in the fixed Fermat fourfold.
As an independent computational check, the companion constructs the whole
`404 x 122` normal map at the good exact specialization
`p=73, a=31, i=27`, where `a^4=-2` and `i²=-1`, and obtains rank122.
The characteristic-zero authority is the preceding exact ideal/Hilbert
proof; the finite-field receipt is a separate reconstruction, not a
substitute for it.

In `S/J`, the two base monomials both reduce to `x3^4*x4^4`. This is a
nonzero standard monomial. Hence the entire base obstruction is

    (ds+dt)*x3^4*x4^4,                                   (3)

and the full two-parameter incidence tangent has dimension one, with
`dt=-ds`. The inherited proper flat family on
`t=-s, c²+s²=4, a^4=b^4=c`, based at `c=-2,b=a`, supplies an actual
smooth curve in this incidence scheme. Its parameter map is unramified at
the origin. Directly, its only nonzero first-order generator variation is

    f3'=(x1^4-i*x3^4)/2,  g3'=(x1^4+i*x3^4)/2,
    f3'*g3+f3*g3'=x0^4*x1^4-x3^4*x4^4.

For completeness, take the finite-type relative Hilbert scheme of the
smooth projective octic family with this Hilbert polynomial. Its local ring
at the named point has embedding dimension one by (2)--(3), while the
actual curve shows its dimension is at least one. A Noetherian local ring
of dimension equal to embedding dimension is regular. Thus this local
ring is regular of dimension one, in particular reduced, and the supplied
curve is the **whole** local incidence germ. Its map to the base is exactly
`t=-s`. This rules out hidden nonlinear branches or nilpotent infinitesimal
directions at this central support; it is not merely a first-order test.

The automorphism defining `C` sends `s` to `-s`; the same argument gives
`t=s` for `C,D`. The rational projector's diagonal orbit acts over the
whole base, so the corresponding translates have the same conclusions.
On the mixed `k=1` branch the slope is `(1-2*sqrt(-2))/3`, neither sign of
one. No native component can be moved individually onto that branch,
even with arbitrary polynomial coefficients or after a ramified base
change. A ramified family still maps into the already determined full
incidence germ. Smoothing a union or using a different representative is
not covered by this assertion.

## 3. Uniform period-annihilator computation for full pure-sector classes

For a nonzero rational vector `v=A0*A+B0*B+C0*C+D0*D`, divide its actual
degree18 residue polynomial by the common nonzero `2048*a²`. Its four
monomial supports, independent of the vector, are

    m1=x0^6*x1^6*x2*x3²*x4²*x5,
    m2=x0^4*x1^4*x2^5*x5^5,
    m3=x0²*x1²*x2*x3^6*x4^6*x5,
    m4=x2^5*x3^4*x4^4*x5^5.

The coefficients, ordered in the original frame rather than in this
monomial list, are

    i*A0+B0 ± (zeta8³*C0+zeta8*D0),
    2*(-i*A0+B0 ± (zeta8*C0+zeta8³*D0)).                 (4)

Each coefficient map from `Q^4` to `Q[zeta8]/(zeta8^4+1)` is injective:
comparison in the basis `1,zeta8,zeta8²,zeta8³` recovers all four rational
inputs, with nonzero signs and factors two. Therefore every coefficient
is nonzero for every nonzero rational input. Rationality is a real guard:
`A+iB` has only two supports and does not obey this argument.

Work in the actual Fermat Jacobian ring `R=S/(x0^7,...,x5^7)`. For two
distinct supports `alpha,beta`, the least possible degree of monomial
multipliers producing a common monomial is

    sum_j max(alpha_j-beta_j,0).

For the six pairs this is at least eight (four pairs give eight and two
give twelve). Hence for degrees below eight, the nonzero output supports
of two different input monomials under multiplication by P cannot
overlap. No cancellation between input monomials is possible. The kernel
is exactly the span of the monomials individually killing all four terms.

In degree at most four, killing `m1` requires a positive exponent in
`x0` or `x1`; killing `m3` requires one in `x3` or `x4`. Killing both
`m2,m4` without exponent at least two in `x2` or `x5` would require
at least three degrees in each of those first two pairs, impossible at
degree four. Thus the minimum degree is four, and equality forces exactly
one factor from each of `(x0,x1)`, `(x3,x4)`, and `(x2²,x5²)`. Therefore

    Ann_R(P)_1=Ann_R(P)_2=Ann_R(P)_3=0,
    Ann_R(P)_4=(x0,x1)*(x3,x4)*span(x2²,x5²), dimension8. (5)

This is a uniform proof, not an inference from ranks of selected examples.
An independent exact number-field calculation on `A+C-D` gave ranks
`6,21,56,118` in degrees1--4, agreeing with the proof. The reproducible
companion uses the simpler exact disjoint-support proof and checks every
quartic product. It records further monomial kernels through degree seven,
but makes no unsupported continuation of the no-cancellation argument
past its sharp degree-eight threshold.

## 4. Why (5) excludes every single CI with this full primitive class

Suppose `Z` is any codimension-three complete intersection in the Fermat
octic, with actual homogeneous regular-sequence ideal `(f1,f2,f3)` and
containment certificate `F0=sum f_j*g_j`. Its native CI residue polynomial
is `P_Z=det Jac(f1,g1,f2,g2,f3,g3)`. There is a direct algebraic reason
that every one of the six factors annihilates `P_Z` in R: if M is that
Jacobian matrix and `v=(g1,f1,g2,f2,g3,f3)^T`, then

    M^T*v=gradient(F0),
    det(M)*v=adj(M^T)*gradient(F0).

No external period-reconstruction theorem is needed for this identity.
The inherited applicable CI class theorem identifies the full primitive
class with a fixed nonzero scalar multiple of the residue of `P_Z`.
Injectivity of the Fermat residue/Jacobian identification then makes its
annihilator the one in (5) if the full primitive class is the proposed
nonzero rational vector.

A factor of degree zero or an identically zero complementary factor
makes a determinant row zero, so cannot give this nonzero class. Thus
every defining degree and complementary degree lies between one and
seven. Since degrees one through three are excluded by (5), both
`deg(f_j)` and `8-deg(f_j)` must be at least four. Every degree must
therefore be four. But all three defining quartics then belong to (5),
so vanish on `P3={x2=x5=0}`. Their common zero locus has dimension at
least three, contradicting the height-three surface regular sequence.

This excludes **all CI multidegrees** for the full primitive class, not
only the previous `(2,2,4)` diagonal producer. It also explains why a
naive period-to-equations inverse on the projected target is the wrong
input: any successful projected CI necessarily has additional primitive
cohomology outside the pure selected class. The inherited surface itself
is a hostile control: `f1*e(P_Z)` is nonzero in R, despite
`f1*P_Z=0`.

## 5. Status, authority and recovery

The exact analytic Hodge classes `A+C-D` and `B+C+D` on the curved `k=1`
germ are inherited unchanged. This packet does not assert their
nonalgebraicity and does not by itself construct their moving cycles.
It proves that a direct geometric producer must change the native central
support/representation, and that a single projected CI producer must
carry a full primitive companion outside the pure e-sector. A sum of
cycles, correspondence, or non-CI surface remains legitimate. The
independent Theory295 correspondence lane is not restricted by either
separator.

`apoly/theory295_hodge.py`, `tests/test_theory295_hodge.py` and
`theory295-hodge.json` retain the exact witnesses. Eight tests pass,
including the whole normal matrix, Hilbert dimensions, surviving actual
direction, rationality and projection hostiles. These are receiver-local
proofs plus exact computational companions, not Lean verification. The
only inherited source-scoped geometric input is the already pinned CI
class normalization; no new source theorem or corpus promotion is needed
for either separator. Root owns independent review, source/corpus and
trajectory lanes, benchmark receipts, and authoritative atlas changes.
