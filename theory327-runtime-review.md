# Theory327 independent runtime review — pre-freeze drafts

Scope: source review of `apoly/theory327_services.py`,
`theory327_interfaces.py`, `theory327_live_search_current.py`,
`theory327_search.py`, `theory327_dependencies.py` and `theory327_probe.py`.
This reviewer owns only this report. No runtime artifact writer, native engine
execution, configuration activation, atlas writer or mirror operation was run.
The permitted Sage checks below inspect declarations and call undecorated
mathematical bodies; they are **diagnostics, not execution certificates**.
`automatic_promotions = 0` throughout.

## Verdict and activation boundary

The inherited declarations, eight new receiver contracts, immediate inherited
mathematical imports and probe design pass this bounded review. The reviewed
services remain `DEPENDENCY_SHA='PENDING'`; the closure does not yet exist, and
`search-current.json` still selects `theory326_live_search_current`. This is an
accepted pre-freeze design, not an activated Theory327 runtime or a claim that
the planned 13 positive and nine hostile native executions have occurred.

One small operational hardening was reported to root before final freeze:
the original `verify()` reads the closure file before rejecting `PENDING`
(`theory327_services.py:10–12`). Consequently a decorated call presently stops
with `FileNotFoundError` while the closure is absent, rather than the intended
`ValueError('unreviewed Theory327 closure')`. No mathematical body runs, so the
boundary is fail-closed. Move the explicit pending rejection before the read
for a stable guard error; the inherited rule wrapper catches `ValueError` but
not `FileNotFoundError` (`theory291_native.py:55–60`). This is not a mathematical
counterexample. Root corrected the ordering before this report was frozen.
The final source at `theory327_services.py:10–15` rejects `PENDING` before
opening the closure. In a fresh Sage process, all eight decorated services
raised exactly `ValueError('unreviewed Theory327 closure')` while that file
was absent. No mathematical body was invoked by those eight guard checks,
and the configured backend remained Theory326. The original reviewed service
draft hash was
`215bf1529afdd655d0e3a22e7c9afbac5987db2a4cda8a00d5a971888c7c1909`;
the corrected final pending draft is pinned below. No unresolved correction
request remains in this bounded runtime review.

## Inherited declarations and input bindings

`theory327_interfaces.py:4–13,35–39` explicitly collects each generation
317 through 326 once, and adds only the eight new `RULES`, `INTERFACES` and
raw input sorts. `theory321_runtime.py:9–20` retains the Theory317 declaration
adapter, whose frozen Theory316 baseline is checked before extension
(`theory317_runtime.py:78–96`). The extension neither calls historical engines
recursively nor drops historical declarations.

In Sage 10.9 I called the unchanged `declarations()` and `_check_declarations`,
then independently assembled the base primitives/interfaces plus each
317–326 module's own declaration tuples, without calling the Theory327 engine:

```text
inherited baseline check: passed
Theory326 full declaration counts: 272 rules, 284 interfaces
with eight Theory327 additions:    280 rules, 292 interfaces
unique declaration names:          280 rules, 292 interfaces
retained generations:              317,318,319,320,321,322,323,324,325,326
```

Each new rule's name, singleton input sort and output sort matches its `SPECS`
row, and each interface repeats that signature with one explicit slot
(`theory327_interfaces.py:18–29`). `RAW_TYPES` contains precisely the eight
new input sorts, not newly accepted output certificates. This check evaluates
the real imported declaration objects in the Sage interpreter, not a textual
rule-count estimate or an unexecuted count assertion in the probe writer.

## Strict bodies and hostile controls

The guarded wrapper first verifies the frozen closure, then applies the
unchanged recursive literal envelope, copies the input, and copies the result
(`theory327_services.py:16–19`). The literal envelope excludes floats, tuples,
symbolic values and oversized data (`theory316_services.py:24–53`). The two
tropical adapters additionally require their own mode before delegating
(`theory327_services.py:21–30`). All other adapters delegate to their strict
native receiver, without substituting data or relaxing its guards.

I imported only `theory327_probe.fixtures()` (not `build()`) and called each
service's `__wrapped__` body. All eight default positive fixtures completed,
retained `automatic_promotions=0`, left supplied input data unchanged and
serialized with finite JSON. For each body, an extra promotion field, one
missing field, `None` and a list instead of a packet all raised `ValueError`:
32 generic hostile rejections.

There were also 22 receiver-specific `ValueError` rejections:

