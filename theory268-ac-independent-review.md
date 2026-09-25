# Theory268 AC — independent reconstruction and capped-fibre separator

Reviewer: the Theory268 solid lane, independent of AC construction.
Baseline 92f9a812d3531a80878ff65ad541db0a6b7bcedf; automatic promotions zero.
This review is advisory. No author experiment, frozen input, shared manifest,
atlas, grammar, or sibling file was changed.

**Verdict:** the paid transposition, fixed-frame equivariance, cost-labelled
naturality, and witnessed path-lifting arguments are valid as scoped. The
frozen computational receipt reproduces exactly. There is no overall speedup
evidence. An additional post-freeze hostile strengthens the orientation
residual: orbit-Pareto deduplication can lose a feasible exact-target
certificate within the caps, not merely return a nonoptimal certificate.

## 1. Independent native algebra and exact costs

For addressed rows r,s, with r the shorter, the four operations produce

(r,s) -> (rs,s) -> (rs,r^{-1}) -> (rsr^{-1},r^{-1})
-> (rsr^{-1},r).

If r=a_1...a_m, successive conjugation by a_1^{-1},...,a_m^{-1}
removes the two copies of r and produces (s,r). This uses
s(rs)^{-1}=r^{-1}, not commutativity. Free reduction only decreases length.
Other rows contribute a constant untouched part to each state's length.

The initial state and next four total lengths are bounded by
L,L+n,L+m,L+2m,L+2m. The subsequent m totals are at most
L+2(m-k), k=1,...,m. Consequently

A<=m+4, peak<=L+max(n,2m),
W<=(m+5)L+n+m^2+4m.

The empty path is used only when the rows are literally equal. The work
bound correctly counts the initial state. Concatenating d row transpositions
subtracts (d-1)L shared endpoints. Using m,n<=M gives the stated permutation
bound (d(M+4)+1)L+d(M^2+5M). The compiler is not claimed optimal.

An independent scratch kernel, importing no AC-author receiver, transport,
or experiment code, implemented stack reduction and the literal fourteen
ordinary operations. It reconstructed all 44 stored trial/control/swap
certificates, all 261 atoms, every ordered endpoint, peak, work, and complete
state-history digest. The rank-three stored example uses only those same
first fourteen addressed operations; untouched third rows were retained.
The same fresh kernel checked the swap construction and three bounds on
all 3,241 tuples in the total-length-at-most-five slice. These are new
finite controls, not the proof of the all-word formula.

## 2. Fixed stabilizers and the honest path-lifting theorem

Relabelling row addresses preserves inversion, right multiplication, and
conjugation while leaving ambient generator letters unchanged. This proves
equivariance case by case. Every row-permuted literal path has the same
statewise total lengths. Stabilization and deletion change the frame and
are rightly excluded.

The two naturality-square paths have the same endpoint, not equal histories
or costs. Work composition subtracts the repeated boundary length. The
author's 686 new squares and 272 unequal cost triples are consistent with
this statement.

At r=s the row-swap stabilizer is nontrivial; canonical orientation is zero,
not a unique coordinate in a free two-sheeted covering. The code recomputes
orientation from the actual resulting literal state. For an edge witnessed
by a native move at its canonical source, equivariance transports that move
to the current orientation, and induction constructs a genuine literal
path. There are exactly as many native atoms as witnessed edges; any final
orientation correction is an additional paid path. The path-lifting theorem
is sound and does not itself justify a search deduplication policy.

## 3. Frozen experiment and accounting reconstruction

I read the full theory268-ac.md, the transport and experiment implementations,
the prospective selector/freeze, the native evidence and transport review,
both author test files, and the needed native receiver definitions.

All frozen dependency and read-only sibling hashes match. An independent raw
word enumeration reproduced the 576 determinant-unimodular, total-length-five
tuples and their twelve least salted hashes. The twelve inputs have zero
literal intersection with the Theory266 and Theory267 cases/controls. This
does not supply a temporal or whole-lineage holdout. Content hashes establish
identity; prospective chronology relies on the recorded producer campaign
sequence, not on an alleged timestamp theorem from the digests alone.

