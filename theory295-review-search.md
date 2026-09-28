# Theory295 — independent search/service review

This review covers the new native declarations, single-initialization
current facade, question-led probe driver, and the two supplied-input
services. It does not re-audit every historical theorem or old parser in
the inherited backend. `automatic_promotions=0`.

## Contract inheritance and live boundary

The declaration collector ends at Theory293. Theory295 appends the five
Theory294 rules and interfaces exactly once, then its own two rules.
Independent construction finds118→120 rules and124→126 interfaces.
With `include_new=False`, the full rule/interface contract digest is
identical to the Theory294 engine's digest. Every Theory294 contract ID
is unchanged and present once; duplicate names are rejected by the engine.

The new facade directly constructs its state instead of invoking the
historical chain of native initializers. A counted constructor call shows
exactly one native engine initialization, no eager source materialization,
and successful inherited verification. Closing the facade invalidates
further verification. This review ran it against the **explicit frozen
Theory294 data configuration** used by the probe driver. The default
Theory295 data paths require the parent publication/integration check;
this review does not silently treat unpublished files as current data.

All relevant local source dependencies are freshly hashed by the inherited
closure scanner, including the two new receiver implementations and facade.
A concurrent legitimate edit to `theory295_native.py` during one review
initialization caused the expected `live source changed` rejection. After
the edit settled, reconstruction succeeded. No cached verdict bypassed
that pin change. No producer file was mutated to manufacture this control.

## Found and corrected: missing upper compactness bound

The first development collision packet named r0 but omitted r1, although
the proved uniform theorem assumes `r in [r0,r1]`. This was a real missing
input: a lower bound alone is not a compact interval and cannot certify the
displayed compact-uniform constant.

The producer was corrected to require literal bounded-rational r1 and
`r1>=r0`, retaining the original strict contour guards. The complete
input box now includes r0,r1,v0,v1,eta,shift. The new
`t295-collision-box-*` example and `theory295-native-probes-v2.json`
supersede the development collision example and receipt; those earlier
artifacts are retained as history, not accepted current recipes. The
independent test rejects both the omitted field and an inverted interval.
It also rejects r1 supplied as an expression, a boolean, or a nonliteral
numeric string. The output is a qualitative C-bound, not a computed C.

## Receiver-local guards and outcome semantics

The new endpoints accept only exact field sets and named receivers. Matrix
shapes are explicitly bounded to1–8 by1–8. Every scalar is passed through
the inherited literal rational parser: bounded integers or short signed
integer/fraction strings, then `fractions.Fraction`. No supplied string is
sent to `eval`, `sympify`, or a symbolic expression parser. SymPy sees
already validated exact rational objects. Twenty additional lattice
hostiles cover booleans, floating values, exponent/arithmetic/import
expressions, symbolic radicals, zero denominators, oversized strings,
Fraction objects outside the public literal API, malformed/oversized
matrices, wrong coefficient rings/receivers, noncolumn targets, and
nonintegral targets. All are rejected.

The lattice example has a rational solution but no integral one. Its outer
search status is correctly `constructed`: the constructed object is the
**certificate**, whose `integral_chain_exists` field is false. This must not
be rendered as a constructed filler. `native_directed_pasting_inferred`
remains false even when an integral solution exists.

The collision service rejects ten further changed/missing-field or domain
hostiles, including the two missing-compactness cases, a second-pole
crossing, insufficient contour separation, nonpositive bounds, floating
epsilon range, and a group/tube receiver cast. No group/subfactor spectrum
or positive integral-chain realization is inferred.

Both new native constructions were independently translated, planned and
executed with exactly one checker call apiece. Their source bindings and
inner residuals are retained. Caller payload mutation does not rewrite
the bound registry occurrence.

## Probe origin and operational observations

The driver freezes questions before retrieval but explicitly labels them
as authored after mathematical frontier work, not blind discovery. Its
four source queries use pinned Theory294 data and do not automatically
bind returned records into native ports. The two exact native inputs are
authored literal fixtures, and both old and corrected receipts report zero
source-record bindings. Thus this is question→proposal→probe→feedback,
not a claim that retrieval synthesized the successful mathematical proof.

The recorded single-process timings separate initialization3.58s from the
first query64.63s, which includes materialization; subsequent questions
take about0.20–0.37s. They are observations, not a statistical speedup
benchmark. This review inspected those frozen results rather than replaying
unchanged large retrieval indexes.

Six persistent independent tests are in
`tests/test_theory295_search_review.py`; all pass in10.89s on the pinned
audit runtime. Producer evidence remains its own, and the final current
manual/config routing and default-data smoke test remain parent publication
tasks. No shared atlas/grammar or producer files were edited by the review.
