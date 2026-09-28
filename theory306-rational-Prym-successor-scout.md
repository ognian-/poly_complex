# Theory306 successor scout — rational coefficients for the 2-torsion Prym

Status: **candidate route, not a new theorem or campaign promotion**.
`automatic_promotions=0`. This bounded source inspection does not extend
Theory306's accepted complex-coefficient scope. The proposed coefficient
change keeps every variety, stack, sheaf, and the base `B=A1_C` over C;
it is not descent of their fields of definition.

Baseline: `7167b0488ef73250facf822c724368dd04055ffe`.
Pinned primary source: *Fourier duality on compactified Prym fibrations*,
[arXiv:2609.31604v1](https://arxiv.org/abs/2609.31604v1), inspected read-only at
`../poly-assist/sources/arxiv/2609.31604v1/source/main.tex`.
SHA-256: `24b4cc69754b913bd8d21679d640fd46b58e2a5d15abcc725835b3ea38c49df8`.
All line anchors below refer to these exact source bytes, not PDF lines.

## Assessment

No unavoidable nonrational scalar was found in the defining formulas for
this receiver. The strongest successor is a coefficient audit of the
explicit source correspondences, including its singular stacky tau functor.
The fact that character values are signs is promising but is not, by
itself, an adequate proof about singular Fourier-Mukai kernels.

Here `Gamma=J(C)[2]=(Z/2)^4`. All stabilizers, subgroups, and products of
the quotient groups used in these constructions have exponent two.
Their eigenvalues and characters are therefore ±1. The five nodal positions
`a^5=1` are complex geometric points, not coefficients multiplying their
cycle classes. They do not force a fifth-cyclotomic coefficient field when
the underlying base remains C.

## Exact source anchors and proposed rational replacements

| Source lines | Source operation | Candidate rational-coefficient audit |
|---|---|---|
| 1040–1045 | Correspondences are explicitly defined with complex coefficients; composition is proper pushforward of a refined intersection. | Replace only the coefficient tensor factor by Q; the geometric operations are rational. |
| 339–349, 438–450 | Eigensheaves, representation-ring decomposition, and fixed-point localization, including the inverse localization map. | `R(Gamma) tensor Q = Q^16`; use the rational idempotents below and the same localized Thomason map. |
| 453–475 | Eigenvalue reweighting rho and the full, potentially singular, tau construction. | Reweight the ± eigensheaves with signs; use the rational tauEG already identified by the source. |
| 387–397, 410, 467 | Stack pushforward, tauEG, and its localized isomorphism are already defined over Q; finite representation line-bundle Chern classes vanish rationally. | Stack denominators such as `1/|G|` are rational, including nonrepresentable pushforward. |
| 488–514 | Stacky Chern character and moving/fixed Todd factors. | Nontrivial eigenvalues are -1, so the moving factor has nonzero rational constant term `2^rank`; its inverse has rational coefficients. |
| 1258–1262 | The descended Poincare kernel and its inverse are honest coherent/derived sheaves on the indicated quotient products. | Their classes start in integral K-theory. No unverified projective representation or extra root of unity should be inserted. |
| 1331–1346 | Definitions of G, G-inverse, their degree pieces, and p/q projectors. | These use tau, virtual Todd classes, degree extraction, finite sums, and correspondence composition; check that each receives rational inputs. |
| 1636–1649, 1673–1685 | Finite Fourier transform and character averaging. | Factors are character signs and reciprocal group orders, not a unitary square-root normalization. |

Concretely, the representation-ring projection at `g in Gamma` would be
given over Q by

    epsilon_g = (1/16) sum_(chi in Gamma-dual) chi(g)^(-1) [chi].

On a g-fixed sector the source's eigenvalue operation would be

    rho_g([E_+] + [E_-]) = [E_+] - [E_-].

Thus the natural candidate for its full singular tau is the same composite

    tau_Q = tauEG_Q o rho_Q o (iota_*)^(-1) o pi_Q,

not merely a smooth formula involving ch(P). Source lines 343–349 describe
the inverse fixed-point-localization operation over the representation-ring
localizations; lines 467–469 explicitly give the tauEG isomorphism over Q
before extending scalars to C. These are particularly useful audit anchors.

For a moving bundle with formal Chern roots x_j, its g-eigenvalues are -1,
so the denominator entering the source's Todd operation has the form

    chEG(rho_g(lambda_-1(V-dual))) = product_j (1 + exp(-x_j)).

Its constant term is `2^rank(V)`. Formal inversion in the relevant finite
Chow grading introduces rational coefficients only. The fixed part has the
ordinary rational Todd series. This does not claim integrality, or even
coefficients in Z[1/2]: ordinary Chern/Todd denominators also occur.

The familiar cohomological character projector likewise has the rational
cycle expression `(1/16) sum_gamma kappa(gamma)^(-1) [Graph(sigma_gamma)]`.
This only explains rational isotypic splitting; it does not replace the
source's additional perverse projector construction.

## Remaining verification gates for a successor

1. Write the rational versions of pi, rho, localized inverse pushforward,
   and tauEG on every actual quotient/product sector. Verify scalar-extension
   compatibility with the pinned singular tau definition. Products of
   exponent-two groups stay exponent two, but this must remain true of each
   chosen presentation used in the audit.
2. Track the honest P and P-inverse classes, all virtual tangent terms, and
   the finite grading of their Todd inverses through lines 1331–1346. The
   smooth formula alone is insufficient because the fibre products carrying
   the Fourier-Mukai kernels can be singular.
3. After establishing rational preimages of the *explicit* source cycles,
   use injectivity of `CH(-)_Q -> CH(-)_Q tensor_Q C` and compatibility with
   composition to transfer the source's polynomial identities: idempotence,
   orthogonality, and the diagonal sum. The relevant complex identities are
   stated at 1351–1362 and proved for projectors at 2501–2516. This proposed
   route does not require guessing arbitrary rational representatives of
   unspecified complex projectors.
4. Separately check rational homological realization and the perverse
   truncation identification using the rational sign-character projectors
   and conservative, t-exact coefficient extension. Do not infer a rational
   theorem merely from the isolated `BQ` notation at lines 1356–1358: the
   source's general correspondence convention is complex and its surrounding
   realization argument is written with C coefficients.

The cross-character vanishing proof at 2017–2023 introduces no new obstacle:
in this case the unequal character ratio can be chosen to be -1, and the
resulting scalar difference is 2. The Adams argument at 2487–2492 uses
integer powers and coefficient separation, not nonrational constants.

These observations specify a sharply bounded and plausible successor.
They do not publish rational Chow projectors now, remove any native
good-fibration guard, descend the geometry to Q, establish a stronger
multiplicative Chow decomposition, or discharge a standing benchmark.
