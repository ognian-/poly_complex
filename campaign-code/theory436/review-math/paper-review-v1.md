# Independent review of the Theory436 octic manuscript

Reviewed frozen `paper/manuscript-v1.md`, SHA-256
`89940f8f021db4f52ed71057243b8b51daea269e1dcf8590bee8e67f205e0273`,
its README and draft manifest. The mathematical argument is accepted as a
bounded research draft with explicit exact-computation inputs. One rendering
defect must be corrected in a new version before presenting it as the current
reviewed draft. This review does not mean user acceptance or publication.

## Findings

1. Equation (15) contains an ASCII form-feed (U+000C, character position9088)
   followed by `rac14`, rather than the literal LaTeX command `\frac14`.
   This is an actual loss of the displayed normalization, despite the intended
   factor being recoverable from the surrounding argument. Correct in v2 and
   preserve the frozen v1 as historical evidence.
2. The title and frequent concatenations such as `degree128`, `rank36`,
   `multiplicity4`, and `Sections2–5` should be spaced for the intended outside
   mathematical readership. A suitable title is “A surface of degree 128 on
   the Fermat octic and its diagonal orbit lattice.” This is editorial and
   does not change the theorem.
3. Optional attribution precision: the coordinate-plane support description
   can cite Aoki §1, including its stabilizer criterion and Theorem1.1, instead
   of attributing the entire support exclusion to Theorem1.1 alone. That theorem
   explicitly asserts a represented character; the preceding stabilizer
   criterion gives the support restriction. The manuscript already gives the
   independent complete-intersection determinant route, so this is not a
   missing mathematical justification.

## Source and proof audit

The literal pinned Villaflor v5 Theorem1.1 gives the coefficient
-(n/2)!/degree(X)=-1/4 for this fourfold. Definition8.1 and Corollary8.1
give the signed-sum polynomial and the primitive pairing. The two negative
diagonal coefficients in the signed Fermat Hessian cancel, so the resulting
formula is exactly minus the socle coefficient divided by8^7. The discussion
after Theorem1.2 and Proposition5.1 supports the singular-CI deformation use.
The version and date in the bibliography agree with the pinned source.

The Stacks tags were opened directly and their actual hypotheses inspected.
[0FV9](https://stacks.math.columbia.edu/tag/0FV9) is the lci excess-intersection
formula. Base-changing the regular embedding Z_d→X along itself gives the
usual top-normal-Chern-class self-intersection formula. The base-changed map
is the identity of Z_d, so singularity of Z_d does not obstruct this
specialization. [0FF7](https://stacks.math.columbia.edu/tag/0FF7) identifies
expected-dimensional lci pullback of a fundamental cycle with the fibre
product cycle under its Cohen–Macaulay hypothesis. The proper intersections
in the draft meet this hypothesis; the local regular sequence gives the
claimed lengths. The bibliography describes these two tags accurately.
The directly inspected pages are frozen in `paper-source-pins-v1.json`.

The Aoki Remark2.2 and modern MMRV Definition3.8 equations agree with the
explicit coordinate conversions in (29). The product map in (27), its four
generic preimages, and the signed Fermat phase factors are correct. Aoki's
join/deletion theorem already yields the character algebraicity used here;
the draft states that limitation clearly and makes no exhaustive priority
claim.

The main theorem is mathematically self-contained in its definitions and
proof structure. It honestly depends on the linked ideal and integer-matrix
certificates for the stated finite reductions. It does not present a Boolean
computer output as a proof of a general geometric assertion. Saturation,
boundary components, residue normalization and the two distinct integral
lattices are all specified. The earlier independent mathematical review and
its two reconstruction receipts cover the finite computations relied on here.

The newly added short orbit argument was checked separately. On each of the
eight characters, alpha0=-3alpha1, alpha3=-3alpha4 and
alpha2=alpha5=-2alpha1=-2alpha4 mod8. Therefore rho1²=rho4²=rho5^(-1),
rho1⁴=-1, and rho4 rho1^(-1) has order2. The signed eight representatives
exhaust the resulting group action; their independently checked orthogonality
separates all sixteen classes. This correctly replaces dependence on brute
enumeration for the small S orbit, while the larger Aoki lattice remains an
explicitly identified exact computation.

The abstract and theorem preserve the important boundaries: reduced does not
mean irreducible; the generators are actual cycle classes; relative saturation
in L_A does not determine saturation in ambient H4; and the computed octic
presentation is not advertised as a new algebraicity theorem. The separate
old24 note is not smuggled into the self-contained paper. The README gives
an actual bounded checker and distinguishes its finite output from formal
verification. The draft is suitable as a concrete manuscript milestone for
this campaign after the normalization rendering fix and editorial cleanup;
external review and novelty assessment remain future work.
