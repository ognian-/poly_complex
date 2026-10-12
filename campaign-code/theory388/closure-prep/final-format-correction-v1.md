# Final readiness report correction

The first actual `finish_campaign_v1.py verify-final` invocation reached the
final `print` after checking the clean tree, committed closure receipt,
upstream/actual remote equality, ancestry and artifact bounds. Python then
raised `TypeError: dict() got multiple values for keyword argument
'automatic_promotions'`: the shared zero occurred in both state dictionaries.
That invocation produced no final PASS receipt and did not complete the goal.

All v1 evidence and code remain frozen. The additive v2 helper changes only
report assembly, requires shared values to agree, rejects metadata that
shadows a state predicate and pins its own implementation in the final output.
The regression reproduces the original exception and tests the corrected
serialization and hostile conflicts. Its fixtures do not certify actual
repository state.

After committing and pushing this correction, run
`python3 campaign-code/theory388/closure-prep/finish_campaign_v2.py verify-final`.
Only an actual PASS authorizes the root to complete the active goal. The
existing validation, synthesis, actual-clean observation and unopened successor
remain unchanged.
