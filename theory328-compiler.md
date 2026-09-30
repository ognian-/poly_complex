# Theory328 — a geometric cycle compiler with full rational comparison

The frozen questions precede this implementation. `automatic_promotions=0`.
This is a native receiver construction for classical varieties, not a new
proof of the universal Hodge conjecture. Polynomial ideals, class comparison,
and actual singular bounding chains are different outputs.

## 1. General producer-span theorem

Let X be smooth projective, V a specified rational Hodge subspace, and
Z1,...,ZN actual codimension-p algebraic cycles. Suppose their classes lie
in V, a complete comparison identifies V with a finite rational vector
space, and a selected class matrix has full rank dim V. Then rational
Gaussian elimination produces, for each certified alpha in V, rational
c_i with alpha=sum c_i cl(Z_i). The ideals and coefficients give a signed
algebraic cycle. Clearing denominators gives an integral cycle for d alpha,
not automatically an integral cycle for alpha.

Proof: full rank makes the class matrix surjective. Exact linear solving
gives the equation in V and hence in the specified cohomology receiver.
No positivity or effectivity is used. Nonzero cokernel records the missing
producer span, not nonalgebraicity: adding more genuine producers can enlarge
it. A proper intersection panel alone is not a complete comparison.

Conversely, cohomology equality does not supply a triangulated singular
chain W with boundary Z-alpha. Such a chain is a separate native output.
A general cycle-space enumeration has no known universal finite degree
bound or stopping rule; a bounded miss is not a Hodge obstruction.

## 2. Split quadric fourfold: complete cellular receiver

Use Q: x0*x3+x1*x4+x2*x5=0. The two plane ideals are
(x3,x4,x5) and (x0,x1,x2). The cellular paving and family/normal-bundle
argument of Theory322 are necessary inputs here, not replayed trust checks.
They give CH2(Q)_Q=H4(Q,Q)=Q a+Q b with Gram diag(1,1) and h²=a+b.
Thus every exact cellular target (c,d) compiles to c A+d B. The primitive
projector has entries (1/2,-1/2;-1/2,1/2); its denominator cannot be erased.
The primitive a-b requires signed coefficients. The sublattice generated
by h²,a-b has index2, so the rational compiler is not an integral saturation
claim. The full divisor-product quotient has rank1.

## 3. A genuine primitive codimension-two cubic receiver

Let X=sum_{i=0}^5 xi³=0 in P5. Its Jacobian has no projective zero,
so X is smooth. Over Q(zeta3) embedded in C, each unordered perfect matching
of six coordinates and three phases a=0,1,2 defines the plane ideal

    I(P)=(xi+zeta3^a*xj for its three disjoint pairs).

The three independent linear generators give a prime saturated ideal with
projective dimension2. Substitution kills X term by term. There are
15*27=405 distinct ideals (the equations uniquely specify each relation).
Only this explicit producer family is required; absence of other planes
is not used for completeness.

Two planes' vector intersection is computed by joining their matching
edges and transporting sixth-root exponents modulo6. Each connected
component either has consistent holonomy, contributing one free coordinate,
or contradictory holonomy, forcing that coordinate to zero. This is exact
linear algebra over Q(zeta3), independently checked against matrix rank.

The intersection Gram values are self3, empty0, point1, line−1. The self
value follows from c(N)=(1+h)^3/(1+3h), whose c2 is3h². Point intersection
is transverse. For a clean common line L, the excess bundle has rank1:
c1(T_X|L)=3h, while c1(T_P+T_Q−T_L)=3h+3h−2h=4h; its c1 is−h,
giving −1. These formulas agree with the independently verified primary
receiver formulas in [Degtyarev–Itenberg–Ottem, §§2.2,2.4–2.5](https://content.algebraicgeometry.nl/2023-2/2023-2-007.pdf).

The code constructs the entire 405-square integral Gram matrix, a
nonsingular 21-square principal block, and exact rational coordinates for
ALL405 rows. Every row is checked against ALL405 columns, not just a
two-observer panel. An independent Sage receiver uses cyclotomic matrices
and QQ linear algebra. The written geometric argument binds these exact
numbers to actual fundamental classes.

The source-scoped smooth-cubic Hodge bound is h22=21 (primitive20).
Its Jacobian-ring companion is R=Q[x0,...,x5]/(xi²): degree3 has the
20 squarefree monomials; the ambient h² adds1. The Griffiths comparison
itself is not proved by counting monomials. The nonsingular block gives
21 independent algebraic Hodge classes; the bound therefore forces their
span to equal all H22. It follows that every rational Hodge class in H4
of THIS Fermat cubic has a signed rational plane representative. This
classical fact is also established by [Yang–Yu, §6.1](https://cam.tju.edu.cn/research/downAchiev.php?id=706).
Our selected basis need not be their saturated integral basis. We do not
import their stronger integral lattice conclusion into this runtime.

For the first matching, fix two phase equations and leave the third pair
free. The resulting proper codimension2 linear section splits into three
planes P0,P1,P2 with multiplicity1, so h²=P0+P1+P2. Therefore
alpha=3P0−h²=2P0−P1−P2 is primitive, has square24, and is produced by
literal polynomial ideals, not by a fitted value.

## 4. Compiler and hostile boundary

Given independently certified rational Hodge alpha and all21 marked
pairings b_i=<alpha,P_i>, the coefficient vector is G_basis^-1 b.
Because the plane classes span H22, this proves equality of classes.
Without Hodge membership, the same pairings leave a two-dimensional
transcendental orthogonal ambiguity in H4. Runtime inputs are therefore
limited to actual supplied ideal-cycle targets; an arbitrary Boolean
"Hodge certificate" or21 fitted numbers is not accepted as native authority.
Masked reconstruction is useful, but it is not autonomous first-origin discovery.

All405 planes have the same Hilbert polynomial but different class rows.
The local family relation h²=P0+P1+P2 preserves multiplicity and coefficient
signs. Erasing multiplicity changes degree; demanding positive coefficients
rejects the primitive literal target. A target represented only by a short
intersection panel, wrong field/coefficient receiver, numerical agreement,
or an unbound class flag is rejected. No singular triangulation, integral
saturation, generic cubic plane completeness, universal termination or
unknown high-dimensional Hodge proof is inferred.

## 5. What the constructive lines now contribute

Poly produces genuine ideals and proper sections. Factorization exposes
the section's three components and multiplicities. Object-per-dimension
separates ambient4, cycle2, cohomology4 and comparison rank21. Work2
separates class equality from a native chain homotopy. Fold compresses405
producers into21 class coordinates without forgetting the individual ideals
and alternate paths. The rational coefficient denominator is retained as a
typed reconstruction datum. The next hard input is a complete comparison
and span-growing producer on a receiver NOT already exhausted by planes.
