# A different actual primitive CM carrier and its complete divisor supports

Advisory written mathematics, automatic_promotions=0. The source-watched
primitive-field action requires an actual field and CM type, followed by
actual divisor correspondences; a group presentation or the old mixed
K4/K7 support count does not do this. The selected source 2609.24114
at 334-397 supplies a necessary central-conjugation pruning argument;
it does not realize a field or a tensor. Its whole source digest and
the frozen preconstruction question are recorded in
selected-source-before-construction-v1.json.

The predecessor's actual C7 and mixed six-slot switch are necessary
comparators. They are not replayed, nor called missing. The construction
here uses the different field K11 and a genus-five carrier. It does not
provide the broader non-permutation four-surface switch automatically.

## Actual field, curve and primitive type

Let K=Q(zeta_11), with Phi_11=1+T+...+T^10. Its degree is ten by
Eisenstein after substituting T+1: all the intermediate binomial
coefficients are divisible by 11, and the constant is 11, not 121.
Its Galois group is (Z/11)^times, and complex conjugation is -1,
central and of order two. The fixed field K^+ is totally real, and
K/K^+ is a totally imaginary quadratic extension. This checks the
source's actual CM guard on a number field, not just a finite group.

Take the smooth projective normalization C of y^2=x^11-1 over Q.
The eleven finite roots are simple, and infinity is the twelfth simple
branch point of C->P1, hence Riemann-Hurwitz gives genus five. Infinity
is a single rational point o. The actual automorphism

    sigma(x,y)=(zeta_11 x,y)

fixes o and is defined over K. A basis of regular one-forms is
x^j dx/y for j=0,...,4: at a finite branch point dx/y is regular,
and at infinity the order of x^j dx/y is 8-2j, nonnegative exactly
for those five indices. Their sigma* eigencharacters are 1,...,5.
Conjugate forms have characters 6,...,10. Thus all ten nontrivial
characters occur once on rational H1 after extension to K; the
minimal polynomial of sigma* is Phi_11.

The Jacobian A=Jac(C) has dimension five, and sigma induces an actual
algebraic endomorphism. The faithful embedding Q[T]/Phi_11 -> End(A)_Q
therefore gives CM by K. Its actual Hodge CM type is
S={1,2,3,4,5}. This type is primitive: its stabilizer under
multiplication by (Z/11)^times is the identity. For an abelian Galois
CM field, a type induced from a proper CM subfield must be a union of
cosets of the nontrivial subgroup fixing that subfield and so has a
nontrivial stabilizer. The exact script tests the ten multipliers,
their distinct images of S, and S disjoint union -S={1,...,10}.
Equivalently the only proper CM subfield here is the imaginary
quadratic field: its two induced types are the quadratic-residue
coset {1,3,4,5,9} and its complement, neither equal to S.

This is a concrete primitive field/type/carrier, not arithmetic
descent of the sigma graphs to Q, an integral Betti basis, or a
new four-surface switch. Its construction over Q and individual
endomorphisms over K are separate assertions.

## Actual graph divisors and their entire middle classes

For a=0,...,10 form the actual divisor on C times C

    D_a = Gamma_(sigma^a) - {o} times C - C times {o}.

Both projections and o are literal algebraic maps/cycles. Subtracting
the two Tate legs leaves the entire middle cohomology class, not a
chosen projection of an unspecified divisor. For each j=1,...,10 set

    D(j) = (1/11) sum_a zeta_11^(-ja) D_a.

Retain the graph variance convention: Gamma_sigma is {(x,sigma(x))},
and pr1*([Gamma] cup pr2*alpha)=sigma*alpha. The displayed coefficient
therefore projects to eigencharacter j. Opposite labels are paired, and reversing graph
variance exchanges them; no unlabeled diagonal is asserted. Orthogonality
of the eleven characters supplies the ten rank-one projectors on the
ten eigenlines. The invariant rank is zero.

On H1 the curve polarization pairs character j only with -j, and that
pairing is nonzero: invariance forces all other pairings to vanish,
while nondegeneracy and multiplicity one force the opposite pair
to be nondegenerate. Thus D(j) has its entire middle K-coefficient
class supported on a single ordered opposite-character dyad, with
the actual nonzero polarization factor retained. It gives an actual
Hodge divisor, since opposite character one-forms have complementary
Hodge types. It is not a four-slot non-permutation tensor.

The cyclotomic relation even has a divisor proof here. On C times C,
the rational function y1-y2 has zero divisor sum_a Gamma_(sigma^a)
and pole divisor 11({o} times C+C times {o}). Generic zeros are simple
because x1^11=x2^11 has eleven distinct roots; the vertical pole
orders are eleven. The point (o,o) has codimension two and contributes
no extra divisor. Consequently sum_a D_a=0 in CH1 exactly. This is
an actual Chow relation, stronger than a zero H1 norm action.

