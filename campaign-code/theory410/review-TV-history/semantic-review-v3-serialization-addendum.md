# Preserve prior residuals and expose an explicit current operand

This is a serialization refinement of the same 18 proposed TV corrections.
The mathematical scope, proofs, candidate dispositions and count of 38
prospective current IDs are unchanged. The v1 and v2 evidence remains frozen.

For the six Theory407 replacements, the prior `retained_residual` is now
preserved literally. The corrected operative residual is a newly added
`current_remaining_operand` field. The read-only backend gives that explicit
nonempty string precedence over legacy `retained_residual`, while preserving
the immutable record's `remaining_operand` as `historical_remaining_operand`.
The 12 newly qualified IDs keep their ordinary `retained_residual` fields.
All 18 proposals also supply `current_next_exact_test`.

Every prior mathematical, provenance and policy field in the six rows is
preserved except the permitted append-only `current_statement`,
`current_guards` and `evidence` extensions. New explicit fields
`current_qualification_precedence` and `current_qualification_revision_reason`
state the TV amendment without replacing older Fox-H or quantifier metadata.
The complete previous qualification and its canonical digest are retained
as the immediate predecessor. The prior object contains its own earlier
predecessor, so no chain history is discarded.

The existing cumulative serializer has a second-generation linkage conflict:
its first checks require `previous_qualification` to equal the complete prior
row, while its final unchanged-field loop requires that same field to equal
the prior row's older predecessor. The same conflict applies to the prior
digest. This is incompatible for an already versioned record. A root-owned
serialization amendment must recognize these two immediate-predecessor links
as version metadata while preserving all mathematical fields. This review
does not alter that serializer or bypass it. Its validation checks that all
other prior fields are exact, and separately documents root admission flags
as the sole remaining authorization step.

The proposal's current top-level admission flags remain advisory (`false`
and `null`). Historical root flags nested inside the exact previous object
retain their historical meaning. Root must separately adjudicate the new
proposal before writing an admitted current manifest.
