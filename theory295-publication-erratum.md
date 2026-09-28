# Theory295 — pre-closure publication correction

Independent review found two typed-coordinate issues in the first generated
publication draft, before it was committed or validated as current:

- 282 labels dim(S/J)_8 for the six-factor ideal, not a Jacobian quotient.
- The uniform annihilator profile [0,0,0,8] requires a nonzero rational
  marked ABCD vector. The ambient residue coefficient field C alone does
  not state this; arbitrary complex marked coefficients are a hostile case.

The corrected spec-v2 makes those guards literal and clarifies that the
E_s squared Prym isogeny is proved, while a marked degree6 isogeny is not.
No numerical value or mathematical theorem changed. Both versions are
retained. The first atlas/grammar/coordinate draft is development evidence,
not an additional parent or additional atlas records. The current v2 deltas
have the same Theory294 parent; duplicate IDs are not concatenated.
The matching shorthand in the first main-integration paragraph is restricted
by theory295-main-integration-addendum.md to rational marked coefficients.

Default configuration and immutable manual snapshot now name v2 manifests.
Native contracts are unchanged, but the facade source pin changed with its
current-data constants, so final probes are regenerated and old probes remain.
The first structural validation process was stopped before producing a
receipt, to avoid validating stale default paths. It is not a mathematical
test failure. Final validation runs on the corrected current configuration.

The original facade bytes are retained in theory295-live-facade-draft.py.txt
for inspection of historical development fingerprints. The current module is
apoly/theory295_live_search_current.py. automatic_promotions=0.
