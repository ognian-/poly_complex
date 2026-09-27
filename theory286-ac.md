# Theory286 — larger paid terminal comparison

The prospectively frozen panel has 64 distinct, signed-unimodular rank-two
presentations: sixteen each at length pairs (5,6),(7,8),(9,10),(11,12).
Inherited panel orbits were excluded before execution. These are not assumed
trivial groups and are not named hard challenge solutions. Every successful
native move sequence and chosen intermediate attempt was independently traced.

Each source/arm has the SAME cap of 1024 atomic execution/replay calls,
path length96, peak length96 and work8192. The three arms are direct,
overlap-first, and direct followed by overlap with the REMAINING shared
budget. There is no free verified prefix. Symbolic candidate enumeration
is separately reported; these paid calls are not a complete CPU cost model.

| arm | certificates /64 | total paid calls |
|---|---:|---:|
| direct |18|770|
| overlap-first |29|2046|
| direct then overlap |29|1920|

All eighteen direct successes survive in this sample and eleven further
presentations acquire complete certificates. Fallback preserves the easy
direct route and avoids126 calls relative to overlap-first. Its preservation
of direct success is a feature of the staged algorithm, not an independent
discovery. The cap is common but is not exhausted in this experiment: these
are equal-budget-cap results, not equal realized work. Extra success costs
more total checker work. No average-case or wall-clock speedup is claimed.

The exact receipt preserves 186 independently traced attempts,2368 additional
review steps, every source, all successful certificates, symbolic costs,
bounded failures and timings. Failed bounded runs are not AC counterexamples
or nontriviality certificates. The positive result is an expanded domain of
native realization for a supplied terminal heuristic, not proof of the
Andrews–Curtis conjecture. Long-source hit rates remain low. A successor
should explain failed terminal acquisition and compare different admissible
non-length-decreasing acquisition mechanisms under a genuinely binding budget.