- Crosswired segment/theta modes.
- Boolean relative arity, Boolean cut multiplicity and changed Hodge baseline.
- Nested spectral Boolean precision, nested extra request field and floating
  coupling floor.
- Unnormalized cover trace and Boolean cover degree.
- Boolean iteration count, changed vector nonlinearity and failed invariant
  ball/contraction gate.
- Artin pullback variance, rational rather than `F_ell` coefficients and Boolean
  dimension.
- Erased omitted-sheet data, erased stack inertia, Boolean stack weight, erased
  fixed-point neighborhoods, changed real-current coefficient and Boolean
  derivative order.

Separately the literal envelope rejected a float, a tuple, a 513-bit integer
and `NaN`: four envelope rejections. Positive supplementary bodies were the
relative bar packet at arity four, the nonsplit tangent packet, and the smooth
Kummer/Green packet. The zero-floor spectral packet completed with
`internal_gap_positive_certified=False`; the default nonzero floor certifies
only its explicit annulus. Changing the actual operator's coupling to zero
while retaining that floor raised
`current literal operator is outside the requested coupling annulus`
(`theory327_spectral.py:76–82`). This checks the corrected receiver binding,
not merely the standalone gap formula.

Representation note, not a guard failure: the theta body has four internal
coordinate tuples in `Newton_triangle`/`Newton_interior_points`. Standard JSON
serialization emits arrays, so the native result is serializable; the literal
*input* validator is not applied to output data. Seven default outputs already
consist entirely of the stricter Python literal subset. No claim that all eight
Python outputs pass `literal(out)` is made.

## Dependency and provenance closure

The dependency builder checks each inherited digest before retaining every
Theory326 manifest path (`theory327_dependencies.py:5–8`). I independently
rehashed all **726** distinct inherited manifest pins; none changed. This is
the count of inherited *runtime manifest* pins, not the larger number of pins
in a live instance including its source/data wrappers.

An AST scan of the five current mathematical modules found the immediate local
imports below, all already covered by the inherited manifest:

```text
theory327_tropical.py -> theory326_tropical.py
theory327_tropical.py -> theory257_adjudication.py  [__main__ writer only]
theory327_spectral.py -> theory326_spectral.py
```

Hodge, Artin and geometric bodies have only standard-library imports. The
builder adds all five current modules and their proof/evidence/review files
(`theory327_dependencies.py:9–12`); current spectral evidence is v2. A missing
correction-provenance link was reported during review and root added the v1
receipt, correction receipt and both exact historical code/test archives
(`theory327_dependencies.py:13–14`). These preserve, rather than overwrite,
the earlier evidence. The current correction receipt points to the same v2
receiver guard checked here.

The closure manifest intentionally cannot include its own digest or the
services' embedded digest without a cycle. `theory327_interfaces.py:30–34`
adds the closure file and the actual service/interface source hashes to each
engine's pin boundary; the inherited runtime verifies the retained parent
boundary and rejects conflicting pins. The actual dependency writer remains
root's responsibility after all named review records exist.

## Advisory source channel, CLI and planned probes

`theory327_live_search_current.py:19–53` is the previous guarded facade with
the Theory327 receiver/data paths and inclusive 274–327 wrapper pin range.
It retains the explicit catalogue, inherited binding-evidence chain, immutable
pin map and lazy source construction. Before accepting a lazy source it checks
every source pin against the live boundary and verifies again; failure closes
that source (`:42–52`). Source retrieval is not a producer for a new raw port.
The inherited `theory270_live_search.py:81–98` separates advisory retrieval
from registry-bound translation and declares `generic_record_to_port_binding`
false. `theory261_live_search.py:61–71` requires an unchanged issued envelope,
unchanged pins and an independently supplied goal before execution.
`ObjectRegistry` requires explicit id/type/value occurrences, known raw sorts,
finite payloads and matching digests (`theory261_search.py:102–129`).

The four-line CLI shim calls the already reviewed Theory324 configured CLI;
it does not switch the current backend merely because this file exists.
The inherited CLI selects a local versioned backend from its configuration and
keeps native execution an explicit act with independently supplied goal,
reviewer, evidence and checker budget (`theory324_search.py:47–83`). No CLI
execution or cache write was used for this review.

