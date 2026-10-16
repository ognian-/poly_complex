# The marked octic inverse on its smooth isogeny branch

Candidate proof version2 for independent review. Version1 is preserved; this version adds the necessary relative Neron-extension and finite-flatness argument. This consumes Theory296 relative
existence, the actual Theory418 moving equations and the Theory421 marked
comparison; none is reopened as an unproved existence assertion.

## The exact smooth parameter domain

Put D1=ell^2-3, D2=ell^2+12ell+9 and use the actual functions

    u=-(ell^2-2ell-5)(ell^2+2ell+3)/D1^2,
    u_t=(ell^2-42ell-45)(ell^2+2ell+3)/D2^2,
    lambda^2=-2D2/D1.

Let U be the projective ell-line with infinity and the roots of
(ell+1)(ell-3)(2ell+3)D1D2 removed. These are eight distinct geometric points.
The exact factorization gives

    u^2-1=-16(ell-3)(2ell+3)(ell+1)^3/D1^4,
    u_t^2-1=-16(ell+1)(ell-3)^3(2ell+3)^3/D2^4,
    v=8/D1, w=8(ell+1)^2/D1,
    b=64(2ell+3)/D1^2, b2=64(ell-3)(ell+1)^3/D1^2.

All base denominators, isogeny kernel guards and elliptic discriminants in
the actual moving construction are units on U. Adjoin lambda,d_s,d_t with

    lambda^2=-2D2/D1,
    d_s^8=4/(u^2-1), d_t^8=4/(u_t^2-1).

This is a finite etale cover of U in characteristic0. Choose the connected
component with ell0=-1-omega, lambda0=omega-2 and the retained d_s=d_t at
the origin. On it s=u*d_s^4, t=u_t*d_t^4 are regular, and
s^2-4=4/(u^2-1), t^2-4=4/(u_t^2-1) are units. Hence the actual native
curves and fourfolds are smooth. This supplies the whole stated parameter
domain, not just a formal jet or an unspecified sufficiently small open set.

Every omitted point has a genuine reason relative to the affine native
family: D1=0 gives s^2=4; D2=0 gives t^2=4. At ell=-1,3,-3/2 and infinity
at least one native parameter has a pole (in fact both do). Thus no omitted
base point is merely an unnoticed removable formula pole inside this
affine smooth family. This classification does not resolve the singular
native fibers or a chosen compactification at infinity.

## Flat equation cycles and marking transport

Over the selected smooth cover the degree16 curve maps and degree6 isogeny
of Theory418 are actual relative morphisms. Here is the extension argument,
which is necessary to justify the entire stated base. The two smooth elliptic
families are abelian schemes and hence are their Neron models over this smooth
base curve. Their generic curve maps extend uniquely from the smooth native
curve families by the Neron mapping property (Milne section17, pinned in the
root source manifest). The generic isogeny extends in the same way, and its
homomorphism identities extend by separatedness. For each extended curve
map, pullback of a relatively ample divisor has constant degree on the
smooth proper source family; its generic degree is16 (respectively6 for the
isogeny), so no fiber map becomes constant. The maps are therefore proper
and quasi-finite, hence finite. Source and target total spaces are regular
surfaces over the smooth base curve; the dimension equality and
Cohen--Macaulay source give flatness by the local finite-map criterion.
Thus the curve maps are finite flat of degree16 and the isogeny of degree6
on the whole declared base. This does not infer a relative morphism from
fiberwise rational extensions alone. Their graph pullback D in
C_s times C_t is finite flat of degree16 over C_s, and therefore flat over
the base. Its fiber is the inherited Cartier divisor, generically reduced
on every component, of bidegrees16 and96. The associated projective-line
bundle gives the proper joining map into the native fourfold. Each fiber
map has generic degree1 on every component, by the same literal inverse
coordinate triples used in Theory418.