A fresh graph construction using the independent native kernel reconstructed
3,241 vertices, 7,092 simple undirected edges, and 1,629 swap orbits, maximum
degree eleven. Its eight-step integer heat recurrence matched the stored
guide digest. Native parallel moves/no-ops are collapsed only for the guide;
the search still charges each attempted native operation.

The twelve fresh-case sums independently agree:

| Arm | Online native calls | Certificate atoms | Certificate work |
| --- | ---: | ---: | ---: |
| symbolic length | 786 | 75 | 274 |
| literal heat | 632 | 73 | 284 |
| folded heat | 632 | 73 | 284 |

All arms succeed on all twelve cases. Fold and literal heat are identical
on this panel. The 154 saved online calls do not offset 45,374 native
preparation calls, even before integer recurrence/audit costs. Returned proof
work is ten greater for each guided arm. The guide has more precomputed
information than the baseline, and those costs are exposed. No independent
family, confidence interval, optimality, statistical generalization, or
all-in/amortized acceleration follows.

The complete new experiment was rerun once for this review and matched the
stored JSON exactly, including accepted arcs, costs, histories, quotas, and
sibling/Fox audits. All eight author tests passed. This is validation of the
new proof-bearing result, not replay of a historical search campaign.

## 4. New post-freeze capped-feasibility separator

This control was discovered after reading the completed author result. It
is exploratory hostile evidence, not a prospectively selected holdout and
not part of the frozen twelve-case comparison.

Take S=(x^{-1},xy), ordered target T=(x,y), path cap three, total-length cap
five, work cap 600. The independently reconstructed path with move IDs
[11,0,5] is

(x^{-1},xy) -> (x^{-1},yx) -> (x,yx) -> (x,y).

It has exactly (atoms,peak,work)=(3,3,11), with history digest
e886a17d243ab1a44cc94a459fb5f7021372753c0e0b63ae7976cf019777e3a2.

But [2,5] gives

(x^{-1},xy) -> (y,xy) -> (y,x),

with costs (2,3,8). Its endpoint is the **wrong** literal target orientation.
The folded policy puts both terminal states under the same orbit key, so
its pair (2,8) dominates the feasible exact-target pair (3,11). Its chosen
five-atom final swap [2,5,2,1,9] cannot fit after two atoms under cap three.

For reproducibility, use the small cap-three, eight-step guide: 217 vertices,
348 edges, 111 orbits, maximum degree six; heat digest
66b539cadf311597e719f6372d1c343e5f299a44d5b577fa2c7a5e4e0f57c75e.
Under online budget 2,000, literal heat finds [11,0,5] after 56 calls.
Folded heat exhausts its capped queue after 840 calls. Its accepted-arcs
record actually contains the feasible last edge ((x,yx),T,move 5); the
orbit label then suppresses enqueueing T. Thus the loss is visible directly,
not inferred merely from unequal search outcomes.

The two independent tests preserve the fresh native kernel and this actual
policy suppression. They recompute only the 217-vertex hostile guide, not
the frozen 3,241-vertex evaluation graph:

```sh
PYTHONDONTWRITEBYTECODE=1 python -m unittest discover -s apoly -p 'test_theory268_ac_independent.py' -v
```

Both tests pass. The JSON packet records the exact sources, paths, histories,
costs, model/cap values, crucial popped labels, and generated final edge.

## 5. Integration consequence and authority boundary

Do not reinterpret this result as a flaw in equivariant path lifting.
A witnessed quotient path still lifts with the stated costs. The flaw is
the stronger inference that orientation-blind orbit Pareto labels preserve
capped feasibility for an **ordered** goal. They do not. The author prose
already rejects native optimality; this new example justifies explicitly
rejecting capped-completeness claims too. No frozen experiment should be
retrofitted or reranked to hide this separator.

A successor may retain orientation-specific labels or incorporate exact
terminal-alignment debt, but correctness and benefit of such a revised
policy require a new proof and frozen evaluation. Even the literal arm's
chosen early target-orbit alignment shortcut is a proposal policy, not
a demonstrated complete native search under all caps.

The current results remain local native algebra, exact finite certificates,
and bounded exploratory search evidence. No general AC theorem, free
quotient identification, rank-changing transport, complete higher-coherence
presentation, Lean verification, or standing hard benchmark discharge is
asserted. The post-freeze control and original experiment remain one lineage,
not independent training families.
