# Theory290 — the exact pre-expansion filter does not earn back its cost

The new preparation-aware AC experiment has a useful negative conclusion:
an exact length gate reduces successor materialization, but it does not
increase solved cases or reduce total charged work on the useful fresh
budgets. The ten inherited unresolved cases remain unresolved in both arms.

The design and source panel were frozen before outcomes in
`theory290-ac-design.md/json`. The exact constructor, tests, and receipt are
`apoly/theory290_ac.py`, `tests/test_theory290_ac.py`, and
`theory290-ac.json`. Baseline `f54ddfebdbcc52645b670939c9494a1799220f86`;
zero automatic promotions.

## New mechanism, not a replay of the old queue

Theory289 exposed an apparent low-budget advantage that disappeared after
prefix preparation was charged. This successor does not call its cyclic
descent, coordinate-helper exposure, or precomputed completion queue. Instead,
two identical literal14 best-first policies are compared; the second uses
an exact boundary-cancellation predicate before materializing successors
outside a common length window.

For reduced words `u,v`, the only reduction in `uv` is cancellation across
their boundary. If `k` is the largest length for which the suffix of `u`
equals the inverse of the prefix of `v`, then

    length(reduce(uv)) = length(u)+length(v)-2k.

The same equation applies to `uv^-1` by indexing `v` backwards with signs
reversed; no inverse word need be allocated merely to test its boundary.
For a nonempty reduced `u`, conjugation by a signed generator `a` has length

    length(reduce(a u a^-1))
      = length(u)+2-2*[first(u)=-a]-2*[last(u)=a].

If `u` is empty, the result is empty. The two endpoint cancellations cannot
create any further cancellation except those already described, since `u`
was reduced. Inversion preserves length. These formulas give the exact same
window rejection as full materialization; they are not probabilistic scores.

An exhaustive independent test checks all14 moves on every pair of reduced
words of length at most2: 4,046 comparisons, with no disagreement. Additional
tests retain complete cancellation, empty rows, final reserve failure, both
original-source replay phases, literal input guards, and the frozen panel.

## Full declared cost model

Both arms retain path96/peak96/cumulative-native-work8192 bounds, original
ordered target `((1,),(2,))`, and visibility peak `source_length+2` capped at96.
They use the same priority and first-insertion literal-state policy. This is
a bounded proposal/search policy, not a completeness theorem for the native
AC move graph or a resource-Pareto theorem.

The per-source budget pays source validation, abelianization, action choice,
filter comparisons, native successor construction, queue admission, final
reserve calculation, complete execution, complete replay, trace validation,
and certificate construction. Every event is reserved before it executes.
The exact weights are in the frozen design. No helper computation is quietly
left in a free preprocessing phase.

These are explicit deterministic work units, **not** CPU time or the old
Theory289 primitive-call unit. Interpreter overhead, forensic event hashing,
JSON serialization, panel generation, and independent scientific review are
disclosed outside that work model; wall time is measured separately.
Therefore the comparison is an equal-modeled-total-budget experiment, not
a claim of equal bit complexity or a universal runtime bound.

Discovering the target is insufficient. The entire original-source path must
fit a separately calculated execution-plus-replay-and-validation reserve
within the remaining same total budget. If not, it remains an unpaid target
proposal. The test suite includes a one-unit-short failure and exact-budget
success to prevent a free-certificate regression.

## Frozen outcome

Fresh sources: eight signed-orbit-disjoint unimodular presentations, two
in each length pair `(3,4),(5,6),(7,8),(9,10)`. Unimodularity is not assumed
to imply triviality. Historical exclusions include the prior source panels;
no scored problem or read-only sibling repository was altered.

| Total budget per source | Materialize fresh successes | Length-gate fresh successes | Materialize fresh work | Length-gate fresh work |
|---:|---:|---:|---:|---:|
| 2,048 | 0/8 | 0/8 | 16,299 | 16,291 |
| 8,192 | 3/8 | 3/8 | 55,432 | 56,780 |
| 32,768 | 4/8 | 4/8 | 164,650 | 165,781 |

At32,768 the gate materializes3,655 fresh successors versus4,119, but consumes
more modeled work. All successes are from the two shortest length strata.
The inherited ten sources yield0/10 under all budgets. At32,768 their
materializations drop from6,329 to5,609, yet neither arm produces a certificate.

The fourteen successful arm/budget observations underwent both receiver
replay and a separate move/reduction kernel reconstruction. Their114 path
atoms cost228 additional reviewer calls in total, explicitly outside search
scheduling. They are repeated observations from four solved source families,
not fourteen independent training examples. There are eight fresh cases,
not twenty-four independent examples merely because three budgets were used.

The JSON retains per-phase charges, event counts and digests, remaining-budget
rejections, every positive path/state trace, source strata, visibility guards,
independent audit counts, and code/source pins. Repeating this experiment
requires the frozen design, not regenerated post-outcome examples.

## Original-source verification

The original Andrews–Curtis paper, *Free groups and handlebodies*,
Proc. AMS16(1965),192–195, DOI
`10.1090/S0002-9939-1965-0173241-8`, was checked on printed pages192–193
using the [original-paper scan](https://scispace.com/pdf/free-groups-and-handlebodies-1ftppv9dqq.pdf)
after the publisher URL returned403. It lists inversion, relator interchange,
relator multiplication, and arbitrary conjugation; its conjecture assumes
full normal closure. This pilot uses the already frozen ordinary literal14
receiver. Interchange, long conjugation, cyclic reduction, stabilization, and
coordinate changes are not free native moves. The present positive paths
are composed of permitted elementary operations; their literal target and
cost are verified from the original source, without using a conjectural
triviality assumption.

## Successor and reopening conditions

This cheap gate is exact but not a successful ranking/acquisition improvement
on the frozen panel. A successor should reduce the fixed per-admitted-edge
overhead, cache boundary information under an explicitly charged update
model, or offer a different original-source native macro. It must keep
preparation plus completion in one budget and retain the current no-gain
receipt. Larger windows or budgets reopen only the bounded search outcome;
they do not turn the ten stops into evidence against the AC conjecture.

> Freeze evidence, not ontology.
