# Theory406 independent marking review

This is a fresh skeptical advisory review, with `automatic_promotions = 0`.
The baseline and exact inputs are pinned in `input-freeze-v1.json`; the initial
repository commit is `ec655d1f74f8a27c28dcb94ac8e30dcf88662274`. Root alone
adjudicates atlas/grammar changes. The review did not rerun the complete
transport or write into root/source directories. Exact changed checks are in
`independent-checks-v1.json`; the distinct elliptic qualification is in
`independent-elliptic-v1.json`.

## Source theorem and cover normalization

The read-only source `1812.03964v5/source.tar`, member `intro.tex`, theorem
label `15.5.2018.2`, states the period factor
`(2*pi*i)^(n/2)/(n/2)! * (d-1)^(n+2)`. For the ordinary smooth sextic
surface this is `2*pi*i*625`. Its assumptions are ordinary projective
smoothness and a complete intersection with the stated homogeneous ideal.
It supplies no weighted-projective formula directly.

The adapter does meet these assumptions. On the ordinary sextic
`Y: y^6+u^6-P(t,z)=0`, a singular point would have `u=y=0` and
`P_t=P_z=0`, impossible for the square-free binary sextic. The map
`pi:Y -> S`, `V=y^3`, is finite of degree three. The inverse-image conic
has ideal `(y^3-B,u^2+A)` and the exact decomposition
`F=(y^3-B)(y^3+B)+(u^2+A)(u^4-Au^2+A^2)`.
The two defining equations form a homogeneous regular sequence. The curve
is generically reduced since `B` is not identically zero on the smooth
conic and `y^3-B` is separable in characteristic zero. The complete
intersection has no embedded components and is saturated, so its ideal
has the required interpretation, including at possible ramification points.

Ordering variables `(t,u,z,V)`, weighted Euler contraction gives
`Omega_S = t du dz dV - u dt dz dV + z dt du dV - 3V dt du dz`.
Substitution `V=y^3` gives exactly `pi*Omega_S=3y^2 Omega_Y`.
On `z=1` both volume conventions restrict with positive sign. Integration
over the pulled-back divisor then contributes the separate trace factor
`1/3`. Branch points do not change the generic degree or complex orientation.

Independent differentiation confirms the root determinant identities
`Jac=36 y^2 u(u^2-A) W`, `Hess=900 u^4 y^4 Hbin`, where
`W=B_t A_z-B_z A_t`. Multiplying by the pulled-back numerator `3y^2 Q`
and reducing modulo the full Jacobian ideal kills `u^5,y^5`. For `b=1`
the surviving numerator is `108 u^4 y^4 t^a z^(5-a) W`; for `b=3` it
is `-108 u^4 y^4 A t^a z^(3-a) W`. Thus the Hessian scalar is
`(3/25)rho`, and `625*(3/25)/3=25`, with the displayed negative sign
for `b=3`.

The reviewer rebuilt `rho` without the producer's Gröbner reducer: the
eight degree-eight multiples of `P_t,P_z` give a rank-eight matrix on
nine monomials, and its one-dimensional annihilator was normalized to
take value one on `Hbin`. All eight exact algebraic periods agree with
the producer. This also checks that Jacobian relations vanish, rather than
assuming a numerical fit. Hyperplane periods vanish because the pulled-back
residue is primitive on `Y`, and `pi*h` is its ordinary hyperplane class.

## Affine reduction and endpoint signs

Use the transverse coordinate `w=V^2+u^6-P`. The ambient form becomes
`Q dt du dw/(2V w^2)`. Differentiating its coefficient with respect to
`w` gives `-Q/(4V^3)`, fixing the double-pole residue sign and factor.

On the product cover `u=f^(1/6)r`, `V=f^(1/2)s`, `s^2=1-r^6`, the
ordinary character form pulls back to
`x^j f^alpha dx * r^b dr/s`, `alpha=(b-2)/6`.
The double-pole version has the same closed twisted cycle with
`f^(alpha-1)` and `s^-3`. Meromorphic continuation of the beta integrals
gives, for `q=(b+1)/6`,

`B(q,-1/2)/B(q,1/2) = -2(q-1/2) = -2alpha`.

Combined with `-1/4`, this gives `alpha/2`. This is a cohomological
continuation statement on closed twisted cycles; the singular affine
integrand is not asserted to converge as an ordinary open real integral.
The exact reduction identity is
`q_a=(p+r')f+alpha r f'`, hence
`q_a f^(alpha-1) dx = p f^alpha dx + d(r f^alpha)`.
The reviewer used extended Euclid to reconstruct all eight reductions.

