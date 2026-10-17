# Theory428 independent root and octic geometry review

Advisory review at repository baseline
`461552eed357ac37dc4ba8ce505dac727d006441`. No atlas, grammar, authority,
author-file, or commit mutation was performed. `automatic_promotions = 0`.
The root's three mathematics records were read in full in the frozen v1 packet;
their contents are unchanged as the first three records of v2. The later typed
composition is reviewed separately. The strongest octic proof and its two
companion programs were read in full. Later conic and other breadth results are
outside this packet.

No mathematical blocker was found in the stated scopes. This conclusion combines
written arguments, primary-source theorem checks, and independent computations;
it is not a formal proof certificate or a new authority admission. The exact
inputs, source reading depths, computations, controls, and outstanding obligations
are in `review-v1.json`.

## Actual C49: why the unimodular extension fails and the envelope works

The theta argument uses the canonical polarized Jacobian, not merely its
alternating lattice. If a proper unimodular integral sublattice L were stable
under the Hodge complex structure, the integral pairing would give
H = L direct_sum L-perp. Orthogonality for a polarization makes both factors
complex subtori with positive principal polarizations. Their product theta
divisor has two components. On a smooth connected curve, W_(g-1) is the image
of an irreducible symmetric product and is itself an irreducible divisor.
Milne's Theorem5.1 supplies its dimension, and Theorem6.6 identifies its
principal polarization. This proves the claimed contradiction. The rank84
orthogonal is also unstable, since its stability would imply stability of its
orthogonal rank14. A product E^7 times E^42 with its product polarization is a
hostile control: it has exactly such a stable proper unimodular factor. Thus no
abstract symplectic-lattice obstruction has been substituted for theta geometry.

My reconstruction uses the earlier actual98 intersection/deck matrices, retained
S and T, and the old loop coordinates. It does not import the new author code.
I enumerate the eighteen group elements and form three quotient averages:
A = average_<h,s>, B = average_<h,s p^2>, G = average_<h,s,p>.
The exact ranks are 14,18,2; AB=G. Hence P=A+B-G is an orthogonal rational
idempotent of rank30. It fixes S. Saturating its integral row image, rather than
using the author's double-kernel construction, gives polarization
(1,2^6,6^7,18). The orthogonal rank68 has type (1^20,2^6,6^7,18).
The sum inclusion has quotient (Z/2)^12 + (Z/6)^14 + (Z/18)^2 and index
103997395628457984. Independently changed integral bases preserve these values.
Deleting G, A-G, or B-G loses part of S. Since the deck group is abelian, its
rational group algebra is a product of fields and an idempotent chooses whole
rational character components. This proves the stated restricted minimality;
it does not bound smaller factors defined by other correspondences.

The quotient curve genera were checked directly. For
Q(v)=v^4+6v^2-3, the identity
((v^2+1)w-8v)((v^2+1)w+8v)=Q(v)^2 has a squarefree Q, disjoint from the
branch points and zero. On the sheet where the first factor vanishes, the
second is nonzero; v is a uniformizer. Thus t has four double zeros.
At v=0 there are two simple poles; at the two infinities there are triple
poles. At v=+/-i, w is a uniformizer and v^2+1 has order2, so 2t+1 has
order3. At v=+/-3i it has order1. These facts account for every zero and pole.
For the two cubic radicands (2t+1)/t and (2t+1)/t^2 there are respectively
6 and8 places with valuation prime to3. The extensions are connected, each
such point is fully ramified, and Riemann-Hurwitz yields genera7 and9.
Changing the denominator powers to 0,1,2,3,4 yields genera5,7,9,5,7;
the genus is not a generic consequence of writing a cubic equation.
The definitions require smooth projective normalization, as the author states.

The subgroup invariants identify the quotient pullback images. The common
image is that of E0, so the sum has the isogeny factors E0, Prym(D7/E0), and
Prym(D9/E0), of dimensions1,6,8. These are rational factors with finite
integral gluing, not a product principal polarization.

