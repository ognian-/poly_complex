# Theory379 independent geometry review

This is an advisory packet. Root alone adjudicates atlas authority and
`automatic_promotions = 0`. The six primary results survive the attacks below.
The two public implementations require the appended v2 input-shape guards.
The auxiliary whole-curve Abel-map sentence requires the correction below.
None of these conclusions closes a full inherited parent.

## CM11: every power, geometric endomorphisms, and the literal source condition

The independent program implements multiplication and Galois substitution in
Z[zeta_11] by integer convolution and reduction. It does not call the supplied
CM11 script or Sage number-field arithmetic. Its Jacobi products reproduce both
degree-ten polynomials. Direct point enumeration over F_p and F_(p^2) gives
(12,520) at p=23 and (100,4392) at p=67. These agree with the first two Newton
sums. The Hasse-Witt matrices are diagonal because p=1 mod 11; the recorded
nonzero diagonals independently justify ordinary reduction as an input to the
new endomorphism proof. Polynomial irreducibility is checked separately by
Sage. The Frobenius/Jacobi cohomology identification remains a standard import;
point counts in degrees one and two alone would not determine the whole
polynomial.

For the supplied pi, the direct computation gives pi*bar(pi)=p and
sigma_a(pi)^22=pi^22 only for a=1. Every root of unity in E=Q(zeta_11) belongs
to mu_22. Consequently sigma_a(pi^r)=pi^r, for any positive r, would force
a=1. Thus Q(pi^r)=E for every r. This is an exhaustive Galois/root-of-unity
argument, not an inference from checking finitely many exponents r.

For each finite extension F_(p^r), the characteristic polynomial is the product
of the ten conjugates of pi^r, which are distinct and form one rational Galois
orbit. The reduction remains ordinary. Honda-Tate therefore gives a simple
ordinary variety with End^0 over this finite extension equal to E. Every
geometric endomorphism descends to some finite extension; the directed union
cannot enlarge E. This proves geometric End^0=E. Good-reduction specialization
is injective and its source has the inherited dimension ten, so it is onto.

The literal source `2405.20394v5/source/IUMJ_accepted.tex`, lines 884-894,
requires equality of dimensions of *geometric rational* endomorphism algebras.
The candidate establishes precisely this premise for the actual CM11 curve.
The source discusses J_60 as its application; transporting this elementary
criterion to another abelian variety is justified by the general reduction
argument, and does not transport the J_60-specific corollary or its field.
The subsequent source condition comparing finite-field and geometric End^0
dimensions also holds here: both dimensions are ten.

There is a short additional consequence for optional root admission. Write
tau(x,y)=(zeta_11*x,y). Over characteristic zero and over p=23,67, the smooth
genus-five curve has differential basis x^j dx/y, 0<=j<=4. Pullback by tau has
eigenvalues zeta_11^(j+1). In particular dx/y has primitive eigenvalue zeta_11,
so the induced Jacobian automorphism is not the identity. Its order divides
eleven and is therefore exactly eleven. The rational endomorphism algebra is
the field E in each case; hence the minimal polynomial of tau over Q is the
nontrivial irreducible factor Phi_11 of T^11-1. This supplies the faithful
integral embedding Z[tau]=Z[zeta_11]=O_E.

The curve and the deck automorphism have a smooth model at these primes after
adjoining zeta_11. Since p=1 mod 11, the primitive root reduces into F_p;
it cannot reduce to 1, since Phi_11(1)=11 is a p-adic unit. Specialization
therefore sends the chosen integral generator tau to this faithful reduced
deck action, so the copies of O_E are identified by the actual reduction map.