At the Fermat endpoint, `U=exp(pi*i/6)u`, `W=iV`, and
`u^b du/V = i exp(-(b+1)pi*i/6) U^b dU/W`.
This is exactly `exp((2-b)pi*i/6)`. The positive simplex substitution
has Jacobian `1/(5*6)=1/30`, giving the three-variable beta integral.
The ordered root differences contribute the fifth-root factor, the
`(b+1)` sixth-root factor, and the sheet factor `-2`. The inherited
source convention uses `dx dU/(2W)`; retaining that factor of two is
essential. These conventions agree with the literal Theory404/405 marked
cycles and do not choose a new abstract lattice isometry.

## Connection and certified transport

Differentiating `x^j f^alpha dx`, then subtracting `d(r f^alpha)`, gives
the row
`[alpha(x^j f_tau-r f_x)-r' f]/f`.
The reviewer reconstructed 24 exact row identities at the changed rational
path points `1/7,2/3,7/8`, using extended Euclid after specialization.
They agree with both frozen connection matrices. The finite roots cannot
collide on the real path: their fifth-root imaginary parts are distinct
for positive parameter, and their integer endpoints are distinct at zero.

The transport recurrence is correct for `q(z)Y'(z)=p(z)Y(z)`. The
denominator-polynomial term of degree `j` contributes
`q_j(n-j)B_(n-j)` to the coefficient determining `B_n`; its zero-derivative
`j=n` term can be omitted. Numerator degrees are at most 11 and denominator
degrees at most 10, so truncation at 352 does not truncate these rational
function polynomials in the disc-bound calculation.

The square ball used in the producer contains the complex disc of radius
`r=4|h|`. Every denominator enclosure excludes zero there. The row-sum
bound `M` therefore bounds the analytic matrix on this disc. Integration
along a radial segment and Grönwall give `||Y(z)||_infinity <= exp(Mr)`.
Cauchy's estimate gives each Taylor-tail entry the stated bound
`exp(Mr)(|h|/r)^(N+1)/(1-|h|/r)`. Adding a square containing this error
disc and multiplying interval matrices propagates truncation and rounding
errors. The final basis conjugation preserves the literal marking.

This is a written analytic proof plus exact and ball computations, with
trusted Sage/Arb arithmetic. It is not a Lean proof. The complete 512-step
transport was not replayed, because no changed transport dependency or
failure signal was found. Frozen matrices were reparsed outward and used
in an independent endpoint/comparison reconstruction.

## Why integer isolation proves the divisor coordinates

For a smooth conic `R`, `h.R=2`, `R^2=-2`, `h^2=2`; thus
`d=R-h` has square `-4`. The sheet conjugate `R'` satisfies
`R+R'=2h`, and the actual involution sends `R` to `R'`, hence sends
`d` to `-d`. These are geometric existence and integrality inputs.

The inherited compact-pair argument is needed, not just a rational
eigenspace calculation. Its two boundary curves are individually invariant;
`d` has zero integral intersection with them. The exact pair sequence and
vanishing `H1` of the boundary identify this integral orthogonal complement
with the image of the affine homology. The affine intersection form is
nonsingular, so the map is injective and the lift is unique. Therefore its
lift is integrally anti-invariant. The exact inherited lattice computation
identifies the full affine anti lattice with the displayed anti8 inside K.

The reviewer rebuilt the phased beta endpoints and the real eight-by-eight
period matrix from frozen transport enclosures. Its determinant excludes
zero; solving with independently computed conic targets isolates
`(0,0,-1,0,-1,0,0,0)`. Independent integral existence means the actual
coordinate vector lies in these intervals. There is exactly one integer
per interval, which proves equality. Residual containment and the norm
alone would not justify it. Both characters pass; the second character
is a consistency control and shares the residue/marking conventions.

Omitting the trace, dividing by three twice, or omitting the source625
factor is rejected by exact norm or failure of integer isolation. Reversing
the sheet gives the negative vector and fails against the original fixed-sheet
target. A simultaneous reversal of every convention would not be detected
by a norm test; the explicit source and Pham conventions fix that ambiguity.

## Expanded conic orbit

The model identities were independently proved over each degree16 field
in the form `B^2-g^2 Abar^3=P`, with `A=c Abar`, `c^3=g^2`.
This proves containment for every exact embedding and every cube root of
`g^2`, rather than deducing it from a zero-containing numerical residual.
The ternary conic discriminant is `c^2(bbar^2-4abar)`, nonzero in both
fields; all these conics are smooth and have multiplicity one. The displayed
homogeneous automorphisms preserve the surface exactly and take these curves
to actual curves with the claimed equation transformations.

All 96 saved distinct coordinate vectors have norm `-4`, agree with their
original16 coordinates, and lie in their isolating intervals. Independent
integer Smith computation gives rank eight with eight unit invariants.
Consequently the displayed actual conic differences generate the entire
integral anti8. This statement is about this explicitly embedded collection;
it does not identify the old eight Hensel-labelled roots in one historical
complex marking. The first seed's rank-four orbit remains valid bounded
evidence, and is not overwritten by the broader result.

