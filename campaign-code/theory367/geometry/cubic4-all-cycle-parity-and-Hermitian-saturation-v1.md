# All-characteristic cubic-fourfold cycle parity and the actual Hermitian lattice

Author advisory for root mathematical review. The exact primary spans and
the actual completed parent Source probes precede constructor selection;
their chronology is frozen in `constructor-choice-v1.json`. This proof uses
algebraic Riemann–Roch on the smooth projective ambient scheme. It does not
lift a characteristic-two surface to characteristic zero. No old plane
enumeration is repeated. `automatic_promotions = 0`.

## A receiver-local parity theorem for every algebraic cycle

Let \(X\subset\mathbb P^5_k\) be a smooth cubic fourfold over a field, and
let \(h=c_1(\mathcal O_X(1))\). For every integral codimension-two algebraic
cycle class \(x\in\operatorname{CH}^2(X)\),

\[
\deg(x^2)\equiv\deg(h^2x)\pmod2. \tag{1}
\]

This statement includes singular surfaces, signed sums and arbitrary
multiplicities. Smoothness is required of \(X\), not of a representative
surface. The congruence concerns integral intersection **degrees**. It is
not an asserted mod-two equality in the whole Chow ring.

The explicitly imported foundational facts are these. On a smooth
projective scheme, every coherent sheaf has a finite locally free
resolution, so \(K_0(X)=G_0(X)\). For an integral subvariety \(S\) of
codimension two, its class \(e_S=[\mathcal O_S]\) has rank zero,

\[
c_1(e_S)=0,\qquad \operatorname{ch}_2(e_S)=[S]. \tag{2}
\]

