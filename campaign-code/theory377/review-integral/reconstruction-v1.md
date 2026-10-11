# Fresh skeptical integral review

This is an advisory review of the five sealed integral-history candidates,
the two root candidates, the arithmetic service, trajectory diagnostic, and
the integral commitment packet. It admits nothing. Root remains the sole
admission authority, with automatic_promotions = 0. The accompanying JSON
pins the exact reviewed inputs and independently computed controls.

## Integral degree two

I reconstruct the feasibility equivalence as follows. An H-invariant integral
cellular cochain is an integral cochain on the quotient grid. Translation
preserves every cell orientation and has no nontrivial open-cell stabilizer.
The quotient is the three-skeleton of the quotient torus with period lattice
L = Z^n + H/N. Attaching the higher cells changes neither the degree-two
cocycle condition nor H2. Thus a prescribed period form has an invariant
representative precisely when it belongs to the integral exterior dual of L.
Pairing the generators e_i and h/N gives N|Ah and N^2|h^T A k. The first
condition makes the second independent of representatives modulo N.

For maximum order, put K = ker(A mod N). The pairing h^T A k/N^2 is
well-defined on K. Every feasible H is isotropic and conversely. If R is
its radical, the perfect finite pairing on K/R gives
|H| <= |R| sqrt(|K/R|). In a normal-form block dJ, write
g = gcd(N,d) and delta = gcd(g,d/g). The block contributes g^2 to |K|
and delta^2 to |R|, so g delta = gcd(N^2,d) gives the proposed bound.
Coordinate subgroups of orders g and delta attain it. Each zero direction
contributes N. A maximizing H contains R and has Lagrangian image in K/R.
This argument covers arbitrary diagonal subgroups; blockwise testing alone
would not have established that upper bound.

Every feasible subgroup is an exact stabilizer, with the stated finite
construction. The H-invariant edge-orbit indicators span all edge cochains
on the quotient graph. For any nonidentity quotient translation g, choose
a character chi with chi(g) != 1 and a coordinate i with chi(T_i) != 1.
A one-cochain in another coordinate j has nonzero (i,j) coboundary. Hence
(g-1)delta is a nonzero integer matrix, detected after extending scalars.
The polynomial family has distinct powers t^j, so no such g gives the zero
polynomial. There are at most m(|G/H|-1) excluded integer t values, and the
displayed interval has one more integer. This is existence with a finite
integer search, with no small-coefficient or polynomial-bit-cost assertion.

Orbit disintegration of a countable invariant probability law proves the
entropy bound and equality case, including infinite entropy. Equality forces
one orbit and a largest stabilizer. It concerns actual cocycles with atomwise
fixed periods, not cohomology classes modulo coboundaries or rational averages.

The service correctly implements dimension four. d1 is the gcd of the six
periods and d2 is |Pf(A)|/d1, with the zero/rank-two conventions handled.
Its subgroup size is a lattice index from maximal minors. I independently
compared it to a Hermite-basis lattice index and integrality of B A B^t/N^2,
then compared both with all 4,464 frozen actual cellular Smith outcomes.
The additional 280 cases include composite moduli, negative coordinates,
redundant generators and the trivial grid. Strict type/magnitude checks reject
the tested malformed inputs. None of this constructs the promised cochain
inside the public service. The explicit false cocycle/adapter flags and zero
native Source ports are essential, accurate authority boundaries.

## Polarized receiver

The enlarged-lattice Riemann-form condition is necessary by Chern-class
naturality. It is sufficient because compatibility and positivity remain
true on the same real vector space. A quotient line bundle with that Chern
class exists; the remaining difference is in Pic0 and is pulled back through
the surjective dual isogeny. This retains a choice of flat twist and descent
isomorphism. The proof does not furnish a canonical choice.

For E0^2, the real marking z=x-iy gives the stated positive convention for
3J direct-sum 9J. The first pullback divisor contains 0,1/3,2/3 and has sum
zero in E0; the second contains E0[3] and its nonzero points cancel in pairs.
Therefore the actual pullback is the given (3,9) product line bundle.
The degree is 3*9=27 and the intersection comparison is 54=27*2.
The matching cellular witness has order-27 stabilizer and a three-element
orbit. This supplies neither a CM19 mixed cycle nor a metric/history adapter.

The candidate record explicitly guards the dimension boundary: line-bundle
descent holds for g>=1, while the invocation of the reviewed n>=3 cellular
theorem is restricted to g>=2. Keep that qualifier when quoting the proof's
application paragraph.

## Native topology, attachments and history

