# Theory277 — integer-sign implementation clarification

Independent review observed that Python `(-1)**j` returns a floating value
for negative j in the finite binomial test. The frozen tiny range remains
exactly representable (even the sum of absolute summands is below2^53),
so no numeric result or mathematical claim changes. The revised test uses
literal integer parity signs, making the exact-arithmetic implementation
explicit without that bound.

The original source and receipts are preserved as
`theory277-spectral-initial-code.txt`, `theory277-spectral-initial.json` and
`theory277-native-initial.json`. Their pins naming the old spectral code
resolve to the byte-identical initial-code snapshot, not the revised code.
New spectral and supplied-native receipts use the corrected code digest.
No search freeze/question/ranking/input or analytic proof was changed.
The native constructor never used the test's floating sign expression.
