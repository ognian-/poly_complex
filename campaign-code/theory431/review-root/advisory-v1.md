# Independent mathematical and source review of the Theory431 root packet

Status: **PASS WITH EXPLICIT GUARDS**. This is an independent advisory, with
`automatic_promotions=0` and `root_adjudicated=false`. The review does not change
atlas authority. It covers the six root mathematical families and the bounded
root service/trajectory claims in the seven-record packet. Analytic cross-trace,
Prym polarization/isomorphism and original marking proofs require the separate
fresh analytic review. Full software, publication and closure review are outside
this packet.

## DGR flex maps

The universal identity follows coefficient by coefficient:

    (x+b)^3-(dx+e)^2-(x^3+c2*x^2+c1*x)
      =(3b-d^2-c2)*x^2+(3b^2-2de-c1)*x+(b^3-e^2).

The elimination quartic is the classical three-division polynomial at -b. The
smoothness condition gives four distinct roots. At d=0, the remaining equations
force c2=3b, c1=3b^2, e^2=b^3; in source parameters this is g=-2h^2 with h nonzero.
The constant B chart is therefore essential and is not singular. If A vanishes
at a root of f, then B also vanishes there and the displayed cubic identity
forces a multiple root of f, contrary to smoothness. Thus X has a double pole
at each of the three finite branch points. At each of the three points above
infinity, valuations of lambda and xi are -2 and -1, so X has no pole. Its
function degree is six and the map to E_k has degree three.

Direct differentiation yields the stated primitive differential. The infinity
valuation test gives the holomorphic basis (k,j)=(3,0),(4,0),(5,0),(5,1) for
lambda^j dlambda/xi^k; the last two are the primitive sixth-character space.
The universal rational-function argument for rank two is valid: after clearing
3b-c2, a quadratic with nonzero quadratic coefficient cannot vanish at four
distinct b roots. In the constant chart a nonzero constant row and another row
with nonzero slope suffice. Four reviewer-selected fibers (3,7),(2,-8),(-1,3),
(0,-2) independently verify the identities, poles and rank; (2,-8) has exactly
one constant-B map. Perturbing B by 1 fails on all sixteen maps.

The actual four-profile constructor retains exact relations and rational
isolating rectangles. Its finite callable domain must remain distinct from the
universal written statement. Identifying the source eight projective lines with
specific surface maps is not established by equality of their quartics. The
Prym isogeny follows from the differential span, but the stronger polarized
isomorphism and original integral marking are separate analytic dependencies.

## Section ring and conductor

An independent transcription with reversed variable order and lex Groebner
normal forms gives repaired R2 rank 24, coordinate cubic rank 52 and R1R2 rank
54 at both (h,g)=(1,1),(2,5). The two multiplication-generated complement
vectors were selected by rank, without assuming the producer's P,QP choice;
they turn out to be P and QP. All eighteen coefficient witnesses reconstruct.
The six-by-six deficit action determinants are 5000/81 and 1171280/81.
Consequently there is no linear annihilator, including no hidden linear
combination of the six sections.

Stacks 08A2, Lemmas 33.35.10 and 33.35.11, has the required indexing. For the
pushforward of O_A under the source L embedding, H1(2L)=H2(L)=0 and dimension
vanishing give 3-regularity. Multiplication is therefore surjective from every
degree n>=3. The independently checked degree-two-to-three multiplication fills
the remaining gap. This proves the asserted generator degrees conditional on
A being the stated smooth abelian surface, L being the complete very ample
(1,6) embedding, and the repaired functions having their source section bounds.
Those are geometric/source hypotheses, not consequences of the finite ranks.

For image equality, source containment I_sat subset J and equality of Hilbert
polynomials imply that the coherent quotient J/I_sat is zero: a nonzero
coherent sheaf on projective space cannot have the zero Hilbert polynomial.
Saturation then gives equality of ideals. This use of containment is necessary.
The inherited Theory430 saturation receipt is a necessary input and was read,
not rerun as a trust ritual. It gives the named-fiber Hilbert series used here.
After image identification, the normal full section ring is finite over the
coordinate ring, and their quotient has Hilbert series 3t^2+2t^3. All coordinate
elements of degree at least two annihilate it, while the independent action
calculation excludes degree one and the nonzero quotient excludes constants.
Thus the conductor is exactly Acoord_>=2 under the stated hypotheses.

