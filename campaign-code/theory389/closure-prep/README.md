# Theory389 root closure helper

This is an engineering serializer and validation gate. It imports without
executing closure and defaults to read-only planning. It never publishes the
mathematics, activates aliases, appends the commitment ledger, commits, pushes,
changes a goal or opens Theory390. Root must supply actual decisions and
observations; this helper never fabricates missing receipts.

```sh
python3 campaign-code/theory389/closure-prep/selfcheck_v1.py
python3 campaign-code/theory389/closure-prep/finish_campaign_v1.py missing
python3 campaign-code/theory389/closure-prep/finish_campaign_v1.py validate
python3 campaign-code/theory389/closure-prep/finish_campaign_v1.py validate --apply
```

`validate` requires publication, activation, public-runtime/manual validation and
official continuity checks to be complete. Without `--apply`, its documentary
outputs remain in memory and are listed as previews. With `--apply`, root
freezes the immutable validation and artifact-size receipts. Existing immutable
files must match exactly; use a reviewed versioned repair for changed evidence.
The helper has not executed a real closure stage during preparation.

Then, after root writes the synthesis and successor instructions:

```sh
python3 campaign-code/theory389/closure-prep/finish_campaign_v1.py prepare-closure
python3 campaign-code/theory389/closure-prep/finish_campaign_v1.py prepare-closure --apply
```

This stages the closure receipt, the next frontier manifest obtained from the
opening capture, and the mutable frontier pointer. It requires coherent phase
commits and leaves the tool goal active. Root commits and ordinarily pushes the
synthesis/closure phase. On a genuinely clean tree:

```sh
python3 campaign-code/theory389/closure-prep/finish_campaign_v1.py observe-clean --apply
```

This writes the actual-clean observation and updates its pointer. Root commits
and ordinarily pushes that documentary observation, then runs:

```sh
python3 campaign-code/theory389/closure-prep/finish_campaign_v1.py verify-final
```

The last command is read-only and checks committed observation bytes, actual
clean status, baseline/synthesis ancestry, upstream equality and live
`git ls-remote` equality. Save stdout outside the repository if desired. Only
root may subsequently complete the active tool goal. Every stage retains
`goal_complete=false`; Theory390 remains unopened.

## Inputs and count routing

All seven mathematical roles resolve through the exact root-adjudicated
`campaign-code/theory389/root/input-versions-v1.json`, supporting positive later
versions. Missing-role v1 paths are guidance only, not forced version choices.
The publication contract supplies record, service, work, coordinate and native
counts and exact additional admission pins. The opening capture supplies the
baseline commit, ledger prefix including its accepted discussion suffix,
completed94 prefix,155 inherited services, first work42044 and67 mandatory tests.

Current expected publication is74 written results, ten services (total165),
three native rules and one interface,13 works42044–42056, and44 coordinates
subject to root correction. Those provisional numbers are not frozen as
validation constants. The checks compare actual arrays, root contract and
publication consistently. Cumulative written totals are derived from the pinned
predecessor report. Source427/439 remains the inherited runtime revision;
current entrypoint430/440 is a separately checked component union. The admitted
native router schema supports exactly the reviewed three-rule/one-interface
component, including its actual dependency and review pins.

The final public review is required at
`campaign-code/theory389/root/public-validation/review-v1.json`; its documentary
schema is in `public-review-contract-v1.json`. It must reflect actual
postactivation calls through the current configuration, not the prior prototype
configuration. Each new service needs a successful public call, the literal
manual commands need their actual exit results, and native calls cover positive,
changed, budget-partial and hostile cases. Root supplies command/input/output
pins. Alias bytes must equal the published immutable snapshots. The helper also
loads the actual public qualified service registry and verifies pinned runtime
and dependency receipts. It does not rerun historical proofs.

Other required root inputs are the complete coverage/adjudication, exact local
completion decision and independent local-binding review, current residual and
lifecycle roles, official closure/successor checks, full frozen successor,
continuity conservation, source effort reconciliation, halo and trajectory
receipts, and publication/work/coordinate artifacts. `missing` lists absent
inputs; presence alone does not imply validity.

The exact partition predicate preserves the completed94 evidence prefix and
all2290 pending binding pairs. It permits no new whole-binding closure under
this reviewed campaign shape. Every inherited59 test and eight accepted
supplementary identities must survive, and the successor must consume exactly
all current selected IDs. The scope remains the full63-parent/556-facet/
5307-context/46-source universe pinned by the baseline, not merely68 tests.

Ledger checks verify its exact opening byte prefix and closing event arithmetic;
references to earlier ledger prefixes are checked as prefixes, not incorrectly
against the whole later ledger. Final size checks include every newly reachable
Git blob since baseline, even if subsequently deleted, and current changed or
untracked files. The maximum is decimal100MB per artifact.

## Engineering validation

`selfcheck_v1.py` runs46 bounded checks using synthetic fixtures, temporary
role-map files, and the actual frozen trajectory schema. It exercises exact
partition conservation, public-call coverage, alternate root count values,
Source/union confusion, work-range gaps, boolean counts, wrong router,
version-role/digest errors, and default no-write behavior. It reproduces the
old `dict(**state, **result)` duplicate-key exception, then verifies safe shared
predicate merging and rejects conflicting fields or metadata shadows.

The report and seal concern engineering only. A full real `validate` cannot
pass until root supplies the remaining inputs and completes publication and
activation. This preparation does not certify campaign closure or remote push.
