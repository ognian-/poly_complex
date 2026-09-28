# Theory295 — paid cross-relator overlap macro

The new macro is an actual ordinary AC construction, but it does not improve
certified solves on the frozen panel. At budgets2048/8192/32768 the atomic
arm certifies0/1/1 of four fresh cases; the cross-overlap arm certifies0/0/1.
All ten inherited cases remain unresolved in both arms at every budget.
The macro loses the middle-budget solve and receives no default promotion.
No source replacement, budget enlargement, or outcome-driven macro retuning
occurred. `automatic_promotions=0`.

## Frozen construction and accounting

`theory295-ac-plan.json` was written and hashed before benchmark execution:

    ad9c3f358968ac0ae76bc7ac1acccca41005202de1dc8d2eefc8968c66072b9b

Four fresh unimodular presentations, with relator-length pairs(3,4), (5,6),
(7,8), (9,10), are signed-orbit-disjoint from460 historical orbits including
Theory294. The ten explicitly inherited unresolved controls are unchanged.
Unimodularity is only a necessary abelianization condition; triviality is
not assumed. Common deterministic source generation is disclosed offline.

Given distinct relator rows i,j, a signed generator g, and sign epsilon,
the new macro is the following three legal ordinary moves:

    r_j <- g*r_j*g^-1,
    r_i <- r_i*r_j^epsilon,
    r_j <- g^-1*r_j*g.

Thus the final source row j is restored and row i is multiplied by the
specified conjugate of the other original relator. Both source rows,
four signed generators and two signs give sixteen candidates. This is
cross-relator conjugated multiplication, not the old cyclic-strip rule.
It introduces no new group-theoretic AC move, free row swap, free cyclic
normalization, stabilization, or hidden basis change.

At each expanded state the macro arm pays for all48 uncached native
planning transitions, candidate guards and comparisons. Among feasible
strictly length-decreasing candidates it selects the least final length,
then the lexicographically least three-atom path. It separately executes
those actual DAG transitions, storing all three intermediate states and
their lengths. Only the endpoint is queued; interior states are retained
in history but not silently declared globally seen. Partial planning or
expansion stopped by the total budget remains charged in the phase ledger.

Both arms use the same canonical prefix DAG, literal-state deduplication,
length/depth/atomic-path queue order, fourteen atomic successors, input+4
peak window, depth96 and path-work8192 guards. The selected triple counts
as three atoms, and every intermediate length counts toward path-work.
Successful terminal proposals pay original-source uncached execution,
uncached replay, trace checking and certificate construction. A target
without the completion reserve is not counted as a certified solve.

## Actual positive constructor and hostiles

For the synthetic input

    ((-2,1),(2,)),

the selected native move IDs are(11,2,10), with literal states

    ((-2,1),(2,))
    ((-2,1),(-1,2,1))
    ((1,),(-1,2,1))
    ((1,),(2,)).

The total lengths3,5,4,2 give peak5, three atoms and work14; counting only
the endpoints would incorrectly give5. This control is not counted among
the fresh benchmark successes. Omitting the restoration does not reach
the exact target. Altered restoration, altered work and altered trace
digest are all rejected by ordinary and independent certificate replay.

## Bounded outcomes

| budget | fresh solves atomic / overlap | inherited solves atomic / overlap | fresh modeled work atomic / overlap |
| --- | --- | --- | --- |
| 2048 | 0 / 0 | 0 / 0 | 8183 / 8161 |
| 8192 | 1 / 0 | 0 / 0 | 28040 / 32725 |
| 32768 | 1 / 1 | 0 / 0 | 101768 / 108511 |

All successes are the same `fresh-3` input. The overlap arm admits2/5/6
fresh macro branches and0/0/2 inherited branches at those budgets, but
admitted branch count is not a success criterion. The planning cost is
material, and the middle-budget loss rules out a claimed gain on this
panel. Near-budget work differences can arise from the last indivisible
event and are not a runtime advantage.

Three emitted panel certificates receive native plus distinct independent
post-run replay. Twenty sampled macro traces receive independent replay.
The panel post-run review totals133 atomic steps: twice17 certificate
trace steps plus99 sampled trace steps. Synthetic hostile review is listed
separately in the receipt and is not included in that panel total.

Ten unit tests pass, covering literal expansion, all48 charged predictions,
intermediate resource costs, depth/peak/work guards, nonshortening rejection,
hostile altered replay, equality of the unchanged atomic baseline adapter,
paid terminal success, interrupted-budget ledger conservation, fresh-panel
reproduction and source guards.

These are declared deterministic event tariffs, not primitive CPU/RAM
measurements. Literal-state deduplication remains a bounded-search design
choice, not preservation of every resource-superior history. The retained
negative result applies only to this panel, sixteen-candidate paid macro,
representation, ordering and budgets. Reopening requires a predeclared
different proposal policy, implementation/cost model, deduplication rule
or resource budget; it is not an AC obstruction.
