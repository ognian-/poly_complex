# Theory 167 prospective search contract

Claim 167.6.  The search experiment freezes its states, actions, outcome
colours, budgets, and holdout episodes before controller extraction.

A state contains no phase/round index or ordered replay.  It records the
visible frontier,
observer state, residual queue, relaxation vector, guard debt, remaining
budget, and checker-visible status needed for a Markov test.  Primitive actions
must be executable counterfactually on cloned snapshots.

The frozen outcome colours are

\[
\{\text{externally reconstructed},\ \text{guarded useful},\
  \text{open},\ \text{rejected}\}.
\]

The counterfactual benchmark compares a zero-observer baseline, a fixed typed
positive-control schedule, a training-minimal word, and per-episode oracle
frontiers under one explicit batched-observer cost algebra.  The existing
spectral/adaptive engine remains a separately costed reference and is not
silently renamed as the fixed schedule.  Candidate visibility, checker colour,
cost, guard debt, and transition-route diversity are reported.  A controller
can be promoted only after a portable prospective policy improves yield or
action economy without deleting a unique route.

> **Freeze evidence, not ontology.**