The source warning is real: Biroth Example 5.37 (printed 77) exhibits
(I:(x))=(x^2-a) before a=0, while ((x^2):(x))=(x) afterwards. A new independent
Sage execution verifies that counterexample. Her printed 78-80 discussion
establishes a necessary j=0 locus and leaves its DGR component and coordinate
conversion unresolved. Neither saturation nor these multiplication checks may
be generalized silently to all parameters.

## C49 full torsion field, quaternion cover and phi

Let K=C(p,z), z^2=p^3-1, t=(p^3-2)^-1. The retained degree-four K(v)/K and
actual degree-24 C49/K are pinned inherited facts. Their original degree
arguments and the Theory421 connected tower were read; they are not inferred
from the displayed annihilating equations.

The proposed point lies on Y^2=X^3+3t^2 X-4t^4 z. Independently, the tangent
inflection test gives

    (3X^2+3t^2)^2-12X*(X^3+3t^2X-4t^4z) = -3t^4 q(v)

at X=tv. Thus the point is nonzero three-torsion; the computation does not rely
on the producer's division-polynomial API. The field is nonsingular since
1+4t^2z^2=(2t+1)^2 is a nonzero rational function.

The quartic discriminant is a square over the complex constant field. Its
cubic resolvent is (u-2)^3-64(2t+1)^2. The point u=2+4p^2/s^2 and recovery
s=(u-2)/(4tp^2) are exact. The function p^3-2 has six simple zeros on E3
(p^3=2,z=+/-1), and its unique pole has order six. Hence it is not a cube,
and K(s)/K is cyclic of degree three. The transitive quartic group lies in A4;
the irreducible cubic resolvent excludes the transitive V4 alternative. Thus
it is A4. All roots of the resolvent lie in the quartic splitting field, so
the chosen u and therefore s lie there. Degrees four and three are coprime;
K(v,s)/K has degree twelve and is the full quartic splitting field.

For the full three-torsion field F, the Galois-equivariant nondegenerate Weil
pairing gives Gal(F/K) subset SL2(F3), since mu3 lies in C. Milne EC2 printed
221/PDF226 supplies the determinant/exterior-square identification; its local
arithmetic setting is not imported as an arithmetic assertion about this K.
F contains the quartic splitting field and both signs of the displayed point's
y-coordinate, from which h is recovered. Therefore F contains the actual
K(v,s,h) of degree 24. Since |SL2(F3)|=24, equality of fields and groups follows.
This is a valid degree sandwich and does not assume the conclusion is Galois.

Independent enumeration of the 24 determinant-one matrices identifies the
normal eight-element subgroup with six order-four elements and a unique
nontrivial involution. It is Q8, not D8. Its fixed field is the resolvent field
K(s), since the quotient is the resolvent C3. Riemann-Hurwitz gives g(B)=7;
using the inherited g(C49)=49, the degree-eight ramification defect is zero.
Thus the compact normalized map is unramified. Nothing here identifies the
old Work2 rank-four lattice with a particular geometric98 sublattice.

There is a small but necessary literal historical phase qualification. With
r_old=z and b=s^6/z^2, the Theory421 quartic

    y_old^4+6b*y_old^2+16b*y_old-3b^2=0

matches the present q(v) under

    y_old=-s^3*v/z,   h_old=i*h_current.

Both identities were independently reduced. Using h_old=h_current fails.
This does not change the same-tower/group conclusion over C, but the phase
must be retained in any future literal marking comparison. The old B and V4
cover are inherited; identifying the top Q8 extension is the new local step.

Direct transformation of the actual point gives (X,Y)->(-X,-iY) over z->-z.
Its square is the central h involution. The equation does not transform this
way over a fixed z, which was checked as a hostile control. Thus phi is a
base-changing lift, not one of the 24 fixed-base deck transformations. No
D4/D5 characteristic-zero splitting or enlarged-group classification follows.

## CM15 tensor correspondence

