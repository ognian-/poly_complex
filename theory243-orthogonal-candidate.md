# Theory 243 orthogonal candidate: the minus-one complement through a Fermat octic surface

**Advisory, not an atlas/grammar promotion.** Baseline commit
`6632a508ba811069a8664abfb6f91b3c71addf58`; inherited local model,
rank-49 Chow projector, and Mellin guard are in
`theory242-fold-projector.md` and `theory242-mellin-fourier.md` (SHA-256
`a317ff4f6609d09e15216b2f0736bebddc91bf0518b756e1e7e52bd938b854cb`,
`cdcca388d014e9b3b9e93d75504f497a2656dac4a793d39c56948a294155ac6c`).
The independent integer checker is `theory243-orthogonal-candidate.py`.

## Exact local Hodge classification

Put `g=y1^8+y2^8+y3^8+y4^8`, `f=x^2+g`, and
`S={g=0} subset P^3`.  The weighted monodromy of `F={f=1}` is
`sigma:(x,y)->(-x,zeta*y)` for `zeta^8=1` primitive.  Thom--Sebastiani
identifies the `sigma=-1` part with the `zeta`-monodromy invariants in
`H^3({g=1},Q)`.  The finite etale quotient
`{g=1}/mu8=P^3\S` and the localization/Gysin sequence give a rational
Hodge-structure identification

`E H^4(F,Q) = H^4(F,Q)_{sigma=-1} ~= H^2_prim(S,Q)(-1)`.