These are the support/topological-filtration leading-Chern identities,
with their coefficient one at codimension two. Here is the local reason
the singular locus creates no extra assumption. Remove a closed subset
of \(S\) of codimension at least one until its embedding is a regular
codimension-two immersion. The generic local ring of the smooth ambient
at \(S\) is regular of dimension two, and the ideal is a regular sequence
there. Its Koszul resolution has localized Chern character with leading
term the fundamental cycle with multiplicity one. The deleted locus has
ambient codimension at least three. Localization on Chow groups therefore
does not change or create a codimension-two class. There is no divisor
supported on \(S\), which gives integral \(c_1=0\). The same argument works
without requiring a global smooth resolution of \(S\). The localized
character construction, support and perfect-complex guards are pinned in
[Stacks 0FB0](https://stacks.math.columbia.edu/tag/0FB0); the associated
cycle multiplicity is pinned in
[Stacks 02QV](https://stacks.math.columbia.edu/tag/02QV). The use of the
leading-Koszul normalization is an imported intersection-theory
foundation, reconstructed locally here, not a Lean theorem.

Choose \(e=\sum n_S e_S\) for a written cycle \(x=\sum n_S[S]\). Then
\(\operatorname{rank}(e)=0\), \(c_1(e)=0\), and \(\operatorname{ch}_2(e)=x\). All Chern classes

\[
c_i(e)\in\operatorname{CH}^i(X)
\]

are integral classes of the virtual locally free resolution. In rational
Chow groups the character expansion is

\[
\operatorname{ch}(e)=x+y+z,
\quad y=\frac{c_3(e)}2,
\quad z=\frac{c_2(e)^2-2c_4(e)}{12},
\quad c_2(e)=-x. \tag{3}
\]

The formula applies to virtual bundles by additivity of the Chern
character and the total-Chern definition. Exact character and tensor
formulas were read and pinned from
[Stacks 02UM](https://stacks.math.columbia.edu/tag/02UM). Torsion in a Chow
or \(K_0\) representative does not affect the degrees in this argument;
we do not quotient torsion before asserting that the displayed Chern
degrees are integers.

The tangent exact sequence gives

\[
c(T_X)=\frac{(1+h)^6}{1+3h}
 =1+3h+6h^2+2h^3+9h^4.
\]

Thus

\[
\operatorname{td}(T_X)=
1+\frac32h+\frac54h^2+\frac34h^3+\frac13h^4. \tag{4}
\]

The Todd expansion is independently pinned in
[Stacks 02UN](https://stacks.math.columbia.edu/tag/02UN).
Algebraic Riemann–Roch for the structure morphism to the field, applied
term by term to a finite locally free resolution, gives

\[
\chi(e)=\deg z+\frac32\deg(hy)+\frac54\deg(h^2x).
\tag{5}
\]

This uses the smooth projective morphism \(X\to\operatorname{Spec}k\),
with finite-dimensional cohomology and hence integer Euler
characteristic; this exact version is pinned in
[Stacks 02UO](https://stacks.math.columbia.edu/tag/02UO). It is valid in
characteristic two. The fractions belong to the rational Chow
calculation, and Euler integrality, rather than a division by two on a
native lattice, will decide the congruence.

Set

\[
d=\deg(h^2x),\quad a=\deg(hy),\quad s=\deg(x^2),
\quad c=\deg c_4(e).
\]

Since \(\operatorname{ch}(e(1))=e^h\operatorname{ch}(e)\), equations (3)–(5)
give the exact finite difference

\[
\chi(e(1))-\chi(e)=a+2d. \tag{6}
\]

Both Euler characteristics and \(d\) are integers, so **\(a\) is an
integer**, even though \(y=c_3(e)/2\) was introduced rationally. Multiplying
(5) by twelve and using (3) gives

\[
12\chi(e)=s-2c+18a+15d. \tag{7}
\]

Every term here is an integer. Reduction modulo two gives \(s+d=0\),
which proves (1). This establishes the all-cycle characteristic-two
antecedent that the previous Hermitian gluing argument deliberately left
open. An embedded-smooth-surface adjunction proof alone would not have
been sufficient for that antecedent.

The choice of virtual resolution is retained as proof data. It is not
canonically reconstructed from a numerical vector. A different
representative changes the higher Chern and Euler terms consistently and
leaves (1), an identity of degrees attached to \(x\), unchanged.

## Alternate proof on a smooth embedded surface

For a smooth surface \(S\hookrightarrow X\), normal-bundle adjunction
gives

\[
S^2=6\deg S-\deg c_2(T_S)
      -3\deg(hc_1(T_S))+\deg c_1(T_S)^2.
\]

Surface Riemann–Roch makes
\(\deg(c_1^2+c_2)=12\chi(\mathcal O_S)\) even, and its twist finite
difference makes \(\deg S+\deg(hc_1(T_S))\) even. Combining them proves
(1) on this smaller receiver. This is a useful independent derivation
and a sign check. The preceding \(K_0\) proof is the route that covers
arbitrary singular algebraic cycles, without importing resolution of
surfaces in characteristic two.

## Application to the marked smooth Hermitian cubic fourfold

Now bind the theorem to the actual receiver

\[
H:\quad X_0^3+\cdots+X_5^3=0
\quad\text{over }\overline{\mathbb F}_2.
\]

Its six partial derivatives are \(X_i^2\), which have no common
projective zero. Thus the smoothness guard is satisfied directly in
characteristic two. Let \(\Lambda\) be the inherited lattice generated by
the 891 actual planes, with its supplied 23-plane basis and Gram matrix
\(G\). Necessary input certificates give

\[
\operatorname{rank}\Lambda=23,\quad
\det G=4,\quad
D=\Lambda^\vee/\Lambda\simeq(\mathbb Z/2)^2.
\]

The primary Hermitian source gives the rational middle span. The exact
integral Gram computation and all-plane coordinates remain inherited
input evidence. They are not regenerated as a trust ritual. The present
checker only uses the Gram and the three previously classified
discriminant representatives because these are necessary inputs to the
new all-cycle theorem's application.

Let \(N\) be the full geometric numerical codimension-two cycle lattice.
The pairing with the rationally spanning planes injects \(N\) into
\(\Lambda^\vee\): a class pairing zero with the plane span pairs zero with
all middle algebraic classes and is numerically zero. Hence

\[
\Lambda\subset N\subset\Lambda^\vee,
\qquad [N:\Lambda]^2\mid4.
\]

The second condition follows because \(N\) has an integral Gram matrix;
its determinant is \(4/[N:\Lambda]^2\). Consequently the only possible
indices are one and two. For index two, \(N/\Lambda\) would be one of the
three order-two subgroups of \(D\).

The supplied three nonzero half-cosets have representatives with

\[
(s,d)=(22,7),\quad(12,5),\quad(14,5).
\]

All violate (1). This failure holds throughout each coset. Indeed a
plane has self-intersection three and degree one, so \(h^2\) is
characteristic on \(\Lambda\). For \(w\in\Lambda^\vee\) and
\(l\in\Lambda\), the change of the parity defect is

\[
((w+l)^2-h^2(w+l))-(w^2-h^2w)
=2(w,l)+(l^2-h^2l)\in2\mathbb Z.
\]

Thus none of the three possible index-two extensions contains any
representative that can be a numerical algebraic cycle. It follows that

\[
\boxed{N=\Lambda,\qquad \det N=4.} \tag{8}
\]

The Frobenius-fixed coset retained by Theory366 has the last pair
\((14,5)\), so the current narrowed question is covered explicitly too.
The new proof does not need to replay the arithmetic-conjugation action
or to assume that the cycle itself is defined over \(\mathbb F_2\).

## Authority, hostile receivers and remaining questions

The checker verifies the Todd expansion, the finite-difference
coefficients, the integer identity modulo two, the actual characteristic
vector, all three cosets and the current fixed one. Its receipt is
`cycle-parity-exact-receipt-v1.json`. The geometric support-to-\(K_0\) and
Riemann–Roch foundations are written mathematical imports, not
kernel-checked by that finite computation.

The saturation conclusion is the full **geometric numerical algebraic
cycle lattice on this exact smooth Hermitian fourfold**. It is not an
integral Chow-generator statement: homologically or numerically trivial
cycles are not presented by the plane lattice. It does not assert an
integral crystalline/l-adic cycle isomorphism at the characteristic prime,
an effective presentation of every surface, or a characteristic-zero
lifting theorem. The singular reduction of literal cubic329 fails the
ambient smoothness guard. The compact Fermat threefold has the wrong
dimension for (1). The standing octic and Kuga–Satake tensor still need
their actual target maps and marks. No affine integral MHS splitting or
physical GL10/84 comparison is inferred.

Reopen (8) if the supplied Gram/rational-span receiver changes, the cycle
equivalence notion changes, or a concrete algebraic cycle has the
forbidden degree/square pair. The broader Hermitian cycle/comparison
parent remains pending outside the numerical lattice target; root alone
can mark the exact local saturation facet answered and carry the residual
Chow, field, effectivity and other-target questions forward.
