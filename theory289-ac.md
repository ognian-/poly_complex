# Theory289 — completion-reserved AC, with preprocessing paid honestly

The frozen panel has10 inherited unresolved presentations and12 fresh
signed-orbit-disjoint unimodular presentations, in four length strata.
Unimodularity is not triviality. Literal14 moves, original-source target,
path96/peak96/work8192 and full execution-plus-replay remain mandatory.

The new producer prepares complete paths from identity, four one-row and
sixteen two-row nonshortening prefixes, cyclic-overlap descent and depth4
all-helper completions. It retains one best full path per prefix, then tries
at most four that fit the remaining online budget. No discarded proposal
is a proof; every executed attempt and accepted certificate was independently
replayed. The [frozen experiment](theory289-ac.json) retains all queues.

| Online budget | Parent fresh successes | New fresh successes |
|---|---:|---:|
|64|3/12|5/12|
|256|5/12|5/12|
|512|5/12|5/12|

Both arms solve0/10 inherited cases at all budgets. New paid online calls
are164 for each fresh table, versus700/860/860 parent calls. This is NOT an
equal-total-work gain: the new queues cost36 actual primitive prefix-step
evaluations per source (792 total), plus separately recorded descent/helper
work and wall time. Preprocessing is performed once per source and reused
under three budgets. It does not supply certificates without native replay.

Independent review therefore added an explicitly POST-OUTCOME sensitivity
that charges those36 calls before allocating the online budget. New fresh
successes become2/12 at64 versus the parent's3/12, and remain5/12 at256/512.
Fresh prefix-plus-paid totals are470/596/596; inherited sources still cost
360 prefix calls without a certificate. Symbolic proposal work remains
additional even to this corrected comparison. The apparent64-call success
gain does not survive the stricter accounting.

This is useful negative guidance: complete-path reservation avoids wasted
online attempts, but exposing complete candidates remains costly and has
not opened the difficult inherited cases. A successor should gate prefix
generation before expansion and compare full preparation+execution budgets,
or seek a genuinely different native macro. This panel does not establish
an AC conjecture advance or a generic runtime speedup. Retain both original
and corrected results; do not rewrite the frozen experiment.
