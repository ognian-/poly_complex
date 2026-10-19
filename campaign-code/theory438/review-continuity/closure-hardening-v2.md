# Theory438 closure type hardening

The opening review remains pinned to the unchanged v1 gate and opening scope.
The opening has passed independent review. Closure admission is a separate step.

A bounded dependency probe found that the historical partition helper accepts
`false == 0`. The new `detour_closure_gate_v2.py` adds strict integer-zero checks
for successor `automatic_promotions` and closure `deferred_execution_credit`
before delegating to every unchanged v1 check. It does not modify the historical
helper, canonical checker, ledger, admitted opening or original review receipt.

Use the new stager for an actual root-approved plan:

```sh
python3 -B campaign-code/theory438/continuity/stage_closure_v2.py \
  --plan campaign-code/theory438/root/closure-plan-v1.json \
  --output-dir campaign-code/theory438/continuity/staged-v2
```

The v2 stager differs from v1 only in its imported checker, the checker pin in
its result, its default staging directory and descriptive docstring. It still
writes no current ledger installation, aliases or atlas records.

The implementing reviewer ran nine rejection cases and a valid-zero delegation
probe. This is a **self-check**, not independent v2 admission. No synthetic test
is represented as actual campaign closure. A fresh reviewer should inspect this
small delta before root admits closure. Actual root evidence must still satisfy
all four active attempts, watched successor conservation, protected effort and
recurring-lane requirements.