For an abelian variety the endomorphism ring is a finite free Z-module.
Multiplication by any of its elements acts by an integral matrix on that
module. Cayley-Hamilton makes the element integral over Z. Thus, inside the
already established rational field E, each endomorphism ring is contained in
the maximal order O_E, while the deck action gives the reverse inclusion.
Therefore each ring is exactly O_E. Specialization restricts to
the identified full O_E and is an isomorphism of integral endomorphism rings.
This uses the *actual deck embedding and maximality* of Z[zeta_11], not a
general inference from rational fatness. Integral Tate-module markings,
polarized cycle lattices, Frobenius cycle weights and prescribed KS/cubic
correspondences are still separate. The phrase "integral endomorphism orders"
need not be carried as an unresolved obligation for these two specified
reductions if root accepts this additional argument.

Proposed precise added statement: for A=Jac(y^2=x^11-1), and for each of
p=23 and p=67, good-reduction specialization induces an isomorphism
End(A_Qbar) -> End(A_pbar), with both rings identified with Z[zeta_11] by the
specified deck automorphism. This statement is about these three geometric
endomorphism rings and these two specialization maps only.

## CM19: local differential orders and the isotypic step

For omega=x^r(x^3-1)^s dx/y^j, the orders at x=0, each root of x^3-1,
and infinity are respectively

    19r+18-ja,  19s+18-jb,  j(a+3b)-19r-57s-20.

The independent program enumerates the smallest allowed r,s using these
inequalities and then all admissible r. It reproduces every one of the 306
supplied rows without using the supplied D formula. Each tau eigenspace has
nine distinct deck characters, the two nontrivial eigenspaces give 18 induced
Prym types in total, and no permitted Galois relabeling matches the target.
The target has trivial multiplicative stabilizer, confirming its primitive
type as an input. The nondeck order-three action and invariant functions
u=x^3, v=y/x^a satisfy v^19=u^(-6a)(u-1)^b exactly. Riemann-Hurwitz gives
genus 27 upstairs, genus 9 downstairs, and ramification degree four.

The candidate's isotypic argument is correct but benefits from spelling out
its center step. If the Prym contains the simple B with End^0(B)=E_19, its
B-isotypic summand is invariant under E_57 because isotypic central
idempotents commute with all endomorphisms. The faithful E_57 action on its
rational H1 forces its dimension to be at least 18. It is therefore the whole
Prym, isogenous to B^2, and its endomorphism algebra is M_2(E_19).

The rational H1 of B^2 has dimension 36 and is rank one over the embedded
degree-36 field E_57. The centralizer of E_57 in End_Q(H1) is therefore E_57
itself. The center of M_2(E_19) commutes with E_57 and must lie inside this
centralizer, so E_57 contains that center. The embedded center is
the standard E_19 subfield of E_57, since an embedding of Q(zeta_19) sends
zeta_19 to a primitive nineteenth root, all of which generate that same
subfield. Hence the restriction to the actual deck E_19 is two copies of a
Galois relabeling of B's type. Both extensions of every holomorphic E_19
embedding to E_57 must occur. This is exactly the equality of the two Prym
buckets that the enumeration tests. A factor hidden in a different isotypic
component, or a noncentral relabeling, cannot evade the test.

The conclusion concerns this specific 306-member family. It excludes neither
other curves nor arbitrary proper mixed CH2 correspondences. The rational
Prym/projector and degree-three map do not remove integral-three, spin or
ramification guards.

## Cubic: projective-bundle signs and the scope of the index

Use the convention that P(Q) parametrizes lines in Q and xi=c1(O(1)). The
tautological line is O(-xi), so the associated two-plane has dual Chern roots
h,xi. Thus g=h+xi and c=h*xi. The filtration of the cubic restriction after
f(x)=0 has line factors with first Chern classes 2h+xi, h+2xi, 3xi. Its zero
scheme is the incidence variety and has codimension three on the pinned
smooth cubic, so the top Chern product applies.

The lines convention is essential: for rank-five Q with c(Q)=(1-h)^(-1),
the relation gives push(xi^4)=1, push(xi^5)=-h and push(xi^6)=0. The independent
expansions yield (69,33,6) and (21,6,0), hence 36h^2 and 15h^2. Using +h in
the second push would incorrectly produce 102h^2 and 27h^2. The corresponding
intersection degrees are 108 and 45, consistent with the tautological Fano
intersections. The Chow identity is justified by the projective-bundle
argument, not merely these numerical cross-checks.

