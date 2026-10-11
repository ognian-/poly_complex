# Independent skeptical reconstruction of the Theory376 geometry packet

This document is reviewer advice, not atlas admission. Root alone promotes.
The author advisory and stable seal have respectively SHA256
`0cf366856c7d1b86f29aaa1d813d4089aa4fbda0d9a160463fd8a95040d66064` and
`f9d6eab90422f29ec016b6e256baba9877fabdcd59418d72cf1b40e26752af9f`.
The final stable file is `geometry/seal-v2.json`. All 60 listed files match.
The earlier seal's actively written stdout qualification remains historical
evidence; the later seal corrects that one stability issue without rewriting it.

## 1. CM19 reconstruction and variance

The inherited B is the actual abelian variety constructed from the dual of
the integral polarized weight-one Hodge lattice OE. Thus multiplication by
eta on that *cohomological* lattice determines the dual torus homomorphism.
It preserves the Hodge decomposition and is algebraic by the classical
analytic/algebraic homomorphism comparison for abelian varieties. Its degree
is the absolute lattice determinant, independently recomputed as 343.
No physical period-coordinate basis for B is thereby produced.

The independent computation reconstructs eta=zeta+zeta^7+zeta^11 and obtains
the claimed degree-six minimal polynomial of eta^3. It verifies the matrix
of the six powers, determinant -391363 and its inverse, not only their stated
hashes. The rank-six determinant summand D=Res(K/Q)det_K(H1(B)) has K-dimension
one, and eta acts there by eta^3 because H1(B) has K-dimension three.

The complete Hodge-sign test, independently rerun on all 2*binomial(18,3)
mixed supports, gives precisely six; the 2*18 divisor supports give zero.
Together with the inherited L=Q(sqrt(-19)) comparison, this identifies the
mixed Hodge space with Hom_L(L,K)=K. The polarization on C supplies the
H1 duality and its Tate shift; a physical marked comparison must retain that
normalization. For Gamma in CH2(C x B)_Q its correspondence is
`x -> (pr_B)_*(pr_C^*x cup cl(Gamma))`, of degree H1(C) -> H3(B).
Pulling Gamma back by id x eta multiplies its output by eta^*, by the
projection/base-change formula. Pushforward would be a different operation.

The graph-polynomial operators in the author proof have the stated values
on each cohomological degree. They are actual rational Chow operations; only
their *cohomological* idempotence is used. If the resulting mixed coordinate
is z != 0, multiplication by z is invertible in K. Its orbit matrix has
determinant Norm(z)*(-391363), proving universal cyclicity, not merely six
examples. All three coefficient reconstruction rows for every supplied
example were independently checked. A genuine seed with unknown z still
proves span existence; its actual coordinates are required to specify the
three prescribed rational linear combinations. No integral cycle saturation
or initial seed follows from this statement.

The zero seed and ordinary divisor products are hostile controls: each has
zero mixed projection regardless of a nonzero total cycle class. The index
391363 concerns the two displayed power-basis lattices. It is neither an
integral Chow-image index nor an automatically identified maximal-order index.

## 2. The parity obstruction and its precise surface scope

The independent cross-sign test implies Hom(C,B)=0 up to isogeny. By
polarizations, it also rules out the reverse Hom and all cross homomorphisms
on powers. Divisor classes on C^r x B^s therefore have even aggregate degree
in each isotypic block. Products and block-preserving pullbacks preserve this;
proper homomorphism pushforward changes the degree in each block by an even
number, including non-surjective maps through their image. Translations act
trivially on cohomology. The Poincare kernel separates by isotypic blocks and
its Fourier transform takes degree i to 2d-i within a block. Pontryagin
products are proper pushforwards under the block-preserving addition map.
Thus this entire specified calculus cannot enter the mixed odd/odd summand.
This is a producer-class obstruction, not a nonalgebraicity theorem.

For a complete-intersection surface in an ambient C/B power, its ambient
class is a divisor product. Pairing with the *ambient* one C class and three
B classes vanishes by parity. A generically finite cover multiplies the
integral of the *pulled-back same four classes* by its degree. The statement
must retain these italicized restrictions: the proof says nothing about new
H1 classes or unrelated new maps on an arbitrary finite cover. In particular,
without an ample Lefschetz hypothesis one should not silently assume every
H1 map on a complete intersection extends from the ambient variety. This
qualification narrows ambiguous summary prose; it does not change the
calculation in the author's proof.

The product-of-curves domination argument has a stronger legitimate scope.
On D1 x D2 every degree-four term pairs two H1 classes on each curve; the
unique C class must pair with a B class. Composing their rational Hodge maps
with the curve polarization would give a forbidden cross Hodge pairing.
Every term is zero. Resolving a rational dominant map preserves H1 and the
relevant pullback intersection, and a generically finite map scales it by its
degree. This excludes arbitrary rational C/B H1 maps for a surface dominated
by a product of two curves in characteristic zero.

All 306 nonzero ordered Fermat-19 triples were enumerated independently, with
60 literal types and no actual-type Galois translate. A positive control
uses (1,1,17), which is present, so the search predicate is not identically
false. The differential basis yields the sign test. The exclusion is only
for the prescribed E-action in this degree-19 three-branch family. Higher
branch counts, other curves, higher Fermat varieties and arbitrary algebraic
correspondences remain eligible.

The auxiliary checks give Smith invariants 1^15,7^3, invertible mod2 linear
action of order63, and eta*bar(eta) polynomial x3-8x2+15x-7. The last is
nonconstant under the CM Rosati involution, so the fixed polarization metric
does not have a scalar similitude factor. The mod2 statement is a linear
statement on H1; an affine permutation of all spin structures needs its
chosen torsor origin. No brane, Floer or metric-transport map follows.

