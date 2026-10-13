# Final documentary gate for the four-campaign goal

This helper is prepared for root review while Theory395 is in progress. Its
presence does not claim that Theory398 has run, that Theory399 is ready, or
that the enclosing goal is complete. It owns no mathematical promotion.

The per-campaign `finish_campaign_v5.py verify-final` deliberately leaves the
four-campaign goal active, including after Theory398. This separate gate
consumes all four executed scopes, validated closures, actual clean receipts,
and the captured predecessor final verifications. It checks the exact baseline
chain beginning at `85c642d686c19d411b3c3d464a3ed0ca7cc70ce0`. It invokes only
the current Theory398 final verifier, and then independently observes clean
HEAD/upstream/live-remote equality. Historical mathematical work is not replayed.

All four paper-to-execution fractions must meet the existing one-quarter
requirement. Validation and closure pins, current successor inputs, committed
artifact bytes, actual attempts and pending-parent coverage are checked. The
complete Theory399 scope must be frozen but unopened, with no actual Theory399
opening/execution/publication artifacts. Pending discussion supplements or a
requested successor refresh block readiness. Current search aliases must match
the frozen Theory398 versions.

The script never calls the goal tool, commits, pushes, fetches, opens Theory399,
changes a historical scope, or rewrites an old receipt. Network use is limited
to read-only `git ls-remote`, including the current closure verifier's own call.
Root must check the actual live goal separately: a local tool-result file only
records a historical observation. The helper checks the pinned goal thread,
objective and active status, without claiming to contact a live goal API.

Preparation has two stages so the final documentary commit is itself checked.
All commands are read-only unless root explicitly supplies both apply flags.
Run from the repository root **after Theory398's actual clean closure and
documentary commit/push**, with this reviewed helper already committed:

```sh
python3 -B campaign-code/theory395-398/engineering/final-goal/finish_four_campaign_goal_v1.py missing
python3 -B campaign-code/theory395-398/engineering/final-goal/finish_four_campaign_goal_v1.py prepare
python3 -B campaign-code/theory395-398/engineering/final-goal/finish_four_campaign_goal_v1.py prepare --apply --root-adjudicated
```

The apply step adds `pre-goal-ready-pointer-v1.json` and `goal-ready-v1.json`
under this directory and updates only `research-frontier-current.json`. It
preserves the pointer's current campaign and all evidence references, marks
the four-campaign scope achieved, and keeps `goal_complete=false`,
`enclosing_goal_still_active=true`, and tool-completion eligibility false.
Root then commits exactly those three documentary changes and regularly pushes
the branch, using the ordinary repository workflow. The helper does neither.

```sh
python3 -B campaign-code/theory395-398/engineering/final-goal/finish_four_campaign_goal_v1.py verify-final
```

This final read-only command rechecks all four campaigns, the complete unopened
successor, current verifier and live remote; confirms that the goal-ready
receipt and pointer are committed; and rejects any intervening changes beyond
the three documentary files. Only a successful result reports
`eligible_for_tool_goal_completion=true`. It still reports
`goal_complete=false` and makes zero goal mutations. Root checks the live goal
and performs the separate goal-tool completion call only then. The repository
receipt documents readiness, not a goal API action that had not yet occurred.
Do not redirect final verification output to an untracked repository file
before invoking it; that would correctly fail the clean-tree gate.

Existing goal-ready outputs cannot be overwritten. If an I/O failure leaves
partial outputs, inspect them and recover deliberately; the helper fails closed
and never completes the goal. A changed mathematical/publication dependency
after preparation requires a reviewed additive successor version of this gate
and its receipt, rather than rewriting the frozen first receipt.

Bounded tests use synthetic states and temporary files only:

```sh
python3 -B campaign-code/theory395-398/engineering/final-goal/test_finish_four_campaign_goal_v1.py
```

They exercise missing/reordered campaigns, broken baseline chains, incomplete
and opened successors, wrong remote/upstream, dirty or uncommitted states,
premature goal completion, dropped discussion leads, the paper floor, failed
documentary push conditions, strict preview behavior, immutable outputs, and
the three-file apply boundary. Synthetic fixtures are engineering controls,
not evidence that the five actual campaigns have completed.
