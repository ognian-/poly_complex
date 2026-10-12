# Theory387 closure helper preparation

`finish_campaign_v1.py` derives exact counts from root input versions, current
publication, lifecycle partitions and independent completion review. It supports
zero new whole-binding closures while preserving the exact inherited prefix.
This is prepared code only: runtime review has not executed closure or mutated
current aliases, the ledger or frontier pointers.

Root must supply `root/local-binding-completion-v1.json` and a pinned independent
`review-publication/local-binding-closure-review-v1.json`. Their `record_ids` and
`new_producers` are equal lists. For zero closures both lists and the new completed
binding list are empty, with recommendation `PRESERVE-EXACT-COMPLETED-PREFIX`.
For a nonempty exact discharge they must name admitted producers and use
`ADMIT-EXACT-LOCAL-DISCHARGE`. Counts always derive from exact sets, never literal
campaign numbers. Scoped clauses do not close a whole local binding.

Postpublication manual and publication reviews, the official continuity checker,
protected effort reconciliation, root records, successor and clean upstream
receipts remain mandatory. The helper never completes the tool goal or starts
Theory388.