The Fourier coefficients require K and division by 11. Neither the
integral lattice index, the original prime-three defect nor an
integral marked period comparison is discharged. Algebraic divisor
correspondences on C and the induced Jacobian endomorphisms exist;
numeric entries of the polarization in an independently marked
integral Betti basis remain separate data.

## Four actual surface maps and their complete ordered kernel pushforward

This is a further construction, not an assertion that the preceding
ten dyads are themselves a four-factor switch. Let iota:C->A be the
Abel-Jacobi map p->O_C(p-o), and S=C times C with base point (o,o).
All four maps to the same actual A are regular and defined over K:

    f1=iota pr1, f2=iota pr2,
    f3=iota pr1+iota pr2,
    f4=iota pr1+sigma_A iota pr2.

Let Poin be the normalized Poincare line on A times A^vee, and on
S times (A^vee)^4 let K_i be its pullback using f_i and the i-th
dual factor. These are actual algebraic lines, normalized at the
chosen zero sections. Form the literal integral cycle

    Z = pr_((A^vee)^4)* (c1(K_1)c1(K_2)c1(K_3)c1(K_4)).

S is proper of dimension two, so this is in CH2((A^vee)^4); the
target has dimension twenty. It is not the graph image of S, whose
codimension there would be eighteen. Poincare normalization makes
the entire c1 of each K_i mixed H1(S) tensor H1(A^vee); there are
no Tate legs silently discarded in this calculation.

Use the actual K-eigenclasses e_a in H1(C,K), a=1,...,10, with
kappa_a=integral_C e_a cup e_-a nonzero, and kappa_-a=-kappa_a.
The pullbacks of their corresponding A classes are respectively
e_a on the first C, e_b on the second C, e_c on both summed copies,
and e_d on the first copy plus zeta^d e_d on the second. Therefore
the exact ordered four-form period is

    I(a,b,c,d) = kappa_a kappa_b
       (-zeta^d [c=-a,d=-b] + [d=-a,c=-b]),

where labels are modulo eleven and bracketed conditions are 0 or 1.
The first sign is minus because the third one-form is moved across
the second to group the two C factors; in the second term the fourth
one-form moves twice. The kernel convention is the ordered perfect
H1 pairing between A and A^vee. Grouping the four source one-forms
before the four target forms uses six interchanges, hence contributes
plus. Thus the displayed periods give the entire four-slot class
of Z in the dual labels prescribed by that pairing, not merely one
nonzero numerical period.

Of the ten-thousand nonzero-character four-tuples, exactly 190 have
a nonzero coefficient: one hundred in each opposite-pair pattern,
with ten overlapping tuples. In an overlap a=b, c=d=-a, the
coefficient is (1-zeta^-a)kappa_a^2, nonzero. All remaining tuples
are exactly zero. For example (a,b,c,d)=(1,2,10,9) gives
-zeta^9 kappa_1 kappa_2, whereas (1,2,9,10) gives kappa_1 kappa_2.
The four-factor ordered output is consequently nonzero and is
constructed from actual rational surface maps and divisor kernels.
The surface and four maps replace the absent complex-period-only
witness on this particular primitive-field receiver.

There is a sharp limit: every support is paired into opposite
characters. Products of paired polarization divisors already have
such supports; no exotic or non-pair-supported Hodge class is
constructed. More generally any four maps from C times C to A
obtained from sums of the two Abel-Jacobi maps and endomorphisms
diagonal in these characters have zero four-period outside the two
opposite-pair patterns, because each curve must receive exactly two
one-forms and its polarization pairs only opposite characters.
This is a bounded producer-family obstruction and a reopening
condition for a genuinely different surface or non-diagonal source
map. It is not a no-cycle theorem on primitive CM abelian varieties.

## What this adds and what the Hodge target still requires

The previous mixed K4/K7 product is not the only source carrier: there
is now a pure primitive K11 genus-five carrier, an explicit CM type,
eleven graph divisors, ten full-support Fourier components and their
actual principal-divisor relation, plus four actual surface maps and
an integral four-kernel CH2 pushforward with all 190 supports checked.
The accepted source action's
number-field, central-conjugation, embedding and divisor-input guards
receive an actual test. Its broader switch and target comparison remain
pending when it asks for stronger non-pair-supported outputs or an
actual declared-target bridge.

A fresh source inspection of the conditional KS amplification proof
(271-333 of generic.tex) confirms that a supplied nonzero algebraic
alpha is multiplied by independent rational factor operations.
It cannot manufacture alpha from the ten dyads above. The quadratic
K3-locus source uses supplied divisor Gram matrices, its cohomological
projector and antisymmetrizers, not asserted Chow idempotence. There
is still no literal cubic329 target vector outside Qh^2+Q[S], actual
proper correspondence from this curve/Jacobian to that standing client,
or prescribed KS tensor. The newly supplied four surface maps and
kernel pushforward have the explicitly bounded pair-supported output
above. Degree, variance,
field, coefficient denominators, marking and exceptional terms must
be checked before any target promotion. A new actual target map would
reopen all the associated Hodge/Gale/CM/retained-choice parents.
