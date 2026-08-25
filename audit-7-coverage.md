# Audit-7 coverage ledger

Status: complete; Works 117 and 118 are sealed.

This is a versioned successor surface.  It does not replace any Audit-6
artifact.

## Stage coverage

| Work | experiment | disposition | evidence | retained boundary |
|---:|---:|---|---|---|
| 117 | `exp132` | complete; 88 PASS twice; three review lanes pass after repair | `apoly/proof_relevant_localization.py`; `EnvLean/ProofRelevantLocalizationFunctor.lean`; `work-117.md`; `audit-7-reviews.json` | exact fixed-choice free-groupoid functor; categorical `pi0=c`; component information loss; no hom-set promotion or higher fillers |
| 118 | `exp133` | complete; 112 PASS twice; three review lanes pass after repair | `apoly/proof_relevant_choice_coherence.py`; `EnvLean/ProofRelevantChoiceCoherence.lean`; `work-118.md`; `audit-7-reviews.json` | arbitrary fixed-family natural isomorphisms and strict 1-cocycle; no uniqueness, contractibility, cross-family, or global/globular promotion |

## Work-117 exact coverage

| commitment | exact value |
|---|---|
| source | free groupoid on the Type-valued exact selected-`v3.1` generator refinement |
| target | free groupoid on Work-113 choice-carrying certified-SDR contractions |
| relations | category laws and adjacent formal inverse cancellation only |
| registered reverses | retained as distinct generators; not declared formal inverses |
| object map | exact Work-114 semantic projection followed by Work-113 `original` |
| generator map | selected source contraction; exact common-critical-normal transport; inverse selected target contraction |
| universal theorem | Mathlib free-groupoid lift; generator, identity, composition, and inverse equations |
| categorical bridge | `ConnectedComponents(FreeGroupoid V)` is proved equivalent to the `EqvGen` quotient of typed generators; literal and Morse specializations recover the frozen quotients |
| component theorem | the actual `literalToMorseFunctor.mapConnectedComponents` map, transported through those equivalences, equals frozen Work-114 `c` and is surjective |
| information loss | uniform stabilization refutes component injectivity, essential injectivity, and component equivalence |
| finite executable panel | all 21 exact registered slots; four vertical roofs reduce to identity and seventeen remain reduced length two |
| excluded promotions | nonfaithfulness, nonconservativity, fullness/reflection claims, occurrence-complete fillers, primitive-shell three-cell, global/globular coherence, FDT |

Release hashes, certificate digests, the 88-check authoritative and isolated
replays, and all review dispositions are sealed in `work-117.md` and
`audit-7-reviews.json`.

## Work-118 exact coverage

| commitment | exact value |
|---|---|
| fixed boundary | one literal presentation, one `Choice` family and nonemptiness witness, and one generated Morse target free groupoid |
| component | `eta(q,r)_B = contract(q(B));expand(r(B))` |
| generator law | both naturality composites freely reduce to the same selected source-contraction/target-expansion roof |
| universal theorem | conjugated functor plus `Quiver.FreeGroupoid.lift_unique`; naturality for every path |
| categorical result | an actual `NatIso F_q F_r` for arbitrary selections in the fixed family |
| strict 1-laws | identity, reversal, and cocycle as propositional equalities of bundled natural isomorphisms |
| component shadow | the actual categorical `pi0` map is selection-independent because every map equals frozen `c` |
| finite executable panel | three genuine sections; `(A,B)`, `(B,C)`, and `(A,C)` over all exact 21 representative slots, hence 63 rows |
| exact replay defenses | full literal fibre-history token, same-source reconstruction, canonical raw words, exact SHA types, ordered cache keys, direct/transitive live pins |
| excluded promotions | functor equality, identity of distinct-choice words, uniqueness, contractibility, automorphism-natural selection, cross-family comparison, higher modifications, occurrence-complete fillers, global/globular coherence |

Release hashes, certificate digests, the 112-check authoritative and isolated
replays, repair history, and review dispositions are sealed in `work-118.md`
and `audit-7-reviews.json`.
