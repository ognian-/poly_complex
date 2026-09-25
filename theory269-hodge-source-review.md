# Theory269 — exact-source Hodge review

Advisory source review after the blind freeze
`5aa882a90ba09999ae032d4b840f051e532ec52462adce1c77f0431487850606`.
`automatic_promotions = 0`. No corpus downloads, extraction, or mutation
occurred. This source packet is separate from the receiver-local proof review.

## Pinned semistable-reduction source

Adiprasito–Liu–Temkin, *Semistable reduction in characteristic 0*,
arXiv:1810.03131v2. The existing mirrored TeX has SHA-256
`b755818238494fce853dd079bf79ec1fe9656ecde0b4dabcc0e2da51b5bc62b7`;
its source archive has SHA-256
`a170606519a134faa6e46c2d98df3bf42fb4d7ed6e64a5bd9c60111ef43ed8ce`.
The exact TeX anchors read for this campaign are:

- Lines 190–209, `def:semistable`: regularity is measured in the actual
  lattice, and a compatible convex piecewise-linear height certifies a
  projective subdivision.
- Lines 329–334, the canonical-subdivision remark: projectivity of individual
  local subdivisions is insufficient; their height data must be compatible.
- Lines 775–825, `toricstackrem`, `liftth`, and `mainlogth`: the scheme chart
  can depend on its monoidal coordinates. Compatible quasi-local fan
  constructions descend through strict étale charts; unrelated local
  resolutions are not automatically such a construction.
- Lines 828–845, `semistabsec` and `semistableth`: the local target criterion
  includes regularity and reduced products of regular parameters. The
  general construction allows alteration of the base.
- Lines 851–884, `mainapp` and its discussion: characteristic-zero existence
  permits stack-theoretic base modification, and a projective scheme base
  can require an alteration. This is not a no-further-ramification theorem
  for the particular octic.

The source supports the framework, not the new octic chart identities or
their gluing. Theory269 must itself preserve `R_original=s*rho`, check
every old/new central intersection, exhibit compatible global weighted
ideals, and descend a common exceptional Cartier divisor. Its explicit
choice `-3E1-4E2-3E3` has the correct relatively ample sign for the convex
height convention. None of this source proves cycle-boundary nonvanishing.

## Chow-source precision

The general-scheme localization statement is [Stacks Lemma 42.19.3,
tag 02RX](https://stacks.math.columbia.edu/tag/02RX), read on 2026-09-25.
It permits a reducible scheme and its reduced closed complement. This is
the appropriate source for the SNC central fibre; the variety-only summary
[tag 0B5Z](https://stacks.math.columbia.edu/tag/0B5Z) points to that lemma.

[Proper pushforward, tag 02R3](https://stacks.math.columbia.edu/tag/02R3),
Definition 42.12.1, kills a cycle whose image has smaller dimension. The
base-field setting satisfies [the setup, tag 02QL](https://stacks.math.columbia.edu/tag/02QL).
These are live primary-source tag/date pins, not downloaded corpus entries
or claims of an immutable Stacks revision.

Their application here retains `dim(S)=1`, a proper modification, and an
isomorphism over the common complement. It neither makes the left map in
the resulting Chow sequence injective nor identifies the particular joined
boundary. The integral coefficient scope is retained.

## Guarded conclusion

The source challenge finds no theorem-hypothesis mismatch once the
general-scheme localization lemma is used. The actual global semistable
model and the surface-support quotient need their receiver-local derivation,
not source proximity. All three standing Hodge hard obligations remain open.
