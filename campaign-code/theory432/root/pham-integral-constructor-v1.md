# Actual Pham marks, integral reconstruction and the fixed-plane lattice

The central member of the retained octic family is
F=x0⁸+x1⁸−x2⁸+x3⁸+x4⁸−x5⁸. Let η=exp(πi/8), ζ=η² and set
z=(x1,x0,x4,x3,ηx5,ηx2). This explicit complex-linear coordinate
isomorphism takes F to Σz_i⁸. The retained plane labels become
z1=ηζ^b0 z0, z3=ηζ^b1 z2, z5=ηζ^b2 z4. The exact script verifies
this adapter and literal ideal containment; a monic linear quotient is
K[x1,x4,x5], so each plane is saturated, prime, degree1 and reduced.

Use the oriented Pham cycle S of Degtyarev–Shimada Theorem2.1, including
its specified real simplex orientation and product of (1−γ_i^−1).
Transport it through the coordinate isomorphism above. The affine cycles
γ1^a1…γ5^a5 S, 0≤a_i≤6, form a basis of affine H4 of size16807.
Their projective images span the primitive part rationally. Together with
the hyperplane-square degree they distinguish rational middle classes by
Poincaré duality. No identification with the original24 marks is made.

Write s8(0)=1, s8(7)=−1 and s8(b)=0 for the other residues. Theorem2.2,
with the identity ordered coordinate pairing, gives the exact intersection

    Q_b(a)=s8(b0−a1)s8(b1+a2−a3)s8(b2+a4−a5).

The sign follows by moving γ^a to the first argument inversely; the plane
ratio transforms by ζ^(a_j−a_k). Both the published and arXiv versions
were checked. Their displayed definition of the barred ring includes an
apparent t0 indexing inconsistency. This construction uses the explicit
right-hand affine presentation in Theorem2.1, independently described in
Aljovin–Movasati–Villaflor1711.02628v2, and the geometric formula of
Theorem2.2; it does not impose an extra φ(t0) relation on affine homology.

For a supplied full signature x, set c_(i,j,k) initially to x_(i,0,j,0,k)
and take a prefix sum in each of its three indices0…6. This inverts the
unitriangular matrix C[b,a]=s8(b−a) on its first7 rows. Check the full16807
signature against the resulting343 coefficients using the eight-term
finite difference; the343 sampled entries alone are insufficient. If D is
the supplied degree, put m=(D−Σc)/8. The resulting class is

    Σ_(b∈{0,…,6}³)c_b[P_b] + m h².

Here h² is itself the sum of the eight planes P_(b,0,0): the two fixed
linear equations cut the hypersurface into these eight distinct planes.
The constructor emits those actual linear ideals with signed coefficients.
It verifies every mark and degree. On a geometric class with the declared
mark this proves equality of rational cohomology classes, not merely an
agreement in an abstract coefficient module. Raw caller labels alone do
not supply the missing map from an external cochain or analytic period.

For integral coefficients, all c are integral and precisely the additional
congruence D−Σc≡0 mod8 is needed. Indeed the unimodular row basis
e0,…,e6,Σe_b transforms C into its unimodular7×7 block plus a zero row.
Its triple tensor has343 active rows; the other169 have zero Pham
signature and degrees8,64 or512 with gcd8. Thus the augmented matrix has
Smith form1^343,8 and kernel rank168. This is the image of the marking
map, not the discriminant of the plane lattice or its ambient saturation.

Ambient primitivity is instead supplied by the exact hypotheses of
Degtyarev–Shimada Corollary1.6. Our smooth family is a sum of three binary
degree8 forms, including the negative third form. In |s|,|t|<1 their roots
are distinct (the only binary discriminant points are ±2); the gradient
criterion proves smoothness. Consequently the fixed512 planes generate a
primitive rank344 submodule of actual H4(Z), throughout this family.
The previous nontrivial Gram discriminant remains correct: a primitive
sublattice of a unimodular ambient lattice need not be unimodular.
This closes that local saturation obligation, not all15-pairing saturation,
the original24 comparison, or a general Hodge claim. The explicit Pham
formula above is at the central fiber; extending it requires retained
parallel transport of these marks, not an unmarked substitution of s,t.

The method uses known geometric intersection and primitivity theorems.
The new repository contribution is the explicit receiver adapter, full
inverse algorithm, actual equations, integral rejection and tested search
composition. No claim of a new general reconstruction theorem is made.

automatic_promotions=0; candidate exact computation and written proof.
