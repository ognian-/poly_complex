# Theory269 search — independent interface and authority review

Advisory review by the solid/AC-independent-review lane. Production sources
were not edited by this reviewer. The reviewed surfaces are
`apoly/theory269_search.py`, `apoly/theory269_live_search.py`, and the
`interfaces` addition to `apoly/atlas_search.py`, together with the inherited
object registry, planner, live-envelope boundary, and actual receivers.
The companion JSON pins the exact reviewed versions.

## Finding corrected before the native freeze

The initial AC adapter mapped the receiver's native `budget_stop` to the
same underscored outer status. The inherited planner accepts `budget-stop`,
not `budget_stop`. A quota interruption therefore could not pass its result
envelope validation. This was an implementation defect, not a mathematical
obstruction. The main agent corrected the adapter to translate
`budget_stop -> budget-stop` before freezing the native interface.

The independent regression exercises the **whole engine**, not just the
adapter function. With one outer checker call available and zero AC native
calls available, the result is now `budget-stop`, its certificate is null,
and the retained event records the native `budget_stop`, zero native calls,
and reopening conditions. With zero outer checker calls, there are no
events and likewise no certificate. These are two different budgets.

## Discovery is sort wiring, not checked applicability

The new operation enumerates the engine's registered macro-interfaces,
including inherited multi-step templates. It does not traverse arbitrary
atlas grammar edges, consume retrieved cards as raw mathematical inputs,
or run any payload checker. A deliberately malformed endpoint payload
still binds by its claimed raw sort, with zero checker calls and
`payload_guards_checked=false`; actual execution rejects that payload and
produces no certificate. The raw registry rejects forged intermediate
certificate sorts before they can enter the engine.

Ordered co-inputs are preserved. Two `FilteredMap` occurrences and three
`GradedRHS` occurrences produce the six ordered `filtered-fibre` bindings;
their actual nested expression leaves match the input order. Missing RHS
data leaves an explicit hole at position one. For the two-input
`composite-representability` interface, the two occurrences p and q yield
all four wirings `(p,p),(p,q),(q,p),(q,q)`. Repeated occurrence is allowed
by this Cartesian construction language and is not silently interpreted
as two distinct objects. Missing both inputs retains both positional holes,
even when their sorts agree.

Enumeration is deterministic by interface name and object ID. The result
cap limits emitted requests, not the reported count of sort-matching
combinations. Twelve endpoint occurrences with cap three report twelve
combinations, emit the lexical prefix `0,1,10`, and mark truncation. This
is not a diversity guarantee or completeness beyond the named interfaces
and cap. An unregistered output has no matching interface; a registered
output with missing co-inputs instead has holes. Neither case is a
mathematical no-path theorem.

An inherited alias collision is also retained honestly: an object whose
literal ID is another object's alias can produce an `ambiguous-input`
translation, while the other request binds. The combination count counts
sort matches, not successfully bound or payload-valid applications.
Consumers must inspect each translation status as well as payload debt.

## Actual execution, macro budgets, and AC authority

The inherited `toric-central-multiplicity` macro was tested using an
independently written exact goal, a supplied resolution input, and a
supplied character input. Its template constructs the fan and then checks
central multiplicities. A one-step planning limit yields a budget stop
with zero checker calls; two planned steps but one checker call retain
the constructed fan as a useful partial result; two checker calls return
the reduced central multiplicity certificate. This tests a real multi-
input, multi-step constructor, not only the new unary interfaces.

AC `found` maps to `constructed`, carrying an actually replayed ordered-
target certificate and exact atom/peak/work costs. `capped_infeasible`
maps to `obstructed` only after true finite-cap exhaustion; the returned
value retains the native receiver, limits, target discipline, and reopening
conditions. An atom-zero example is such a capped obstruction even with
zero native-call quota, since no legal extension can fit the atom cap.
A wrong ordered orientation is not mistaken for the target.

An independently supplied goal that accepts only constructions does not
accept this obstruction as a certificate. The online quota stop never
does. Native atoms, peak, work, and online budgets reject Boolean, negative,
fractional, null, and out-of-range values. Invalid source rank, generator,
zero letter, Boolean letter, unreduced word, or extra payload field fails
closed. The finite Jordan receiver similarly enforces its small literal
size/period caps and remains a rational finite shadow, not a solid-limit
evaluator. Endpoint output remains a local polynomial identity, not a
global resolution certificate.

The registry detaches supplied payloads; external mutation does not change
the stored object. Internal registry mutation is detected. A changed
independently requested goal is rejected. The live integration additionally
checks that discovery issues no execution envelope, explicit execution
uses a locally issued object-bound envelope, and a modified envelope is
rejected. The live check deliberately uses the frozen Theory268 data
configuration during Theory269 prepublication; it is not represented as
a test of the later final publication configuration.

## CLI compatibility and validation

The new CLI branch calls only interface discovery, defaults to no
catalogue, and does not call native proposal or execution. A historical
backend without the new capability rejects the command explicitly.
All six old command parsers retain their surfaces; the old query limit
remains 1–16 while the new discovery limit is 1–64. Existing CLI tests
continue to distinguish advisory retrieval, declared grammar matches,
coordinate annotations, chart proposals, explicit native execution, and
dependency failures. The direct live Python class retains its inherited
`use_catalogue=True` default; the reviewed opt-in statement concerns the
maintained CLI, which passes false unless `--catalogue` is supplied.

The independent suite, author native suite, and unchanged legacy CLI suite
are run with the audited SymPy environment. Their exact outcomes and
command lines are recorded in the JSON receipt. The native checker suite
does not need to replay historical campaigns or modify their freezes.

No automatic promotion, arbitrary constructor search, semantic
completeness of raw sort matching, native solid computation, general AC
decision procedure, or standing hard-benchmark discharge is established.
Final live publication and its complete seven-command smoke test remain
main-integration responsibilities, separate from this prepublication
interface review.
