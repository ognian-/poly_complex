# Theory269 AC — orientation-faithful capped feasibility

Baseline `33ab367f6ba307a31ec868f85157ea780819ee3c`. This lane repairs the
search inference separated by Theory268's independent review: a witnessed
quotient path may lift correctly even though orbit-level dominance loses a
feasible ordered-target certificate. The new engine retains literal
orientation, proves continuation-safe dominance under fixed atom/peak/work
caps, and never treats the target orbit as a terminal state.

This is a finite-resource feasibility result, not a general AC decision
procedure, optimal-cost search, state-space compression or speedup theorem.
The fresh bounded panel finds no performance gain. The inherited hostile is
repaired, but remains calibration rather than fresh holdout evidence.

## 1. Pinned scope and prospective protocol

The [freeze](theory269-ac-freeze.json), SHA256
`a372f4e7d4565eb71e6fe5c63049a151887ca18b1e26a6e0122c5cfce7108e1b`,
was installed before the new tests and actual search comparisons. It pins
the implementation, native receiver, independent sibling kernel, predecessor
freezes/review and Theory268 atlas/grammar. It records all 16 salted raw
inputs, the inherited calibration and three hostile controls. Digests certify
identity; the recorded execution order supplies prospective chronology.

The receiver is ordinary fixed-rank two, alphabet `x,+/-; y,+/-`, with the
fourteen actual inversion, right-multiplication and single-letter conjugation
moves. Tuples and target are ordered and freely reduced. Empty words and
legal no-op atoms are allowed. Rank changes, generator relabelling and
unpaid row permutations are excluded. The default target is `(x,y)`; the
proved algorithm also accepts another supplied legal ordered rank-two target.

Inherited obligations were orientation-sensitive pruning and premature
target-orbit stopping. Success means a proved cap-preserving algorithm,
native witnesses and hostile checks, not a larger success count. No corpus
source or challenge submission is used. No sibling source or shared
atlas/grammar/manifest is written by this lane. `automatic_promotions=0`.

## 2. Orientation is a faithful encoding, including stabilizers

For a literal state `s=(r0,r1)`, let `tau(s)=(r1,r0)` and

```
rep(s) = min(s,tau(s)),    epsilon(s) = 0 if s=rep(s), else 1.
key(s) = (rep(s),epsilon(s)).
```

Decode by returning the representative at orientation zero and its swap at
orientation one. At a fixed point `r0=r1`, only orientation zero is valid.
Thus decoding after encoding is the identity and two valid encoded keys are
equal iff their literal states are equal. This is not a free two-sheeted
cover: fixed points have one allowed label. It is also not a compression of
the literal search space. The cap-three graph has 217 literal/oriented keys,
111 un-oriented orbits and five fixed points.

The engine stores the actual literal state and applies its actual move ID.
It does not need to choose quotient-edge witnesses or lift them during
search. Theory268's equivariant lift remains valid and unchanged, but it
does not supply this dominance proof. The only terminal equality test is
literal equality to the ordered target. A swapped target is expanded like
any other nonterminal state; no chosen swap compiler replaces all suffixes.

## 3. Exact continuation dominance under one fixed peak cap

For a path `P` including its initial state, write

```
a(P) = number of native atoms,
w(P) = sum of total relator lengths of all its states,
p(P) = maximum of those total lengths.
```

Fix finite nonnegative integer caps `(A,B,W)` throughout one invocation.
Every admitted prefix has `a<=A`, `p<=B`, `w<=W`. At the same literal
endpoint, retain the Pareto pairs `(a,w)`. Suppose admitted prefixes `P,Q`
end at the same state `s`, and `a(P)<=a(Q)`, `w(P)<=w(Q)`.
For any native suffix `R:s->t`, determinism gives the same suffix state
sequence after either prefix. Its costs satisfy

```
a(P;R) = a(P)+a(R),
w(P;R) = w(P)+w(R)-length(s),
p(P;R) = max(p(P),p(R)).
```

If `Q;R` fits `(A,B,W)`, its atom and work inequalities imply those for
`P;R`. Its peak bound implies `p(R)<=B`, and the separate admission guard
already supplies `p(P)<=B`. Hence `P;R` fits all three caps and ends at
exactly the same ordered target. This proves that discarding `Q` cannot
destroy existence of a feasible continuation.

