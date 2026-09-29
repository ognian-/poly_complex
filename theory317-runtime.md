# Theory317 — one-pass native initialization with unchanged verification

Advisory infrastructure packet at baseline
`f353c86b90853b7d9015e4554d85fa5a27730d79`. No old pinned file was edited.
The new `apoly/theory317_runtime.py` collects the reviewed Theory294 inherited
declarations and each Theory294–316 delta once, without constructing discarded
historical engines or repeatedly rescanning their import closures.

## Exact preservation and boundaries

One fresh original Theory316 engine was initialized in the test fixture.
Every one of its 212 Rule objects (including callable identity), all224
InterfaceSpec objects, their order, all187 raw sorts, and all438 source pins
equal the reconstructed baseline. The optional54-object catalogue still comes
from its original producer. No source record is converted into an input port.
No search mode, ranking, mathematics, or automatic-promotion setting changes.

The frozen source boundary is in `theory317-runtime-baseline.json`, extracted
from the pinned Theory316 native proposal and checked against the fresh
original engine. Every source is rehashed on each construction. The ordinary
SearchEngine still recomputes registry/contract fingerprints and rehashes its
pins at each operation; native service wrappers still check their own frozen
closures per call. Two new infrastructure pins supplement, never replace, the
old438. Cached declarations are not cached source-verification results.

Only immutable declaration data is shared. Frozen dataclasses alone would not
protect the mutable dicts inside interface templates, so the cache stores
serialized templates and each instance reconstructs fresh trees. Registries,
plans, caller input/output objects and mutable interface trees are isolated.
Old bytecode fingerprints are retained as historical evidence: the archived
digest is `9e0b1b14bdccd78253407c9df4c04d27036340828c84823159444522eedc6e75`,
while BOTH current constructors give
`1630b7c080998713de0ac7c4dd8bffd7fac9b3ee740d1f19f6cd7f4cc3b7f160` from
identical source files and declarations. A portable source-pinned declaration
fingerprint avoids treating that environment-dependent value as a source
change. The engine's existing live bytecode-change check remains enabled.

## Reusable API

```python
from theory317_runtime import engine
native = engine(given, extra_rules=RULES, extra_interfaces=INTERFACES,
                extra_raw_types=RAW_TYPES, extra_pins=reviewed_pins)
```

With no extras this is the complete Theory316 declaration set. There is no
`include_new=False` ambiguity. All extras are explicit trusted code contracts,
not uploaded executable input. Duplicate/shadowing declarations and conflicting
old pins reject. Later campaigns can extend directly without invoking an old
engine. `declarations()` returns detached extensions of the ordinary Theory261
base and `pins()` returns freshly verified old pins plus infrastructure pins.

## Validation and timing

`tests/test_theory317_runtime.py` passed13 tests in183.556 seconds. Its original
engine initialized once in182.054126 seconds; the one-pass engine took0.047164
seconds. Both measurements have already-imported modules, fresh engine state
and the same source filesystem; the one-pass declaration cache was initially
cold. They are constructor measurements, not whole CLI/source-search costs.

A separate fresh wrapped Python3.12.13 process measured0.406711 seconds of
imports and0.068231 seconds for its first engine:0.474941 seconds inside the
script,0.579186 seconds for the whole wrapped process. Three further fresh
engines took0.043865,0.044196,0.042384 seconds. These are single-host wall-clock
observations with uncontrolled OS page caches, not statistical performance
claims. No original warm-rebuild sample or warm speedup is claimed. The older
probe already supported retaining a template for batches after initialization;
this change removes repeated work from the fresh-constructor path itself.

Hostiles cover changed source files after construction, changed inherited
source/manifest checks after warming, conflicting pins, forged plan hashes,
different external goals, raw derived-certificate forgery, registry mutation,
template mutation, caller aliases, zero checker budget and native closure
rejection. The test-owned changed-source fixture never edits a historical file.
Rerun through the disk-backed absolute Sage/glibc launcher in `search-manual.md`:
`python /home/ogi-agent/github/poly_complex/tests/test_theory317_runtime.py`.

## Receiver-axis search handoff

The actual API is `CoherentAdaptiveAtlasSearchDriver.run(AtlasSearchQueryV3)`;
`atlas_search.validate_chart` supplies stricter literal/field guards than the
historical dataclass parser. Fixed `axes` can name carrier, coefficient, degree,
branch, orientation, locality, authority, quantifier, scale, receiver, stratum,
level, variance and metric. Adaptive axes are scale/receiver/stratum/level/metric.
Authority and quantifier cannot be relaxed. Other mismatches need explicitly
allowed axes plus directed adapter witnesses; two repairs need a square, three
need a cube. Unknown/unspecified receiver data is not a wildcard proof.

Operator-domain and native-realization are NOT supported named axes. Encode
them in an exact receiver/carrier contract with explicit guard fields; do not
silently append unsupported axis names or pretend a matching token verifies
them. Token/neighbor proposals remain advisory, and axis-compatible overlays
are not independent discoveries or mathematical maps. No common AXES, atlas,
grammar, default query ranker or current configuration was edited by this lane.