The Hodge calculation was reconstructed from geometric donor eigenvalues,
without copying the producer's infinity-type rows. Write the four eigenvalues
as zeta3^a, sign*sqrt(-15), zeta5^b and zeta5^(2c), with a=1,2, sign=+/-1 and
b,c=1,...,4. The holomorphic labels are a=1, sign=+1, b=1,2 and c=1,2.
The two projector factors select b=2c modulo five and J=U. Exactly eight
characters survive; their zeta15=A^2B^2 labels give degree three for
{1,2,4,7}, and degree one for their conjugates. Thus h31=h13=4 and h22=0.
Replacing the fourth donor action by the ordinary deck action produces
h40,h31,h22,h13,h04=(1,2,2,2,1), so the changed K5 action is essential.
The literal 64-by-64 rational matrix is idempotent of trace/rank eight and
coordinate denominator 150. The integral character lattice independently has
rank five; mu15 is absent while 2mu15 belongs and adjoining mu15 has index two.

The correspondence realization is legitimate at the stated scope. On the
selected elliptic factor C/(Z+i*sqrt(15)Z), multiplication by i*sqrt(15)
preserves the lattice and is holomorphic. Milne CM Proposition 6.1, printed/PDF
46, makes it algebraic by the full faithfulness/Chow argument. External
products, rational sums and compositions of the resulting graphs, restricted
by the four curve pi1 projectors, realize the displayed operator. Use graphs
or transposed graphs consistently with the declared pullback convention. This
review admits an algebraic correspondence inducing an idempotent on the
specified H1 tensor; it does not separately claim an equality of cycles modulo
rational equivalence for a new Chow-motive assertion.

The displayed saturated image basis and denominator concern the specified
64-coordinate presentation. A literal comparison with pre-existing integral
geometric donor markings would require those basis comparisons. They are not
an integral square-root construction or an identification of the primitive
CM15 class. The actual graph's rational coordinate equation also remains an
explicit-construction obligation. The source permits an algebraic CM graph;
it does not prove the new comparison with the CM15 symmetric-square factor.

## Integral plane pairing

The matrix was reconstructed from the independent tensor formula

    G=64*I^3-8*(JII+IJI+IIJ)+(IJJ+JIJ+JJI),  J=all-ones 8x8.

Its entries are exactly 0,1,-6,43 and G^2=64G. Its rational rank is trace(G)/64
=344. Instead of rerunning the Smith routine, a sequence of unit Schur
complements modulo 128 and divisions by two gives elementary-divisor counts
[20,0,0,108,0,0,216] at valuations zero through six. This proves the claimed
1^20,8^108,64^216 nonzero factors, with 168 zero factors. There is no possible
odd-primary torsion: on the saturation of the image G acts as 64, so 64 kills
the cokernel torsion. Its order is 2^1620. A simple constant-plus-differences
Haar lattice already has determinant eight in one factor; rational Haar
coordinates therefore do not supply an integral unimodular change of basis.

This is the coefficient-pairing cokernel, not ambient H4 torsion or saturation
of the geometric plane lattice. The geometric identification of the pairing
is inherited; original24/Pham and nonplane CM coefficients remain pending.

## Service, trajectory and review limits

Nine reviewer-created CLI cases pass: three changed flex positives, one new
zeroone pipeline positive, one branch-missing useful partial and four malformed
or overclaimed requests refused. The partial result actually contains the
first child construction. These calls support the bounded four-profile route
and its literal comparisons. They do not review the cross-trace/Prym proof,
full software attack surface, public registration or runtime integration.
The reported temporal and CM15 holdouts are refusals, not positive
generalization. All variants remain one mathematical family, with zero
independent training samples, no learned-gain result and no RL readiness.

The independent mathematical scripts contain 189 passing assertions, 27 of
which are hostile controls. The nine CLI cases include four additional hostile
requests; those counts are kept separate. No producer scripts were rerun for
the mathematical reconstruction, and no author files or global records were
modified. One reviewer lex computation with the expensive variable order was
stopped; the preserved v2 reverses the variables and completes the same exact
questions. This was a resource choice, not a producer failure or theorem.
