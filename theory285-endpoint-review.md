# Theory285 — independent review of live-goal repair

Advisory verdict: accept this packaging-only repair. No existing publication
or review pin was edited. `automatic_promotions=0`.

The native interface translator constructs GoalBinding with accepted statuses
`constructed, obstructed`. The live boundary requires EXACT equality with
the independently supplied goal; it does not merely test that the result
would satisfy a narrower requested status. The first Gamma example supplied
only `constructed`, so the recorded rejection was correct. Its alternatives,
object address, output type and label were already identical.

I verified that accepted_statuses is the only changed field. The preserved
`t285-gamma-goal-direct-v1.json` is byte-identical to the original example
at commit `9fe0ac4f5`. The frozen native probe's complete plan and execution
still carry that original narrower goal and their constructed direct-engine
result; they are not relabeled as earlier successful live translation.
`theory285-validation-failure-1.json` retains the exact rejected-boundary
message. The translator, equality guard, Gamma rule, normalization receiver
and current backend are byte-identical to that historical revision.

I ran `test_theory285_live_goal.py` in the configured audit environment.
Its test passes exact equality between the new supplied live goal and the
unchanged translation, inequality from the preserved historical goal, and
an ACTUAL constructed result with one checker call. The final validator
also explicitly demands constructed for each native example; accepting the
canonical goal's two statuses cannot let an obstructed result silently count
as this campaign's successful example.

All eight cached command receipts have return code zero and none reads the
changed Gamma goal path. Reusing those already successful commands is scoped
to unchanged dependencies; the failed ninth command is the one that must be
rerun. This review does not claim that the rerun or final validator has already
finished. Main retains that responsibility.

No mathematical result, contour authority, source-record binding, checker
budget, admission rule or atlas/grammar executable status changed. The new
test closes a packaging gap between the direct engine and documented live
translator without weakening either boundary.
