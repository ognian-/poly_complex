# Theory285 — live goal reconciliation

The first current-CLI validation correctly rejected the Gamma example:
its independently supplied goal accepted only constructed, while the native
interface translator's canonical goal accepts constructed and obstructed.
The alternatives, bound object, output sort and label already agreed. Direct
engine probes had passed because they planned against that same narrower
goal rather than passing through the live translator.

The original direct-engine goal is preserved as
search-examples/t285-gamma-goal-direct-v1.json. The documented live goal file
now agrees exactly with the existing translator, including accepted statuses.
No translator, guard, receiver, source binding or authority boundary changed.
The successful live check still requires the actual result to be constructed;
an obstructed result cannot silently pass this campaign's test.

The original probe receipt retains its complete plan and original goal, and
the original writer/example revision is preserved in commit9fe0ac4f5. Replaying
that historical direct probe uses that revision or its captured plan; it is
not retroactively relabeled as successful live translation. The first CLI
failure remains in theory285-validation-failure-1.json. Current recipe checking
continues with the repaired live example, preserving the earlier eight valid
command receipts. No mathematical result depends on this packaging correction.
