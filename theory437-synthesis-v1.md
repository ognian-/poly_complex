# Theory437: exact marked cycles, ambient octic primitivity and a K3 quotient frontier

This campaign advances all three questions in the user-authorized paper detour
from commit `b7f6a8ba2fc1936b68502fadd0a290aa470845cb`. The main paper artifact is
the [independently reviewed manuscript v2](campaign-code/theory437/paper/manuscript-v2.md).
It now includes the octic ambient integral splitting, arithmetic descent and an
exact moving-cycle reconstruction. It remains a draft; internal review establishes
neither exhaustive novelty priority nor the user's satisfaction or submission.

## Marked classes now have actual equation recipes

For the original marking put `v1=A+C−D`, `v2=B+C+D`. On the retained smooth
Theory418 branch, with the specified central sheet, the actual cycles satisfy

    Z=e[S_D]=−8v1+8v2,       Z'=rho_q*Z=−8v1−8v2.

Thus every rational target `delta=p v1+q v2` has the exact representative

    delta=((q−p)/16) Z−((p+q)/16) Z'.

The construction translates the inherited saturated seed ideal through the
512-element phase group and four rho_q cosets, giving at most2048 finite ideal
specifications. The basis-target coefficient denominator bound is16384; arbitrary
rational targets retain their input denominators. Containment, dimension and
generic multiplicity use the actual seed, while flat continuation preserves the
marked equality on the retained smooth cover. These are equations-and-coefficients
recipes, not newly expanded Gröbner bases or a general Hodge inverse.

The missing signs were determined geometrically. Pulling the old complete
intersection through the resolved cylinder produces an explicit curve
correspondence. Chow localization restricts discarded boundary terms to factor
divisors, which have no mixed H1 contribution. Polarized degrees of actual curve
maps then give rank-two traces and coordinates `(-8n,8n,0,-8m)` for the central
CM map `m+n phi`. The moving map is specifically `phi−2`; all four of its common
sheets lie in V1. Arbitrary central CM maps need not lie in that plane.
See the [full derivation](campaign-code/theory437/root/curved/marked-cycle-derivation-v1.md).

A further bounded probe gives Smith factors8,16 and index128 between the two
named lattices of rational classes. Each basis vector needs denominator16 in its
unique expression using this fixed cycle pair. This does not identify the
ambient integral Betti lattice or prove optimal denominators among all cycles.
The four central sheet classes sum to zero, so their unweighted average cannot
provide a nonzero representative. Their arithmetic descent action remains open.

## Actual topological periods prove ambient primitivity

The rank-eight primitive S orbit retains Gram `1024 I8` and discriminant `2^80`.
Eight actual integral Pham cycles now pair with this basis as the identity matrix.
Therefore its lattice is saturated in the full ambient integral cohomology within
its rational span. This is stronger than the earlier saturation inside the
rank-36 residual lattice.

The comparison constant is derived by pole-three reduction, simplex integration
and Gamma duplication/reflection, with an independent plane normalization
control. No polynomial coefficient lattice is substituted for the Betti lattice.
The class `b000/2` demonstrates why this matters: it has even integral square256
and integral pairings with every class of the actual rank-36 Aoki lattice, but
an integral Pham cycle pairs with it as1/2.

Arithmetic conjugation of the actual cycle equations gives explicit integral
Galois matrices. The Q-invariant lattice has rank2 and Gram `2048 I2`; half of
the actual full transfer cycles represents its two generators over Q with
rational coefficients. The five subgroup transfer indices are1,4,16,4,4.
These do not classify the image of all integral Chow cycles over smaller fields.
See the [period and descent proof](campaign-code/theory437/octic/ambient-pham-and-descent-proof-v1.md).

Another receiver distinction is now settled: the unpermuted rank-eight S orbit
has zero image under the old marked projector, whereas the separately permuted
surface has the inherited projection `4A`. This is a rational cohomology
statement, not Chow vanishing. The larger residual lattice's saturation,
arithmetic action and full marked comparison remain live; its field is
`Q(zeta8,c)`, `c²=zeta8+zeta8³`, not automatically the smaller S field.

## Full K3 lattices and a concrete positive quotient route

