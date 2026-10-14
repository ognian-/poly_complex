# Independent-review count projection

The sealed exact-plane-binding-review-v2.json independently accepts three literal bindings and pins the opening operative view. It omits two duplicate display fields expected by the existing exact-partition checker. The new read-only bridge derives `old_completed_inputs = 125` from that pinned opening view's unique completed pairs and `total_completed_inputs = 128` from their disjoint union with the review's three accepted pairs. It consumes no root count.

The bridge checks the exact review role, full file pins, schema, selected/opening pins, independent authority, zero promotions, literal/broad-parent boundaries, historical partition, uniqueness and preservation flags. It returns a copy with just the two derived display fields; all original fields and bytes remain unchanged. The existing `exact_partition` runs unmodified against that copy, the original lifecycle, the successor partition and root local completion, so conflicting root counts still fail.

finish_campaign_v10.py passes the frozen `local['independent_review']` pin rather than a newly computed expected pin. It retains all 161 `need`/`zero` guard occurrences from v9 verbatim. Its validation receipt additionally pins the bridge and records the derived-count explanation. No mathematical admission or authority changes.

Eighteen direct hostile checks pass, including stale pins, duplicate or previously completed accepted pairs, changed count claims, promoted parents, altered successor partition and conflicting root counts. A fresh independent reviewer ran 34 checks and reviewed the one-line frozen-pin strengthening. The full `finish_campaign_v10.py validate` preview passed with empty stderr and `applied: false`; original review, root admission, source and mathematical artifacts remain unchanged.

Root may now adopt v10 for the same closure workflow. The separately reviewed aggregate completion helper must explicitly select v10; its prior sealed implementation remains historical. Root still performs actual validation installation, documentary closure, clean observation, commit/push and live remote equality checks.
