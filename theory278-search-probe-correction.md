# Retained status-envelope defect and no-replay continuation

Attempt001 completed the parent-arm integer root input and the fractional
hostile before its assertion stopped. The integer case constructed. The
fractional checker event was correctly `rejected` for literal-integer weights,
but the outer execution packet was `no-certificate`: the unchanged goal accepts
only `constructed` and `obstructed`. The frozen expectation incorrectly required
outer `rejected`. This is an experiment-harness defect, not a mathematical
guard failure. See `theory261_search.py` lines436-484 for the existing contract.

Unlike Theory277's pre-execution correction, this correction follows two actual
outcomes and explicitly pins them. Original code, inputs, freeze, failed attempt
and event digests are unchanged. A supplemental frozen continuation changes only
the hostile assertion to require outer `no-certificate`, no certificate, and an
inner `rejected` event whose reason is the integer-weight guard. It validates
the two retained outcomes without executing them again and runs only the five
remaining eligible native cases. The two arms still spend at most two calls
per calibration family. No question, ranking, source, weight, matrix, expected
rank, detector, independent goal, exposure gate or budget changes.

Both attempt files must be read together. The correction is not counted as a
new mathematical family, discovery, successful prospective test, or evidence
of an improved ranking policy. The exact harness failure remains visible.
`automatic_promotions=0`.
