# Root integration checklist

These candidates preserve the full frontier and attach actual author evidence.
They are not mathematical admission, fresh review acceptance or closure.

1. Resolve the fresh package review and pin its final files. Update feedback
   `x01` from pending only after that review. Reassess the new scoped Frobenius
   item `k09` and the moving prerequisite proof chain against the reviewer.
   Author detached checks do not answer `x01`.
2. Copy the feedback candidate to a root-owned disposition, make actual decisions
   and set `adjudicated_by` to `root`. Preserve every registered question and
   completion test. Eight optional extensions remain unfinished in this proposal:
   `k10`, `k11`, `k12`, `o09`, `o10`, `o11`, `m06`, `m07`.
3. Generate the exact unfinished handoff using
   `continuity/prepare_feedback_handoff_v1.py`. Its output must contain every
   non-addressed row, including a narrowed required question if any. The current
   advisory handoff also contains pending `x01`, so do not promote it unchanged.
4. Copy the closure-plan candidate and supply actual root mathematics, atlas
   publication IDs, final independent review and once-counted effort. Confirm
   three substantive parent attempts, without giving editorial treatment credit
   for the whole nineteen-facet frontier. For the moving parent, use the supplied
   appendix source mechanisms and exact graph/branch checks; the new Fermat-sextic
   comparison alone is not a moving-construction source certificate.
5. Update the compact successor/backlog with actual reviewed results, actual
   unfinished feedback, root admission and publication pins. Preserve all nineteen
   facet questions and every one of the 275 deferred IDs. Add the closure gate's
   computed watches rather than inventing a watch count in advance.
6. Stage and check the root-approved closure using the existing v2 tools below.
   The expected suffix, absent new parents, is6079 change and6080–6082 attempts.
   Do not mark a broad parent closed because its paper is now reviewable.

```sh
python3 -B campaign-code/theory442/continuity/prepare_feedback_handoff_v1.py --disposition campaign-code/theory442/root/feedback-disposition-v1.json --output campaign-code/theory442/continuity/feedback-successor-handoff-v1.json
python3 -B campaign-code/theory442/continuity/stage_closure_v2.py --plan campaign-code/theory442/root/closure-plan-v1.json --output-dir campaign-code/theory442/continuity/staged-v1
python3 -B campaign-code/theory442/continuity/detour_gate_v2.py closure --scope campaign-code/theory442/continuity/staged-v1/executed-detour-scope.json --manifest-pin campaign-code/theory442/continuity/staged-v1/manifest-pin.json --overlay-root campaign-code/theory442/continuity/staged-v1/staged-publication
```

Canonical installation reuses
`campaign-code/theory424/ledger-engineering/segmented_ledger_v1.py`:
acquire `root_lock`, open the current `LedgerSnapshot`, call `prepare_append`
with the literal staged `events.jsonl`, verify its outputs and proposed manifest
against the reviewed stage, recompute the v2 closure gate, then `install`.
The opening-specific `register_feedback_v1.py` installs only event6078 and must
not be reused for closure. The Theory441 installer hard-codes historical counts;
it cannot install this campaign without a reviewed adaptation.

After installing, run the segmented commitment checker with the explicit current
scope, maintain root frontier/search pointers, and preserve the exact frozen
campaign snapshots. This checklist does not itself authorize mathematical
promotion or report any of these future steps completed.

The trajectory lane is already evaluated in
`continuity/trajectory-evaluation-v1.json`: no training, zero clean new evaluation
samples, and honest unavailable temporal/lineage/equal-budget metrics. The
candidate uses that receipt without inventing execution of its planned traces.