## 3. Saturation and the p-adic analytic bound

I independently reconstructed the 80 by 72 integer constraint matrix from
`X^*H+HX=0` and the E-valued matrix trace, with H=diag(2,2,3-2t).
Its rank is40, and its kernel is the supplied rank32 integral module L.
All Smith invariants of the inclusion L -> Z72 are1. More explicitly, the
review receipt stores an integral 32 by72 matrix J with J*L_basis=I32.
This is the missing explicit justification that passage from ambient matrix
coefficients to the saved Lie coordinates loses no p-adic valuation.

All 496 commutators were recomputed as actual cyclotomic matrices and compared
columnwise. The integer identity BR=10I32 and bracket Smith invariants
1^28,2^3,10 hold. Mod2 rank is28 and mod5 rank31: replacing integral bracket
saturation by rational surjectivity would incorrectly erase real obstructions.

Here is a fully spelled-out denominator argument. For every rational prime
p and positive k, v_p(k!) <= k-1. In a coefficient of total degree r in a
product of exponentials, a term with q positive factorial arguments has
denominator valuation at most r-q <= r-1. For the logarithm, write it as a
sum of (P-I)^ell/ell. Each of the ell nonconstant factors contributes at
least one positive factorial argument. The denominator bound becomes
`r-ell+v_p(ell) <= r-1`, since v_p(ell)<=ell-1. Sums cannot worsen this
bound. It applies to the fixed finite product of 496 commutators uniformly
and includes p=2.

The first nonzero total-degree term of the product and its logarithm is the
bracket term p^(2n)Bt. Every omitted term has r>=3. After dividing by p^(2n),
its valuation is at least
`(r-2)n-(r-1)=(n-2)+(r-3)(n-1)`.
For n>=2 this is >=n-2 and tends to infinity with r. The resulting series
is restricted and its error E is p^(n-2)-Lipschitz on Z_p^496, because an
integral monomial is 1-Lipschitz there. Formal unitary and determinant
identities put each coefficient in the rational Lie space. Applying the
integral retraction J proves the same bound in the actual 32 coordinates.
No denominator of H inverse is introduced by this argument.

For n>=2 the exponential and logarithm converge inversely on p^n Mat3(OE_p)
and 1+p^n Mat3(OE_p), including ramified and split products. The identities
`log(g)^*H+Hlog(g)=0` and `trace(log g)=log det(g)` yield exactly p^n L_p.
The inverse direction follows from exponentiating the same identities.

Set c=v_p(10) and C=R/10. For y in p^(c+2)Z_p^32, the map
`t -> Cy-CE(t)` sends Z_p^496 to itself. Its Lipschitz exponent n-2-c is
positive for n>=c+4. The p-adic contraction theorem gives a parameter t,
and BC=I then gives F(t)=y. Each of the 496 limiting parameters is an actual
p-adic value; this is a finite product of actual commutators, not only a
limit in the closure of their subgroup. Consequently
`U_(2n+c+2) <= [U_n,U_n]` has the claimed meaning.

## 4. Actual local circle lifts and the residual global issue

The pinned 04-theta.tex invocation is explicitly local before being adelic.
An independent primary check of Borade et al., arXiv:2402.16808v2,
sections3.1,3.1.1 and4.1.1, confirms a circle extension, smooth Heisenberg
representation, local unitary splittings, and their product construction.
Its characteristic assumption is characteristic different from2, so Q2
is included. This import does not give the actual receiver's phase values.
Primary URL: https://arxiv.org/html/2402.16808v2

Use the actual inherited rational charts and the standard additive character
with Z_p conductor. At odd primes the projective integral symplectic action
preserves the line of 1_(Z_p^24): equivalently it preserves the unique line
fixed by the standard Heisenberg lattice (the factor1/2 is integral). At2
the inherited level8 subgroup has big-cell factorization: its integral linear
factor preserves the characteristic function, upper quadratic chirps have
trivial phase on Z_2^24, and lower ones follow by the self-dual Fourier
operator. The two actual inputs are the transported reference vectors;
the inherited chart denominator estimates bind these statements to U_n.

In this same Heisenberg operator extension, choose the scalar of an operator
above g uniquely so it fixes the nonzero reference vector. Products also fix
it, hence uniqueness proves that these choices form a homomorphism. The
source local lift has the identical underlying Heisenberg action, so its
ratio with this fixing-vector section is scalar by irreducibility. Being a
ratio of genuine lifts, it is a character. Smoothness follows directly by
evaluating the smooth source action on the vector: the character has an open
kernel. This argument would fail for two arbitrary projective sections or
for a splitting known only on rational arithmetic points.

Every such character kills [U_n,U_n]. The exact safe levels are therefore
23,10,15,10 at p=2,3,5,31. The associated product is a *finite-bad-prime*
bound. It is not established here as a full adelic principal level: every
omitted compact factor still needs its actual nonsplit integral model and
normalization comparison/perfectness argument. Smoothness alone does not
exclude a character at an omitted prime. Minimal conductors, phase values,
same-surface rational H1 maps and nonzero ordered period remain absent.

## 5. Authority and validation scope

Six scoped candidates are arithmetically and mathematically supported with
the explicit surface/linear-spin/source-import qualifications above. The two
new questions remain pending. No exceptional CH2/CH3 seed, full global Weil
level, physical CM19 integral marking, cubic329 cycle or prescribed KS map
has been supplied. No full parent or standing benchmark hard gate is closed.

The exact reviewer run uses the installed Sage launcher, not a relabeled
numerical calculation. No Lean proof is claimed: the main analytic argument
and imported Hodge/Weil realizations are beyond a small selective formal
kernel. The explicit matrix certificate is exact computational evidence;
formalizing it alone would not verify those imports or create a cycle.