The peak conclusion is deliberately not `p(P;R)<=p(Q;R)`. For example,
starting from `(x,y)`, native paths `[2,3]` and `[0,0,0,0]` both return to
`(x,y)` and have cost triples `(a,p,w)=(2,3,7)` and `(4,2,10)`.
The first dominates atoms/work and is safe under fixed `B=3`, but is not
admissible under `B=2`. Thus this implementation does not optimize peak or
allow a label table produced at one peak cap to be reused at another. It
stores actual historical peak in each path record and checks it on every
extension. A simultaneous three-objective optimization would need the peak
coordinate in its dominance relation, or a fresh run for each fixed cap.

Equal `(a,w)` labels at the same state may retain either feasible history.
Replacing a label by a new dominating one, and discarding stale queued
copies, is safe by the same argument and transitivity. Equal orbit keys
without orientation do not satisfy the equal-literal-endpoint premise.

## 4. Finite capped completeness and its exact limit

The new engine considers all fourteen moves from each live nonterminal
label with fewer than `A` atoms. It rejects only a violated resource cap or
the same-literal-state dominance just proved. The guide controls order only;
zero, missing or negative integer guide values are never rejection tests.

There are finitely many rank-two words with total length at most `B`, and
at most `(A+1)(W+1)` possible atom/work labels per state. Once removed by a
dominator, a label cannot be reinserted: the retained replacement or its
successor still dominates it. Consequently the unrestricted-online run
terminates. Equivalently the depth-`A`, branching-14 path tree is finite.
Repeated use of continuation dominance preserves a feasible target path
through every pruning step. If the finite queue is exhausted without a
target, no certificate exists in this receiver under these exact caps.

This proves finite capped soundness/completeness for `budget=None`, and
for any run that actually exhausts the queue. A finite online quota can
interrupt a live label or an expansion and gives only `budget_stop`.
The value `capped_infeasible` is never returned for that interruption.
Exhaustion bounds do not imply practical tractability, global
nonreachability, completeness with a prescribed online budget, or any AC
conjecture. Reopening conditions include changing the caps, target or native
receiver; a quota stop additionally reopens with more calls or another order.

The literal-reference policy differs only by using the literal tuple instead
of its bijective encoding as the key. By induction, both policies have the
same queue order, labels, native applications, costs and certificate on every
input with the same guide/caps/quota—not merely on the evaluated panel.

## 5. Positive and hostile native witnesses

The inherited calibration is `S=(x^-1,xy)`, target `(x,y)`, with
`(A,B,W)=(3,5,600)`. The corrected engine returns `[11,0,5]`, with
`(a,p,w)=(3,3,11)`, after 70 native calls. The unchanged old folded policy
exhausts its own queue after 840 calls and returns nothing. The literal
two-atom prefix `[2,5]` reaches `(y,x)` with work 8; it cannot dominate the
correctly oriented target label. The new engine retains both orientations.

The old literal heuristic previously found this path in 56 calls. The new
engine spends 14 extra calls expanding the swapped target instead of
discarding it after a failed chosen alignment. That additional search is
required by the general completeness argument; the old shortcut is not
silently retained as an optimization.

A separate constructed hostile isolates that shortcut. Let
`S=(empty,x)`, `T=(x,empty)`, and `(A,B,W)=(2,2,4)`. They are in the same
swap orbit. The inherited swap compiler requests four atoms, so rejecting
the entire state because this suffix exceeds `A=2` would lose the legal
two-atom path

```
(empty,x) --2--> (x,x) --5--> (x,empty),
```

whose peak is 2 and work is 4. The new search finds it. This is an explicit
hostile theorem input, not one of the salted fresh cases.

The literal exact-depth oracle also preserves useful alternative proofs.
On inherited calibration it finds `[11,4,0]`, work 10; the guided return has
work 11. On fresh-01 it finds `[2,2,1]`, work 11; all online policies return
`[2,1,3]`, work 12. Both alternatives and all returned state traces are
retained in the evidence. Feasibility preservation is not cost optimality.

## 6. Frozen panel and honest charging

The fresh reservoir contains all 128 freely reduced ordered rank-two tuples
of total length four and abelianization determinant `+/-1`. None occurs as
a literal source field in the pinned Theory266/267/268 freezes. The 16 least
salted hashes were selected without solver-success or reachability filtering.
They are new literal inputs in the same AC lineage, not independent
mathematical families or temporal/whole-lineage holdouts.

All three online policies share 384-call quotas and `(A,B,W)=(3,5,20)`.
The common exact eight-step cap-three heat guide has 217 vertices, 348
simple edges and 111 row-swap orbits; missing length-four/five states get
score zero, not rejection. All actual moves are still native and charged.

