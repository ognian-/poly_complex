# Theory267 independent skeptical search/AC review

Advisory packet; `automatic_promotions = 0`. Baseline at this review's test
freeze: `b18437bbe0536e519804bc5940d887ec1dda3f08`. Root owns authoritative
integration. This reviewer writes only this packet, its companion JSON, and
`tests/test_theory267_search_independent.py`.

## Prospective test freeze

The test file and companion JSON were frozen before this review's first test
execution. The tests are code-informed; the reviewer has read implementation,
mathematical claims, and existing artifacts. This is not a blind benchmark,
whole-lineage holdout, or independent discovery claim. Source hashes are in
the companion JSON. The test list covers actual two-hop execution, typed
malformed-input rejection, partial/checker budgets, certificate forgery and
JSON-type aliases, inherited retraction reconstruction, exposure mode and
budget boundaries, generator-addressed masks, finite graph/kernel/fold
identities, and the exclusion of free native row swap.

Results and receiver-local findings will be appended after execution.

## Initial execution

All 16 prospectively frozen tests passed in 3.146 seconds. The exact initial
test SHA256 was `61a43d1957414aa47412dc8350ca657e0a876be130ae5d111b49b5150ed31864`.
The actual two-hop events, useful budget-one partial, safe inherited
retraction metadata guard, native legality/budget distinction, and exact
weighted graph fold passed independent reconstruction.

## Supplemental prospective freeze

Source inspection after this run suggested two recovery-layer risks. Before
executing them, two additional tests are now frozen: compile an acquired
`((1,2),(2,))` packet at initial-only work cap 3 and check reported partial
moves against their state; and scan named quotas 1 through 256 for
`((1,1,2),(2,1,-2))` at depth zero, requiring checked factors to survive any
quota interruption after a positive factor-equality count. Neither probe
asserts that a stopped search establishes mathematical nonreachability.

A third, separately frozen pre-execution probe counts retraction rebuilds in
both the new `safe_transfer` guard and inherited `transfer_detector`, checking
the returned `validation_costs` against the actual number performed.

## Supplemental findings (retained initial failures)

Both partial-record probes failed on the frozen source. These failures do not
exhibit an accepted false complete certificate.

1. `compile_charged(aq.acquire(((1,2),(2,))), Ledger(100,10000),
   Limits(300,180,3), (0,3))` returns `bounded_stop`, `moves=(3,)`,
   `state=((1,2),(2,))`, `work=5`, `peak=3`. But native replay of move 3
   ends at `((1,),(2,))`. The inherited compiler appends the attempted move
   and cost before testing caps, and only then assigns its state. A partial
   record must separate accepted prefix from failed attempted atom, or
   explicitly retain the attempted state with a noncertificate warning.
2. `run(((1,1,2),(2,1,-2)), arm='exposing', budget=512,
   named_budget=50, prefix_depth=0, prefix_states=1)` pays and executes one
   factor-equality check, then stops. Its interruption record retains only
   source, prefix, before/after ledger, and reason; the already checked factor
   and substitution step are absent. The in-progress acquisition packet must
   survive quota interruption if the claimed complete partials are retained.

The separate recomputation-cost test passed: the current safe retraction
wrapper performs and reports two full pairing-retraction reconstructions.
The wrapper's JSON-digest check correctly rejects boolean/integer and
float/integer metadata aliases that Python value equality would conflate.

The main integrator was notified with exact reproductions. The failing tests
are intentionally ordinary regressions, not marked expected failures; any
repair and rerun will be appended rather than erasing this initial result.

## Search evidence and mode boundaries

The existing search artifact contains 24 requests: 12 constructed, 9
no-certificate, and 3 budget-stop, with 33 primary checker calls. Its two
forged-mask variants are separately rejected after the corresponding genuine
mask constructions; those genuine rows are not acceptance of the mutations.
The feedback receipt spends one call for a retained support-descent result
and then two calls for a fresh complete rerun, explicitly three calls rather
than a claimed cached continuation.

The artifact's 48-file implementation closure had one stale pin at review
time, for `apoly/theory267_search.py` (the safe-wrapper cost accounting
changed). Root was notified that a current, append-only successor receipt is
needed after final source changes. This is provenance drift, not a claim
that the old receipt proves the new implementation.

New bindings correctly prevent raw injection of intermediate masks, reject
unknown fields, literal booleans/floats in AC words or quotas, empty ordinary
rank, and unsupported exposure modes. Actual exposure output is a stable
empty-target certificate; it cannot be reported as ordinary rank-two AC.
One-call exposure remains a compound native producer internally: it is not
an equal-CPU comparator to a mask or polynomial rule call. Final AC replay
is explicitly outside proposal quotas and independently validates full
successful traces.

## Independent mask and graph proof review

The legal-mask proof is a correct case split on this fixed receiver. A positive
singleton `g` is deletable exactly when its total absolute-generator count is
one; `g` need not equal its row index plus one. Other native operations impose
only their advertised rank/address conditions, not work or length caps.
Reconstruction checked additional rank-three/four/eight fixtures and all their
257 native rows. Preprocessing counts both validation traversals plus support
counting, with table predicates separate from CPU or total Python work.

The bounded graph reconstructs 217 vertices, 348 simple edges, 28 components,
and native spanning forests of total size 189. Component indicators are
killed by the Laplacian; independent forest columns and incidence rank bounds
give the stated kernel dimension. The review independently reconstructs every
row of the folded operator from adjacency and verifies weighted symmetry
`D Q=Q^T D`. It also confirms that unweighted Q actually is nonsymmetric.
Thus the orbit-size metric is essential, not ornamental.

Row swap preserves this finite unlabelled graph and makes the partition
equitable. It grants neither a free native atom nor a zero-step identification
of ordered AC states. The test excludes those claims, not the possible
existence of a longer native realization. Spectral inclusion follows from
the injective intertwiner `L P=P Q`, not from native proof-path lifts.
Components of the length-capped induced graph are not full-graph
nonreachability certificates.

## Orthogonal reopening: two distinct invisible-obstruction mechanisms

Conditional on the separately proved solid foundations, the comparison
defect `D(M)=cofib(E tensor M -> Lambda M)` is E-local and t-invertible.
Therefore every finite reduction `Q_n` kills D even if D is nonzero. For
the polynomial example `q=t`, completion is zero, while the E-local source
has nonzero sections; the cofiber is the shifted source and survives despite
all finite reductions vanishing. This is a stable-category obstruction
object in an observer's kernel, not an ordinary linear nullspace. Negative
sections tests require no assertion that Gamma is conservative.

For a rational support contraction `C`, a vector `k` with `Ck=0` but
`ell(k)!=0` obstructs factoring ell through `image(C)`. This is an actual
linear-kernel witness, accompanied by a detector that sees what C discards.
The finite receiver supplies such vectors exactly; it does not compute the
geometric Chow/nearby-cycle comparison itself.

The useful common question is: which specified observer kills which retained
obstruction, and what extra detector sees it? There is no constructed functor
between these receivers, no natural categorical equivalence, no identification
of a stable cofiber with this rational kernel, and no promotion from analogy.
Reopen only with explicit receiver and comparison data, not source proximity.
