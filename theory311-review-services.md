# Theory311 bounded integration review

Reviewer: metric attacker, independent of the interface author. Read-only
review of `apoly/theory311_services.py`, `theory311_interfaces.py`,
`theory311_probe.py`, and `test_theory311_interfaces.py`, against the four
mathematical packets and the metric service. Only this review record was
written. `automatic_promotions=0`.

## Finding requiring clarification before publication

The Prym boundary response labels the same integer array
`[1,5,10,10,5]` simply `quartic_coefficients` for every `root_index`.
Those are the coefficients of the **normalized** curve E2048. For the
actual root `zeta=exp(2*pi*i*root_index/5)`, the boundary quartic has
coefficients `[1,5*zeta,10*zeta^2,10*zeta^3,5*zeta^4]`; the identification
uses `u=zeta*t, w=zeta^2*v`. The present packet is correct, but the service
omits that normalization map and does not identify the input root convention.
A consumer can therefore read a root1..4 output as the literal unnormalized
boundary equation, which would be wrong. Qualify the field as normalized
and retain the root convention and scaling adapter in the output.

Related output completeness: the response calls itself a guarded
boundary-correspondence **recipe**, but currently returns numerical
arithmetic, a pivot, a target string, and a scope sentence without the
actual symbolic normalization formulas or a proof reference. Retain
`u_i=Q_i j_a`, `v_i=2 p_b Q_i`, `U_i=A'_i u_i`, `V_i=v_i B'_i` and the
named proof/choice guards, or call the output a guarded boundary summary
instead. This is not a request for expanded Fourier cycles: those remain
an explicit nonclaim. The hardcoded multiplier2 is correct today but can
be read from `p['normalization_multiplier']` to bind it to the packet.

## Contracts checked and accepted

- The cycle wrapper passes the exact fields expected by the reviewed
  compiler, checks literal channel strings, and preserves its guarded
  recipe label, Q coefficient guard, receiver guard and odd-deck hostile.
  A constructed recipe is not represented as an expanded native cycle.
- The minimum wrapper accepts only registered full175-bit parity strings,
  requires the saved complete empty lower exclusion, and returns the
  actual orbit member with its native address, full twice-half-vector and
  minimum. Its scope explicitly excludes arbitrary cosets and effectivity.
  The 84 registered entries divide into36 minima6 and48 minima8, agreeing
  with the mathematical packet.
- The metric wrapper translates outer `case` to the inner named
  `receiver` without altering the port matrix. The inner helper enforces
  the correct21/22 dimensions, literal integer entries, range and count.
  Its returned receiver is the concrete case, intentionally more specific
  than the outer interface receiver. Ambient labels and null native glue
  labels for nonintegral raised states survive delegation unchanged.
- `root_index` is an actual int in0..4; booleans are rejected. All four
  wrappers require exact input-key sets and reject wrong receiver or
  coefficient values. No supported input silently casts a source record.
- Rules, input types, output types and interface plans match their fixture
  rows. The probe labels these as post-proof supplied constructions, not
  autonomous discovery. Its checker budget1 is the number of registered
  rule evaluations, not a claim that each rule performs only one arithmetic
  operation or that the separate port-policy experiment was rerun here.
- The inherited import-closure scanner traverses local imports inside
  functions, so it does include `theory311_metric_service.py` despite that
  file not appearing in the interface module's explicit start list.

## Tests and freshness boundary

The runtime dependency manifest was initially pending and was filled by
the main agent during review. The completed manifest includes the four
packets/proofs, producer code, metric helper, prior exact-enumeration and
matrix helpers, and pinned source inputs. The facade is separately pinned
by the search engine, avoiding a manifest/service hash cycle.

A schema-only in-memory smoke initially mocked `verify` while the manifest
was being finalized. It checked the four response shapes, all84 registered
minimum rows and all five root indices. That smoke is **not** authority or
freshness evidence. After the actual manifest appeared, all six interface
unit tests passed without mocks of verification (except the intentional
warm-dependency hostile inside its own test). The reviewer did not invoke
`probe.build()`, because it writes examples and receipts owned by the main
agent.

The existing interface tests exercise one minimum-six row and root0 only.
Add semantic assertions for a minimum-eight member and a nonzero root's
normalization adapter when addressing the finding above. The lower-level
metric tests already cover its dimensions, malformed cases and warm packet
freshness; their omission from this small integration suite is not a new
mathematical defect.

No other incorrect field mapping, guard bypass or mathematical overclaim
was found in this bounded review. Final acceptance of the boundary recipe
is conditional on making its normalization/recipe fields explicit; the
main agent owns those edits, pin refresh and final probe executions.

## Recheck after the main-agent correction

The boundary response now separates normalized coefficients from native
coefficient/zeta-power pairs, declares `zeta=exp(2*pi*i*root_index/5)`,
and supplies `u=zeta*t, w=zeta^2*v`. It also includes the symbolic
normalization maps, their actual correspondence premises and proof path,
and reads the multiplier from the packet. The ambiguity identified above
is resolved without claiming expanded Fourier cycles.

The expanded integration suite now includes a nonzero root and a registered
minimum-eight class. All eight tests passed under audited Python on the
corrected code. Accept the corrected service contracts. The previously
frozen six-test aggregate and boundary probe still describe the earlier
interface revision at recheck time; they must be refreshed or retained as
explicitly earlier receipts before the final publication freeze.
