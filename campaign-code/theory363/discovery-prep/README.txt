This directory contains code only. No campaign was frozen or executed here.

Planned Theory363 portfolio: 133 distinct normal public Source requests:
63 complete-parent probes + 41 current-remaining-facet probes + 6 pending
candidate probes + CP1-CP9 + P1-P9 + all 5 projector actions.
The actual 363 scope has 83 historical/current facet IDs, 127 complete facet
object variants, 508 historical parent/facet attachments, and 191 current
attachments. Actual future scope controls all frozen records and counts.
Theory364 is read dynamically; changed CP/P residuals should be supplied in
the scope's current_cp_remaining_operands/current_prym_remaining_operands/
current_projector_action_remaining_operands fields, or reviewed explicitly.

Preparation imports no backend and does not read the corpus mirror. All writes
are append-only. Complete literal questions/actions/guards/source IDs, all
facet variants and all candidate packet variants live in a gzip context.
The lexical request is separate, punctuation-free, capped at 32 unique terms,
and carries no implicit/explicit labelled input/output/interface declaration.
The recorder request is "recorder transition checkpoint history". Historical
output-tracks failure and subsequent lexical repair remain complete contexts.

Root first supplies a JSON opening gate with:
  schema: LosslessProspectiveOpeningGate-v1
  campaign: theory363 (or theory364)
  root_ready/blind_ready/clean_committed_opening/fresh_bounded_blind_completed:
    literal true
  baseline_commit: exact 40-digit clean baseline commit
  automatic_promotions: integer 0
  scope/blind_packet/baseline_record: exact pinned file paths
  pins: corresponding {path, sha256, bytes} objects, plus any root review pins

Only after the actual clean opening and fresh blind packet are complete:
  python3 prepare_portfolio.py --root /home/ogi-agent/github/poly_complex \
    --campaign theory363 --scope campaign-code/theory363/execution-scope-v1.json \
    --opening-ready ROOT_CREATED_OPENING_GATE.json --output NEW_PREPARATION_DIR

The builder creates an UNAPPROVED ready-template-v1.json with root_ready and
blind_ready false. Root reviews the concrete portfolio, missing operands and
contexts, then creates a DISTINCT ready seal with true flags and
authorized_by: /root. It must preserve every exact input/code/blind pin.

Execute later through the documented normal Sage/Python wrapper:
  python run_portfolio.py --root ROOT --portfolio FROZEN_PORTFOLIO.json \
    --ready ROOT_REVIEWED_READY.json --run-id prospective-v1 --output RUNS_DIR

The runner freezes an execution checkpoint before importing/constructing the
normal current backend; each call is exactly public Source.query(query,limit=4)
with checker budget 0 and unchanged backend guards/data. Every query produces
actual raw gzip plus a small per-query receipt. Retrieval PASS is never a
mathematical pass or source verification.

For an additive continuation, add --continue-from PRIOR_FAILURE_OR_RECEIPT.json.
The runner verifies all prior PASS raw receipts and never calls those requests
again. Failures stay unchanged. --continue-on-query-error preserves guard
failures while attempting the untouched later proposals; any unresolved query
keeps the aggregate run failed. A rewritten lexical repair requires its own
root-reviewed portfolio, preserving the rejected original proposal/receipt.

After every frozen query has an actual positive retrieval receipt:
  python finalize_execution.py --root ROOT --portfolio FROZEN_PORTFOLIO.json \
    --receipt FINAL_RUN_RECEIPT.json --output NEW_COVERAGE_DIR

This produces retrieval coverage and a gzip question->proposal->probe->feedback
record. Mathematical/source probes, guarded root adjudication, all recurrent
lanes, publication and watched-current checks remain separate root work.

Synthetic tests are confined to temporary directories and fake fixture data.
They never import a backend or run a campaign/public Source query:
  python3 -m unittest discover -s /tmp/theory363-portfolio-prep -p 'test_*.py'
