# Small corrections for Theory412 opening

Preserve Theory411 opening evidence. When deriving the next helper, change the
selector at `publication-engineering/prepare_opening_scope_v1.py:141`:
`complete_context_inventory=scope["complete_inputs"]["historical_contexts"]`
selects the old 5,307-row base. Select the complete predecessor preservation
manifest (Theory411 advisory `successor_preservation` → `all_historical_contexts`)
or construct `compact_questions_v1.context_inventory(scope)` and compare every
row. The exact 5,353-row closed410 manifest was verified against the complete
current scope, including all46 additive occurrences; do not infer completeness
from a header count.

The analytic packet builder derives binding indices only from its current test
consumers (`analytic/build_packet_v1.py:38`). This misses31 historical
analytic-owned rows whose current routed tests are entirely other lanes. Opening
role portfolios or their consumers must preserve both the historical-owned
partition and current watched tests. Rows lacking an own-line producer need an
explicit exact current-peer handoff, not a fabricated analytic execution. The
Theory411 advisory `historical_analytic_owner_reconciliation` records the31
identity-specific joins to existing fresh integral/geometry watched evidence.
Keep that reconciliation in the complete successor; ownership labels are not
mathematical receiver equivalences.

These are input-selection fixes, not new mathematical results or a new workflow.

The integral discovery consumer builder selected prior inherited-consumer rows
but missed61 consumers of17 discoveries appended late in410. Future coverage
must join the complete predecessor discovery handoff by `(discovery_id, test)`,
including its newest rows. Geometry read both inherited and current views for802
identical pairs; merge those identities while retaining both references, rather
than count them twice. The411 advisory exposes the exact late reconciliation
and same-identity view audit for these two cases.