Source inspection of the probe writer confirms eight positive receiver probes,
eight unknown-field hostiles, three supplemental positive modes, the
zero-floor/nonzero-floor feedback pair and one zero-checker-budget hostile
(`theory327_probe.py:24–43`): 13 intended positives and nine intended hostiles.
The feedback changes a declared coupling interval, not the operator or its
protected exterior cluster. The zero-floor result is retained. Every native
probe explicitly translates, plans and executes with a reviewer/evidence and
checker budget before its artifacts are installed (`:16–23,44–47`). The writer
records zero generic source bindings, zero first-origin discoveries from these
post-proof executions, and zero automatic promotions. These are a sound probe
design, not executions certified by the undecorated-body diagnostics above.

## Reviewed draft pins

Repository HEAD observed during review:
`e49ddc2fb6dbbcd1f77f601febf77ea7aeceba5f`. This is a campaign checkpoint,
not a claim that the untracked runtime drafts were part of that commit.
Parent closure: `theory326-runtime-dependencies.json`,
SHA-256 `0a901669ed72d36dc6cb061f2911ffc77743c5c7159e35ddd662b9c9a15ea687`.
The unchanged current configuration hash is
`a05db1216b5c6990a1b50142f32b4a9ae445675b3442f9edbf3ac56688d1b38d`.

| Reviewed pending draft | SHA-256 |
| --- | --- |
| `apoly/theory327_services.py` | `68c47e6b6f9196268b52e1cd5f10ec09d7e661574824a2ba92c383f38bcc3883` |
| `apoly/theory327_interfaces.py` | `b70a06c861c4191186b8d8553aafad0681d93c8c86b6d9a6be82b75d92b4225f` |
| `apoly/theory327_live_search_current.py` | `a18e130eef78ae95e877ab4c64a1133196e9d5861287cd237a0cf1148762e204` |
| `apoly/theory327_search.py` | `82e4724b97bc4551f66a3995761baf72ffcdf3b0aa6ed0566b6ff7b37a74d871` |
| `apoly/theory327_dependencies.py` | `3238d1917ce8d43a62cea30589c3488ec9a15d8d855f02ae3f6b045b36b6a4f2` |
| `apoly/theory327_probe.py` | `07d14468f60f8c4ffeb8eb197a669421cbd2aefd9f4dc471b027e37cc37bf064` |

The undecorated bodies were checked at these mathematical module hashes:

| Mathematical module | SHA-256 |
| --- | --- |
| `apoly/theory327_tropical.py` | `268eb93bbf6635a47355f2016ec92a6d71dfbd4b883da1def891fbf6b7883da3` |
| `apoly/theory327_hodge.py` | `23ce2665ed3fcd8d7a339c92ca52ff38657df87954ee5443cdcbf0b5b45c12e4` |
| `apoly/theory327_spectral.py` | `df0deaf8dc0f6fd93e983e0cb67c33d775d2a551e51bd7e20d2d6162a95d93b2` |
| `apoly/theory327_artin.py` | `5121897a6d92328edd63349c3dfa90a730737d77ea80ec9642a81f7f36c23062` |
| `apoly/theory327_geometric.py` | `e95e7327d1597cc892d20c3ab7e91e732e54a7e7715e54a4756342f7e478870d` |

The two immediate inherited mathematical module hashes, checked against the
retained parent closure, are:
`theory326_tropical.py` =
`540a9c14d825b29d69bfb93df7bf7811d102ecbd1820bb43575b7ee72b1006a3`;
`theory326_spectral.py` =
`c02d1054f9ece993898d494223aad21522325d4ff7fadf628cd47eaddb6753e2`.

Current spectral v2 receipt SHA-256:
`a40d164353cdde38fff7d234582218716fee151db2788873dd5b573c284e4cff`;
correction receipt SHA-256:
`a7646304a1f14b841d01eca9059ea09885cb6bb4617f16197048502bcc2924b2`.

## Remaining root work and exact reopening signals

Root must write the dependency closure after all reviews exist, replace only
its explicit pending digest with
the reviewed closure hash, and run the actual guarded native probes and final
CLI/fullchain checks before activating the configuration. This reviewer did
none of those state-changing steps. A body accepting a hostile packet, any
changed inherited pin, loss/duplication of an inherited declaration, counts
other than 280/292, a native execution succeeding with an unfrozen closure,
zero-floor promotion to a uniform positive internal gap, or a generic
record-to-port cast reopens this review. No broader mathematical source claim,
standing Hodge/KE hard-gate discharge, algebraic Puiseux realization or global
building/metric construction is inferred from a native result type.