For the actual cyclic-four quotient `q:S_a⇢Q_a`, all of Piroddi's ambient gluing
classes are essential. They give the literal integral pullback onto the invariant
lattice. Since `det NS(Q)=9`, an integral splitting at2 and the quotient norm
force `[T(S):q*T(Q)]=1`. The finite discriminant form then determines

    T(Q)=U⊕U(3),       T(S)=U(4)⊕U(12).

The latter has determinant2304 and Smith factors4,4,12,12. Its discriminant
length excludes S from being the Kummer of any abelian surface and excludes a
Shioda–Inose structure on S in Morrison's sense. On the other hand, the primitive
embedding of T(Q) into U³ supplies a Shioda–Inose structure on Q and an abelian
surface with `NS(A)=U(3)`. Hence a degree-eight rational map `S⇢Km(A)` exists.
The two elliptic rays of NS(A) suggest an actual addition map of degree3, not9.
Their donor identification and equations remain missing.

These lattice claims require `E_plus` not isogenous to `E_omega`. Nonintegral
rational j is only a sufficient certificate used by the finite checker. CM by
another field need not violate nonisogeny; isogenous rank-jump fibres are separate.
See the [integral proof](campaign-code/theory437/k3/integral-lattice-proof-v2.md)
and the [precise current qualification](campaign-code/theory437/root/mathematical-admission-v1.json).

The successor received a real initial pass: on the actual Q,

    iota(r,x,y)=(a²/r,a⁴x/r⁴,−a⁶y/r⁶)

is an explicit symplectic involution with eight fixed points for every smooth
`a≠0,±1`. Its invariant field has equation

    v²=(u²−4a²)(X³−(u−1−a²)²).

Its specific Kummer identification is not proved. The next exact test is the
Weierstrass model obtained with `d=u²−4a²`, `x'=dX`, `y'=dv`: verify the expected
`I0*,I0*,IV,IV*` fibres, torsion-height constraints and integral quotient index.
The [candidate route](campaign-code/theory437/review-math/successor-route-advisory-v1.md)
retains those unresolved steps rather than treating the lattice existence theorem
as an equation-producing identification.

## Search, review and recurrent lanes

Ten new reviewed records and three separately callable services bring totals to
4351 records and435 services. Nineteen base current qualifications and four later
refinements preserve historical evidence. Current manual/configuration aliases
use Theory437 v2. Independent runtime review exercised55 v1 public calls and six
targeted v2 calls, including changed valid inputs, hostile rejection, the repaired
Theory421 route and exact registry preservation. The new recipe binds its seed,
nested parameter data and imported checker before and after execution.

Native declarations remain436 rules/443 interfaces, with no new constructors.
However direct native417 execution fails an inherited live-policy hash check
under both436 and437 configurations. This is an intentional authority gate;
archived policy substitution would bypass it. The separately verified reviewed435
and checked-service routes work. A specific versioned policy-migration question
is retained, and the [manual](theory437-search-manual-v2.md) states the limitation.

Fresh blind sentinels covered all four benchmarks before source-conditioned work.
Hodge receives the results above; categorical-Kähler, discrete-Lie and
condensed-perfectoid have compact no-change receipts because their actual missing
adapters were not supplied. Orthogonal reopening, exact-source, adapter/surprise
and independent skeptical roles ran. Paper-to-execution received a conservative
10/30 estimated substantive units; writing and administration are excluded.

The trajectory lane retains three inherited construction families, useful partials
and exact hostile outcomes. The two successor probes are related companions,
not independent training examples. No model or reinforcement training ran, and no
holdout score or equal-checker-budget superiority is claimed. No new Lean theorem
or automatic promotion is asserted.

## Persistent successor and closure

Two exact questions are answered: the specified rational marked-cycle recipe and
the guarded K3 construction/comparison contribution. Their stronger unfinished
facets are registered as two successor questions. The rank-36 octic residual
question stays partial. Five substantive attempts include the two real initial
successor passes; three registrations also retain the native migration issue.

The closure handoff conserves6060 events and492 commitments, with279 pending:
three active mathematical questions, all275 original deferred questions, and one
new operational migration. All276 watched handoffs are retained; deferred
questions receive no execution credit. The [persistent backlog](theory437-discovery-backlog-v1.json)
and [next scope](planning/after-theory437/README.md) carry every original facet
and the full return frontier. The paper detour continues until the user considers
the paper satisfactory. Theory438 is not opened by this campaign's closure.
