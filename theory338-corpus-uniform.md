# Theory338 — fresh post-blind uniform proof and source challenge

The [blind packet](theory338-blind-halo.json) was frozen first, SHA-256
`9e469cf3e26d1efe08f2ae9c00196d77d91fa612c23aea54a77e355ece64c833`.
No corpus was read before that freeze. This advisory packet is
[theory338-corpus-uniform.json](theory338-corpus-uniform.json).
No native/shared files, corpus, atlas or registry were changed.

## Receiver-local verdict

The actual ordinary argument is sound in its declared scope:

- The principal-part shift preserves inner/outer supports and continuity, so
  it supplies x-preimages in the actual section modules and their quotients.
- It descends **k-linearly**, not A-linearly. For nonempty T, constant-section
  rows alternating0 and x^-1 survive finite-support-plus-diagonal quotienting:
  at any parameter point they are not eventually constant. Multiplication by
  x kills the original family but xR_x restores it, giving an actual quotient
  obstruction to A-linearity.
- Every nonzero element of A is x^n times a unit. Unit inverse action preserves
  supports; dividing lifts proves divisibility of the modules, quotient
  kernel summands and image.
- The written principal-ideal Baer/Zorn proof makes these divisible ordinary
  A-modules injective. Kernel and image identity maps extend to retractions,
  giving chosen abstract split-image normal form for every declared compact T.
- That normal form does not remove the cokernel. Omega+1 onto uses its
  separate inherited triangular-support proof; the compact product's
  non-surjectivity obstruction persists.
- The identity pair on ImF contracts in degrees0,1. This establishes bounded
  comparison-complex formality only, not an unbounded tower or solid adapter.

The root incorporated the reported precision: the quotient non-A-linearity
witness requires **nonempty** T. Empty T has zero modules and trivial R_x.
The final snapshot also retains a verified alternate kernel proof:
F R_x=R_x F on the actual coordinate-inclusion quotients, so R_x preserves
kerF and supplies its x-preimages; units preserve kerF too. This establishes
kernel divisibility without the compact kernel decomposition, and does not
make R_x A-linear. No broader parameter scope is promoted here.
No other mathematical defect was found in the reviewed snapshot.

## Primary-source challenge

Read all 556 lines of [Chencheng Zhang, A note on inverse limits of injective
modules, 2609.36089v1](https://arxiv.org/abs/2609.36089v1), from the read-only
mirror at `../poly-assist/sources/arxiv/2609.36089v1/source/inverse_limits_note.tex`.

Actual source TeX SHA-256:
`a1a7941775263fbac86fa3469c9a69072da9e6f135e9953b9c4df10bf2b526a3`.
Actual archive SHA-256:
`c4f4611bc6ad70f6bd963c3f095ee12729804a80ad045657dd154a27a111739b`.
Metadata and exact inclusive passage hashes are retained in the JSON.

The source's stabilization proof, lines411–420, uses precisely the ordinary
divisible-quotient/injective-submodule splitting pattern. Its stationary
Theorem B, lines219–235, has **split-monic** transitions and identifies an
ordinary limit/intersection. Its Roos onto proof, lines247–261, instead
requires **epimorphic** transitions. These mechanisms must not be conflated.
Coinduction is a proved source adjoint; no solid or section/product
comparison is supplied here. This is a fresh reading of a reused primary
source, not a second independent theorem.

A coefficient-matched hostile reconstruction uses actual nonzero divisible
A-module D, I=direct-sum_n D, and the right shift sigma. I is injective and
sigma split monic; finite support gives ordinary lim0. For the ordinary
countable Roos difference, however,

`R^1lim(I<-sigma I<-...) = D^N/D^(N) !=0.`

The JSON retains the complete finite-sum telescoping/kernel proof. This
prevents injectivity or bounded comparison formality from becoming an
unbounded higher-limit vanishing claim.

## Checks and authority

All 10 existing uniform tests pass. Additional independent finite checks:
304 x^n-preimages, 722 additive pairs, 160 field-scalar identities and 12 hard
malformed/category/choice/parameter rejections: **1,198 cases, all pass**.
These checks are finite companions, not the proof of injectivity, quotient
nonvanishing or arbitrary-section division.

The final reviewed snapshot hashes and prior draft hash are in the JSON.
Later native edits require a
successor/final review receipt. No native source binding, automatic promotion,
standing benchmark discharge, canonical/effective/continuous section, solid
transport or unbounded splitting is asserted.