| Fresh 16 inputs | Found | Native search calls | Returned atoms | Returned work |
| --- | ---: | ---: | ---: | ---: |
| Original orbit-fold heuristic, quota 384 | 6 | 4078 | 17 | 64 |
| Corrected oriented, quota 384 | 6 | 4078 | 17 | 64 |
| Corrected literal, quota 384 | 6 | 4078 | 17 | 64 |
| Corrected oriented, online quota disabled | 6 | 5362 | 17 | 64 |
| Exact-depth literal oracle, online quota disabled | 6 | 9996 | 17 | 63 |

Every fresh online failure is a quota stop. The separate unlimited-online,
still finite-native-cap runs and exact-depth oracle agree that the other
ten inputs have no path under these particular caps. This does not turn the
384-call failures themselves into proofs. The oracle keeps minimum work
per exact depth and literal state, using no orbit keys or cross-depth
dominance. Its scheduling is independent; it shares the native kernel.

Three controls and inherited calibration are separate from these 16.
The controls are `(x^2,y^2)`, `(y,x)` and fixed-point `(x,x)`; all are
infeasible under the fresh native caps. The abelianization obstructions for
the first and third are also global, but their search failures alone do not
prove that. The swapped-target failure is only a cap-three statement.
The original policy stops there with zero calls after rejecting its chosen
swap, while the corrected exhaustive run uses 952 calls. No efficiency gain
is claimed from changing the correctness contract.

Graph preparation costs 3038 native calls, 3672 folded heat recurrence terms
and 7304 literal recurrence audit terms. These are outside online quotas
and are not free. Across all 20 cases, online/search totals are 5338 for the
original arm, 4972 for each corrected quota arm, 7140 for the corrected
unlimited-online arm, and 13132 for the exact-depth oracle. The inherited
old implementation performs another 17 final native replay calls and 102
quotient re-encoding/lifting calls. New final local replays cost 80 calls.
Independent sibling audits replay all 34 returned certificates using 97
native calls, reconstructing every ordered endpoint, atom count, peak, work
and full-state-history digest.

A separate instrumented validation of the complete new experiment counted
exactly 38791 local native applications and 97 sibling applications,
matching the sum above including preparation and audits. This validation
replay itself costs that much again; it is not hidden inside an online
performance number. Python validation, tuple/key construction, hashing,
heap operations and integer arithmetic are not equated by this counter.
There is no fresh discovery-rate gain or all-in speedup on this panel.

## 7. Evidence, reconstruction and authority

[Full compact native evidence](theory269-ac.json), SHA256
`3210b3d79839ce00387770354da738c21f2389467e2c405b5b52033c8d545778`,
retains all returned certificates, independent literal state traces, oracle
layer sizes/digests, terminal-orientation events, costs and controls. Complete
search-event logs are returned by the pinned API; the compact publication
pins their digests instead of repeating all those events in five arms.
They regenerate from the frozen inputs, guide and exact call arguments.

Seven tests pass. They check the key bijection on all 217 cap-three states,
fixed stabilizers, the inherited suppression, the premature-goal hostile,
the changing-peak-cap hostile, budget/guard distinctions, and an exhaustive
comparison of corrected/literal/exact-depth policies on all 49 source
tuples of total length at most two under `(A,B,W)=(2,4,12)`.

```
PYTHONDONTWRITEBYTECODE=1 python apoly/test_theory269_ac.py -v
PYTHONDONTWRITEBYTECODE=1 python apoly/theory269_ac_experiment.py
```

The new dominance, key-bijection and finite capped completeness statements
have the full mathematical proofs above. Specific panel outcomes and native
counts are exact computational evidence; sibling replay is independent
certificate reconstruction, not an independent proof of the whole search
algorithm. No Lean or other formal-verification claim is made. Main-agent
adjudication and any independent review remain separate from this advisory
lane and own authoritative atlas/grammar changes.

Main integration owns blind four-client halo, source-observatory and
trajectory-policy receipts. This local lane consumes no new corpus; it
exports feasibility-preserving paths, useful alternate costs, cap/quota
separators and an orientation residual for the recurring policy lane. This
is at most one correlated mathematical family. There is no training, model
artifact, RL readiness or standing benchmark discharge.

Strongest successor: a genuinely smaller goal-sensitive quotient or safe
cross-orientation dominance needs an explicit native continuation simulator
with atom/work/peak slack bounds, not path lifting alone. Any proposed
compression or guide benefit needs a new frozen harder panel and fully
charged preprocessing. Rank-changing transport remains outside this proof.
