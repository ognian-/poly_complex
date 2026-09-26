# Theory281 AC: paid resource portfolios and stable finite-archive selection

Advisory receiver-local written proof; root adjudication owns promotion.
`automatic_promotions=0`. This is a finite-archive resource theorem, not a
new unrestricted Andrews–Curtis theorem. No finite replay proves the statements
below, and no Lean/kernel-checked compiler claim is made.

## 1. Native realization remains inherited and fully paid

Work in the free group on ordered positive generators `x,y`. The receiver is
ordinary rank two, with fourteen literal row inversions, right row
multiplications and signed-letter conjugations. Words and tuples are freely
reduced and literal; the endpoint is exactly `(x,y)`. No target orbit,
row swap, generator relabeling, or stabilization is free.

For each of the seventeen right-Nielsen witness words `Q` of depth at most
two, Theory280 computes mutually inverse generator maps `beta,gamma` and
checks both compositions. If the inherited cyclic unique-occurrence
recognizer succeeds on `gamma(S)`, its all-word schedule `P` is transported:
inversion and right multiplication retain their native IDs; conjugation by
`a` expands into conjugations by `beta(a)` in reverse letter order; the
reverse inverse sequence `Q^-1` is appended. The Theory280 transport lemma
proves this path starts at `S` and ends at the literal target.

Symbolic coordinate substitution is a proposal calculation, never a native
transition inserted into that path. No execution is hidden in proposal
generation. In particular every interior of a lifted conjugation and every
terminal inverse-basis atom is executed and charged. Its exact atom count is
the inherited formula

`A(P,Q) = A(P) - number_of_conjugations(P)
          + sum_conjugation_positions |beta(a)| + |Q|`.

The new policy does not turn an atom count or conservative length bound into
an exact peak/work estimate. Exact resource vectors are obtained only from
native execution and complete replay. It does not enlarge the inherited
depth-two exposure grammar or primitive guard.

## 2. Paid prefix theorem

For a literal path `p=(m_1,...,m_A)` write its states `S_0=S,...,S_A`, total
lengths `l_i`, and resources

`c(p)=(A,B,W)`, `B=max_(0<=i<=A) l_i`, `W=sum_(0<=i<=A) l_i`.

Suppose the source satisfies the initial peak/work caps and a candidate's
exact `A` fits the atom cap. Before beginning it, reserve `2A` author-native
calls from the remaining allowance. Execute in order, stopping immediately
after the first atom whose cumulative peak or work exceeds its cap. Otherwise
execute all `A` atoms and require the exact ordered target. Let `k` be the
number of executed atoms, including a violating last atom if present.

Replay all `k` atoms from the original source. A completed path is replayed
under the actual resource box; a stopped prefix is replayed under its exact
observed `(k,B_k,W_k)` so that its full literal history can be checked. The
latter replay is explicitly a prefix receipt, not a solved certificate. Its
observed cap violation is preserved, not retrospectively waived.

Then exactly `2k <= 2A` author-native calls are made. The inherited emitter
reserves twice every emitted prefix length, so a full reserved candidate
cannot run out of native allowance. The changed wrapper actually consumes
the stopped prefix's reserved replay, in addition to replaying successful
paths as before. No-op atoms count. Initial empty replay has zero transitions.
Induction over attempted candidates gives

`total author-native calls = 2 sum_attempts k <= allowance`.

Peak and work are nondecreasing under extension of a fixed prefix, since
lengths are nonnegative. Consequently a stopped path cannot later become
feasible in the same box. This permits exact rejection of that candidate,
not rejection of different coordinate paths or AC nonreachability. A route
whose exact `A` exceeds the atom cap is likewise infeasible without native
execution. A route skipped for insufficient complete replay reserve remains
unknown; it might have failed cheaply or succeeded within a tighter exact
execution budget, and it is never recorded as mathematically impossible.

## 3. Finite Pareto sufficiency, stable updates and cap-aware choice

Fix a finite collection `D` of completed, receiver-verified certificates for
the same source and target. Costs are literal nonnegative integers. Identical
move sequences have identical costs and histories; deduplicate those paths.
Different paths with equal vectors are retained. Define strict dominance by

`d <_P c` iff every coordinate of `c(d)` is at most the corresponding
coordinate of `c(c)`, and at least one is strictly smaller.

Let `F(D)` consist of the undominated certificates. For an arbitrary
coordinatewise upper resource box `K`, let `D_K` contain the feasible members,
and order certificates lexicographically by `(A,W,B,moves)`.