## Elliptic square and inherited numerical correction

Both determinant-one factor changes in the current Theory406 receipt were
reconstructed from complete two-row periods. The old originalC holomorphic
rows agree with exact-root computations; all eight de Rham period entries
intertwine under the declared changes. The tensor change satisfies
`S^t G S=G`; exact reconstruction gives `Cnew=S^-1 C`,
`Cadjointnew=Cadjoint S`, the two degree12 identities and the same kernel.
A changed original16 vector and wrong-transpose controls pass/reject as
appropriate. This compares actual bases; it asserts no isogeny or equality
between the two elliptic period lattices.

The review found an inherited precision bug in the Theory405 integral-history
producer, specifically the Eomega tuple with Python integer `a2=0`.
`z+a2/3` coerces an exact QQbar root to `ComplexDoubleField` because
`0/3` is Python float zero. The printed 384-bit balls therefore enclose
periods of the rounded roots, not the exact cubic. The determinant check
does not detect this: a perturbed cubic still has the Legendre determinant.
The old independent Theory405 review already recomputed correct 512-bit
periods using exact QQ coefficients, but did not compare these against the
producer enclosures. Those correct values agree with the originalC receipt.

The current Theory406 elliptic composition uses `QQ(0)` and is unaffected.
The inherited Eomega numerical receipt requires the separately pinned
append-only correction. Old bytes remain historical evidence; the invalid
enclosure must not remain the current numerical authority for ordinal83.
The completed originalC, its exact matrices, and the new conic comparison
have no changed dependency from this correction.

## Per-root qualifications and successor obligations

* **83:** accept the exact determinant-one elliptic basis/C square on the
  stated fixed fibre, with the inherited Eomega interval correction. Compact
  cochain/de Rham products, all named NS columns, family marking and full
  compact134 comparison remain pending.
* **88:** accept the actual oriented sheet at the explicitly declared complex
  embedding and the expanded anti8 geometric comparison. This supplies a
  concrete comparison datum for the historical convention; it does not define
  the unspecified convention retrospectively. The eight old Hensel labels,
  minimal joint compositum and compact gluing remain separate.
* **89:** accept the receiver-local actual anti8 geometric generation and,
  once its own service controls pass, the bounded signed-divisor constructor
  on that component. The invariant NS directions, all18 named columns,
  full134 adapter, compatible families, special84 receiver, original octic24
  excess and independently requested historical product cycles remain open.

The branch-line/resonant-character idea is a successor question, not an
established comparison. At `b=2`, alpha is zero, so the present modular
inverse reduction dividing by alpha is unavailable. A relative/resonant
comparison needs its own actual basis, residues and marking; reusing b1
or b3 would violate the receiver guard.
There is also a precise target distinction: these branch lines are
sigma-invariant. They can address the compact sigma-invariant rank-six
NS part, or its affine rank-four portion after the boundary directions.
They cannot give the remaining tau-plus algebraic rank-four part of the
sigma-noninvariant K. Indeed an invariant vector in
`ker(1+sigma+sigma^2)` is killed by three and is zero in the torsion-free
lattice. The two occurrences of rank four must not be conflated. The b2
character is itself sigma-invariant, consistently with the former target.

The finalized catalog and service passed a separate consumer check after
the mathematical comparison. All 96 expanded ideals were independently
reconstructed by monomial actions in the exact cyclotomic coefficient field
`Q(zeta24)`; their model/root bindings and original coordinates match the
orbit. The saved integer right inverse satisfies `V^t R=I8`, and the
original16 coordinate map and projector satisfy their exact identities.
The class represented by output is `sum q_i R_i-(sum q_i)h`; its hyperplane
correction is indispensable and is present. Sixteen raw CLI controls cover
new rational/integral inputs, opposite sign, mixed and pure invariant inputs,
zero, malformed requests, forbidden historical labels and a detached mutated
catalog. Every output class was independently summed exactly. The service
accepts a general original16 input only to construct its anti projection;
it reports the invariant residual and sets `complete_requested_class=false`
when that residual is nonzero. The frozen service is acceptable as a
separately callable bounded constructor with these guards.

The inherited numerical correction is pinned by
`inherited-elliptic-erratum-v1.json`, which references the independent
768-bit corrected producer/receipt in `../review-integral/`. The exact
affected historical record is `t405-discussion-geometric-cochain-comparison`,
ordinal83. Root must adopt this qualification without rewriting the old
receipt. The correction does not invalidate the completed originalC or
the current Theory406 basis square.

No general Hodge conjecture, native composition, unbounded algebraicity
recognition, historical orientation coercion, full compact marking, or
family theorem follows from this review.
