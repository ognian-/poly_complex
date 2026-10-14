# Theory409: an integral equation lattice on the fixed Hodge receiver

These are root research derivations, pending the fresh independent review.
The receiver remains the literal double sextic
S: V²+u⁶=tz(t²−z²)(t²−4z²) and A=Eplus×Eomega.
The actual integral compact22 marking, primitive NS18, rational Hodge40
criterion and primitive transverse rank2 are completed Theory408 inputs.
The polarization qualification concerning primitive H11⊗H11 remains in force.
No abstract lattice isometry supplies a new geometric marking.

## A useful failed symmetry route

The actual reciprocal automorphism is

    h(t,u,z,V)=(2z, sqrt(2)u, t, 2sqrt(2)V).

Indeed P(2z,t)=8P(t,z), so the weighted equation is preserved. Its square is
weighted projective scaling by2. The finite residue comparison in
`probe_reciprocal_symmetry_v1.py` transports eight independent actual anti
conics and isolates their integral coefficients by the already certified
period matrix. The two tau triples and the branch divisors determine the
remaining components geometrically. The resulting integral involution
preserves cup and the ample class. Applying it to all48 prior mixed conics
preserves the index4 lattice. This rules out this particular shortcut; it
does not rule out other automorphisms, inverse equations or broader producers.

The small spans used in408, when tested against the *current* index4 lattice,
contain no new conic coset. Extending the calculation to the second anti
family and second tau triple produces96 degree-two roots outside that lattice.
The exact bounded search and its ordered input columns are retained in
`missing-coset-period-span-output-v2.json`. These are class candidates, not96
new equation constructions.

## A second inverse construction, with an exact coefficient field

Write R_i for the actual conics in the406 catalog and T_i for the six
individually marked tau conics in408. Select

    delta=(R49+R52−T4+T5)/2.

Its original22 coordinates are retained in the inverse and orbit receipts.
It is integral in the actual compact marking, has degree2 and square−2,
and is outside the equation lattice of index4. The408 root census and the
ample-degree argument supply existence of its unique smooth conic. In
particular the inverse construction has an independently justified domain;
an arbitrary period kernel is not being declared algebraic.

The second tau triple has

    q_j=−zeta3^j u²/r²−tz,
    B_j=−i zeta3^(2j)u(t²+2z²)/r,
    r³=3, r>0.

Here j=0,1,2 and V=B_j. These are exactly the previously marked second
triple: the same-sheet branch condition is (a−1)(a−2)=0. The R49 and R52
equations use the second catalog polynomial for g, its root in the rectangle
(−2.236,−2.235)+i(−0.170,−0.169), and the principal c with c³=g².

An explicit Kummer relation keeps the field manageable. In
K0=Q(zeta12,g), of degree64, the polynomial d³−3g² splits completely. Exactly
one of its three roots has the certified complex embedding c*r. Thus c=d/r
in K=K0[r]/(r³−3), of degree192. The input polynomials, factorization, root
selection and coefficient representations are retained. This is an exact
field with specified embeddings. A general compositum attempt exhausted its
PARI stack, and an absolute-field backend incurred expensive conversions;
those are implementation limitations, not mathematical obstructions.

On the ordinary sextic cover Y:y⁶+u⁶−P=0, V=y³, each input curve is a
complete intersection (q,y³−B), with

    F=qH+(y³−B)(y³+B).

Villaflor Loyola1812.03964v5, Theorem1.2, gives its period functional by
det Jac(q,H,y³−B,y³+B). The common pullback/trace factors cancel in the
linear combination and in exact class comparisons. For the variable order
(t,u,z,y), the determinant divided by y² is

    −6 det(gradient(q), gradient(H), gradient(B))_(t,u,z).

The sign follows by replacing the fourth row by its difference with the
third and expanding the y-column. The tower implementation uses this identity
and an elementary exact polynomial division routine; every division verifies
f=quotient*divisor+remainder.

Apply the408 proved complete-intersection/Gorenstein colon criterion to
delta. The15×6 quadratic pairing has rank5. Its kernel gives q up to scalar.
The10×10 cubic pairing has a four-dimensional kernel: q times the three
linear forms, plus B. A representative BB determines a scalar ratio from
BB² modulo q. One nonzero residue pairing fixes its sheet scale directly;
the code then checks the square of that scale, containment, and every
degree-six residue functional. This avoids an arbitrary square-root branch.

