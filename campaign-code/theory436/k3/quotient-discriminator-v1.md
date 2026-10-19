# Actual K3 quotient and an integral discriminator

Advisory mathematical derivation for independent review and root adjudication.
Characteristic zero; geometric statements are over C. Let a != 0,+1,-1 and
P(t)=t(t²−1)(t²−a²). The actual smooth double plane is

    S_a : V²=P(t)−u⁶,

with homogeneous model V²=tz(t²−z²)(t²−a²z²)−u⁶. The source is the same surface
as Theory435, not its elliptic donor. No novelty is claimed before prior-art
comparison. The separately callable checker verifies finite algebra; it does
not prove the geometry below.

## 1. Two different involutions, and the actual order-four quotient

The involution (u,V)->(−u,V) is nonsymplectic. Its invariant equation obtained
from x=−u² is V²=x³+P(t). The minimal elliptic model has six fibres of type II
(five finite and infinity), discriminant degree 12 and chi(O)=1; it is rational.
It must not be labeled S_a or a K3 model.

Instead the globally defined weighted-projective automorphism

    g(t,z,u,V)=(−t,z,i u,−i V)

has order four. Both sides of the double-plane equation are multiplied by −1.
The holomorphic form dt∧du/V has multiplier (−1)i/(−i)=1, so g is symplectic.
Its square is (t,z,−u,−V). Quotienting by g² gives the genuine K3 quotient

    T_a : Y²=X³−P(t)²,
    X=P(t)/u²,  Y=P(t)V/u³.

These invariants recover u²=P/X and V=Yu³/P, so the function-field degree is
two. The induced involution of T is (t,X,Y)->(−t,X,−Y). Its invariant coordinates
give the following explicit quotient by the full cyclic group:

    Q_a : y²=x³−r⁴(r−1)²(r−a²)²,
    r=t²,  x=t²P(t)/u²,  y=t³P(t)V/u³.                 (1)

All three functions are g-invariant. Conversely, t²=r and u²=t²P(t)/x, followed
by V=yu³/(t³P(t)), give at most four preimages. The four powers of g give four
distinct generic preimages. Thus (1) identifies k(Q) with k(S)^<g>, and its
degree is exactly four. The proper graph supplies the global rational map;
the displayed formulas need not be regular at the omitted divisors.

Garbagnati–Penegini, published 2015, §7.1, gives product-quotient equations
y²=x³+f₆(t)². The intermediate T is an actual instance, with f₆=i tz(t²−z²)
(t²−a²z²) in homogeneous coordinates. This identifies a quotient of S with that
source form; it does not identify S itself or invoke the paper's broader
classification without checking its hypotheses.

The quotient Q has a further exact prior-art identification. Put
s=(r−1)(r−a²)/r, x_R=x/r² and y_R=y/r³. Then
y_R²=x_R³−s², the extremal rational elliptic surface with fibres IV and IV*.
The base map has degree two and branch values −(a+1)²,−(a−1)², distinct and
away from 0,infinity on the stated smooth domain. Hence Q is precisely its
quadratic-base-change family, the construction described by Kimura,
arXiv:1710.04984v3, §2.1 and §2.3. The source's plus sign is changed to our minus
sign by constant complex scalings. The checker executes this identity on the
same changed parameters. This is actual overlap, so the quotient family itself
is not a proposed new construction.

## 2. The quotient lattice on the nonisogenous locus

The minimal Weierstrass model Q has a₄=0 and a₆=−r⁴(r−1)²(r−a²)². At
r=0,1,a²,infinity, the orders of a₆ are 4,2,2,4. They are all below six, so
no local Weierstrass scaling can reduce them. In the infinity chart s=1/r,
x'=s⁴x,y'=s⁶y, the last coefficient is −s⁴(1−s)²(1−a²s)². Thus the fibre types
are IV*, IV, IV, IV*, with Euler numbers 8,4,4,8. The minimal resolution is an
elliptic K3. The fibre and zero-section lattice is U; the remaining components
give the trivial lattice

    L_triv = U ⊕ E₆(−1)² ⊕ A₂(−1)²,
    rank L_triv=18,  |det L_triv|=3⁴=81.              (2)

For the local fibre classification, component groups, Shioda–Tate formula and
discriminant formula use Schütt–Shioda, arXiv:0907.0298v3, Table1 (§4.5), §7.2–7.5,
§6.9/Corollary6.13, and §11.10 equation(22). The source's symbol T(S) in (22)
means the trivial lattice, not the transcendental lattice used below.

Write f=r²(r−1)(r−a²). The section (0,if) is nonzero and has order three:
its tangent is horizontal and intersects the cubic three times there.
The component groups at the four bad fibres are all Z/3; the torsion subgroup
injects into their product, so its exponent divides three. There is no further
three-torsion: the division polynomial is 3x(x³−4f²), and 4f² has valuation two
at r=1, hence is not a cube in C(r). The only possible nonzero torsion points
are therefore (0,±if), and MW(Q)_tors=Z/3 exactly.

