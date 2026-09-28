# Theory305 — the actual finite quadratic form and bounded saturation witnesses

Main-agent draft, pending independent review. The input is Theory304's full
integral primitive Gram B of rank175, computed from all192 lines and48 actual
complete-intersection curves. It is not a Gram on a selected rational basis.
The discriminant is2^423; the entire finite group has exponent64.

## An executable finite quadratic object

For the even lattice N with Gram B, retain the presentation

    D(N)=Z^175/B Z^175,
    b(x,y)=x^t B^-1 y mod Z,  q(x)=x^t B^-1 x mod2Z.

Replacing x by x+Bz changes q by2 z^t x+z^t Bz, an even integer; hence this
is well-defined. The new receipt stores the full exact integer matrix
64 B^-1, verifies its product with B, and retains B's actual integral basis.
This is strictly more data than the Smith multiplicities: quadratic isotropy
and orthogonality can now be tested without reconstructing the form.

An order-two class can be represented by v/2 in N tensor Q, where Bv is even
and v is nonzero mod2. The kernel of B mod2 has dimension123. Its linear
coordinates parametrize all two-torsion classes, but isotropy is QUADRATIC:

    q(v/2)=v^t Bv/4 mod2Z,  hence v^t Bv=0 mod8.

The receipt stores an integral LLL basis change U with determinant±1,
B_red=U^t B U, a mod2 kernel basis V, and V B_red V^t. These determine the
full restriction of the quadratic form. LLL is just a checked integral change
of coordinates, not an unproved short-vector oracle or an automorphism of
the geometric generator set. No native symmetry quotient is used.

## A bounded search that yields actual exclusion witnesses

The declared search examines123 basis lifts and both signed sums of each
pair:15129 lifts in total. It reaches5539 distinct isotropic classes, of
which190 have explicit new-coset representatives of norm at most12. This
does NOT enumerate all2^123-1 nonzero classes or prove8-saturation.

The smallest found norm is8. The receipt retains twice that vector in the
original basis and an integral basis/Gram of the explicit index-two even
overlattice N'=N+Z(v/2). The construction takes the integral row lattice of
[2I;v], divides its basis by2, and verifies evenness and

    disc(N')=disc(N)/4=2^421.

Thus this candidate really is an ABSTRACT even overlattice, but cannot be
an extension inside the actual primitive Neron–Severi lattice: its new
square-minus8 class contradicts the inherited smooth-octic bound <=-12.
This is a successful geometric exclusion, not production of a new curve.

For norm12 candidates the inherited equality characterization is additionally
needed: they would be differences of skew lines, all already in N. Their
nonzero coset therefore excludes those extensions too. A source theorem is
not replaced by the finite search; these exact geometric premises stay named.
One bounded portfolio now has concrete exclusions, while the much larger
unexamined complement remains unclassified.

The rank-one controls distinguish the two logically possible outcomes:
<-24> has the even index-two extension <-6>, introducing a short vector;
<-56> has the extension <-14>, introducing none at threshold12. Passing or
failing such a local test does not satisfy the full-rank/all-lines hypotheses
for an arbitrary geometric receiver.

## Status and next use

`theory305-integral.json` contains lossless matrices and digests, the bounded
counts and one complete extension witness. The source still has rank175;
no new algebraic curve, full saturation or integral NS equality is claimed.
The next useful step is structured quadratic-isotropic orbit classification
and more efficient short-vector certificates, only after proving the relevant
native group preserves N. Expanding numerical counts without those structures
is not the intended successor. Automatic promotions remain zero.
