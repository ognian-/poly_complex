# Two actual equation cycles span the curved octic Hodge plane

Status: new receiver-local proof submitted for independent review. It depends
on the exact selected-sector transfer proof in this directory and the analytic
lane's independently derived native curve differential, and is not yet a
root promotion. The change of basis to a prescribed marked vector remains.

At the Fermat fiber, set d⁴−2d²+2=0, hence d⁸=−4, retaining the same branch
in both degree16 quotient maps f:C0→E0. Direct differentiation of the actual
weighted coordinates, in the function field z⁸=x⁸+1, gives

    f*(dx/y)=d dx/z² − d³ x² dx/z⁶.

Both coefficients are nonzero. The two holomorphic terms have characters
(1,1,6) and(3,3,2); their complex conjugates have(7,7,2) and(5,5,6).
This calculation is on the actual quotient, rather than a comparison of
differential equations. Its branch is among the actual retained d choices;
other choices require their own marked transport.

Let α:E0→E0 be the actual origin isogeny φ−[2], of degree6. Its action on
the holomorphic line is ω−2 and on its complex conjugate −ω−2, both nonzero.
The mixed H1⊗H1 part of the graph class is the tensor representing α*
under the nondegenerate elliptic cup pairing. In holomorphic/antiholomorphic
bases it is a sum of the two opposite-type tensors, each with nonzero
coefficient. This follows directly by pairing the graph with exterior
products of one-forms: integration over the graph is integration on E0 of
the first form wedged with α* of the second. The precise signs and elliptic
area normalization are immaterial for this nonvanishing argument; they are
essential for the remaining numerical marking matrix.

Pulling the graph back by f×f gives the actual Theory418 divisor D. Each
of its mixed character coefficients is the product of nonzero coefficients
from the displayed differential and a nonzero isogeny coefficient. The
factor H2⊗H0 and H0⊗H2 terms are killed by the selected source projector.
Combining the mixed terms with the two Tate surface characters leaves
exactly four triples:

    (3,3,2 ; 7,7,2 ; 6,6,2,2),
    (1,1,6 ; 5,5,6 ; 2,2,6,6),
    (7,7,2 ; 3,3,2 ; 6,6,2,2),
    (5,5,6 ; 1,1,6 ; 2,2,6,6).

The companion checks their membership in the actual24 source characters
and identifies the target residue rows as6,9,14,17 (zero-based), exactly the original
rational four-space. No cancellation occurs within a character: each
listed coefficient has one tensor origin.

The actual rational Fermat divisors D0,D1 have Gram−I/4. Their combinations
D0+iD1 and D0−iD1 have the two disjoint surface-character supports: this is
also immediate from cos θ±i sin θ in their literal64-line definitions.
Neither combination is zero, since its pairing with the conjugate is−1/2.
For each surface character, the preceding list contains nonzero graph
coefficients. Hence E[D×(D0+iD1)] and E[D×(D0−iD1)] are nonzero and
linearly independent over C. Therefore the rational classes

    a_j=E[D×D_j], j=0,1,

are independent over Q. The exact selected correspondence inverse proves
that Γ_*a_0,Γ_*a_1 are also independent and nonzero.

These classes have actual equations. Use the64 degree896 ruled-surface
equation specifications from Theory418, with its literal rational coefficients
cos(π(a+b−j)/2)/32, and then apply the inherited finite rational target
projector e to their images. Each support is the proper image with multiplicity
one; repeated supports must be combined. For cohomology, the difference
between total pullback and strict transform lies in the exceptional kernel
and is killed by E. Thus the displayed equation cycles have precisely
Γ_*a_j as classes. This use of the exceptional-vanishing theorem does not
assert a Chow-ring equality between total and strict transforms.

Over a sufficiently small connected neighborhood on the retained smooth
isogeny parameter cover, these cycles have flat classes. One can use the
finite-flat graph pullback and proper correspondences directly on cohomology,
or shrink to simultaneous flat component families; no bad-fiber extension
is asserted. Their origin classes are rational Hodge classes in the original
rank24 sector. Theory293 exhausts that rational origin space by A,B,C,D.
Theory294 shows that precisely V1=span_Q(A+C−D,B+C+D) in this four-space
stays Hodge along the actual k=1 curved branch, which Theory296 identifies
with the rigidified isogeny germ. Therefore the two independent constructed
classes lie in V1 and form a rational basis of it.

This proves that the explicit finite equation recipe generates the entire
targeted rank-two curved Hodge plane after an unspecified invertible rational
two-by-two change of coordinates. It does not yet give the coefficients
for the named individual vectors A+C−D and B+C+D. The remaining task is
to compute that matrix by actual intersections or normalized periods, with
the sign, degree64, degree16 and rational-projector denominators retained.
The result also does not supply integral saturation, uniform degree/precision
bounds for arbitrary inputs, special-fiber cycles or a general Hodge theorem.