The rank-one construction is an actual circle factorization. A saturated
primitive generator of an integral rank-one column lattice gives integral
v,w. The signed staircase has the correct endpoint and deck translation,
and additivity of oriented path chains proves every degree-two boundary
square. It follows geometrically that all higher homotopy actions vanish
for this constructed map. Restriction of coefficients through Z, whose
cohomological dimension is one, gives the global four-extension conclusion;
ordinary tensor exactness is not used. The displayed radial homotopy is
specific to the selected diagonal rank-one matrix. Its strict coordinate
difference avoids every cube center before the endpoint, while the endpoint
lies in the one-skeleton. The standard singular prism identity then applies
with shared face restrictions. This is not a cellular prism matrix for an
arbitrary rank-one map.

The attachment hostile is an actual map construction. In the 2-connected
universal cover, beta=(t0-1)d4C is a nonzero 16-term cycle representing pi3
by Hurewicz. Augmentation cancels it exactly. Relative pinching of the chosen
three-cell inserts this based sphere while fixing the boundary. Thus the
ordinary cellular matrices agree in all 1,215 columns, but the adjacent
four-cube boundary acquires -beta. Its nonextension is a statement about a
fixed partial map. It does not contradict the vanishing global pulled-back
cohomological four-extension class.

The native UT6 packet gives an 80-edge spanning tree and five independent
non-tree loops. I checked the literal edge endpoints and tree-generator
coordinates. The 46-letter commutator multiplies to I+E16, while the first
two coordinate loops give the torus relator image I+E13. It is an observer
of the free one-skeleton; torus two-cell descent fails. Nilpotence, lack of
unitarity and the absence of initialized recorder/F570 bindings remain.

For the affine source family, M(x,y)=x-y satisfies all three stated axioms,
f(x)=a*x+b has the stated inverse for every real a!=0, and
S(x,y)=a*x-y/a+b+b/a. Finite S-terms in variables and the distinguished
constant remain affine by structural induction. Products and exponentials
therefore cannot be generated on an open real domain. This proves the whole
specified affine nongenerator family, not classification of nonlinear pairs
or languages enlarged by solving equations, limits or independent operations.

## Original Work2

I rebuilt the increasing-axis cubical boundary independently of the old
Work2 implementation. All five frozen rows satisfy all 324 primal equations,
using all 486 primitive coordinates with omitted entries interpreted as zero.
All 85 periods, 755 closed lower-bound cuts, and every recorded exact sector
primal/dual certificate are checked against those incidences.

The three endpoints 0,4/27,1/6 share one integral J. Linear interpolation
therefore gives a real-parameter upper bound with plateau 1/54 and final
slope 1/8. Independently, a 27-cell compact cycle has constant half-integral
phase, and puncture7 has eight faces, integer initial period and slope one.
Their distances to integral corrections give lower bounds 1/54 and t/8
throughout the specified interval. This proves the continuum formula without
relying on a numerical optimizer or rational sampling. The exact sector
certificates support the stated tie split at 1/7. Arbitrary phase chambers,
unequal weights and unrelated circuit supports are not classified.

## Coverage, source intake and trajectory

The packet preserves 30 parents, 753 binding addresses, 260 distinct facets,
19 completed-input uses, and 22 global source-action ordinals. All referenced
source bytes match the 44 pinned primary anchors. Every binding retains the
full input pointer and original guard-alias pointer, including literal nulls.
The 260 facet rows use 26 distinct exact calculation arguments. These are
shared prospective producer tests applied to different receiver requests,
not 260 independent discoveries or completed constructions. Their actual
calculations and remaining operands are present; generic wording such as
"Apply this exact test" must be read with the accompanying evaluated equation,
not upgraded into an unexecuted future construction. Every compound original
parent remains pending. Selected primary foundations and the two source
passages underlying the native hostile and affine candidate were freshly read;
the anchor audit does not assert whole-paper independent theorem review.

The trajectory packet is accurately a deterministic environment diagnostic.
Two orders each consume ten checker calls and seven arithmetic calls, yielding
three accepted scoped computations, two useful partials, four invalid inputs
and one exact separator. It has one mathematical family, no trained model,
no training data ESS, and no scored temporal/lineage holdout. Feasible arithmetic
does not supply either the original Fold inverse or a polarized geometric
receiver. Nothing here establishes a learned ranking advantage.

Recommendation: no blocking mathematical issue found in the reviewed scope.
The full integral degree-two classification is eligible for exact local
clause closure after root adjudication. Keep the original compound facet and
all operation/metric/history adapter clauses pending; use the classification
as their new input. The other results are eligible only under their displayed
local receiver guards. No original parent, standing benchmark or source-to-
native adapter is closed by this review.
