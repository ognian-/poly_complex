The operative execution plan is `plan-v2.json`, implemented by
`validate_public_v2.py`. Plan v1 was prepared but never executed. Read-only
inspection of the actual qualified dispatcher and its core showed that the CLI
parses the caller file and the core forwards a canonical JSON serialization in
a temporary input file. The v1 proposed assertion incorrectly compared the
child's request hash with the formatted caller-file hash.

Version2 checks all three actual values: the caller's parsed parameters, the
dispatcher's `supplied_input_sha256`, and the child's `request_sha256`. The hashes
must equal canonical JSON of the actual supplied caller document. The raw caller
file remains separately pinned. This correction changes no implementation,
service, mathematics, native admission, or public input. No successful execution
or mathematical credit was inferred from either prepared plan.

The native view is deliberately limited to the five files read by the unchanged
policy wrapper's view verification, plus its manifest. The admitted415/416/417
native routes execute in the live repository and check all admission, source and
interpreter pins. Historical Source/info execution is outside the view's scope.
The view is removed before final sealing; live campaign instructions control
throughout. The root reviewed and approved this minimal native-only preparation.

This public wiring review receives zero substantive research and zero protected
paper-to-execution effort credit. It makes no successor coverage assertion.