Alternatively, take the scheme-theoretic horizontal closure of each generic
ruled surface in the projective native family. Its structure sheaf is
torsion-free over every local base DVR: contraction of a generic ideal
contains f whenever it contains a nonzero base multiple of f. Torsion-free
over a valuation ring is flat (Stacks tag0539). Thus these are explicit flat
closures over the whole selected smooth curve. Fiber fundamental cycles
include their scheme multiplicities. Proper pushforward commutes with
specialization (Stacks section62.4), so their fibers have the same cycles as
the joining construction. This avoids assuming that raw cleared equations
specialize to their intended saturated ideal.

For an affine base chart A with fraction field K, the exact closure ideal is
I_K intersect A[X0,...,X5]. It is a finite, effective ideal prescription:
compute a Groebner basis over K, invert the finite product f of all
coefficient and reduction denominators, clear denominators, and contract
from A[1/f][X] by f-saturation. Then impose projective saturation. The
normalized base and the actual rational maps are specified above, so this
is an equation algorithm with a proved target. No expanded minimal basis,
runtime bound or minimal coefficient field is claimed. The source code
checks the crucial hostile examples: (a*x) has generic closure (x), while
specializing (a*x) first gives a spurious whole fiber; x^2-a*y^2 is already
flat, and its special cycle has multiplicity2, which reduction of the
special ideal would incorrectly erase.

Apply all64 retained line substitutions and the actual1024 signed projector
actions fiberwise. Their coefficients and diagonal automorphisms are
constant over this family. The resulting signed rational cycle families
C0,C1 have locally constant rational cohomology classes. At the retained
Fermat point Theory421 proved, for sigma=tau=1,

    v0=(-C0-C1)/16, v1=(C0-C1)/16.

Uniqueness of flat transport now proves the same equations throughout the
selected connected branch, where v0,v1 mean the transport of those actual
origin classes. The other retained branch signs use their own verified
constant2x2 matrices. This constructs global invariant sections of this
rank2 subsystem on the chosen cover; it does not select a trivialization of
the full rank24 integral local system or an unmarked descent through every
deck transformation. No arbitrary cohomological classes are inferred from
two pairings: membership and the origin comparison are inherited geometric
inputs, and flatness transports that already proved identity.

## Explicit uniform bounds on this recipe

For a requested class r*v0+s*v1, with exact rational r,s and retained branch
signs, the two cycle coefficients are

    c0=(epsilon*r+eta*s)/16,
    c1=(-eta*r+epsilon*s)/16, epsilon,eta in {+1,-1}.

The line coefficients are +/-c0/32 or +/-c1/32, with32 occurrences of each
before zero coefficients are discarded. Each has1024 signed projector terms
of absolute coefficient1/1024. Each support has degree896, preserved by
flatness and the projective automorphisms. Therefore:

* At most65536 raw supports occur, each of degree896.
* If r=A/D and s=B/D with integers A,B and D>0, multiplication by2^19*D
  clears every displayed cycle coefficient, producing an integral signed
  algebraic cycle. Repeated supports may be combined afterwards.
* The sum of absolute rational coefficients times support degree is at most
  896*(abs(c0)+abs(c1))=112*max(abs(r),abs(s)).
* The cleared integral signed cycle has total positive-plus-negative degree
  at most58720256*max(abs(A),abs(B)).

These are effective construction bounds, not optimal bounds or the index of
the algebraic lattice inside the full integral Hodge lattice. In particular
2^19 is not claimed to be necessary, and the original24 compact Pham and
integral saturation comparisons remain unresolved. Exact changed rational
inputs on all four retained branches verify the coefficient bookkeeping.

## Remaining receivers

The original Theory294 unprojected(2,2,4) complete intersections have a
different ambient correction problem; the degree896 supports do not replace
them. A selected-sector cohomology inverse does not establish rational
equivalence of arbitrary total/strict-transform cycles, nor their exceptional
Chow corrections. Singular native fibers require degeneration and limiting
cycle/marking data beyond this smooth-curve proof. General marked-class
reconstruction, optimal degrees, certified period precision, the original24
integral lattice and full-family monodromy remain persistent questions.
What changes here is a verified marked equation recipe on an explicit
moving smooth branch, together with uniform bounds for that recipe.
