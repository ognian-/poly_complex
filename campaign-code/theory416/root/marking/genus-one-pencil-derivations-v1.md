# Actual genus-one pencils from the cofactor constructors

This is a new use of the exact functions, on the same fixed K3 S at a=2.
The full primitive NS18 and the inherited rho=18 proof are essential
inputs (see Theory408 root marking derivations, lines29–33). Statements
excluding every section would be only relative to a sublattice without
that full-NS identification.

Twenty of the24 cofactor functions have divisor D−D' with D and D'
effective, disjointly supported and linearly equivalent, D²=0 and D
primitive in NS18. They give14 distinct positive fiber classes. The
four remaining functions have positive divisor square4 and fail the
genus-one receiver guard. They remain valid principal functions.

For the explicit relation number4,

    D=C0+C3, D'=C49+C65,
    f=F_4/(q49*q65), div(f)=D−D'.

Here F_4 is the actual17-row cofactor determinant expression already
proved to have its entire specified divisor. No approximate coefficients
or unproved period-kernel interpretation enter this construction.

The intersection computation gives D.D'=D²=0. Since the two divisors
share no irreducible component, every local intersection multiplicity
is nonnegative. Thus their supports are disjoint as subsets of S. The
canonical section of O(D') and its product with f form a pair of sections
with no common zero. They define a morphism S→P1 with fibers D and D'.
Equivalently the global rational function f has disjoint zero and pole
divisors. Written ambient quartic numerator/denominator expressions have
common fixed components; cancellation as sections is essential. The raw
ambient pencil without that cancellation is not the fiber scheme.

The Stein factorization has a smooth curve B with H1(O_B)=0, because S
is K3. Hence B is P1. If B→P1 had degree m>1, the fiber class D would
be m times the integral connected-fiber class, contradicting primitivity.
The fibers are therefore connected. In characteristic zero generic
smoothness gives a smooth generic fiber, and adjunction gives arithmetic
genus 1+D²/2=1. This proves the actual genus-one fibration. Nefness also
follows: each component in D meets the linearly equivalent disjoint D'
nonnegatively, and any other irreducible curve meets D nonnegatively.

All20 cases have intersection divisibility gcd(D.NS)=2. Each has a
named actual catalog curve of intersection2; in case4 this is C7. Its
map to the base has degree2, so it is a bisection. No curve can have
intersection1, hence there is no section. The generic genus-one curve
has index2. This does not exclude an elliptic fibration with section
on the same K3 for a different primitive isotropic class.

For each case the checker constructs the integral kernel Dperp and
quotients by the primitive vector D using unimodular Smith transforms.
The resulting rank16 negative-definite frame has determinant576:

    det(Dperp/ZD) = -det(NS18)/div(D)^2 = 2304/4.

This uses the integral quotient itself. There is no asserted splitting
NS=U plus frame for the index2 fibration. The source's section-dependent
Mordell-Weil formulas are consequently not applied.

For case4, four complete reducible fibers are identified among the
retained curves: (0,3), (49,65), (54,72), and (69,80). Each pair has
intersection matrix [[−2,2],[2,−2]] and sum exactly D. Curve116 is also
vertical, but its other fiber components are not present in this bounded
catalog scan. The pair matrices alone do not distinguish transverse I2
fibers from tangential typeIII; that needs actual local intersections.
The remaining singular fibers and the Jacobian equations are uncomputed.

There is a concrete new residual cycle. In case4, D.H=4 and C116.H=2.
The fiber containing C116 has class D. Its multiplicity cannot exceed2
by ampleness; multiplicity2 would consume the entire H-degree and force
D=2C116, contradicting primitivity. Thus the multiplicity is1 and

    R=D−C116

is an actual effective residual fiber divisor, with R.H=2, R²=−2 and
R.C116=2. Its equations and irreducibility are not established. The
next explicit construction is to compute the constant f(C116), take
the corresponding cofactor fiber, and remove the fixed ambient
components and C116 with the correct scheme multiplicities. This is a
specific new support candidate, not a claim that the retained catalog
already contains its prime components.

`genus_one_pencil_v1.py` is a separately callable constructor on bounded
actual192 relation vectors. It first obtains the exact function from
the principal114 constructor, then checks the primitive squarezero and
support guards, builds the integral frame, and searches actual catalog
multisections. It certifies the index only when the named degree equals
the intersection divisibility. It rejects the square4 cases and retains
unconstructed class relations outside the principal114 domain.

Schütt–Shioda, *Elliptic Surfaces*, §§12.9–12.10 supplies the reopened
squarezero/section/frame mechanism. Its stored body and read window are
pinned in `genus-one-pencil-source-question-v1.json`; the public version
is https://arxiv.org/abs/0907.0298. The initial pair-square observation
was internal. Source-informed implementation credit begins with the
subsequent guarded pencil/frame/multisection constructor, not with the
earlier cofactor functions or first pair scan.

Next questions are the explicit generic-fiber/Jacobian equations,
local fiber intersections, the missing vertical component, torsor
descent over the actual coefficient/monodromy cover, and original
Work2/Betti/cup/deRham comparisons. A base curve of genuszero for this
fibration is not the genus49 parameter cover trivializing NS transport.