The mixed-Hodge Thom--Sebastiani step uses the `x^2` reduced `H^0`
sign line; it is not inferred from monodromy eigenvalues alone.  An
independent spectral check gives exponents `1/2,3/2,5/2` for the three
bands below, matching Hodge types `(3,1),(2,2),(1,3)` and weight four,
so the Tate twist and grading are fixed.  The mixed-Hodge join theorem
is in Scherk--Steenbrink, *On the mixed Hodge structure on the cohomology
of the Milnor fibre*, section 8, Theorems 8.2 and 8.11
([primary PDF](https://webhomes.maths.ed.ac.uk/~v1ranick/papers/steenbrink3.pdf)).

The last isomorphism is **cohomological**; it is not yet an algebraic
correspondence from the surface to the original octic fourfold.
The homogeneous Fermat character lines over `Q(zeta)` are indexed by
`a=(a1,a2,a3,a4) in {1,...,7}^4` with `sum(a) == 0 mod 8`.
They are one-dimensional.  For `sum(a)=8,16,24`, they have Hodge types
`(3,1),(2,2),(1,3)` after the Tate twist, of respective dimensions
`35,231,35`.  Thus `dim_Q E=301` and the inherited rank-49 Chow summand
leaves `252=35+182+35` Hodge dimensions, as Theory 242 recorded.

The **rational Hodge** subspace is smaller than the 231-dimensional
complex `(2,2)` band.  Galois acts on character labels by
`a -> [u*a]_8`, `u in (Z/8)^times={1,3,5,7}`, with representatives
in `{1,...,7}`.  A rational orbit is entirely `(2,2)` iff
`sum(a)=sum([3*a]_8)=16`; the `u=7,5` tests then follow by complementation.
Exact enumeration gives 175 such character dimensions, distributed among
39 four-element, 9 two-element, and 1 one-element Galois orbits.  By the
Lefschetz `(1,1)` theorem, these are precisely
`NS(S)_prim tensor Q(-1)`; in particular `rho(S)=176` including the
hyperplane class.  No one-dimensional complex character line is being
called individually Q-rational.

Let `P49` denote the inherited rational Chow projector inside `E`.
The following subtraction uses the explicit guard that its realization
on *this same local limit-MHS* is a Hodge idempotent with a rank-49
Tate-type image; a mere vector-space rank-49 inclusion is insufficient.
Under that inherited Chow-realization guard, the
polarized rational Hodge structure `E` splits into a rank-175 rational
Hodge part `A` and a rank-126 part `N` with **no rational Hodge classes**.
A Hodge morphism `N -> im(P49) ~= Q(-2)^49` vanishes, so `P49` kills `N`.
Therefore the unresolved `E-P49` has an exact rational-Hodge rank 126
and non-Hodge rank 126.  The latter has Hodge dimensions `(35,56,35)`;
the former is pure `(2,2)`.  The 56 complex middle character lines in
`N` are not rational Hodge classes: their Galois orbits also contain
outer-type lines.  The 126 non-Hodge dimensions comprise those 56 plus
70 outer dimensions.  This proves neither transcendence nor global
nonalgebraicity of the complement.

For an audit of the orbit arithmetic, all 81 Galois orbits have signatures
`(n_8,n_16,n_24)` with counts
`(0,4,0):39`, `(0,2,0):9`, `(0,1,0):1`,
`(1,2,1):28`, `(2,0,2):3`, `(1,0,1):1`.

## Actual Fermat lines, and the exact 78/48 separator

For the pairing `(12)(34)`, let
`L_{lambda,mu}={y1=lambda*y2, y3=mu*y4}` in `S`, where
`lambda^8=mu^8=-1`.  These are 64 actual algebraic lines.  Their
intersection Gram matrix, indexed by `(lambda,mu)`, is
`G=-8 I_64 + J_8 tensor I_8 + I_8 tensor J_8`: the diagonal is
`2-8=-6` by adjunction; two distinct lines intersect once iff exactly
one label agrees.  With `H` the hyperplane class, primitive classes
`L-H/8` have Gram matrix `G-J_64/8`, which has eigenvalue `-8` on
`Aug(Q^8) tensor Aug(Q^8)` and zero on the other 15 dimensions.
Its exact rank is 49, checked by an integral tensor eigenbasis in the
companion script.  Character support is exactly
`a1+a2=a3+a4=8`, a 49-element packet.

The three coordinate pairings each supply one such algebraic 49-packet.
Any two packets meet in 7 character lines and all three meet in 1, so
their primitive union has dimension `3*49-3*7+1=127`.  Thus, **on S**, the
other two pairings give 78 additional algebraic character directions
beyond one fixed pairing.  The remaining 48 rational Hodge character
directions are absent from every line pairing; they are the 24
permutations of `(1,4,5,6)` and the 24 permutations of `(2,3,4,7)`.
They are algebraic divisor classes on `S` by Lefschetz `(1,1)`, but this
argument does not exhibit individual curves representing them.

The 78 are **not merely candidate classes on S**: explicit lines and
their exact Gram rank prove algebraicity there.  Yet the equality of the
inherited *global/semistable* Chow `P49` image with this one Fermat-line
packet under the cohomological Thom--Sebastiani map is a missing
native-realization comparison.  Accordingly, the formula
`126=78+48` describes the Fermat-surface character ledger relative to
one fixed line pairing, not an already-proved decomposition of the
original octic's `E-P49` Chow complement.  Without that comparison, the
projection of the line union to `E-P49` has dimension between 78 and 126.

There is a concrete local-cycle test: the affine Milnor fibre `F` contains
the algebraic surfaces
`{x=+1, y1=lambda*y2, y3=mu*y4}` and
`{x=-1, y1=lambda*y2, y3=mu*y4}`.  They are cones over the above lines.
They exchange under `x -> -x`.  But their Borel--Moore cycle-class map
to `H^4(F,Q)` must be checked against the Thom--Sebastiani/Gysin
identification before assigning the Gram rank 127 to native local
algebraic cycles.  A nonzero exact period/intersection pairing with a
dual Milnor basis or an explicit algebraic correspondence would close
this local step.  Lifting it through the actual semistable model to a
global smooth octic is a further, independent step.

## Independent analytic observer, not a realization theorem

Theory 242's 64-phase Mellin--Fourier packet separates its selected
49-character slice.  The same difference-ray calculation extends
locally to all 301 `sigma=-1` characters.  For
`P_a=product(y_i^(a_i-1))` and phases `m=(m1,m2,m3,0)`, the product
rapid-decay integral is

`L_m(P_a;lambda) = K_a zeta^(m1*a1+m2*a2+m3*a3)
                    lambda^(-1/2-sum(a)/8)`, where
`K_a=Gamma(1/2)/8^4 * product_i((1-zeta^a_i)Gamma(a_i/8)) != 0`.

Since `sum(a)=0 mod 8`, `a4` is uniquely determined by `(a1,a2,a3)`.
The 512 addressed phases `(m1,m2,m3)` therefore Fourier-separate every
one of the 301 monomial coordinates at `lambda=1` (inverse coefficient
`1/512`).  Fibre periods have powers `t^(1/2),t^(3/2),t^(5/2)` on the
three bands, all with sign monodromy.  The unweighted phase average is
zero on all 301.  This is a **complex local analytic observer** of the
rank-252 residual, not a rational cycle map, global filtered comparison,
or Fox-H packet: no Mellin--Barnes contour or pole-separation chamber
has been supplied.

## Hostile controls and successor test

* Do not identify 231 complex `(2,2)` dimensions with 231 rational Hodge
  classes; 56 fail Galois-orbit closure.
* Do not identify a cohomological Thom--Sebastiani isomorphism with an
  algebraic correspondence or with the inherited global Chow projector.
* The Fermat lines are algebraic over a cyclotomic extension of Q, hence
  integral Betti classes over C; this does not assert that each line is
  defined over Q or that all 48 extra divisors are explicit.
* The diagonal-character splitting uses `Q(zeta8)` for eigenlines; the
  175/126 subspaces and (under its same-MHS realization guard) `P49` are
  Q-structures.  No integral saturation,
  2-primary descent, grading shift, or sign orientation is erased.
* A Work2/RDIC native filler needs its own carrier/incidence and
  admissible analytic deformation.  A zero phase average, rank equality,
  or formal Fourier inverse is not such a filler.

The strongest next falsifier is to compute the Borel--Moore class map of
the explicit local affine planes, then compare its 49-packet with the
semistable labelled difference lattice in one family.  Failure of either
map leaves the 175/126 Hodge classification intact but blocks algebraic
promotion to the global octic.
