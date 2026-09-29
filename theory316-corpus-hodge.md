# Theory316 corpus Hodge — trace invariance is not generator descent

Role: post-blind exact-source reader and atlas-adapter skeptic. The blind
Hodge/Kähler packet was frozen before this reading. The corpus mirror was
read only; no download, modification or management occurred. This note is
advisory. `automatic_promotions=0`.

## Pinned source and exact read

Selected suggested inventory source: Barnhart–Brysiewicz–Burr–Yahl,
*Restricted monodromy containing transpositions*, arXiv2609.23238v1,
submitted/updated2026-09-19. Source archive SHA256 from its metadata:
`fa070a5d27315731c91489454c53b9fa9c4559aaf3328494726010bfbcd0c18e`.
The metadata's original retrieval lane is wave27; being reconsidered in the
campaign's wave40 portfolio does not rewrite that provenance.

- Mirrored TeX: `../poly-assist/sources/arxiv/2609.23238v1/source/main.tex`.
  SHA256 `cf0d10822f465d2a8b13e535ffceabde33bf183477ea6775ab0e0ea2f42b77ae`.
  The unversioned mirrored alias has identical bytes.
- Metadata: `../poly-assist/sources/arxiv/2609.23238v1/metadata.json`.
  SHA256 `436b67eabf7f8c3a7e0edacda04ea52743faa319b19a6effea0bd23a04b16eda`.
- Read: introduction/main theorem, lines110–148; transposition subgroup and
  branched-cover definitions, lines280–390; generalized trace setup,
  proposition and proof, lines710–839; the fourth-root counterexample and
  generalized restricted trace theorem, lines839–880. Sparse interpolation
  statements were screened, not implemented or independently validated.

The main theorem assumes a branched cover of irreducible varieties, a
dominant map with a generic level set, a restricted cover of the same degree,
and a transposition in its monodromy. Under those hypotheses the theorem
relates the minimal block system and full symmetric-group property of the
restricted and ambient covers. None of these conditions is inferred for
the arithmetic field extension in the present cycle receiver.

The Generalized Trace Test proposition (`prop:generalizedtracetest`) concerns
coordinate sums of subsets in a **generic** fibre of an affine branched cover.
Its equivalence is between descent of the analytically continued sum and
invariance of that sum under every monodromy element. Completeness of the
subset follows only with the additional absence of proper trace-invariant
subsets. Genericity is used in the proof to rule out isolated coincidences;
it cannot be erased when applying the statement.

## Independently reconstructed hostile from the source

For the cover z->z⁴, a generic fibre is `{a,ia,-a,-ia}`. The proper subset
`{a,-a}` has coordinate sum0, and all cyclic translates also have sum0.
Consequently a descended scalar trace does not identify the whole fibre.
After embedding the same cover by z->(z,z²), that subset has sum `(0,2a²)`;
its translate has sum `(0,-2a²)`, different for a!=0. The abstract cover and
monodromy group are unchanged; the observed trace has changed with the
embedding. These identities are elementary exact reconstruction of the
paper's displayed example, not a new discovery or a numerical trace test.

## Receiver-local applicability and mismatch

Useful guard: the object being traced, its representation/embedding and the
complete action must be supplied. A invariant norm or descended scalar
observer does not establish descent of a labelled generator. This directly
challenges any attempt to use the old N2222 Gram as a descent certificate.

The new common-field receiver instead checks literal number-field embeddings
and a complete relative automorphism list. It derives the action from actual
quartic coordinate functions and the actual Theta_N correspondence. Its
trace is proper pushforward of a Chow cycle along a finite field extension,
not a sum of coordinates of a numerically continued subset. The proof of
cycle-class descent is the explicit Galois base-change identity and the
intersection-degree argument in `theory316-hodge.md`; it is not an instance
of the source's sparse trace test or restricted-monodromy theorem.

The source therefore contributes a **useful partial guard / falsifier**, not
a native producer and not a discharged Hodge obligation. No transposition,
full symmetric group, generic sparse-system hypothesis, finite interpolation
degree bound, or numerical continuation certificate is manufactured here.

Other suggested sources were triaged: 2609.23124's degree13 Albanese
recognition passage was reread, but its specific surface, intersection bound
and j0 endomorphism norm do not establish this j1728 root-descent result.
The initial 2609.22737 wrapper was inspected without a matching typed input;
it was not deep-read or used. No source is counted as a new independent
proof of the arithmetic construction merely because its language mentions
trace, monodromy or descent.
