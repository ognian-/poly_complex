# Actual trajectory exporter draft

`export_actual_trajectories_draft_v1.py` reads the existing Theory377 frozen
environment and actual evaluation. It never imports or executes the environment
driver or arithmetic checker. Its read-only `--check-inputs` mode passed all
frozen input pins, twenty original state hashes, action identity, both exact
checker budgets and equal outcome counts.

Root can run publication after supplying an explicit admission JSON with:

```json
{
  "schema": "Theory377ActualTrajectoryExportAdmission-v1",
  "root_adjudicated": true,
  "export_allowed": true,
  "training_allowed": false,
  "automatic_promotions": 0,
  "evaluation": {"path": "...", "bytes": 0, "sha256": "..."},
  "published_records": {"path": "...", "bytes": 0, "sha256": "..."},
  "manual_adjudication": {"path": "...", "bytes": 0, "sha256": "..."}
}
```

The placeholders must be replaced with actual content pins; the exporter
checks them against the files passed on the command line. No admission file
has been written by this advisory agent.

```sh
python campaign-code/theory377/review-handoff/export_actual_trajectories_draft_v1.py \
  --output-dir campaign-code/theory377/trajectory \
  --admission ROOT_AUTHORED_ADMISSION.json \
  --published-records atlas-deltas/theory377/reviewed-records-v1.json \
  --manual-adjudication campaign-code/theory377/root/mathematical-adjudication-v1.md
```

The draft produces three new append-only files: a canonical actual-event JSONL,
a model card, and a pinned manifest. Each of ten canonical action records has
an explicit question/proposal/probe/feedback dependency chain and hashes, typed
interfaces, frozen AST/guards, both actual policy occurrences, residuals and
hostile witnesses, original before/after authority, and postpublication
admission/adjudication references. A canonical question is explicitly a
projection of the frozen pre-probe state in this post-discovery diagnostic;
it is not presented as an independently logged blind discovery question.

Object-key order and exact duplicate semantic actions are quotiented. Both
actual policy orders and their budget-dependent state hashes remain literal;
no unsupported commuting-order equivalence is asserted. Marked coordinates,
periods and generator order remain semantic data. The ten records and twenty
probes constitute one family with ESS 1 and training ESS 0. Each symbolic order
uses ten checks and seven arithmetic calls. Neither temporal nor whole-lineage
holdouts are scored, and there is no learned policy, training, claimed efficiency
advantage or open readiness gate.

Dataset admission remains distinct from mathematical promotion. The historical
event authority fields are preserved verbatim, the independently published
six-period theorem is linked as provenance, and export changes no atlas record,
native port or broader-parent status. The script writes nothing without all
four explicit publication arguments and a matching root admission.
