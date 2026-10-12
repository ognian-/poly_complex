# Future closure inventory proposal

The two observed Theory390 final verifiers had passed pin verification and were
waiting on `git diff --no-renames --name-only -z BASE`, with each child consuming
one CPU. The repository contained 194,047 tracked files. A read-only
`git diff-tree --no-commit-id --no-renames --name-only -r -z BASE HEAD` returned
853 committed changed paths in approximately 0.2 seconds. The running verifiers
were left unchanged and subsequently passed.

`engine-sources-v2.json` preserves the eleven original publication modules and
selects a separately staged closure implementation under `future-engine-v2/`.
No pinned Theory390 source or captured Theory391 staging was changed.

The only execution change is a clean-state path in `artifact_sizes`. The final
verifier selects it after its existing clean-state gates; ordinary validation
retains the original working-tree diff. With a clean tree, BASE-to-HEAD and
BASE-to-working-tree name sets are equal. The new path also checks clean HEAD
before enumeration, immediately after it, and after the blob scan. It keeps
the untracked scan, exact decimal size cap, and every newly reachable committed
blob, including files subsequently deleted. No obligation or closure predicate
is removed.

Thirty-eight checks pass in `selfcheck-inventory-v2.json`: exact complete report
equality on a synthetic clean Git history; unusual filenames; dirty/staged/
untracked rejection by the clean path; unchanged default dirty behavior;
oversized deleted-blob rejection; moving-HEAD rejection; all four future engine
renders; and actual frozen Theory391 capture compatibility.

The actual capture retains 63 parents, 556 facets, 2,290 pending bindings, 94
completed inputs, 5,307 contexts, and 46 plus nine source actions. Its current
portfolio contains 69 tests; the next work is 42070 and the service prefix is
177. The compact question anchor and complete addendum prefix survive the
opening transformation. Every captured engine byte remains unchanged.

Root can review the alternate Theory391 bytes at
`proposed-engine-v2/theory391/manifest-v2.json`. Installation requires a new root
adoption manifest selecting these bytes; do not rewrite the original capture
or its staging manifest. The closure destination retains its existing filename,
while this source-manifest revision records the implementation change. Root's
ordinary closure commands and later predecessor capture therefore use the
adopted implementation at that destination.

For later campaigns, render the reviewed source revision explicitly:

```bash
python campaign-code/theory390-394/engineering/render_engine_v2.py --campaign 392 --stage
```

The default command without `--stage` only reports proposed paths/digests.
The original transition helper deliberately continues to use source manifest
v1. After each actual predecessor capture, root may adopt this v2 engine via a
new manifest, retaining both earlier source and capture history. These tools
never install files, activate aliases, append ledger events, or open a campaign.
