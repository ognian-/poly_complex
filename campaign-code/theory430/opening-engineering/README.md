Theory 430 opening preparation
=============================

This is a semantic port of the reviewed Theory 429 `opening_v3.py` and
`check_v3.py`. The configuration identifies Theory 430, predecessor 429,
successor 431, campaign index 3, the authorized 428–433 batch, and completed
campaigns `[428, 429]`. Original code and dependency digests are pinned. Historical
files are untouched; no global numeric substitution was used.

The reviewed Theory 429 materializer and common reader are used with the
unchanged Theory 424 segmented-ledger API. Role ordinal schedules come from
Theory 429 projection-v1. Configuration fixes inherited structural invariants
and the admitted completed-operand count. Discovery, source, qualification, and
record growth is measured against the final closed successor scope, including
its exact `actual_final_successor_counts`. The earlier assembly observation is
preflight evidence only. It cannot authorize projection or opening.

Each discovery consumer exposes `question_closed`, `successor_research_mode`,
`scoped_completion`, `reopening_conditions`, and `latest_reopening`. The exact
question and consumer references remain present. An explicitly open question
whose mode was absent receives `pending-substantive-pass`; absent optional
fields are explicitly null. Closed questions retain their scoped completion and
watched reopening boundary, with `pending_substantive_pass_required=false` and
`completed_history_replay_required=false`. All historical consumers remain in
the views. Original parent and binding completion predicates are untouched.

Implementer controls:

```sh
python campaign-code/theory430/opening-engineering/check_v2.py
python campaign-code/theory430/opening-engineering/targeted_controls_v1.py
```

The preflight materializes the real Theory 429 portfolio and inspects its actual
lifecycle partition. Targeted controls exercise count growth and mismatch,
required lifecycle fields, completed-consumer pending/replay rejection, pinned
ledger-prefix rejection, and authority/write-prefix refusal. Synthetic fixtures
are restricted to those controls; they never become a campaign scope.

Only after `planning/after-theory429/scope-v1.json` exists:

```sh
python campaign-code/theory430/opening-engineering/opening_v1.py project
python campaign-code/theory430/opening-engineering/check_v2.py --projection campaign-code/theory430/opening-engineering/projection-v1/coverage-v1.json
```

Projection checks the installed closed predecessor scope and ledger prefix,
then writes immutable preparation views under this directory. Projection is
not an opening or independent review. Its implementation, configuration,
scope, dependencies, and outputs are pinned in its coverage receipt.

Root must separately admit the independent helper review, complete scope,
clean pushed predecessor, fresh blind evidence or explicitly conditioned
dependency rebase, active enclosing goal, and prospective contract. The
templates intentionally contain false/null admissions. Only root may invoke
`prepare --admission <root-opening-admission>` and, after reviewing that staged
preview, `install --root-only --stage <stage> --admission <root-installation-admission>`.
The preserved helper refuses unadmitted calls and verifies ledger prefixes
before staging/installing. It does not update atlas, grammar, or frontier aliases.

Preparation has zero mathematical execution and protected paper-to-execution
credit. The implementation seal is frozen before independent review; an actual
projection receipt may be appended later without changing the implementation.
