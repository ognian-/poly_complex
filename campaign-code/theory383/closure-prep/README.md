# Theory383 closure preparation

Root-callable migration of the reviewed Theory382 `closure-prep-v2` gate.
Counts derive from frozen receipts and the actual predecessor capture through
`../publication-prep/campaign_context_v1.py`. Current role files resolve through
the exact seven-role map; predecessor evidence retains its published versions.
No closure stage ran during preparation.

After fresh review, literal manual execution, official successor/closure checks,
protected-effort reconciliation and complete successor preparation, root runs:

```bash
PYTHONDONTWRITEBYTECODE=1 python3 campaign-code/theory383/closure-prep/finish_campaign_v1.py validate
PYTHONDONTWRITEBYTECODE=1 python3 campaign-code/theory383/closure-prep/finish_campaign_v1.py prepare-closure
```

Commit the validated synthesis and verify the actual tree is clean, then run:

```bash
PYTHONDONTWRITEBYTECODE=1 python3 campaign-code/theory383/closure-prep/finish_campaign_v1.py observe-clean
```

Commit and push the documentary receipt, then verify clean/upstream state before
opening Theory384. The helper performs no Git mutation or goal-tool action.
Every stage retains `goal_complete:false`; two requested campaigns remain.

Effort accounting uses exact `Fraction(str(numerator)) /
Fraction(str(denominator))`: 11.0/35.5 is 22/71. The denominator must be positive,
protected effort must lie between zero and total effort, and the declared
minimum must be at least one quarter. Existing native, no-training,
whole-binding/broad-parent, review, conservation and byte-cap guards remain.
Root can supply precise `closure_deferred_work` in the publication contract.

`selfcheck_v1.py` reads frozen predecessor receipt schemas, uses changed-count
and hostile fixtures, verifies the decimal fraction and goal boundaries, and
writes only the engineering receipt beside itself. It executes no closure stage
or historical mathematical computation. Optimized Python rejects before any
mutation. Fresh runtime/publication review and actual clean closure remain
separate requirements.