Assume E_{+,a} is not isogenous to E_omega. Theory435's actual Chow projector
then proves rho(S)=18. A dominant rational map between K3 surfaces induces
an injection of transcendental rational Hodge structures whose image contains
H^(2,0); the transcendental structure is the smallest rational Hodge substructure
containing H^(2,0). Applying this also to the transpose shows equality of ranks.
Consequently rho(Q)=18. Shioda–Tate and (2) give MW rank zero. Dividing the
trivial-lattice determinant by the square of the torsion order gives

    |det NS(Q)|=81/3²=9,  |det T(Q)|=9.               (3)

The second equality uses primitive NS inside the unimodular K3 lattice. It is
an integral statement, not the determinant of a numerical sample of periods.

The checker supplies an elementary sufficient nonisogeny certificate for some
rational parameters: the known j invariant

    j(E_{+,a})=−27(a²−1)(9a²−1)³/a²

is rational but nonintegral. Such an elliptic curve cannot have complex
multiplication, since CM j invariants are algebraic integers. E_omega has CM,
and CM is invariant under isogeny. In particular a=2,5/2,4/3 qualify. Integer-j
parameters are rejected in the discriminator mode; a=3 and 1/3 are genuine CM
fibres, while the coordinate quotient remains valid on them. The general theorem
above assumes nonisogeny and does not mistake this sufficient test for its
necessary characterization.

## 3. Integral obstruction for the actual source

Let q:S --> Q be (1), and put M=q* T(Q) inside T(S). Resolve the graph; exceptional
classes are algebraic, so integral pullback/pushforward restrict to these
transcendental lattices. The pairing on M is four times that of T(Q):

    det M=4⁴ det T(Q)=2⁸·3².                         (4)

The quotient norm q*q_* is the sum of the four g-powers on transcendental
cohomology. A symplectic automorphism is identity there: its invariant rational
Hodge substructure contains H^(2,0), and hence the entire transcendental
structure. Thus q*q_*=4 id, so 4T(S) is contained in M. The finite cokernel
T(S)/M is annihilated by four. Its order is therefore a power of two, say 2^m.
By the integral index-determinant identity,

    |det T(S)|=2^(8−2m)·3²,
    v₃(det T(S))=2.                                 (5)

Integrality forces 0<=m<=4. Hence the determinant belongs to
{9,36,144,576,2304}; this argument does not determine its two-primary part or the
full lattice isometry class.

Kumar–Kuwata, arXiv:1409.2931v3, Theorem2.5, states the integral scaling
T(F^(n)) ≅ T(F^(1))<n>. Remark2.2 identifies T(F^(1)) with the product's
transcendental lattice. For a nonisogenous elliptic pair the product NS is U,
so this rank-four lattice is unimodular and |det T(F^(n))|=n⁴. Thus its 3-adic
valuation is zero or four for 1<=n<=6, contradicting (5).

**Conclusion.** On the nonisogenous locus the actual S_a is not isomorphic (nor
birational, since both are smooth minimal K3 surfaces) to any standard
F^(n) attached to a nonisogenous elliptic pair, for n=1,...,6. This includes the
product Kummer (n=2) and product Inose (n=1). An isogenous pair has different
transcendental rank, so cannot produce a rho18 surface in this series either.
This does not exclude a Kummer surface of a non-product abelian surface, a
finite isogenous correspondence, or the proven rational Chow summand.

The generic-j fibre table immediately before Kumar–Kuwata Theorem2.5 assumes
nonzero unequal j invariants. The lattice theorem itself has no such restriction;
its explicit torsion exceptions concern both j's equal to zero, or both equal
to 1728. Our nonisogenous pair has exactly one j equal to zero. We use the
lattice theorem, never the inapplicable generic fibre table.

## 4. Residuals and paper relevance

The old donor transformation is now positively distinguished from the actual
carrier. The explicit symplectic quotient and odd discriminant isolate a real
integral distinction behind the rational tensor-motive relationship. This
strengthens a possible K3 companion paper without claiming a new K3 family or
new general algebraicity theorem.

Still required: determine the two-primary index m and the full integral lattice;
compare with known order-four quotient and non-product Kummer families; identify
whether the value144 and a degree-three gluing of elliptic factors occur. The
last sentence is a candidate question, not an established model. Piroddi,
*K3 surfaces with a symplectic automorphism of order 4*, published 2024,
arXiv:2208.01962, describes integral maps for precisely this type of quotient
tower. Its abstract and published metadata identify a concrete next source for
the unresolved two-primary index; its detailed lattice classification has not
been executed in this packet. Preserve the
CM fibres separately, since rho20 changes the determinant calculation. The
original all-smooth Chow identity, reduced graph multiplicity, and old full
semiregularity obstruction are unchanged.