## Full integral push and transfer

This comparison depends on actual old-loop push images, not on a rank match.
Let C_A,C_B be the two old98 rows whose push is6alpha,6beta. A quotient
average is transfer-push/18, so

    transfer = 3 [C_A G; C_B G].

I reconstructed this matrix first, derived J_E = transfer J transfer^t/18,
and obtained J_E=[[0,-1],[1,0]]. Its unimodularity verifies that these two
actual one-turn elliptic cycles form an integral basis. Taking the adjoint
then recovers the full push matrix as

    F = (J_E^-1 transfer J)^t.

The resulting integral matrices agree entrywise with the proposed ones,
have Smith factors(1,2), and satisfy transfer F=18I and F transfer=18G.
Changed rational cycles, changed integral source basis, and a changed
unimodular elliptic basis all satisfy the appropriate identities. Reversing
only one intersection orientation fails the adjunction, as it should.

The six dual coefficients are independently recovered as
(0,-4),(0,6),(-2,-20),(-2,-14),(-2,-2),(3,21). This verifies a single actual
elliptic differential row on all six duals. It does not produce the other48
rows, numerical periods, full144 action, or the original in-house comparisons.

## Integral octic descent: cohomology, the norm, and its defect

The source theorem checks support the written proof. For a smooth octic
X in P5, the cover M={F=1}->U=P5-X is the actual homogeneous degree8 cover.
Euler's formula shows that a nonzero critical point of F would make X singular;
the isolated-singularity Milnor-fibre cohomology is the inherited topological
input. Milnor's affine CW theorem applies to the smooth affine U and gives
a model of dimension at most5. The lifted cochain modules are coinduced, so
Milne's Tate-acyclicity theorem applies, including products over cell sets.

In 0->Z->C0->...->C5->A->0 with A=H^5(M,Z), there are six acyclic
modules. Each short exact step shifts Tate cohomology positively by1. Thus
hatH^0(C8,A)=hatH^6(C8,Z)=Z/8. This is a cohomological argument; it
does not identify an augmentation tensor with its dual or with a geometric
marking. Top cochains are closed, and every invariant top cochain is a norm
cell by cell. Consequently image(q*)=NA.

In Cartan-Leray there are only rows0 and5. In total degree5 the base-row
term H^5(C8,Z) vanishes. The only differential into H^6(C8,Z) is d6 from
A^C8, and it must be onto because H^6(U,Z)=0. This yields exactly

    0 -> H^5(U,Z) -> A^C8 -> Z/8 -> 0.

The Gysin sequence follows from the oriented tubular neighbourhood/Thom
isomorphism for the smooth complex divisor. Since H^5(P5,Z)=0, it
identifies H^5(U,Z) with ker(H^4(X,Z)->H^6(P5,Z))(-1). This is the
specified primitive integral lattice. The rank is (7^6+7)/8=14707.
Pullback, transfer, and Gysin are natural under smooth parameter transport,
so the comparison is a local-system statement. It neither supplies a literal
Pham basis nor computes parameter-monodromy Smith forms.

The independent executable uses Z[C_d]/Z*N as an integral presentation of
the augmentation dual, rather than inverse-transposing the author's action.
Changed degree/arity pairs (3,1),(3,2),(4,2),(5,3),(5,4),(8,1),(8,2) give
exactly trivial defect in odd arity and Z/d in even arity. They test the
algebraic parity mechanism, not the geometric117649-rank matrix.
A geometric hostile is a smooth plane cubic: H^2(P2-X,Z) has a Z/3 torsion
kernel under pullback to its Milnor fibre, while the norm fills the invariant
lattice. Thus the even-fourfold injective edge sequence cannot be reused
unchanged in odd hypersurface dimension.

## Octic full-base constant10 and exact curved12

