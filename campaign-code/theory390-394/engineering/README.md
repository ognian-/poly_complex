# Reusable transitions for Theory391–394

`transition_v1.py` stages reviewable files under this engineering directory.
It never installs authority files, opens a campaign, activates search aliases,
commits, pushes, or changes the goal. No real predecessor capture or opening
preview has been run during preparation.

The helper renders the twelve pinned Theory390 publication/closure modules in
one simultaneous token pass. Campaign names and campaign-number tokens change;
historical runtime names such as `current_atlas_search_389.py` remain literal.
Historical JSON never undergoes substitution. A changed engine source fails
closed and requires a reviewed new source-manifest version.

After root finishes Theory390, including documentary commit/push and successful
`finish_campaign_v3.py verify-final`, and while the tree is actually clean:

```bash
python campaign-code/theory390-394/engineering/transition_v1.py plan --campaign 391
python campaign-code/theory390-394/engineering/transition_v1.py capture --campaign 391
```

Capture independently invokes the predecessor's actual final verifier. Before
its first write it requires clean HEAD/upstream/live-remote equality, the closed
predecessor, the complete unopened successor, unchanged frozen search aliases,
and no pending discussion supplements. It derives counts, the next work number,
service prefix, and frontier version from that actual predecessor. Its writes
then make the tree dirty; they do not retroactively claim a clean observation.

Root next runs fresh blind lanes and supplies the normal opening request at
`campaign-code/theory391/root/opening-request-v1.json`. The request must contain
exact pins for `goal`, `blind_seal`, `blind_adjudication`, `mathematical_scope`,
and `baseline_observation`; the same active goal thread/objective; complete
`assignments` and `routing`; `root_adjudicated=true`, `automatic_promotions=0`,
`requested_campaign_count=5`, and `authorized_campaigns=[390,391,392,393,394]`.
The observation must name the captured commit and its actual clean observation.
Do not commit between capture and preview: HEAD must still be that baseline.

```bash
python campaign-code/theory390-394/engineering/transition_v1.py preview --campaign 391 --request campaign-code/theory391/root/opening-request-v1.json
```

Review `captures/theory391/activation-preview-manifest-v1.json`. It lists exact
preview bytes and destination pins for the engine, predecessor capture, scope,
baseline, frontier manifest, and current pointer. Root installs those exact
bytes, verifies the official scope and compact-question conservation, then
commits the opening. Installation is deliberately absent from this helper.
The resulting engine retains ordinary publication plan/apply, separate alias
activation, actual public/manual checks, and ordinary closure/remote gates.

Repeat with campaigns 392, 393, and 394 using their actual clean predecessors.
The opening keeps the original compact question references and the complete
existing addendum prefix. Publication appends a new pinned addendum; it does not
copy or rewrite the large historical scope. The opening `complete_inputs`
advances to the captured current predecessor's portfolio and role map. Its old
value remains pinned by `/complete_inputs` under
`historical_predecessor_complete_inputs`. The original question anchor and
complete current seven-role map remain separate and unchanged.
No synthetic count is promoted into a baseline or publication contract.

The reused engine supports zero new native components and zero new whole-binding
closures, matching its reviewed authority boundary. Either kind of actual new
admission requires a separately reviewed engine extension. Per-campaign closure
continues to report the enclosing goal active, including Theory394. Root closes
the goal only after checking all five actual closures, the complete unopened
Theory395 successor, and final clean HEAD/upstream/live-remote equality.

`selfcheck_transition_v1.py` passed 44 bounded checks (current receipt
`selfcheck-transition-v2.json`): all four engine renders,
non-cascading substitutions, historical runtime preservation, changed counts,
compact question/addendum preservation, phase/state rejection, campaign bounds,
and premature goal-completion rejection. The inherited68/current69 regression
rejects a stale opening portfolio or role map. It creates synthetic evidence
only; the original 40-check receipt remains historical.

`validate_commitments_v3.py` and its separate notes/selfchecks address repeated
official document-pin validation. They do not validate JSON pointers or change
the official commitment predicates. Running v2 processes must finish normally;
use v3 only for future invocations after its review.