The image of the *specified subgroup* Zg^3+Zgc is 3Zh^2 because
5*15-2*36=3. This is an index inside the specified rank-one group Zh^2, not
the saturation index of the entire Chow group or the full integral Hodge
lattice. Three general Plucker hyperplanes cut the actual curve needed for
the g^3 ruled producer, using smoothness/Bertini/connectedness. The gc class
need only be a Chow class for the second identity; no unproved claim that it
is an integral smooth curve is needed. The residual modulo V remains zero.

## All-order jets: invariant is essential

The ruled-bundle argument survives. On U x P1 the base monomials are unchanged
under a vertical chart change. Any positive-weight vertical jet coefficient
has a finite filtration whose graded factors are O_P1(-2 sum l_j), of strictly
negative degree. Thus all such coefficients vanish. The remaining polynomial
is pulled back from the base jet variables, and this statement is intrinsic
under the z-dependent transition functions of the nontrivial ruled bundle.

For a scalar invariant jet polynomial in characteristic zero, change only the
highest coefficient a_k of a tangent-to-identity parameter change. It changes
z_k by a_k*z_1 and fixes lower variables. Polynomial invariance gives
z_1*dP/dz_k=0, hence independence from z_k in the polynomial domain. Descend
in k to obtain P=a(z)*z_1^m. Its global gluing is a section of K_E^m, giving
the asserted one-dimensional space. This also supplies an alternate proof
that avoids choosing an inverse series on the regular locus.

This must always be stated for reparametrization-invariant jet differentials.
It is false as a one-dimensional assertion for the full Green-Griffiths bundle:
on an elliptic base, translation coordinates make all weighted base jet
monomials global. At k=3,m=5 there are five such GG monomials. The exact review
calculation gives dimension five before invariance and dimension one after
the unipotent invariance equations. The primary candidate correctly includes
the invariant qualifier. Both versions still lose positive vertical jets.
No characteristic-p extrapolation or full metric/Floer reconstruction follows.

## Nodal extension, graph quotient, and the Abel-map repair

For a connected labelled graph with fixed component line bundles and fibre
trivializations, the component-unit action is the incidence map of split
tori. A spanning tree gives an integral splitting, so its nonzero Smith
invariants are one. The exact quotient calculation is valid for supplied
units over any ring; that does not assert every family of components over
every ring has only componentwise scalar automorphisms without hypotheses.
The public implementation is the exact rational-point slice of this quotient.
Changed tests verify reversed tree orientations, a loop, gauge invariance,
cycle-coordinate inversion and zero/product/tree guards.

For E:y^2=x^3-x, P=(0,0) is nonzero and has order two. Identifying P with O
gives the stated projective nodal curve and the generalized-Jacobian extension.
The Poincare evaluation torsor has class P-O up to the declared orientation;
it is nonzero. Pullback by [2] kills that class, so the pullback semiabelian
extension is E x G_m after a splitting. Projection to the original extension
has kernel E[2] of order four. It is therefore a degree-four isogeny, not an
isomorphism of the original group. Node inversion still inverts G_m even though
the order-two extension class is unchanged. The actual extension is a written
geometric result; the graph checker explicitly does not compute it.

The auxiliary `receiver-source-proofs-v1.md` section 9 needs replacement:

> Topologically C is homotopy equivalent to E wedge S1, so pi1(C)=Z^2 * Z.
> The standard Abel map to Pic^0(C) is defined on C_smooth=E minus {P,O},
> after a smooth basepoint is chosen. This smooth locus has fundamental group
> free of rank three. Its Abel map kills commutators because Pic^0(C)(C) is
> a topological group with abelian fundamental group. No Abel map from the
> whole singular C into this group is asserted. Any separately supplied
> continuous map from C to that group would likewise kill commutators.
> Extending the algebraic Abel construction across the node instead requires
> an appropriate compactified Picard receiver, which is not the group Pic^0.