**Finite-archive selection theorem.** `D_K` is nonempty iff `F(D)_K` is
nonempty. Their lexicographic minima, including the path tie-break, coincide.

Proof: if a member is dominated, follow a strict dominating predecessor.
Finiteness and strictness terminate at an undominated member; its vector is
coordinatewise no larger, so it lies in every upper box containing the
original member. Also strict componentwise dominance strictly improves
`(A,W,B)`, hence improves the full lexicographic rank independently of the
move tie-break. Thus a global feasible rank minimum cannot have been removed.
Equal-cost paths remain, so the final path tie-break is unchanged. This proves
both assertions. The empty collection and empty feasible set obey them too.

The frontier is independent of input order and idempotent. Moreover, for a
second finite verified collection `E`,

`F(D union E) = F(F(D) union E)`.

Indeed every removed member of `D` has a retained predecessor no more costly;
it can neither become undominated after adding members nor uniquely dominate
a member of `E` which that predecessor does not also dominate. Duplicate
paths are immaterial. This establishes stable incremental retention, although
the current small implementation computes its frontier in a batch.

Tightening caps can select a formerly nonselected incomparable route without
any more native calls. Enlarging caps cannot worsen the minimum rank *within
this same fixed archive*. These statements do not say that separately rerunning
the budgeted producer with larger caps has monotone success or cost: larger
caps can make earlier attempts consume more calls and prevent later attempts.
The pure `frontier` and `choose` functions order already verified data. They
are not verifiers of arbitrary externally supplied certificate dictionaries.

## 4. Bounded portfolio completeness and its exact scope

The deployed policy sorts recognized Theory280 candidates by the inherited
`(expanded A, |Q|, Q, native path)` key. It evaluates every atom-feasible
candidate for which a full `2A` reserve remains. It continues after work or
peak failure, retains all successful certificates, then applies Section 3.

If there are no allowance-skipped candidates, it returns a path iff some
candidate in the *fixed enumerated schedule family* fits the current box;
the returned path minimizes `(A,W,B,moves)` over that family. Proof: all
atom-infeasible candidates are exactly rejected, every other one is evaluated,
and by Section 2 prefix rejection is exact for that path. Section 3 then
preserves the optimum. A sufficient, not necessary, allowance is

`2 sum_(recognized candidates with A<=atom_cap) A`.

With allowance skips only the evaluated-family statement remains. In
particular failed proposals are not Pareto-pruned using guessed full costs.
There is no completeness over other helper choices, deeper coordinates,
different schedules, primitive words, arbitrary AC paths, or other native
resource boxes. Every no-path output reopens if these bounded dependencies
or the allowance change. There is no dominance over full-budget C2 or over
the atom-min baseline in success, author calls, external audit calls or CPU.

## 5. Actual incomparable archives and guarded recovery

The prospectively declared historical hostile controls yield the following
fully paid incomparable vectors under the wide box `(96,96,8192)`; these
wide-box archive illustrations are separately frozen **post-panel**:

| Source | Actual retained `(A,B,W)` vectors | Tight box selection |
| --- | --- | --- |
| `(x^-1 y^-1 x, y^-3 x^-1 y)` | `(12,8,63)`, `(13,8,51)` | work cap 51 selects `(13,8,51)` |
| `(x^-1 y^-1 x^-1, y x^3 y)` | `(10,11,80)`, `(20,8,105)` | peak cap 9 selects `(20,8,105)` |

All inverse-coordinate paths and their terminal corrections are retained in
the supplement, not just their vectors. In the original frozen tight-box
experiment the atom-min path stops after 8 atoms for work, respectively one
atom for peak; full stopped prefixes are replayed. The portfolio succeeds
with the indicated alternate paths, using 210 and 126 author-native calls.
This proves no family-wide generic benefit: these are deliberately chosen
changed-cap controls inherited from Theory280, not fresh difficult AC cases.

## 6. Authority and non-claims

The written proofs here concern paid accounting, finite Pareto sufficiency
and bounded enumerated-family selection. Their native realization depends
on the inherited Theory279 streaming and Theory280 paid-transport theorems.
The source grammar, domains, branches, ordered orientation and finite depth
guards are unchanged. Exact order-60 quotient controls establish nontriviality
independently of determinant-one abelianization; the bounded producer rejects
them without promoting determinant information to a certificate.

Tests and complete retained traces give computational evidence, with an
inherited independently implemented replay kernel, not an independent new
mathematical lineage. No generic success improvement appears in the frozen
unconditioned panel. No learned selector, RL, arbitrary normal-closure
acquisition, stable AC, hard challenge success or universal compiler
correctness follows. Root alone decides authoritative admission.
