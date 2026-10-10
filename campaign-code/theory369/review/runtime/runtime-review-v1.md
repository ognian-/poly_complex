# Theory369 runtime review

The maintained wrapper delegates configuration/data pairing, native argument
validation, planning and execution to the frozen Theory368 operator. Its Source
owner remains enclosed by that operator's `finally: live.close()`. Written
reviewed records are a separate result arm and do not feed native requests.

Two actual defects found during review were corrected by root. The first seal
used only bytecode instructions and missed changed constants or defaults. The
replacement initially used `marshal.dumps(code)`, but this runtime changes
interned-string marshal markers after first execution: an unmodified query then
rejected itself. Retaining each immutable code object and its identity avoids
that false rejection and still detects replacement, including code with the
same instructions and different constants.

`hostile-receipt-v2.json` is the qualified contained-fixture evidence. An unchanged
owner repeatedly queries successfully. Nine code/default/row/evidence/manifest/
policy/callable mutations reject permanently even after restoration. Six invalid
inputs reject without poisoning the unchanged owner. Returned records are
detached; empty results remain bounded; a closed owner rejects access.

The callable replacement case deliberately verifies at an independently retained
publication boundary, matching the maintained wrapper. Replacing a method that
contains its own verifier can bypass that method's internal check; therefore
standalone publication also needs an outer `owner.verify()` before output.

`hostile-receipt-v1.json` is an exploratory pre-fix receipt, not accepted runtime
validation. Its mutation cases lacked an unchanged baseline, and the marshal
false rejection confounded several outcomes. It is retained to show the actual
failure and repair rather than rewritten into retrospective success.

`wrapper-validation-receipt-v1.json` records seven actual wrapper subprocess
rejections before any backend or Source construction: invalid display limit,
competing stdin, missing execution reviewer, execution-only arguments supplied
to planning, non-list native given, empty interface output sort, and missing
grammar selector. No native checker ran.

Installed written-library recipes remain to be checked once the root-generated
manifest, admissions and maintained configuration are frozen. The ordinary
`--receiver-scope` selector applies to the frozen Source arm; the reviewed written
arm retains its own explicit parent addresses and guards.
