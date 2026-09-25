# Theory273: frozen paid endpoint-alignment test

Baseline: `9818c18f346d2bcf818899c29c0610f5afb654ae` (Theory272 closure).
This is a new bounded attack on the paid boundary-alignment theorem of
`theory272-ac.md`, Section 7, not a replay of its macro experiment. The main
agent adjudicates; this packet has no atlas or native-interface authority.

## Prospective design

Select 12 freely reduced ordered rank-two presentations of total length 8 and
unimodular exponent-sum matrix. Exclude every signed source orbit appearing in
the Theory265–272 AC freezes and the inherited calibration orbit. Sort the
remaining literal presentations by SHA256 of the fixed salt
`theory273-paid-endpoint-alignment-prospective-v1:` plus compact JSON; retain the
first representative of each signed orbit. The source pool is selected without
native moves, feasibility checks, or evaluation outcomes. Freeze this design,
the selected data, source dependencies, code and tests before any new native
experiment. The attack is conditioned on the prior theorem, not blind to it.

The literal target is always `((1,), (2,))`. All arms have native resource caps
`A=7`, `B=10`, `W=58` and an author-native-call ceiling of 8192 per case. This is
equal maximum allowance, not equal consumed work after early termination.

Three deterministic arms:

1. `C2-single`: unchanged Theory272 C2 search, with seven calls reserved for
   its final native replay.
2. `C2-unsigned-eight`: eight separate 1024-call workers, alternating identity
   and unsigned simultaneous row/generator swap four times. These repetitions
   are deliberately disclosed identical controls, not independent evidence.
3. `C2-paid-alignment-eight`: one 1024-call worker for each of the eight signed
   actions, in the inherited fixed group order. Workers search `F_g(S)` to the
   same literal positive target. Only the unsigned target-fixed C2 can merge
   states within each search. Workers share neither transitions nor labels.

For a worker with `q` negative output rows, reserve exactly `2q` path atoms and
`q*(Lsource+2)` path work, leaving interior caps
`(7-2q, 10, 58-q*(Lsource+2))`. A found interior path is transported back with
`g^-1`, not `g`, using the explicit prefix and suffix inversion blocks around
the `B_(g^-1)` move permutation. Its native endpoint is the original literal
target, its peak is unchanged, and its atoms/work include the boundary costs.
No inversion cancellation, signed quotient, uncharged edge, retuning, changed
target, target-orbit acceptance or native-interface binding is permitted.

An interior search certificate of length `a` costs `a` replay calls; its
lift costs `a+2q` calls. A worker reserves `2*Ainterior+2q` computational calls
before searching, so even both replays fit its 1024 allowance. The single arm
needs only one replay. All eight workers run even after another succeeds;
unused quota is not transferred. Every alternate literal certificate is kept.

Four separately reported inherited controls are calibration, wrong ordered
source, negative generator source and nonunimodular source. Their results do
not count in the fresh-panel discovery rate. Wrong requested targets are guard
tests, not alternate successful queries.

## Measurement and verification

Each case/arm has two plain timing repetitions and one separate tracemalloc
repetition, with deterministic rotated arm order. Every invocation and native
call is charged, including measurement repetitions. Core results must agree
exactly across repetitions. Report native attempts, both replay categories,
unused reserves, transformations/letters, canonicalizations, wall time and
peak traced Python memory. Timing excludes process startup/imports; build
time includes pin checking and selection reconstruction. Memory is Python
tracemalloc, not process RSS. No cache or offline transition graph is built.

The inherited independently implemented Theory270 kernel reconstructs all
interior and lifted positive certificates, preserving full paths and states.
These independent audit calls are outside online quotas but fully reported.
Cheap tests additionally exercise the all-eight-action inverse law, exact
boundary formulas (including non-involutive actions), literal target guards,
small exhausted queues against the unmerged independent oracle, and exact
call ceilings with an instrumented author move function. Unit-test calls are
recorded separately. There is no expensive full-cap oracle or unreported
pilot search. A quota stop never means infeasible.

The primary observable is fresh-case success at these equal ceilings versus
`C2-single`; unsigned-eight is a split-budget/restart control. Report all
pairwise wins/losses, statuses and path-cost differences without statistical
or general-performance claims. Negative results remain valid only for this
panel, policy, resource box and allocation. The signed theorem is not at stake
in a negative scheduling result. Future adaptivity, allocations, caps, panel
changes or stronger transport require a newly frozen experiment.

`automatic_promotions = 0`. No learned policy, training, source-driven native
adapter, atlas write or standing benchmark conclusion is authorized here.
