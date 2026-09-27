# Theory287 path receiver: pre-outcome design freeze

This design is written after exact source reading, but before implementation
or any new path-receiver experiment. It is an authored construction panel,
not a blind discovery, temporal holdout, or learned ranking experiment.
Baseline `4a719a077e991d952d7a7a534bce4a0eb481b29b`;
`automatic_promotions = 0`.

Receiver: a finite rational quiver, nonnegative integral arrow weights,
acyclic weight-zero subquiver, and a finite monomial path ideal. Paths retain
their start/end vertices, including distinct empty paths/idempotents.
Paths are listed in traversal order; algebra multiplication p*q means first
q, then p, and is zero when endpoints disagree. Degree truncation is by
weight, not arrow count. Surviving paths are those containing no forbidden
contiguous monomial. Build actual sparse regular operators and projective
summands, not ranks. The pure service will require literal bounded inputs.

Source instance: E and Phi; n:E→E of weight1, c:E→Phi of weight0,
v:Phi→E of weight1, as in the proof of Markarian's
`thm:general-defect-transport`. Source TeX SHA-256
`de1beb8da27ab73388ebb2d2e23037dd6b463320841c321339bfe0cd8d6120db`.
The Q monomial-quotient family is an explicitly constructed receiver, not a
claim that the source Hodge gluing representation satisfies a new relation.

Questions Q1–Q10 and five competing recipes are literal in the JSON freeze.
Q9 is deliberately malformed and must be rejected before mathematical use.
All recipes pay one checker invocation per question; rejected calls count.
Report basis states, multiplication attempts and composition products
separately; equal calls are not equal cost. No backend/default changes.

Predeclared feedback: Q3 from the single-E projective arm gains the missing
Phi projective; Q8 from wrong-variance restores opposite composition;
Q10 from cutoff-zero increases to the independently supplied degree bound.
Each costs one extra checker call, preserving the old result. Reopening an
erased-presentation input requires restoring vertices, not raising a cutoff.

Success is a native nonzero path/operator witness, a bound-and-coverage
justified zero, or an exact semantic/input rejection of a supplied bad
producer. Do not count malformed-job rejection as a solved mathematical
identity. Every completed claim requires the written all-degree proof.
