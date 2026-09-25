# Theory271 — independent AC classification and frozen-receipt review

Advisory review at baseline `5ae54e5242d25db93bb6edf98750a9483f1044e6`.
`automatic_promotions = 0`. Main adjudication owns admission. Author files
were read but not changed. This review used no AC literature or corpus.

## Verdict

No blocking mathematical or frozen-receipt error was found. The theorem
classifies the target-fixed native graph automorphisms **inside the stated
64-member natural class**, not all AC graph automorphisms. The measurements
support the stated modest key reduction, negligible fresh native-call saving,
and negative fresh timing/allocation tradeoff on this execution. They do not
support a practical-speedup claim or a new signed quotient.

## 1. Independent reconstruction of the exact obstruction

Write the proposed action as
F(r)_i=alpha(r_{pi(i)})^{epsilon_i}. Fixedness of the ordered singleton
target forces alpha(x_{pi(i)})=x_i^{epsilon_i}; thus pi and the two signs
determine alpha uniquely, leaving eight target-fixed transformations.

If epsilon_i=-1, a positive native right multiplication in original row
pi(i) transforms the target into a state whose changed row is
x_j^{-epsilon_j} x_i. This reduced length-two word begins with the *other*
generator. Every one-step native neighbor of the ordered target has its
changed row of length one (inversion), length two beginning with its own
generator (right multiplication), or length one/three (conjugation).
The transformed endpoint is therefore not adjacent. This excludes all six
signed target-fixed actions having at least one negative row sign.
The all-positive identity and combined row/ambient swap are precisely the
two retained actions; the predecessor's equivariance proves sufficiency.

For k=-epsilon_j, right multiplication followed by conjugation by x_j^k
really sends x_i to x_i x_j^k to x_j^k x_i. Both intermediate endpoints
are freely reduced after literal native application. Their total lengths
are 2,3,3, so the repair cost is (2,3,8). Nonadjacency proves minimality
of its two atoms. In contrast the purported transported single edge would
cost (1,3,5). A two-atom macro does not rescue same-cap dominance.

I reconstructed every original edge, transformed endpoint, and minimal
repair using a fresh reviewer-owned literal word kernel in
`apoly/theory271_ac_independent_review.py`, not the author's move function.
The check includes all fourteen target neighbors, six original edges, and
six two-atom repairs: 32 native calls in total.

## 2. Independent bounded feasibility and literal certificates

The reviewer implements a literal exact-depth dynamic program. At fixed
depth it retains only the minimum accumulated work for each identical
literal state. This is sound because any continuation adds the same suffix
work and depth from that state; all retained histories have already passed
the same fixed peak cap. It never identifies symmetry-related states.

On all 27 frozen cases, this fresh implementation reproduces the entire
recorded minimum-work-by-exact-depth dictionary, every layer size, and the
native application count. All 54 exhaustive arm decisions agree with it.
The 24 stored successful arm certificates were also independently replayed,
including every ordered endpoint, atom/peak/work cost, and trace digest.
The six positive cases comprise four fresh sources and two controls; repeated
arm certificates remain one mathematical lineage, not independent examples.

The audit checked every per-repeat event and certificate digest against its
stored outcome. It reconstructed the frozen raw selection by calling the
fully inspected selection routine and checked every pinned dependency.
That selection reconstruction is not advertised as an independent raw-deck
implementation. The literal move kernel and feasibility oracle are new
reviewer code; their algorithmic principle is the same independently
justified dynamic programming principle used by the submitted oracle.

## 3. Measurement and accounting audit

The frozen 24 fresh orbit cases were selected from raw inputs without a
success filter. The fixed online quota and finite atom/peak/work bounds are
kept distinct, as are online budget stops and exhaustive capped negatives.
All 432 recorded search invocations have their native search applications,
final replay calls, canonicalizations, and wall time included in the
all-repeat ledger. I recomputed those totals and the fresh status, native
call, per-case plain-median wall, and traced-Python-peak aggregates.

The fresh 14-call saving is not the much larger control saving. Sum of
per-case allocation peaks is not simultaneous peak memory or RSS. The
separate canonicalization and tracemalloc passes are correctly excluded
from plain timing comparisons while still charged in total execution.
The raw timing samples were not rerun: their arithmetic and measurement
scope were audited, but they remain the author's original shared-host
execution receipt, not an independently repeated benchmark. No practical
gain or stable cross-machine ratio should be inferred.

The new review's own one-pass ledger is separate from the author's ledger:

| Review component | Native calls |
| --- | ---: |
| Exact signed-class witnesses | 32 |
| Literal bounded-feasibility oracle | 398,860 |
| Stored successful certificate replay | 104 |
| Total | 398,996 |

The recorded review elapsed time is about 1.087 seconds, descriptive only.
No profile search was repeated and no author evidence was overwritten.
The complete reproducible read-only command is

```sh
PYTHONDONTWRITEBYTECODE=1 /home/ogi-agent/.local/bin/glibc-local-run /home/ogi-agent/.local/share/mamba/envs/apoly-audit4/bin/python apoly/theory271_ac_independent_review.py
```

The companion JSON pins this review's inputs and script. This is independent
mathematical reconstruction plus exact finite verification, not Lean
verification, a general AC theorem, a global optimum, or a new search-policy
promotion. The correct remaining route is a symmetry outside the classified
class, a separately costed macro theorem, or an implementation change tested
under the same native authority and resource guards.
