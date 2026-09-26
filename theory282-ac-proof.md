# Theory282 AC: sound abstract resources and paid Pareto pruning

Advisory receiver-local written proof. Root owns admission;
`automatic_promotions=0`. The statements below concern fixed literal native
paths and a finite enumerated portfolio. They neither settle unrestricted
Andrews--Curtis nor claim a new primitive-word recognizer. No kernel-checked
free-group/compiler correctness theorem is claimed here.

## 1. Receiver and inherited realization

The native receiver is ordinary rank two on ordered generators `x,y`, with
the same fourteen literal row inversions, signed right row multiplications,
and signed-letter conjugations as Theory281. Sources and every native state
are freely reduced words. The target is literally `(x,y)`, not its orbit.
Coordinate exposure depth is two: the unchanged seventeen right-Nielsen
witness words generate the unchanged Theory280 schedule family. Inverse
coordinate substitutions remain symbolic proposals; every lifted conjugation
letter and terminal inverse-basis correction remains an actual paid atom.

The exact path atom count `A`, including no-op atoms, is the fully expanded
move-list length. The exact native resources are

`B = max_(0<=t<=A) (|r_0(t)|+|r_1(t)|)`,
`W = sum_(0<=t<=A) (|r_0(t)|+|r_1(t)|)`.

The source and endpoint are included. The inherited paid prefix construction
reserves `2A` author-native calls before attempting a path. It stops just
after the first peak/work violation and replays the whole observed prefix,
including that violating atom; a successful path is fully replayed with its
literal target. Hence an executed prefix of length `k` costs exactly `2k`.
The new bound computation performs **zero native transitions** and never
replaces this replay or turns its predictions into a solved certificate.

## 2. Elementary word inequalities

Let `e(w)=(e_x(w),e_y(w))` be the integral exponent vector of a reduced word,
and let `c(w)` be the length of its cyclically reduced core. Then

`||e(w)||_1 <= c(w) <= |w|`,
`|w| = ||e(w)||_1 (mod 2)`.

For the first inequality, each letter contributes one unit to a signed
coordinate, so cancellation can only lower the coordinate absolute-value
sum. Removing an inverse first/last pair preserves exponent sums. Continuing
these removals reaches a cyclically reduced core. Removing pairs also proves
the parity assertion: modulo two, every letter contributes one regardless
of generator or sign, and replacing signed coordinates by their absolute
values does not change their parity.

The cyclic-core length is invariant under inversion and conjugation. For
inversion the reduced cyclic core is reversed and inverted. For conjugation
by one letter, write `w=u v u^-1` with `v` cyclically reduced. Reducing
`a u v u^-1 a^-1` either alters the exterior conjugator or, when it reaches
`v`, cyclically rotates `v`; its core length is unchanged. This also covers
the empty word, whose core has length zero.

For freely reduced length, inversion preserves length and signed-letter
conjugation satisfies

`|w|-2 <= |a w a^-1| <= |w|+2`.

The upper inequality is concatenation length; the lower follows by applying
the upper inequality to the inverse conjugation. For multiplication,

`||u|-|v|| <= |u v^epsilon| <= |u|+|v|`, `epsilon in {+1,-1}`.

The upper bound again follows by concatenation. Since
`u=(u v^epsilon)v^-epsilon`, `|u|<=|u v^epsilon|+|v|`; exchanging the two
length roles gives the reverse triangle bound. These statements are about
word metrics, not commutativity of the free group.

## 3. Sound forward abstract interpreter

At time `t`, keep for each row `i` its exact exponent vector `E_i`, an
interval `[L_i,U_i]`, and a cyclic-floor integer `C_i`. The invariant is

`L_i <= |r_i| <= U_i`, `C_i <= c(r_i)`, `E_i=e(r_i)`.

At the source use exact row lengths and cyclic-core lengths. On every step
only the addressed row changes. The other row's entire abstract state is
retained.

For inversion, replace `E_i` by `-E_i`; keep `L_i,U_i,C_i`.

For letter conjugation, keep `E_i,C_i` and replace

`L_i <- max(C_i,L_i-2)`, `U_i <- U_i+2`.

For right multiplication `r_i <- r_i r_j^epsilon`, use old interval
endpoints on the right and set

`E_i <- E_i + epsilon E_j`, `N=||E_i||_1`,
`L_i <- max(N,L_i-U_j,L_j-U_i)`,
`U_i <- U_i+U_j`, `C_i <- N`.

Finally, in all cases replace `L_i` by the least integer no smaller than
`max(L_i,||E_i||_1)` having the parity of `||E_i||_1`. This rounding is
sound because the true length is itself an integer of that parity.

**Abstract soundness theorem.** The invariant holds at every time along
every ordinary literal14 path, with no target, unimodularity or recognition
assumption.

Proof by induction. The source is exact. Exponent updates are exact because
the exponent map is a group homomorphism into the additive group `Z^2`.
Inversion and conjugation use Section 2. At multiplication,
`|r_i|-|r_j| >= L_i-U_j` and
`|r_j|-|r_i| >= L_j-U_i`; the reverse triangle inequality supplies both
lower bounds. The norm supplies the third; concatenation supplies the upper
bound. The new norm is also a lower bound on the new cyclic-core length.
The parity step preserves the lower inequality. This proves the induction.

