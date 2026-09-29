# Theory325 — bounded runtime draft review

Review state: **source draft accepted after one rejection-path correction;
runtime publication and current-CLI validation still pending**.
The reviewed service has `DEPENDENCY_SHA='PENDING'`. No dependency closure
was installed, no current configuration was updated, no atlas/grammar was
published, and no native search execution was authorized by this review.

## Exact draft pins

| Artifact | SHA256 |
|---|---|
| `apoly/theory325_services.py` — corrected **PENDING** draft | `179d0270e2efa0c3bb09638bb60211bb0c843e74a0e90ba848f0445d09391b31` |
| `apoly/theory325_interfaces.py` | `1030a569bc08b5c5d04b73f071d71e1a4c6cd080f202efaa754f4147b0fd846d` |
| `apoly/theory325_live_search_current.py` | `a37d1c2e238b94d605a34deaeee41a6be4b6e9b13a42549a43ab9eb9a677a6cc` |
| `apoly/theory325_search.py` | `ec38ae1f109bedb2b7dcb483dfb0872970211efce929d4eda0ac48024f1cc157` |
| `apoly/theory325_dependencies.py` | `f673fea68341dfdbe9056a86ec6526d5c2ac2a703d011358e74da27677f11efc` |
| `apoly/theory325_hodge.py` | `9898afcede2bd5f544c97b0db9868988714be72c9207cdf1cb8fc10383da8f8b` |
| `theory325-hodge-review.md` | `c9a6ea2cc90f395fe61088e62926c84402512555093182752eb1005fefd16cc8` |
| existing `search-current.json`, still Theory324 | `548a633d91c7f4fdb82fda67edfa56d8f6f48065b1b43db133a7d9e332d445e3` |

The service hash above intentionally describes the PENDING version, not the
future hash-bearing service. Replacing only that placeholder with a reviewed
closure hash requires a new final service digest and an activation receipt.
Any other source change requires renewed review of the changed boundary.

## Found and corrected: rejected Hodge input became a constructed output

The initial service draft, SHA256
`bea2320ce79c3ff9526f42b7f47158de113b45b15f89a0bff43358d3fbc793fd`,
called `theory325_hodge.receive_packet`. That function intentionally catches
native guards and returns `{'accepted':False,...}`. The inherited `wrap`
from Theory291 applies `out(result)` unconditionally, whose default status
is `constructed`. Thus an invalid native packet would have produced a
constructed outer envelope containing an inner rejection. That is a real
runtime typing error, not merely a prose ambiguity.

The integrator corrected the service to call strict `analysis(p)` instead.
On the pinned corrected draft, the isolated undecorated Hodge function body
raises `ValueError('unknown native receiver')` for a malformed receiver;
valid geometry, period and regulator fixtures return their intended analysis
schema and retain `numeric_regulator_nonzero_certified=False`. These body
checks deliberately do **not** bypass the pending guard for a runtime claim.

The genuinely guarded call still refuses execution. At review time the
closure file does not yet exist, so it fails with `FileNotFoundError` while
reading it; once a file exists, the explicit PENDING/hash comparison remains
a further refusal. No missing-closure result was labeled mathematical
obstruction or successful construction.

## Reviewed operational structure

- The service decorator rechecks the entire named closure on every call,
  applies the inherited bounded JSON-literal envelope, and copies both
  inputs and outputs. Native field/domain/metric/trace guards remain in
  the four receivers. The literal envelope is not a mathematical adapter.
- Four new raw input sorts and four one-step rules are declared. The
  modules for Theory317 through Theory324 are appended in the same
  order as the inherited wrapper before the new rules; no old rule body
  or declared prefix is rewritten. `include_new=False` removes only the
  four new declarations, not the guard or pin boundary.
- The live wrapper uses one native engine, preserves the guarded reading
  portfolio and selected-source verification methods, snapshots pins in
  `MappingProxyType`, and lazily constructs the configured direct source.
  An unbound source pin closes the just-created source rather than issuing
  an unchecked reading route. Nothing converts source prose into raw native
  inputs or treats retrieval as a construction.
- The CLI shim delegates to the inherited reviewed Theory324 dispatcher.
  That dispatcher loads the explicit current configuration and backend,
  keeps chart/retrieval/native commands distinct, and requires supplied
  input objects, independent goal, reviewer/evidence and checker budget
  before native execution. The shim alone does not change the current
  backend. The old separately frozen chart closure remains its own check.
- The dependency builder verifies the parent closure, retains its paths,
  and adds the new receiver code/proofs/evidence, wrapper and review files.
  Its parent comparison uses Python assertions; run the documented normal
  interpreter, not optimized `python -O`. Tests are evidence rather than
  runtime execution dependencies. Final mathematical and runtime manifests
  must still pin them separately.

All five new draft modules passed syntax parsing. The corrected Hodge body
passed three valid-mode checks and the malformed-receiver rejection check.
No full interface engine or live source was initialized against the
unpublished Theory325 data paths. No callable-service result is being
promoted to a global filler, regulator certificate or benchmark discharge.

## Required activation checks — not yet performed here

After the integrator freezes all reviewed mathematical artifacts and the
runtime closure, installs the single expected hash, and publishes the data
paths, the actual maintained current CLI must be exercised:

1. `info` must name the intended Theory325 backend and the actual published
   atlas/grammar/coordinate paths, not merely print this module's defaults.
2. Interface discovery must expose all four new rules and preserve inherited
   declarations. Explicit native fixtures must bind, review and execute
   with independent matching goals under the current configuration.
3. Wrong field/domain/trace/measure/quotient and malformed Hodge requests must
   produce rejected native envelopes, not constructed inner rejections.
   Unchanged raw input data must remain unmutated.
4. Changed dependency bytes, stale review/envelope pins and wrong goals must
   reject; valid proposal-only retrieval must still execute no native checker.
   Current chart and coordinate recipes must use their real published paths.
5. Record the final service digest, closure digest, current config/manual
   snapshots, CLI commands and receipts. A successful draft body check or
   this review is not a substitute for those published-runtime tests.

`automatic_promotions=0`. This report authorizes no atlas or grammar change.
