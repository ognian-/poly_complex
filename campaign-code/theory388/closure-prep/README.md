# Theory388 root closure helper

`finish_campaign_v1.py` is prepared for root review. Importing it and running the
selfcheck do not execute any campaign closure stage. It never commits, pushes,
opens Theory389 or changes the tool goal.

Root runs these stages after actual publication, public CLI validation and the
official commitment checks:

1. `python3 campaign-code/theory388/closure-prep/finish_campaign_v1.py validate`
   freezes `theory388-validation-v1.json` and the final artifact size receipt.
2. `python3 campaign-code/theory388/closure-prep/finish_campaign_v1.py prepare-closure`
   freezes the closure gate and manifest v57, then advances the mutable frontier
   pointer. The synthesis and successor instructions must already exist.
3. Root commits the synthesis/closure phase and ordinarily pushes. With a clean
   tree, `python3 campaign-code/theory388/closure-prep/finish_campaign_v1.py observe-clean`
   writes the actual-clean receipt and updates the pointer.
4. Root commits and pushes that documentary receipt, then runs
   `python3 campaign-code/theory388/closure-prep/finish_campaign_v1.py verify-final`.
   This final command is read-only; send its stdout outside the repository if
   saving it, so that saving the check does not itself dirty the tree.

Only after the last stage passes may root complete the active tool goal. The
helper always returns `goal_complete=false` and makes no goal-tool call.

The local closure review is read from
`campaign-code/theory388/review-publication/local-binding-closure-review-v1.json`.
Its recommendation and exact evidence fields are checked; no nonexistent
`status` field is assumed. The completed94-entry evidence prefix is compared
with the actual baseline role, and the2290 pending pairs are conserved exactly.
The root completion receipt uses `prospective_binding_investigations`, not a
claim of2290 independent mathematical executions.

The effort receipt is selected through the current `record_assembly` role.
All seven roles follow `root/input-versions-v1.json`. Final artifact sizes cover
both current changed/untracked files and all newly reachable committed Git
blobs since the pinned baseline, including blobs later removed from the tree.

The public review schema expected at `root/public-validation/review-v1.json` is
shown in `public-review-contract-v1.json`. Root must supply actual command
receipts. This helper creates no fabricated validation inputs.
