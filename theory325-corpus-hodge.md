# Theory325 conditioned Hodge / two-fibre exact-source receipt

Baseline `c9a958f1e9db27dd32656d8d73c841dfdacd670d`.
Blind halo frozen first at
`a322781b701f3937fc34349a9b0244b1c535f87e7bc96dc732405bc35f594148`.
Role `/root/t325_blind_geometry` was reused after this freeze as the
conditioned exact-source reader and geometric attacker. This is staged
conditioning, not a second independent reader. The independent review is
assigned separately. `automatic_promotions=0`.

The bounded source set was exactly three pinned mirrored papers. Their
raw TeX and archives were independently hashed; all matched the inherited
pins. Files were read in place. No corpus download, extraction, write,
metadata management, or external source search occurred. Official links
below identify the versions; no new official-version-page check is claimed.

## Asakura: genuine smooth family, qualitative extension, not a numeric bound

[Asakura, 1402.0074v2](https://arxiv.org/abs/1402.0074v2),
`../poly-assist/sources/arxiv/1402.0074v2/source/main.tex`:
raw SHA256 `eeb7e95f6cdaa0230c909eab867eb89027e01a94a67bf7652cd6277412c8be4a`;
archive SHA256 `9108f11a99e615ce45f09c6d1f0d96f56cb079b51afbcf673578682d4f66274e`.
Read lines140–215,338–771.

The theorem `main` requires a smooth projective family of elliptic surfaces
with section, a split multiplicative I_n degenerating to I_m with m>n,
and the fibre/section quotient NF. Full indecomposable-regulator passage
requires `NF_Q=NS_Q`. The self-product section, equations `e-km1` through
`e-km4`, explicitly supplies the smooth Kummer family over `a notin {0,1}`,
the model and section, singular values and Kodaira types, and the nearby
rank19/non-CM qualification. We retain the earlier correction that the
displayed NF=NS iff non-CM sentence applies away from a=-1.

In Step3, `km12` represents the extension by a logarithmic term and a
holomorphic-at-zero correction after the allowed F2 adjustment. Equations
`km13`–`km14` pass to the real Hodge receiver and give bounded smooth
remainder terms. The proof provides no numerical norm of the correction,
no effective neighborhood, and no regulator value at a chosen parameter.
It is not a source for the new actual period equation or the quantitative
period bound. Those are reconstructed locally in Theory325.

Adapter: smoothness of the resolved family, together with the fixed-domain
boundary estimate, permits a manifold-with-boundary transport. The explicit
Kummer product map normalizes the new beta period. Neither operation
constructs the source normal function's missing regular horizontal data.
The Tate constant-shift family and actual-flat-section translation in the
new proof show why residue/admissibility/homogeneous periods cannot fix
that data. The falsifying extensions are not claimed to be the fixed
algebraic cycle's regulators.

## KLM: the boundary terms and period ambiguity must remain

[Kerr–Lewis–Müller-Stach, math/0409116v1](https://arxiv.org/abs/math/0409116v1),
`../poly-assist/sources/arxiv/math-0409116v1/source/AJKLM.tex`:
raw SHA256 `b1abf974da5472e55c0b83549280e93d03730b4e1c31c03e1e771ee74cc8634e`;
archive SHA256 `00e2648e24e7752d4d15ea8db7e49895f56c3c0c9b24e054b76ceafb2a41cbd6`.
Read lines790–847 and1040–1155.

The n=1 example supplies the curve logarithms minus the membrane integral
with the matching branch and Tate convention. Changing the integral
membrane adds a closed period. The complex map and product remarks retain
proper-intersection/closed-cycle hypotheses and support the inherited
normalization, not numerical nonvanishing. Applying a closed-period
Picard-Fuchs identity to a moving membrane leaves boundary and moving-chain
terms; discarding them is not licensed by this source. Likewise arbitrary
flat complex translation of a normal function is distinct from the
discrete period ambiguity of a fixed membrane/regulator.

The new service therefore accepts neither an entered analytic bound nor
a raw nonzero complex period as an indecomposable-regulator certificate.

## Lekili: isolated-fibre Weinstein geometry versus the full two-fibre domain

[Lekili, 2609.23884v2](https://arxiv.org/abs/2609.23884v2),
`../poly-assist/sources/arxiv/2609.23884v2/source/kodaira.tex`:
raw SHA256 `06e5c99b6623361254e5c5e68589a6b19ef635ddce5c0efc77a7afa2627fea59`;
archive SHA256 `c0e3875c5616ea5b02352f71977a7144dea174cf8734068e7a446c4edd58c842`.
Read lines150–284,684–711,791–822,2464–2565,2828–2877.

The main theorem is for a relatively minimal elliptic fibration with
smooth total space, proper over a disk with exactly one singular fibre,
and a nowhere-vanishing holomorphic two-form. `thm:neighbourhood-surgery`
gives a sufficiently small Weinstein neighborhood for ReOmega, skeleton
F_red, and transverse-disk cocores. For I_n it is the positive cycle
plumbing. `subsec:bulk-data` gives H2 freely on all components and bulk
characters on that H2, with oriented components and exact graded spin
branes carrying bulk trivializations. The wrapped equivalence retains
those requirements; no unqualified two-fibre theorem is imported.

`lem:period-positivity` is uniform over winding/branches of a fixed
isolated-fibre setup. Its holomorphic units and sufficiently small radius
are not uniform constants for a family with colliding critical values.
They are not the new certified Kummer matching-period estimate.

Native adaptation: apply only the central isolated I4 plumbing/retraction
statement, extend its topology across a regular t-annulus, and then use
the independently constructed smooth parameter-domain bundle. This gives
H2=Z4 but does not transfer a primitive or Weinstein structure. The new
exact period computation detects a nonzero ReOmega period in the missing
matching direction on every real punctured parameter. Nearby I2 component
data span only saturated rank3; beta represents twice the missing primitive
quotient coordinate. Thus bulk data on those components alone omit a
coordinate as well. Pointwise phases on the punctured disk can kill the
real period; no continuous nowhere-zero such scalar phase extends across
the center. None of this forbids changing the form/domain or constructing
a different qualified categorical comparison.

## Question → proposal → probe → feedback

Q: Can the actual degeneration supply effective regulator data and a native
two-fibre comparison, beyond inherited qualitative nonvanishing?

Proposal: derive actual periods from the Kummer graph classes and Legendre
integrals, determine the fixed-domain lattice, then test exactness before
using the isolated-fibre Floer theorem.

Probe: the closed matching period is `C^2-A^2`; positive binomial integral
coefficients prove `|Z|>=(pi^2/4)|epsilon|` on radius1/8, with explicit
stronger rational constant. The transported domain has H2=Z4 while
nearby components span saturated rank3. Its real-period obstruction and
phase winding are nonzero. The derived homogeneous third-order equation
still leaves the normal-function forcing/initial extension data absent.

Feedback: genuine effective closed-period/Hodge-coefficient construction
and a sharper exactness/bulk obstruction; no numeric regulator certificate
and no Weinstein/categorical comparison. All standing same-receiver hard
gates remain open. Useful successor experiments must supply actual regular
extension data, or change/augment the symplectic comparison while retaining
the missing matching and bulk coordinate.
