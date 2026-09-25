# Theory269 AC — independent fixed-cap completeness review

Reviewer: Theory269 solid lane, separate from AC construction. Baseline
`33ab367f6ba307a31ec868f85157ea780819ee3c`; advisory only;
`automatic_promotions=0`. The companion JSON pins all reviewed evidence.
No author freeze, experiment, source, sibling file, atlas, or grammar was
changed. The fresh review kernel and unpruned oracle are preserved in
`apoly/test_theory269_ac_independent.py`.

**Verdict:** the orientation-faithful encoding, fixed-peak-cap continuation
dominance, and finite capped completeness arguments survive independent
review. The inherited capped-orientation failure is actually repaired.
The fresh panel supplies no discovery-rate or speedup gain, and the new
oriented engine is a literal-state encoding, not a state-space compression.
No counterexample to the new scoped theorem was found.

## 1. Independent mathematical reconstruction

The encoded key is injective on actual literal states. Given the canonical
row-swap representative and orientation bit, decoding recovers exactly
the original ordered tuple. At a fixed point the orientation must be zero;
there is no free-action premise. Equal keys therefore imply equal literal
endpoints, which is precisely the condition absent in the inherited orbit
pruning counterexample.

Fix one peak cap B. If prefixes P and Q reach the same literal state,
both were admitted under B, and P uses no more atoms or accumulated work,
append the same native suffix R to both. Deterministic native operations
produce the same suffix states. Atom differences and work differences
remain those of the prefixes, because the common boundary state's length
is subtracted once in both concatenations. Both prefix peaks and the
suffix peak are at most B whenever Q;R is admissible. Thus P;R is
admissible and reaches the same ordered target.

This argument does not compare the two historical peaks, does not allow
reusing labels under a smaller peak cap, and does not prove Pareto or
minimum-work optimality. The author's explicit (2,3,7) versus (4,2,10)
same-endpoint example correctly distinguishes fixed-cap feasibility from
peak optimization. The independently reconstructed traces agree.

Removing a dominated label is safe even if its dominator is later removed:
the replacement relation is transitive and keeps the same literal state.
There are finitely many literal states under the length cap and finitely
many integer atom/work labels under the fixed caps. No removed label can
return after its remaining dominator or a still better successor was
retained. Together with enumeration of all fourteen native moves this
proves termination and capped completeness of an actual queue exhaustion.
It is not global AC decidability.

The source code's quota handling agrees with this proof. A stop before a
live expansion or during its fourteen-move loop is `budget_stop`, never
`capped_infeasible`. Popping a target needs no new native call, and popping
atom-cap labels can safely finish the remaining queue without new calls.
A finite budget that is never the reason for stopping may still exhaust
the finite queue. The proof applies to that event, not merely to the
literal argument `budget=None`.

Literal and oriented policies differ only by a bijective key encoding.
The priority, FIFO serials, actual states, native calls and label tests
therefore agree inductively on every invocation with the same inputs—not
just on the measured cases. Heat is only an ordering key. A fresh hostile
guide with alternating positive and negative integer values gives the
same feasibility verdict as an independent unpruned oracle on all 49
sources of total length at most two.

## 2. Independent native computations, without the author's kernel

The review file implements word reduction and the fourteen literal moves
afresh, importing no author receiver, graph, transport, or search module
for this kernel. Its certificate audit reconstructs all **34 returned
certificates and 97 atoms**, verifying the full state traces, ordered
endpoints, atom counts, historical peaks, work, and SHA256 history digests.
Every stored sibling trace agrees too. This is independent reconstruction
of actual certificates, not an independent formal proof of the search
algorithm.

A separate recursive generator reconstructs the entire 128-element
length-four determinant-unimodular source reservoir. Historical literal
`source` fields are independently extracted from the three pinned prior
freezes, the inherited calibration is added, and the excluded set agrees.
The sixteen least salted hashes and all raw selected tuples match exactly.
This confirms literal-input freshness, not lineage or temporal independence.
Chronology still comes from the campaign record, not from a hash timestamp.