All dimensions concern the rational span of the64 actual Theory427 central
cycle presentations. Their uniform Jacobian determinant convention includes
the holomorphic-volume factor. I independently recovered rank36 both over
the coefficient field and after restriction to rational coefficients, with
28 coefficient relations. This does not confuse algebraic coefficients
with Betti rationality: the rational columns are the retained actual cycles.

There is a simpler independent all-order argument than a Pochhammer sequence
comparison. A residue monomial of pole1 or2 has degree2 or10. On the central
Fermat fibre these standard monomials form F3, and the resulting holomorphic
sections remain a frame on a sufficiently small smooth neighbourhood.
Differentiation in s and t adds4 to the respective pairs of exponents.
Modulo8, only the two perturbation parities matter. For a fixed test
monomial and parity, its possible central socle-complement monomial is
unique. If a reduced exponent is7 the residue is zero; otherwise pole
reduction has a nonzero rational coefficient. Only reduction to pole3 can
pair with the retained central(2,2) classes. Thus a coefficient is detected
at some order precisely when its dual deformation-character orbit meets an
F3 character. No assumption about independence of different hypergeometric
sequences is needed.

Enumerating those orbits gives26 independent rational forbidden-coordinate
conditions. The resulting rational constant image has rank10, and its
support is exactly the ten lines in the geometry packet. There are18
parity-protected slots in the larger coordinate support, but eight cannot
occur in this rational kernel; merely counting those18 would be incorrect.
All ten characters form a Galois-stable set, and the actual kernel, rather
than the list alone, establishes rational dimension10.

I also wrote a separate cubic executor enumerating the entire F3 frame:
21 pole-one and2667 pole-two monomials. It uses the first three derivatives
of F^(-h), the signed elementary pole-reduction identity, and
t=kappa*s+(11/192)*kappa*(1-kappa^2)*s^3. It imports neither the author's
jet program nor its matrices. At k=1,2,-1,1/2,3 it finds constraint ranks
14,14,24, hence class-kernel dimensions22,22,12. The straight-tangent
hostile instead has cubic rank26 and rejects the actual V_k. These five
tests are bounded; no all-rational-k rank theorem is inferred.

For k=1,2, the already established algebraic V_k is independent modulo
the constant10, providing an all-order lower bound12. The cubic calculation
is an upper bound12. Together they prove precisely the claimed curved
classification. Orders4--7 were inspected in the author's packet, not
independently regenerated here; they are unnecessary for this squeeze.
The result concerns classes Hodge along the whole marked germ. Every
central class is Hodge at the Fermat point itself, so it is not a statement
that each individual fibre has only twelve classes from the span.

## Why the ten classes are algebraic

The inherited degree64 domination is a literal map with the displayed
polynomial containment identity and generic root-count argument. The surface
group acts throughout the deformed family. Its character on a target alpha
is beta=(alpha0+alpha1,alpha3+alpha4,alpha2,alpha5) modulo8. Six of the ten
characters have a nontrivial beta containing zero entries. Such a character
does not occur anywhere in the Fermat surface's cohomology: primitive H2
has nonzero entries, other nonzero degrees have trivial character, and odd
cohomology vanishes. Their graph pullbacks therefore vanish.

Resolve the domination by smooth-centre blowups q:Ytilde->Y and a morphism
p:Ytilde->X. Principalization is applicable in characteristic zero. In H4,
each exceptional summand is H2(Z)(-1) or H0(Z)(-2), since centres have
dimension at most2 after discarding identity divisor blowups. Its rational
(2,2) classes are divisors or components and are algebraic by Lefschetz(1,1).
Thus a rational Hodge class with zero graph pullback is algebraic after
pushing its exceptional representative forward and dividing by64. The
argument does not use the invalid identity Gamma_*Gamma^*=64 for an
unresolved rational map.