Set `l_t^- = L_0(t)+L_1(t)`. Then

`b(p) = (A, max_t l_t^-, sum_t l_t^-) <= (A,B,W)=c(p)`

coordinatewise. This is a certified lower bound, not a formula for exact
native peak/work. It uses no hidden native profiling, endpoint substitution,
or uncharged prefix execution. The emitted `source_letter_visits` field is
a **conservative source-scan allowance** (`3` times total source length),
not an exact count of character accesses: two exponent scans and at most one
source-length cyclic scan are covered. `abstract_steps` is the exact number
of abstract move updates. Python integer/CPU work is not equated to a native
checker call, and these bounds make no bit-complexity dominance claim.

## 4. Safe cap and archive rejection

Fix an upper resource box `K=(Amax,Bmax,Wmax)`. If any coordinate of `b(p)`
exceeds the corresponding cap, the complete path cannot fit `K`. Rejecting
that **one proposed path** is sound without executing it. No group-level
nonreachability is inferred.

Suppose `d` is an already completed, fully paid, receiver-verified path for
the same literal source and target. If `c(d)<=b(p)` coordinatewise and at
least one inequality is strict, then `c(d)<_P c(p)` by transitivity. Thus
`p`, if completed, cannot belong to the finite Pareto frontier and cannot
improve Theory281's selected rank `(A,W,B,moves)`.

Equality of vectors alone is deliberately insufficient: another path could
have equal resources and a smaller literal move-list tie-break. Distinct
equal-cost paths stay eligible. The policy does not use a guessed full cost,
a prior cap failure, a determinant, or an uncertified external dictionary as
its dominating witness. The helper `pruning_reason` has an internal
same-source/verified-certificate precondition; like Theory281 `frontier`,
it is not a public verifier for arbitrary certificate-shaped dictionaries.

If a dominating witness is later removed from the final archive by a better
completed certificate, finite strict descent supplies a retained witness
that also dominates `p`. This follows from Theory281 finite Pareto
sufficiency and stable update, and does not depend on a taxonomy of routes.

## 5. Paid finite-family preservation

The new algorithm preserves the exact producer and atom-first candidate
order. Before paying for each candidate, it computes the bound and applies
the two sound rejection rules. Otherwise it uses the unchanged `2A` reserve
and paid execution/replay, then updates the completed archive. Every native
call is still counted in exactly one executed-and-replayed attempt:

`total author-native calls = 2 sum_attempts k <= allowance`.

Every candidate, including a pruned candidate, retains its **entire**
expanded native move sequence and coordinate provenance. A pruned proposal
is not relabeled as a completed certificate. Its bound trace, rejection
reason and, for dominance, the completed witness path/vector remain explicit.
All actual alternate completions and first-violation prefixes remain intact.

**Bounded archive preservation theorem.** If there are no
insufficient-reserve skips, the new archive has the same finite Pareto
frontier and selected minimum as evaluating every recognized schedule that
fits the atom cap under the same peak/work box.

Proof. Every absent candidate is atom/cap-infeasible, is exactly rejected by
its observed monotone violating prefix, or is strictly dominated by a paid
completed witness. It therefore cannot supply a missing frontier member.
Conversely the new archive is a subcollection of those full evaluations;
discarding strict dominated paths changes no frontier member. Equal-cost
distinct paths were never strictly rejected merely for equality. Theory281
finite Pareto sufficiency yields the selected minimum. Empty archives and
empty proposal families satisfy the statement as well.

If the **unpruned** portfolio finishes without reserve skips, the pruned
portfolio also does: at every position its attempted paths are a subsequence
of the unpruned attempts, each with the same native cost. It uses no more
calls and has at least the reserve the unpruned algorithm had. In this
complete-family regime the full frontiers coincide, not only success bits.

With reserve skips the enumerated-family completeness conclusion is
withdrawn. Saved calls may permit later attempts which the unpruned run
could not reserve; the resulting attempted families and totals can differ.
No unconditional total-call or success monotonicity theorem between arbitrary
budget-limited runs is asserted. Every insufficient-reserve candidate stays
explicitly unknown, even if it might have stopped cheaply.

## 6. Scope and authority

The abstract soundness and finite-pruning claims above are general written
proofs; the panel and tests below are computational validation, not their
proof. Native compiler realization is inherited from the Theory279 streaming
and Theory280 paid transport arguments. The independently implemented
literal replay kernel checks the new finite evidence, but generated route
companions are not independent mathematical families.

No bound proves the presented group trivial. In particular determinant one
is only a necessary abelian condition, and the inherited determinant-one
order-60 quotient control still receives no certificate. Bounds on a finite
unchanged schedule family do not imply arbitrary AC reachability, stable AC,
normal-closure acquisition, other helper schedules, deeper coordinate
exposure, generic primitive recognition, or hard-challenge success. Failed
outputs reopen when those guards, the visible source family, boxes or native
allowance change. No Fox extension, commuting-move quotient, learned policy
or RL claim has been introduced.
