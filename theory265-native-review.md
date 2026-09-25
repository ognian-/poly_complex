# Theory265 — independent native-interface and solid comparison review

Review scope: the parent-owned `theory265_search.py` wrappers,
`theory265_inputs.py`, generic `produce_detector`, and solid proof §§2–4.
This is an advisory bounded review, not an atlas promotion. Reviewed code
and primary-source hashes are frozen in [the packet](theory265-native-review.json).
`automatic_promotions=0`.

Two implementation issues were found and resolved before this snapshot:

1. Nested JSON triangle entries reached `set(face)` before integer-type
   validation, producing an uncaught `TypeError`. The AC geometric receiver
   now checks entry types first; all malformed cases produce typed
   rejections. The amended final AC receipt is `theory265-ac-v3.json`; its
   predecessors are retained and native paths/costs are unchanged.
2. Automatic SearchEngine pins covered thin rule wrappers but not their
   imported implementations. The parent added the static local-import
   closure (39 Python files). Review confirms the actual new and inherited
   producers appear in plan receipts. An in-memory mocked change to
   `theory265_inputs.py` is rejected before execution; no disk file was
   modified for this hostile check. Dynamic imports and the external Python
   runtime are outside the stated static-closure guarantee.

Eight independent suites pass in
`apoly/test_theory265_native_review.py`. They test ambiguous/missing tangent
coinputs, carrier and support-order mismatch, zero/one/two primitive budgets,
partial construction without a terminal certificate, malformed nested JSON,
raw-certificate injection, false AC witnesses, extra realization fields,
full native AC certificates in wrapper output, and changed-source rejection.
The integration budget counts primitive receiver calls, not AC atoms; a
single geometric invocation retains its separately counted expanded path.

The generic cokernel producer was checked against an independent two-row
minor-rank oracle on 729 matrix/vector pairs over `{-1,0,1}`. It agrees for
zero, singular, invertible and non-nilpotent matrices. A nonzero annihilator
evaluation certifies only the supplied rational cokernel class. The output
expressly does not infer nilpotency, geometric monodromy, a Hodge structure
or regulator origin. A zero detector remains inconclusive. The legacy
`MonodromyDetectorInput` sort name does not override this narrower authority.

The statistical construction respects the actual carrier, ordered support,
positive masses and supplied tangent map. Its one-step statistic is not
treated as a complete two-step restricted-Fisher certificate when the
checker budget ends. The reviewed diagonal-tangent fixture correctly loses
ambient information while retaining all information along that tangent.

The solid comparison proof reconstructs under the pinned primary-source
hypotheses. Compact solid `P` and the uniformly degree-zero quotient tower
justify commuting its tensor through the sequential limit. Representable
`Gamma_B` commutes with limits, and compact `B` allows filtered localization
colimits. The finite localized product has one denominator bound per finite
precision, giving precisely the degreewise bounds for `Y`. The witnesses
`p^-j` and `p^-i` separate global from degreewise bounds and degreewise from
unrestricted coordinates. Failure after `Gamma_B` disproves equivalence
without assuming it conservative. No product-preservation of the discrete
embedding, unguarded localization/completion exchange, or identification
`E_k = iota(k[[t]])` is used. This reviews a receiver-local proof conditional
on the pinned solid foundations, not a finite simulation of solid objects.

No further defect was found within these bounded checks. Broader software
security, dynamic dependency integrity, arbitrary infinite-array membership,
and general geometric/Hodge realization remain outside this review.

Reproduce:

```
PYTHONDONTWRITEBYTECODE=1 python apoly/test_theory265_native_review.py -v
```
