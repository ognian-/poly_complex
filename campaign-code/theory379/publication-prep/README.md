# Theory379 root publication scripts

These scripts are engineering serializers of explicit root decisions. They do
not admit an advisory candidate. Only the root publisher runs them after the
mathematical inputs and pinned independent reviews are final.

The order is `publish_scoped_math_v1.py`, `assemble_records_v1.py`, then
`finalize_continuity_v1.py`. The first script needs the final selected-record
input, reviewed-mathematics freeze, checked-service registry/admission, residual
decisions, complete receiver coverage, local-debt lifecycle, residual handoff,
coordinate specifications, mathematical adjudication, manual, and runtime review.
The first two publication inputs must explicitly say `root_adjudicated: true`.
Every selected record needs its own root-adjudicated authority and must be a
guarded scoped result. The campaign publishes exactly 23 records and preserves
the eight Theory378 services as the exact prefix of the 15-service registry.

`record-assembly-input-v1.json` provides `root_adjudicated`,
`automatic_promotions`, `families` (one mathematical family per record ID),
`work_groups` (`number`, `title`, `record_ids`), `source_context`, and `halo`.
The work groups partition all selected records exactly once. The source context
contains pinned `phase_evidence`. The halo contains the four named clients,
15 `hard_gates`, zero `hard_gates_closed`, and pinned `conditioned` receipts.
The reviewed mathematics freeze supplies `reviews` and `lane_advisories`.

The runtime trajectory evaluation must pass and explicitly report no training
or learned model. Its required fields are `training_effective_sample_size`,
`canonical_mathematical_families`, `temporal_holdout`, `whole_lineage_holdout`,
`policy_results`, `leakage_audit`, `useful_partial_constructions`,
`bounded_no_path`, and `comparison_limit`. The current campaign has zero
admissible training ESS. The root residual-decision keys must equal the 23
selected record IDs. All 2,298 opening operative bindings require a root coverage
row, and all 46 literal source actions remain counted.

Immutable output conflicts fail closed. Output writes are sequential, so these
scripts are not a multi-file transaction; a failure after the first write needs
inspection before any rerun. Continuity finalization checks the exact opening
ledger immediately before its sole append. It conserves historical question
fields and context rows and requires the successor scope to stay below 100 MB.

After assembly, run the bounded audit with `--stage publication`. After
continuity finalization, run it with `--stage complete`:

```bash
python campaign-code/theory379/review-publication/audit_publication_v1.py --stage complete
```

This audit checks new publication integrity and literal lineage conservation.
The root separately runs the official continuity checker and owns all authority,
campaign closure, and commits.
