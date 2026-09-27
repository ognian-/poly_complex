# Frozen Theory290 AC experiment — charge the filter before expansion

Freeze this design and its case JSON before outcomes. Baseline
`f54ddfebdbcc52645b670939c9494a1799220f86`. Reuse the ten inherited unresolved
sources in Theory289; add eight fresh signed-orbit-disjoint unimodular sources,
two at each relator-length pair `(3,4),(5,6),(7,8),(9,10)`. These are not
assumed trivial. Fresh data generation is panel acquisition, disclosed once,
not per-source search preprocessing.

Hypothesis: an exact boundary-cancellation length predicate can reject
out-of-window row-prefix successors more cheaply than materializing them.
Compare `materialize` and `length-gate` best-first searches under identical
total deterministic modeled-work budgets `2048,8192,32768`, including all
preparation and full final execution plus replay. This is a NEW cost unit,
not comparable numerically to Theory289's primitive-call quotas.

Both arms use literal14 ordinary rank-two moves and original-source target
`((1,),(2,))`, native caps path96/peak96/work8192. Their same additional
visibility window is total relator length at most `source_length+2` (capped
at96). Queue priority is `(current_length,path_length,path)`; a literal state
is kept at first insertion. This heuristic policy is not a complete bounded
AC search or a Pareto-optimal path theorem.

Every charged event is paid BEFORE its work. Source validation costs
`1+source_length`; an action selection or queue pop costs1. A native move
materialization costs `1+source_length+changed_raw_word_length+inverse_letters`:
the initial term accounts for receiver validation and the latter terms for
word construction/reduction. Queue admission costs `1+state_length+path_length`.
Abelianization is charged `1+2*source_length`; completion-reserve calculation
costs `1+path_length`. Each final trace comparison costs one plus the sum of
its state lengths, and certificate construction adds that amount plus path
length. These charges are included in the final reserve.
The filter costs1 for its dispatch plus one for each inspected boundary
comparison. Integer arithmetic, memory allocator details, and Python interpreter
overhead are not CPU-time estimates. Wall time is separately observed.
Forensic event hashing/JSON serialization and independent audit are reporting
overhead, not hidden search primitives; their wall time is not interpreted
as equal to this modeled operation count.

The filter computes the exact post-move length without constructing the
successor: multiplication cancels the maximal inverse suffix/prefix;
conjugation inspects endpoints; inversion preserves length. It rejects ONLY
successors outside the same visibility window as the materializing arm.
These rejection rules are exact and independently tested against literal
execution, not learned labels. Each allowed successor still needs literal
execution. Native cap violations are rejected after their paid execution.

Discovering the target is only a proposal. Before accepting a certificate,
reserve twice the known sum of materialization charges along its entire path,
then execute and replay from the original source, both under the same total
budget. Independent post-experiment reconstruction is disclosed separately and
does not affect within-run scheduling. A target that lacks completion reserve
remains a bounded stop, not a free certificate.

Retain all positive paths, modeled costs by phase, event-stream digests,
visibility/budget stops, fresh/inherited summaries, and source/code pins.
No uncharged helper, cyclic-descent, coordinate search, or pretrained queue is
called. A tie, slowdown, or no inherited success is a valid outcome. There is
no global conjecture claim, no generic runtime claim, no scored-instance or
sibling mutation, and `automatic_promotions=0`.