This retains a genuine obstruction on the actual smooth-locus Abel map and
the whole-curve topological calculation without inventing an extension.
Apply this qualification to every coverage occurrence of the unqualified
"nodal Abel map kills commutators from Z^2 * Z" sentence. It does not change G1.

## Moment correspondence and Floer authority

With the source's generator -sum w_i*d/dphi_i and omega=sum A_i*dphi_i^dt_i,
the Hamilton equation gives mu=-sum w_i*A_i*t_i. The ambient source form is
omega_can - omega_Y + omega_Y, because its Omega is -omega_can. Pulling back
the last factor adds sum w_i*A_i*dtheta^dt_i, cancelling the cotangent term.
The first coordinate theta and the retained input y make the graph globally
injective; compactness of S1 x Y gives an embedding. The half-dimension count
is correct.

At every pole/interior stratum, the moment image is exactly the stated open
interval and the stabilizer is the gcd of active weights. The finite enumeration
is exhaustive, including strata with only one active coordinate and all-pole
critical points. A useful hostile case is the effective weight vector (2,3):
although its global gcd is one, at level zero with unit scales it meets a
stratum with stabilizer order three. The program correctly rejects free
composition. Mixed weights (1,-1,1) at zero have a free regular level and
density 3/8; this is independent of the signs of the weights, as required.

Closedness, connectedness and spin of (P1)^n satisfy the literal source
theorem. At a free regular level, Z is oriented with trivial normal line in
spin Y; Delta is diffeomorphic to S1 x Z and is spin. The zero section is
exact, and the source's unobstructedness/embedded-composition conclusion
therefore applies with the chosen brane data. The source explicitly warns
that the resulting bounding cochain need not be zero. No Floer differential,
rank, product, continuation count or native response has been computed.

The inclusion-exclusion density is the normalized Liouville pushforward,
with each angular factor integrated out. It is a compact uniform convolution;
it cannot identify an unbounded Gamma law or a metric/clock receiver.

## Coverage and inherited debt

The 592 binding records preserve 200 distinct facets and 12 literal source
actions. They use 13 shared mathematical probe families; these numbers must
not be presented as 592 independent mathematical experiments. Sharing a
changed producer or a proved obstruction is legitimate, with the exact
receiver guard stated and all remaining operands retained. The strongest
direct receiver work is CM11, CM19, cubic incidence, original ruled jets,
actual nodal geometry and compact moment geometry. Many other rows are
changed-producer/type rejection passes rather than constructions on their
original native receivers. Their all-facet/all-parent closure flags are false.

The 50 inherited completed inputs and nine new Theory378 completion clauses
remain inputs. In particular, this campaign should not reopen CM15 same-surface
H1 maps/sufficient Weil level, the old CM19 four-branch exclusion, ruled E(3,5),
CM11 good ordinary reduction, GF4 formal inversion, the previous Gram repair
or the C5 punctured Abel section as undone work. Original contexts may quote
their old completion tests for provenance; the appended residuals, not those
literal historical quotations, govern successor work.

The 12 action applications have actual bounded mechanisms or exact failed
antecedents: cubic cylinder/Gram, quartic double-cover exceptional H1,
finite-derived full-map obstruction, rational CM11 fatness with absent ordered
Clifford map, nontrivial spin moment action, integral logarithm Smith mismatch,
dimension loss under moment reduction, nodal torus extension, tautological
index three, order-three nonintegral centering, and CM19 type rejection.
They do not establish each original source action's full completion test.
The Floer action, for example, gains an admissible changed spin carrier while
the original ruled spin/brane/response receiver is still pending. Likewise
the new cubic Gram example does not provide an exotic independently marked
target, and the finite-derived example does not supply the source formal-group
operator ring. These limitations are mathematically necessary.

The nodal Abel-map correction and the GG/invariant distinction are required
qualifications. Optional CM11 integral-order completion removes a spurious
new residual for these two reductions only. All other marked Tate, Chow,
period, spin, metric, full Floer and native-composition obligations survive.
