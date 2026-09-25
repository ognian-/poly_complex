# Theory270 — independent solid review

Advisory mathematical review after the blind freeze and the Hodge review.
Baseline `7aec3ae1f505b951c3fca1d8a63b52b3f71a7b2b`.
`automatic_promotions = 0`. The reviewed proof, receipt, code, tests and
source have byte pins in the companion JSON. All 163 lines of the mirrored
`2403.08472v3/source/general_solid.tex` were freshly read without mutation.

## Verdict and exact scope

The arbitrary ordinary-derived-input product theorem and the uniform finite
solid-envelope extension pass independent reconstruction under the pinned
solid foundations. The crucial new step is a uniform two-triangle
construction for every ordinary unbounded complex; no common amplitude
bound or splitting of that complex is assumed. The derived-limit result
then applies to the actual supplied bonds, without resolving those bonds.

This does not prove arbitrary solid product exchange, dualizability of E,
smashing completion, perfectoid realization, or existence of a nonzero
outer defect. The conclusion is conditional on the explicitly imported
source foundations, distinct from the finite arithmetic receipt.

## 1. Finite global dimension really includes arbitrary modules

For `R=Z[t]`, identify `R tensor_Z A` with finite polynomial strings with
coefficients in the underlying abelian group A. The map delta is
`t tensor 1 minus 1 tensor t_A`. A nonzero top coefficient cannot cancel:
its contribution in degree one higher is the same coefficient. This
establishes injectivity for arbitrary A, including torsion and infinite
rank, without division. The displayed finite telescoping formula proves
that the quotient is A, so the induced-module sequence is exact.

Every abelian group has a free resolution of length at most one; tensoring
it with the Z-free ring R gives a projective R-resolution of either induced
term of length one. Lift delta to these resolutions. The mapping cone has
length two and resolves A because delta is injective. Localizing at 1+t
takes projectives to projectives and leaves a B-module unchanged. Thus
`gldim B <= 2` is justified for all ordinary B-modules, not only finite or
finitely generated modules. There is no corresponding solid-heart claim.

## 2. Finite overlap, not a hidden boundedness assumption

The source's exact products and exact filtered colimits imply that products
and coproducts commute with each cohomology functor in the standard
t-structure. For a family `Z_q` with only finitely many nonzero
`H^r(Z_q)` at each fixed r, the canonical sum-to-product map induces the
ordinary finite sum/product isomorphism in that degree. Nondegeneracy
then detects an equivalence. Indices may run in both directions. No
convergence assertion or truncation-limit interchange is needed.

For ordinary projective `P_i^q`, its image `A_i^q` is a retract of a
coproduct of copies of the unit. Thus `L A_i^q` is a retract of a coproduct
of copies of E and lies in the actual inherited window `[-1,1]`.
This is a bound on one supplied coefficient class, not uniform Tor
amplitude on arbitrary solid coefficients.

The source compact-product lemma is applied only to the family of
degree-zero `A_i^q`, with q fixed. This is within its common-upper-bound
hypothesis for every index set i. Thereafter the product rearrangement
uses only that a shifted output window `[q-1,q+1]` overlaps a fixed
observed degree in at most three q-values. Input windows overlap in one.
All arrows are canonical and their composites with every i-projection
give the original tensor comparison. This rules out replacing the
comparison by an accidental abstract isomorphism of objects.

## 3. Two syzygy triangles handle genuine unbounded nonformality

Choose in each degree a free surjection `P_0^q -> H^q(X)`. It lifts through
the cycles of a representative complex because its domain is projective.
The resulting chain maps from all `P_0^q[-q]` sum to a map `P_0 -> X`;
no boundedness of the representative is needed. Cohomological
surjectivity makes the long exact sequence of its fibre Y1 into

    0 -> H^q(Y1) -> P_0^q -> H^q(X) -> 0.

The preceding degree's surjectivity is exactly what removes the preceding
connecting term. Dimension shifting lowers projective dimension from at
most two to at most one. Repeating gives Y2 with projective cohomology
in every degree. For each q, the identity of `H^q(Y2)` lifts through its
cycles; the direct sum of these maps is a quasi-isomorphism from the
formal projective complex. This proves formality of Y2, not of X.

For every i choose these triangles separately. The natural product
comparison is a map between exact functors on the discrete family
category `S^I`; products preserve finite triangles in a stable category,
and L is exact. Two-out-of-three first on
`Y2_i -> P1_i -> Y1_i`, then on `Y1_i -> P0_i -> X_i`, gives the actual
canonical comparison for arbitrary ordinary X_i. Nonfunctorial resolution
choices cause no problem, since naturality applies to the chosen maps.

The Koszul hostile is correctly nonformal: the sequence on the regular
pair `(p,t)` represents a nonzero generator of `Ext^2_B(B/(p,t),B)`.
The localization at 1+t does not kill that residue, since 1+t maps to 1.
Thus the proof is not just a relabeling of split shifted coefficients.

## 4. Actual tower bonds and finite solid envelopes

The product comparison is natural for every actual endomorphism of the
tower product, hence intertwines the Roos shift formed from the supplied
bonds. Exactness then identifies its fibres. There is no need to choose
a resolution functor compatible with all bonds or to manufacture backward
maps between successively larger localizations. This gives O=0 for the
stated ordinary towers, with `D(limit)=Rlim D(stages)`, not necessarily zero.

For envelope depth zero, flattening arbitrary product indices reduces
the claim to the ordinary theorem; product retract data remain actual
retracts. At the next depth, products preserve cofiber triangles and
retracts. Naturality and two-out-of-three apply uniformly to each supplied
presentation. This induction establishes both product closure of A_d and
exchange for its families, with one finite d shared across the family.
The Roos fibre adds at most one available depth, so any fixed finite
number of nested countable limits is covered.

This is a presentation theorem, not a membership algorithm. Unbounded
depth across stages receives no certificate from finite prefixes. A
constant tower on `iota(B[1/p])` remains the important separator: O=0 but
its completion defect remains nonzero. No inference from vanishing finite
t-adic observations or from conservativity of Gamma enters the proof.

## 5. Verification and remaining boundary

I independently ran

    PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=apoly python apoly/test_theory270_solid.py -v

All ten tests pass. Inspection confirms exact integer/Fraction input
validation, preservation of the leading coefficient, reconstruction of
the polynomial remainder, the cohomological overlap formula, and hostile
abstention for arbitrary solid inputs or missing uniform depth. The
test suite is explicitly a finite arithmetic shadow, not a native solid
category evaluator or a proof by sampling.

No blocking mathematical error was found. The result strictly reduces the
outer-defect frontier: a counterexample must escape the supplied uniform
finite envelope (or refute one of its imported hypotheses). Merely
presenting growing depth does not show that no alternative bounded-depth
presentation exists, and does not show O is nonzero. A genuine new example
still needs an exact noninvertible induced `1-s_F` in the native receiver.
All standing hard obligations and main-agent admission boundaries remain.
