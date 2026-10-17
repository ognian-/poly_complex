# Theory428 qualified search runtime candidate

This directory is a staged software proposal. The active `apoly` frontends,
current configuration, atlas, admissions and search manual are unchanged.
Root review and publication are required before making this the default.

The inherited question is `t427-runtime-published427-replay` (execution test87).
The frozen427 library contains4064 records. Initialization encounters53743
evidence references, totaling9845858644 repeated bytes, but only4432 distinct
evidence pins totaling662201766 bytes. The original constructor deduplicates
its stored pin list only after reading every repeated reference.

The proposed frontend checks identical initial evidence pins once, then checks
the complete distinct pin set again before construction returns. Every query
still revalidates all evidence, the full record and qualification policy,
implementation and callable seals both before and after querying. No persisted
cache, modification-time shortcut, selected-record-only admission or unchecked
index is introduced. Different pins for the same literal path reject. Existing
permanent-poison behavior is preserved. Resolved-path containment uses the
same repository boundary without repeated `Path.parents` construction.

Ranking is unchanged: exact record or parent address first, then literal token
overlap, then deterministic ID order. Exact-ID queries continue to include the
same full eligible order; unknown IDs continue through literal overlap. Only
displayed matches are copied into returned results. Historical/current receiver
fields, statements, guards, residuals, local completion and broader pending
parents remain untouched.

`validate_runtime_v1.py` compares complete returned JSON for six frozen queries
and invokes both actual427 and staged428 standalone/combined CLI routes.
`hostile_controls_v1.py` checks isolated synthetic fixtures, including persistent
mutation during initialization, later source/qualification/dependency changes,
conflicting pins, in-memory policy changes, callable replacement, path escapes,
and rejection after a poisoned owner's source bytes have been restored. These
fixtures are software tests, not mathematical research families.

The candidate retains the inherited limit: checks are not an atomic filesystem
snapshot and do not detect a transient A-B-A modification restored between
checks. Timing observations apply to this host and frozen library under the
current workload. The profiler output is diagnostic; instrumented timings are
not the before/after benchmark.

For root installation, copy the two staged modules to their corresponding
`apoly/*_428.py` names, pin their actual installed bytes in the new configuration,
and retain every existing library and qualification dependency. The modules
resolve the repository root from either location. The staged compatibility
configuration deliberately uses the427 library and qualifications to isolate
the software comparison. Actual newly published428 data need a fresh public
smoke check; that remains explicit in `pending-questions-v1.json`.

`trajectory-readiness-v1.json` evaluates the software change's authority and
learning boundary. It does not relabel unchanged427 mathematical executions as
new428 trajectories. New428 producer composition and corresponding holdouts
belong to subsequent root integration. No training, weights, native rules,
mathematical promotion or new independent mathematical family is claimed.
