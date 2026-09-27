# Theory284 — retained final-endpoint fixture failure

The first complete current-backend validation passed atlas structure and
eight CLI calls but rejected the new framed example before native execution:
`question and independently requested goal differ`. The failed attempt is
`theory284-validation-failure-1.json`.

The example originally specified `accepted_statuses:["constructed"]`.
The declared interface uses the inherited exact GoalBinding contract
`["constructed","obstructed"]`. The independently supplied goal must match
that contract exactly. The example now has those two statuses; the actual
valid-input test still requires its result to be `constructed`. No guard,
receiver formula, native implementation, atlas schema, mathematical claim
or manuscript changed. The safety check was correct to reject the mismatch.

The new endpoint test compares the supplied request's actual translated
goal to the independent example, without running a mathematical checker,
and retains the original mismatch as a negative control. Existing successful
CLI receipts are retained; the validation run reuses them and executes the
previously rejected call. No successful execution is backdated to attempt1.
