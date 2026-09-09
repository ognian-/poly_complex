# Object subdivision does not preserve strategy topology

Status: explicit counterexample at Work 2352. Date: 2026-09-09.

`P2` and its barycentric subdivision are contractible realizations of the same
object.  Nevertheless their absolute strong-Morse strategy profiles are
`(1,0)` and `(1,1,0,0)`.  With the two endpoints frozen, the profiles are two
points and `(1,1,0)` respectively.

Thus neither absolute nor relative strategy topology is a subdivision
invariant.  The strategy complex records the chosen presentation and its
available reductions, which is useful information rather than an object
homotopy invariant.

Evidence: [certificate](evidence/Strategy-subdivision-noninvariance-v1.json).
