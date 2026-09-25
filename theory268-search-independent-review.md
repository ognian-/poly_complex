# Theory268 — independent native-interface audit

Advisory bounded implementation review. `automatic_promotions=0`.
This audit uses the declared constructor-informed deck, not a blind discovery
test, whole-lineage holdout or proof of arbitrary atlas usability. It changes
no production code. The test file and companion JSON pin the exact inputs,
native implementation and outcomes.

## Result

All thirteen declared requests reproduce their recorded native results.
The independent suite also attacks argument types, coefficient/domain
guards, forged toric intermediate data and rehashed construction plans.
Thirteen independent test methods pass. No blocker was found in these four
new interfaces under their documented bounded input domains.

| Request | Actual terminal status | Callback calls | Decisive output |
| --- | --- | ---: | --- |
| fan-four | constructed | 1 | 10 unimodular cones |
| fan-three | constructed | 1 | 7 unimodular cones |
| fan-boolean-hostile | no-certificate | 1 | explicit integer-weight rejection event |
| central-reduced | constructed | 2 | R multiplicities zero or one |
| central-double | obstructed | 2 | nonzero R multiplicities are two |
| central-nondescending | no-certificate | 2 | quotient-character descent rejection |
| central-budget | budget-stop | 1 | genuine fan partial retained |
| denominator-global | constructed | 1 | row 9, degree 0, residual 1/3 |
| denominator-row | constructed | 1 | row 1, degree 14, residual 1/5 |
| denominator-composite-hostile | no-certificate | 1 | composite-prime rejection event |
| paid-swap | constructed | 1 | exact swapped target, five paid moves |
| fixed-swap | constructed | 1 | equal rows, zero moves |
| missing-native | unresolved-input | 0 | no invented raw operand |

Totals are seven constructed, one obstructed, three no-certificate, one
budget-stop and one unresolved-input, using fifteen declared callback calls.
With budget two, the same central request succeeds; budget zero executes no
callback. The stored fan partial at budget one is an actual finite
construction, not an empty placeholder.

## Hostile audit

- Fan inputs reject booleans, floats, strings, null, container values,
  out-of-range weights, missing fields and extra trust flags.
- Characters reject nonintegral or boolean components, negatives, zero,
  wrong lengths and non-descending lattice characters. A valid doubled
  character is returned as a genuine reducedness obstruction rather than
  rejected merely for disagreeing with the default example.
- Six forged toric packets alter count, ray coordinate, support height,
  index type, scope claim or original weight. All are rejected by full
  reconstruction before a supplied ray string is evaluated. The registry
  also forbids submitting `ToricFanCertificate` as raw evidence.
- Denominator requests reject composite primes, nonintegral/boolean bounds,
  unknown comparison kinds, wrong containers and extra assumed-prime flags.
  The exposed callback does not use the low-level float-accepting multiply
  helper noted in the separate solid review.
- Row swaps reject wrong rank, invalid/free-unreduced words, zero or
  out-of-alphabet letters, boolean/float indices, equal addresses and
  excess length. Five changed valid word pairs, including empty and equal
  rows, independently replay to their exact ordered targets with matching
  move, work, peak-length and history receipts.
- A construction plan with an invented candidate ID and recomputed digest
  is rejected against the independently bound goal and regenerated plan.
  Mutating the original raw input after engine construction does not
  mutate its detached occurrence. Wrong input sorts remain type mismatches.

These are finite scoped tests, not a claim that arbitrary inherited receiver
code or every possible serialized input is verified.

## Manual usability and authority boundary

The four interfaces are usable through explicit structured `interface` and
`inputs` requests over named raw occurrences. They do not add natural-language
question patterns. For example, a `ToricResolutionInput` containing exactly
`{"m":4}` can feed `toric-interior-fan`; obtaining central multiplicities
additionally needs a `ToricCharacterInput` with the requested character.
Sort labels alone never manufacture those operands.

Consumers should distinguish terminal `no-certificate` from its preserved
`rejected` callback event: these three cases are input guard failures, not
mathematical impossibility. Likewise, a budget stop is not an obstruction.
The doubled character is a real obstruction only to reducedness of the
supplied monomial on this exact fan. Neither it nor a constructed fan is a
global octic resolution or a central Chow-boundary computation.

The declared checker count measures trusted callback invocations, not CPU
time or every nested arithmetic verification. The central callback visibly
reconstructs the fan once, recorded as `certificate_recomputations=1`.
Paid AC paths separately retain move count, peak length and work. These cost
units must remain separate in comparisons.

All 52 files in the frozen static local import closure matched their pins
at audit time. This closure does not pin the Python/SymPy runtime or detect
arbitrary dynamic imports. Full historical source-role coverage, automatic
record-to-native-operand binding, generic prose theorem solving and
whole-atlas route completeness were not tested or asserted. Reopen this
bounded review after changed callback dependencies, new input domains,
changed serialization or concrete failure signals.
