# Native policy dependency: inherited failure and source role

The direct `apoly/current_atlas_search_417.py --config ... info` route fails
closed under both the Theory436 and Theory437 v1 configurations with
`changed dependency AGENTS.md`. The reproduced calls and actual/expected policy
hashes are frozen in `native-routing-failure-v1.json`. The documented combined435
info route is separate and passes.

The three live native admissions for Theory415, Theory416, and Theory417 each
pin `AGENTS.md` at 9,727 bytes and SHA-256
`51fb37250a090e111bb82ccf6dc30a6972d529f9b81f520ff389262b4be13206`.
The current file has 9,947 bytes and SHA-256
`228ba4ebf950e0313b9245cb9fb5c71e8fde14e175a757328d71891cc1f8dda2`.
The Theory437 v1 native configuration/admission references are unchanged from
Theory436. This is an inherited failure, not a new source-rule mutation.

This reference has an active authority role. The admitted415 router explicitly
requires the current policy, the historical policy snapshot, and its policy
wrapper among the dependency pins. All three `policy_bound_search_415.py`,
`policy_bound_search_416.py`, and `policy_bound_search_417.py` compare the live
policy hash to a literal `CURRENT_POLICY`, compare the configuration's
`current_policy` to that live pin, and require validation of the native component
admissions against the actual current-policy repository. Their separate
historical filesystem view is for the older Source/Euler path; the415–417 native
components execute against the live-policy repository.

Consequently the repaired421 root-marker relocation is not an adequate remedy
here. Substituting archived text or dropping the current-policy dependency would
relax an intended authority check. A safe repair needs a separately reviewed,
versioned policy migration: retain old admissions and snapshots; bind the current
policy and applicable policy-wrapper implementation in new admissions and
configuration; test the affected live-policy and historical-view routes and the
original rejection guards. This review does not perform that migration.

The bounded disposition is: 436 native rules and443 interfaces remain declared;
the direct retained native router currently rejects execution before dispatch.
Written retrieval, the separately callable services, and documented combined435
info must be reported independently. The failure is not a mathematical
obstruction, a no-path theorem, or permission to weaken a verifier. No native
execution, policy substitution, admission mutation, or alias activation was
performed in this audit.