`reconstruct_second_conic_v6.py` and `finish_second_conic_v3.py` recover the
explicit ideal (q,V−B). Its quadratic determinant is nonzero, and
P−u⁶−B² is divisible by q. Projection is therefore an isomorphism to a
nonsingular plane conic; the weighted homogeneous ideal is prime, saturated
and reduced, with multiplicity1. Equality of all primitive residue
functionals and of degree gives equality of the full marked class. The
source theorem concerns the ordinary smooth cover, not an unstated weighted
residue theorem. The earlier nongeometric annihilator controls still apply
outside this certified domain.

## From one conic to every integral divisor class

Apply the literal surface automorphisms g and sigma to the new conic,
retaining their inverse coordinate substitutions on equations. Only the12
images under g^a sigma^b, 0≤a<4, 0≤b<3, are needed; no additional coefficient
field conjugation is asserted. On the tau triple g swaps the two sheets and
sigma cyclically permutes j. On the anti conics their actions are the
already marked catalog words. These facts give each full original22 column,
independently of class norm matching.

Append these12 equations to the162 prior actual divisors. Their174×18
primitive NS coordinate matrix has Hermite form I18, with an explicit
integer transformation T satisfying T*A=I18. Consequently *every* integral
NS class is an integral signed sum of actual polynomial divisors. The
equation lattice has index1. This closes the missing geometric generator
problem for this fixed divisor lattice, not an arbitrary family comparison.

Both specifically retained408 root targets now have explicit integral signed
recipes in these174 divisors. These recipes identify their entire classes.
They do not yet give the single irreducible conic ideal for each of those
two named roots; that narrower inverse task is retained separately.

## Integral Hodge40, including the algebraic graph components

NS(A) is the unimodular hyperbolic plane generated by
F1=point_Eplus×Eomega and F2=Eplus×O_Eomega. Its orthogonal mixed H1 tensor
lattice is an integral direct summand. The actual Kunneth marking therefore
splits the rational Hodge subspace into the two end axes, NS(S)⊗NS(A), and
the two transverse classes. The408 exact saturation computation shows that
centered C and sigmaC already generate the entire primitive integral
transverse rank2, with index1. The new coordinate script additionally checks
saturation of the whole40 lattice in integral134 coordinates.

The actual reduced graph satisfies

    [W0]=8[point×A]+3[S×point]+h⊗(3F1+4F2)+C,
    [sigmaW0]=8[point×A]+3[S×point]+h⊗(3F1+4F2)+sigmaC.

The fresh geometry derivation independently checks the degrees3 and8 and
both divisor contractions. Fixing a generic Eomega point imposes V=Y*u³,
a section of3h, giving3h. The original genus10 curve maps to Eplus with
degree4, as witnessed by the degree8 pole divisor of its T coordinate;
fixing a generic Eplus point therefore gives4h. The factor conventions are
checked against the actual polynomial ideals. Thus the graph corrections
are integral, with actual multiplicity-one graph ideals.

Combining the174 divisor recipes, two point-factor ideals, and these two raw
graphs gives integral signed polynomial cycles for every integral class in
the fixed Hodge40 lattice. All134 coordinates, including the algebraic
components of the graphs, are retained. This is stronger than rational
completeness or saturation of a class lattice without cycle equations. It
remains a statement about this particular S×A and its supplied exact marking.

The candidate service `integral_hodge40_service_v1.py` accepts a bounded
integer vector in that declared134-coordinate marking. Pivot coordinates
propose40 coefficients, but all134 residuals are checked before admission.
The integral transverse conversion and graph correction are applied before
emitting signed ideals. A geometric constructor on supplied exact marked
coordinates does not infer that marking from approximate periods or Work2.

## Comparison and continuity boundaries

The analytic lane now supplies a genuine integral20-cycle model and chamber
transport on the original branched curve. The integral lane uses it for a
compact Work2 map and exposes the precise deleted-fixed-point obstruction
for its specified affine action on the punctured carrier. This is a real
cross-line comparison operand. It is not a cup-preserving K3 cochain map P,
nor a comparison of the Work2 metric with the geometric Hodge star.

The fixed integral equation lattice also does not supply global monodromy,
the original relative18/special84 marking, the historical eight-conic common
embedding, octic24 equations, or the same nonzero object's global reduced
Kuranishi map. Each has its own receiver-local investigation and remains
watched by the new producer. No general Hodge conjecture, native search
composition, formal Lean verification or novelty against all existing
period-reconstruction methods is claimed.
