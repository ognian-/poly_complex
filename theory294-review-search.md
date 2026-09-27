# Theory294 independent native/search migration review

Reviewer: separate Hodge/circulation-review agent. Baseline
`096b55280bbcbda2765acd6cb04b03d8f07b446e`. This review used the frozen
Theory293 configured atlas/grammar/coordinate data, before Theory294
publication. It does not authorize new mathematical promotions.

## Verdict and findings repaired before final freeze

No remaining blocking defect found in the reviewed current declarations,
flat initializer, literal services or issuance boundaries. Two substantive
findings were returned to the main author and fixed:

1. The first implementation pinned the new Hodge module but omitted four
   executed calibration dependencies: `theory293_hodge.py`,
   `theory291_hodge_cycles.py`, `theory290_hodge_gm.py` and
   `theory291_hodge.py`. The new import-closure scanner recognizes both
   `apoly.foo` and `from apoly import foo`; all four paths are now present
   in both native and facade pin maps. The scanner hashes exactly the bytes
   whose imports it parses, avoiding a separate-read version mismatch.
2. Numeric value bounds were initially checked after the inherited
   Fraction parser. Arbitrary scientific-notation strings could therefore
   request expensive integer construction before rejection. No harmful
   allocation was executed. The new wrappers impose a short lexical
   rational grammar before parsing. Tests mock the parser and prove that
   exponent strings, overlong strings, code-shaped strings, floats and
   booleans are rejected without reaching it. Inverse, spectral, fifth-map
   and Gamma-product wrappers retain their later receiver-specific guards.

These fixes do not alter an inherited mathematical rule or contract.
Historical development probes remain historical; the final publication
must pin the corrected code, not overwrite its earlier receipts.

## Independent preservation comparison

A complete old Theory293 facade and the new facade were constructed with
the same Theory293 configuration and `use_catalogue=False`. The comparison
found:

- no omitted instance-state keys;
- no omitted or changed inherited live source pins;
- identical reviewed reading scopes;
- all 113 inherited rules exactly equal, including their callable objects,
  inside the new 118-rule engine;
- all 119 inherited interfaces exactly equal inside the new 124-interface
  engine;
- all inherited raw input types retained;
- `source_materialized=False` in both instances.

The same-process construction times after imports were 85.838 seconds for
the old facade and 2.231 seconds for the new one, with the old construction
run first. This is an indicative ordered measurement, not a controlled
cold/warm performance benchmark. The final source-closure fix adds work,
so those values are not claimed as final corrected-engine timings.

Inspection of all skipped initializers confirms that their relevant final
state consists of the native engine, current configuration, lazy source
state, reviewed reader, wrapper pins, issued-envelope registry and the
accumulated source pins. Those are reconstructed, while every inherited
method is retained through the class hierarchy. Avoiding intermediate
engine construction does not avoid current pin/contract verification.

## Receiver and envelope checks

`tests/test_theory294_native.py` uses the old configured data deliberately.
It tests current state/declarations without repeating the expensive full
historical initializer. An independently encoded residue column for A
recovers exactly `(1,0,0,0)` and leaves external comparison provenance,
integrality and effectivity uncertified. Code-shaped strings are never
passed to symbolic evaluation. Only the literal four cyclotomic rational
coefficients per row are decoded by the public inverse wrapper.

The registry rejects an attempted raw intermediate certificate. Invalid
reading requests are rejected before materialization. A real supplied
period input produces and executes a one-checker envelope with a separately
provided goal. Modified envelopes and wrong goals are rejected. Mutation
simulations use mocked read-only byte/hash access: changing an inherited
Hodge dependency invalidates native verification and facade verification.
No repository file was changed by these hostile controls.

The inherited issuance mechanism still requires an issued unchanged
envelope, matching live pins, the current translation and an independently
supplied goal, reviewer and evidence. It does not bind atlas/source text
to a native operand or promote a supplied native/calibration tag to an
external provenance theorem. The registry remains detached from caller
data and intermediate certificate sorts remain non-raw.

## Remaining scope and validation

The import scan is a current local Python implementation-closure mechanism,
not a general dynamic-import verifier. Its dynamically selected historical
native modules are also explicitly imported and retained. Future import
styles or service dependencies require rechecking this closure. Neither
the migration nor this review creates a persistent cache of execution
verdicts, mathematical authority or source hashes.

This bounded review intentionally did not materialize the full advisory
text indexes. Current-data retrieval/CLI execution after publication
belongs to the parent campaign's final validation. The construction
preservation comparison and literal native tests should not be described
as an unrestricted historical replay.

The first post-fix native suite of nine tests passed in 5.711 seconds.
The final suite additionally includes pre-parser resource guards and
records its result in the companion JSON. Relevant source and test SHA256
pins are recorded there. Main-agent adjudication remains the only atlas
promotion boundary; `automatic_promotions=0`.

Final execution addendum: all 11 native/migration tests passed in 5.819
seconds against the pinned corrected code, including the mocked-parser
and dependency-mutation controls. No further source fix is requested.