The independent move kernel also rebuilds the cap-three guide:
217 vertices, 348 simple edges, 111 row-swap orbits, five fixed points,
maximum degree six, and 3,038 attempted native moves. An independently
implemented literal eight-step integer heat recurrence yields digest
`66b539cadf311597e719f6372d1c343e5f299a44d5b577fa2c7a5e4e0f57c75e`,
exactly the frozen guide. The independent recurrence uses no quotient
matrix from the author.

For all twenty fresh/control/calibration cases, the new review oracle
enumerates the full literal path tree through the supplied atom cap,
rejecting only actual peak/work cap violations. It performs **no state
merging, dominance, orbit folding, or cross-depth memoization**. It makes
27,594 native applications and reproduces every feasible/infeasible
verdict and every minimum-work value at each exact depth recorded by the
author's dynamic oracle. This materially differs from checking two
implementations of the same dominance rule.

The empty-word shortcut hostile is independently reconstructed:

```
(empty,x) --2--> (x,x) --5--> (x,empty)
```

Its costs are two atoms, peak two, work four. It refutes stopping merely
because a chosen four-atom swap compiler cannot fit. The inherited
orientation hostile retains its distinct exact-target path and wrong-
orientation cheaper prefix; the new engine no longer merges their labels.

## 3. Frozen outcomes and honest accounting

The entire new author experiment was regenerated exactly, including
compact event-log digests and all traces. Independent call instrumentation
counted **38,791 local and 97 sibling native applications** per complete
replay, matching the published ledger. One preliminary instrumented replay
and one final receipt-generating replay were run during this review; each
is additional validation work, not an online search advantage.

The sixteen fresh cases give six successes for every online policy, with
identical totals of 4,078 online calls, seventeen returned atoms, and
work sixty-four. Corrected unlimited-online search uses 5,362 calls and
still finds exactly six; its ten actual capped failures are independently
confirmed. The exact-depth oracle improves aggregate returned work to
sixty-three, confirming that the guided return is not minimum-work search.
Every fresh online failure is merely a quota stop until separately proved
infeasible by these exhausted finite-cap runs.

The inherited hostile improves correctness but is calibration, not a fresh
success. The smaller corrected total over all twenty cases is not an
all-in speedup theorem. The equal fresh outcomes, unchanged literal state
count, graph preparation, recurrence work, replay/lifting, and sibling
audits remain explicit. No wall-clock or generalization conclusion follows.

All seven author tests and three new independent tests pass:

```sh
PYTHONDONTWRITEBYTECODE=1 python -m unittest discover -s apoly -p 'test_theory269_ac.py' -v
PYTHONDONTWRITEBYTECODE=1 python -m unittest discover -s apoly -p 'test_theory269_ac_independent.py' -v
PYTHONDONTWRITEBYTECODE=1 python apoly/test_theory269_ac_independent.py --receipt
```

The JSON receipt records the independent path-tree calls per case and the
instrumented complete-replay count. These are validation costs, separate
from each measured arm's online budget.

## 4. Authority and successor

The continuation theorem and encoding proof are receiver-local
mathematical arguments. Panel counts and certificates are exact finite
computations; native replay is not Lean verification. The source/target
rank, ordered framing, actual atom set, fixed resource caps, and historical
work convention are indispensable guards. No rank-changing extension,
general AC theorem, cost optimum, learned-policy advantage, benchmark
discharge, or automatic promotion follows.

A genuinely smaller quotient remains a separate frontier. Safe
cross-orientation pruning needs a **native continuation simulator with
explicit atom/work/peak slack**, not merely an endpoint swap or witnessed
path lifting. Keep the new encoding result and the older quotient-lifting
theorem distinct; neither retrospectively repairs the old orbit policy.