For the other four lines, the curve characters are exactly
(1,5,2),(5,1,2),(3,7,6),(7,3,6). Independently enumerating all Fermat
curve characters shows these are precisely the four characters on which
(x,z)->(i*x,zeta8*z) acts by-1. This automorphism survives the deformation.
The maps W=z^2/x, V_+=x^2+x^-2 and V_-=x^2-x^-2 satisfy

    V_+^2=W^4+2-s,   V_-^2=W^4-2-s,
    dW/V_+=(x^4-1)dx/z^6,
    dW/V_-=(x^4+1)dx/z^6.

I checked the equations and exact differential factors independently.
Generic inversion gives four choices of x and two of z, hence degree8;
the two pulled forms are independent. Their holomorphic spans and complex
conjugates identify exactly the rank4 rational factor. After choosing
fourth roots of the nonzero constants, both targets become fixed elliptic
curves with CM by Q(i). The two quotient singularities at s=+/-2 are real
guards; changed rational s values and these singular cases were checked.
Swapping the displayed differential numerators fails the exact identity.

For the surface, coordinate squares T8->T4 have degree8, and the quartic
characters1111 and3333 pull back to2222 and6666. The quartic is dominated
by C4 times C4 with degree4. The three explicit degree2 maps from C4 to
elliptic quartics pull back to x dx/z^3, dx/z^2, and -dx/z^3. These are
a full holomorphic basis, so Jac(C4) is isogenous to a cube of the same
CM-i elliptic isogeny class. Curve Abel-Jacobi maps and norm/isogeny
correspondences provide the required algebraic cohomological projectors.

For completeness, rational descent in the CM argument is valid. Over Q(i)
the H1 of a power of this elliptic curve splits into plus and minus weight
spaces. Every balanced exterior monomial factors into balanced degree2
monomials. The Hodge group is the norm-one torus; therefore these are all
Hodge invariants. Surjectivity of the multiplication map from the algebra
generated by degree2 invariants may be checked after the faithfully flat
extension Q(i)/Q, so the rational Hodge algebra is generated by rational
degree2 classes. Lefschetz(1,1) makes them divisor classes. This does not
assert that arbitrary abelian varieties have divisor-generated Hodge rings.

Consequently every rational Hodge class in the identified curve/curve/surface
factor is algebraic. For each of the four native classes, lift an algebraic
representative of q_*p^*delta by q^*, restore the exceptional difference,
then push by p/64. Together with the six exceptional classes this establishes
the stated10, and with the old V_k it establishes the stated12. The finite
base changes and rational correspondence denominators must remain explicit.

## Executable boundary and review limitations

The services evaluate pinned rational homology matrices. Their mathematics
is not proved by a PASS result, and the code never consumes a caller's
assertion that a theorem has been proved. The API retains homology variance,
the literal receiver, three map names, rational-format bounds, exact request
keys, and the nonnative/nonexistence flags. My41 checks include4 changed
positive inputs/compositions compared with independently reconstructed
matrices and37 rejections. They cover Boolean and noncanonical coordinates,
denominator bounds, receiver substitution, wrong variance, forged theorem
flags, cycles, invalid node references, duplicate JSON keys, nonfinite values,
oversize requests, and both budget boundaries. A four-node graph has an exact
declared cost19600 scalar matrix-entry terms. The documented9800 two-node
cost has the same meaning; neither number measures bit complexity, source
verification, or wall time. There is no learned generalization evidence.

No new native ideals, effective degree bounds, Chow equalities, rational
field-of-definition descent, integral original24/Pham marking, full period
matrix, minimal global Hodge closure, or generalized Hodge theorem is certified.
The inherited actual topological markings, old branch existence, Milnor
bouquet theorem, principalization, and general blowup theorem remain named
premises; this review checks their application rather than formally proving
all foundational results. The primary source reading was targeted to the
recorded theorem/proof anchors, not a claim to have audited whole books.
Early reviewer harness failures (Sage invocation, integer versus rational
Smith ring, rational constructor, empty matrix shape, and JSON scalar type)
were repaired; their logs are preserved and are not mathematical candidate
counterexamples. All final reviewer executables pass.
