# Theory271 search — independent review and non-frozen guard correction

Baseline `5ae54e5242d25db93bb6edf98750a9483f1044e6`.
`automatic_promotions=0`. Main requested a bounded independent review of
the 63-card reading portfolio, lazy live backend, CLI integration, and
same-instance native envelopes. No multi-GiB global retrieval rerun was
performed. All tests use the pinned parent data configuration or mocked
global indices. No historical freeze or result was edited.

## Verdict and corrections

The maintained `theory271_live_search_current` facade passes the reviewed
guards. The frozen backend remains an unchanged experimental artifact with
the limitations below. The review found two concrete gaps and one reporting
issue, reported them to main **before** patching, and then implemented the
explicitly authorized correction in a new module:

1. **Selected unknown-source freshness.** The frozen reading library checks
   and pins its 63 reviewed cards, but selected unknown audit cards inherited
   source references from the global index without rechecking their actual
   files at issuance or adding them to live pins. The frozen run includes
   `P44342` from `atlas-deltas/theory258/grammar-v2.jsonl`,
   `T270-ROUTE-support` and `T270-ROUTE-mellin` from the Theory270 proof-route
   segment, and `t137-work-4694` from the Theory137 node segment. None of
   those files was in the inspected live pin set. A cached index could
   therefore issue a stale unknown card after its underlying file changed.
   A read-only mocked-hash reproduction confirmed this without touching
   any source file. This was a provenance/freshness defect, not an observed
   native-binding or automatic-promotion defect.
2. **Direct-API guard ordering.** Frozen `source_proposals` checked the
   review limit and polarity only inside the final selection step, after
   accessing and querying both global indices. A literal-invalid limit
   `True` triggered both mocked index searches before rejection. The CLI
   already checked limits early, but direct API callers could incur the
   expensive index construction for an invalid request.
3. **Low-cap reservation metadata.** The frozen result always said both
   cross-receiver and unknown slots were reserved. At total cap one or two,
   it cannot reserve both after its first same-scope slot. Output counts
   never exceeded the cap; the issue was the unconditional metadata flag.

The new facade validates nonempty text, literal integer limit 1–16, and
allowed polarity before entering frozen retrieval. It checks the current
digest and repository containment of every selected source and additional
source; only after all references pass does it extend the live pin map.
It returns `selected_source_pins`, explicitly records the wrapper's own
implementation pin, and re-verifies the extended map before issuance.
Malformed or stale sources abort without a partial pin update. Every
later live verification now includes the newly selected sources.

Reservation metadata now records `limit>=3` for reserving both later
channels and reports the actual nominal channel capacities; unfilled
capacity may serve later channels and source availability is not promised.
Ranking, family selection, original result bytes, and the native engine
are unchanged. This is a post-review guard correction, not a retroactive
claim that the original frozen run executed the stronger guards.

## Source, polarity, and budget boundaries

The 63 cards are a manually reviewed slice: 52 inherited annotations and
11 recent anchors. Source file digests and addressed payload digests are
checked during reading-library construction; supplementary proof files
are pinned where supplied. The side index is deterministic and independent
of the two full metadata/role indices. None of its labels is a native sort.

Requested polarity ranks same-scope candidates first but may leave explicit
`polarity-debt`; it never turns a condition or missing witness into a
supplied query instance. Cross-receiver cards retain an adapter debt and
separate channel. Unknown cards retain unknown meaning, not a mathematical
incompatibility verdict. Every output stays non-executable, with
`instance_supplied=False`, `bindings_verified=0`, and no no-path claim.
Family grouping is source-review deduplication, not object identification.

The displayed total cap is one literal integer from one through sixteen.
The native planner and primitive-checker budgets are separate and retain
their exact Boolean rejection and caller-supplied limits. The experiment's
equal review cap concerns four metadata plus four reviewed-role occurrences
versus at most eight portfolio entries. It is not an equal preparation,
source-information, memory, or wall-clock comparison; the raw baseline
query artifact also preserves its separately typed interpretation channel.
The annotation author knew the questions, so no blind or held-out learning
claim is justified by these four queries.

## Lazy native execution and unchanged-envelope validation

The new facade does not access the global source property during native
planning or execution. It loads the small reviewed reading library, but
does not materialize the large metadata/role indices. Source cards are
never converted into native input occurrences: native construction still
uses only the caller's explicit objects and any separately opted-in
catalogue, together with reviewed receiver interfaces.

The inherited `run` boundary independently checks that the envelope digest
was issued by the same live instance, that the entire envelope is unchanged,
that its source-pin snapshot equals the current live pin map, and that
retranslation of its original question matches the separately requested
goal. The native executor additionally reconstructs the object-bound plan,
verifies its registry and implementation pins, and charges each primitive
checker call. An unchanged digest alone is not execution authority.

Extending live source pins deliberately invalidates a previously issued
native envelope whose pin snapshot is now narrower. Such a caller must
repropose before execution. This fail-closed behavior is covered by the
new tests; there is no silent envelope rebinding after a reading query.

The maintained CLI's optional `_current` backend suffix is confined by a
full regular-expression match and an existing local module file check.
`--receiver-scope` enters only reading proposals; `--polarity` without it
is rejected. The direct query dispatch never enters the native planner,
and the live instance is closed on both success and rejection. Bare lexical
query behavior is inherited, not reclassified by this review.

## Verification and authority

The independent test file contains eleven tests, executed in two groups:
eight facade/authority/native tests passed in 46.282 seconds, and three CLI
tests passed in 0.006 seconds. After making the positive CLI configuration
fixture independent of future changes to `search-current.json`, those same
three CLI tests passed again in 0.007 seconds. The original eight reading
contract tests also passed in 1.330 seconds. A first attempt with system
Python failed at import because SymPy is absent; subsequent validation used
the documented audited interpreter and glibc wrapper.

The tests cover all display caps 1–16, polarity debt, cross/unknown authority,
early rejection before source access, stale selected-source rejection,
future selected-source mutation, wrapper implementation mutation,
low-cap reservations, foreign and mutated envelopes, zero and Boolean
checker budgets, source-pin expansion, and CLI import/dispatch guards.
They use mocked global indices and mocked hash changes rather than editing
repository evidence. Exactly one actual native Mellin checker application
was performed; its result was constructed, and the global source index
remained unmaterialized. Zero-budget execution used zero checker calls.

This is a reviewed operational correction, not a mathematical promotion or
an empirical reranking improvement. The frozen ranker and original run
remain byte-identical and reproducible at their original hashes. The
companion receipt pins the new facade, final tests, inspected CLI and
original artifacts. Main owns the default configuration switch, publication
records, and authoritative search-manual integration.
