# Theory264 — exact ordinary/stable AC receiver and proof-carrying folds

This lane supplies an executable receiver and local theorems, not a result on
the full Andrews–Curtis conjecture. The baseline is
`fb44242d643d0ddd43301712742c1cf8492af6bd`; sibling semantics are pinned at
`a0fd6e6f52d82c93ccc06ab91d81e8fa3678256e`. The sibling remains read-only.
Exact inputs, code hashes, budgets, paths, costs, and compressed proof arcs
are in [the final receipt](theory264-ac-receipt-v2.json). The initial draft
receipt `theory264-ac-receipt.json` is retained unchanged; version two adds
the later geometric probe, boolean-cost guard, and final code pins.

## Native receiver and authority

`apoly/theory264_ac_receiver.py` independently implements signed-word
reduction and the 14 ordinary/257 stable frozen move IDs. Ordinary rank two
has the exact ordered target `(x,y)`. Stable rank at most eight has empty
target. At every stage there are exactly as many declared generators as
relators; each freely reduced letter lies in that declared alphabet.
Stabilization appends a fresh positive generator and its singleton relator.
Destabilization removes a positive singleton only when its generator is
absent from every other relator, then shifts larger generator indices.
Relator position need not equal generator index. Negative singletons must
first be inverted. General Tietze elimination, cyclic reduction, and relator
permutation are not free moves.

The existing `presentation_residual_core.py` supplies **only** integral free
group-ring arithmetic and left Fox differentiation. No old theorem or search
hit supplies a native AC path. All 424 ordinary and 424 stable published
training certificates independently replay with exact target, length, peak,
and cumulative-work agreement. This is implementation conformance, not 848
new discoveries or independent holdouts. No scored problem was searched or
submitted. Initial alphabet and budget checks here are deliberately stricter
than the sibling's manifest-trusting replay wrapper.

## Local mathematical arguments

For a tuple `r` in a group, write `N(r)` for its normal closure. Inversion
preserves `N` because membership in a subgroup is inverse-closed. Replacing
`r_i` by `r_i r_j`, with `i != j`, preserves it: the forward inclusion uses
multiplication, and the reverse reconstructs `r_i=(r_i r_j)r_j^-1`, while
`r_j` is unchanged. Multiplication by `r_j^-1` has the analogous reverse.
Conjugation preserves it because normal subgroups are conjugation-closed;
the inverse conjugation gives the reverse inclusion. These statements do
not rely on the presented group being trivial.

For stable insertion, the group homomorphism sending the fresh generator to
the identity and retaining old generators descends through the new normal
closure. Inclusion of the old generators descends in the other direction.
Both composites fix their quotient generators, since the fresh singleton is
one in the quotient. Thus the two presented groups are isomorphic. Legal
deletion is the inverse construction after the explicit order-preserving
generator relabeling. This argument explains why occurrence absence in the
other relators is load-bearing; a singleton in one row alone does not permit
arbitrary column/row deletion. The stable isomorphism argument is a written
mathematical proof, not claimed as part of the Lean kernel.

For the left Fox derivative, with relator rows and generator columns,

```
D(r^-1)   = -r^-1 D(r),
D(r s)    = D(r) + r D(s),
D(c r c^-1) = D(c) + c D(r) - (c r c^-1) D(c).
```

These follow from `D(uv)=D(u)+uD(v)` and `D(1)=0`. They hold in the integral
group ring of the **ambient free group**, before presentation quotient or
abelianization. Stabilization inserts a last unit block into the Jacobian.
Under legal deletion, all undeleted relators avoid the removed generator;
their corresponding derivative column is zero, the singleton row is a unit
row, and relabeling transports every retained coefficient. The executor
compares each transported matrix against direct differentiation. The frozen
panel has 838 exact transport comparisons, including noncommuting words and
all legal stable moves on standard states of ranks zero through eight.
These are local transport identities, not AC-distinguishing invariants.

## Macros, representative lifts, and exact cost

A certificate stores receiver, literal source and target, atomic move list,
atomic length, peak total word length, cumulative work, and a digest of the
entire state trace. Every stored field is reconstructed before acceptance.
The cost is `W(p)=sum_{k=0}^m total_length(state_k)`, so concatenation obeys

```
length(p;q) = length(p) + length(q),
W(p;q) = W(p) + W(q) - total_length(shared_endpoint).
```

Every macro counts its **expanded atomic** length and every intermediate
word. A fold supplies actual paths `l_x:x->rep(x)` and `l_y:y->rep(y)`.
Given `e:rep(x)->rep(y)`, its lifted native edge is
`l_x ; e ; reverse(l_y)`. Native endpoints and receivers must match exactly.
An endpoint shadow cannot replace either lift. The implementation refuses
to reverse rank-changing paths without an additional addressed relabeling
witness; it does not silently choose one. The recorded example joins a
conjugated tuple to an inverted tuple through two explicit ordinary moves.

Search uses literal tuples as keys. Every accepted edge, including duplicate
routes, is retained in a losslessly compressed proof-arc list. Scheduling
retains a Pareto set of atomic-length/cumulative-work labels per exact state;
one shorter but more expensive prefix does not erase an affordable prefix.
The recorded label set is a search view, not a quotient proof.

## Equal-budget probe: negative ranking result retained

The frozen probe uses six generated reversible toy scrambles and the first
three disclosed Miller–Schupp training instances. Each arm receives 256
atomic-application probes and the same `(path,word,work)` caps `(16,32,256)`.
Both prioritize current total word length with FIFO ties. The proposal arm
also tries the distinct adjacent move pairs from `ms-train-0001`; a pair is
only a proposal until its charged exact replay supplies a native edge.
Every attempted atom, including invalid moves and macro interiors, counts.
Final certificate replay is separately disclosed, not hidden in the search
budget. The unit is atomic checker calls, **not** equal wall time or total
word-operation CPU cost.

Both arms solve all nine frozen cases. The template arm is never cheaper in
atomic probes: it ties the identity and first training example, and spends
more on the other seven. It sometimes returns a longer path. This is useful
negative evidence against treating candidate macro volume as performance.
All paths and source exposure remain recorded. There is no temporal or
whole-lineage holdout; the effective independent family count is at most two,
not nine and certainly not 848. No model or reinforcement training is run.
A one-probe hostile test stops partway through a two-atom macro and rejects
its completion. Every bounded stop names caps and reopening conditions.

Thirteen recorded hostiles reject ordinary stabilization, three illegal
deletion forms, cyclic/permutation fake targets, cost/boundary lies, path
and work overruns, bool move IDs, initial overruns, and a missing fold lift.
Additional unit controls reject bool costs, undeclared letters, malformed
states, and forged history digests.

## Geometric calibration, added after the first search receipt

This additional probe was requested after the initial bounded-search result;
it is not presented as a prospective search success. The ribbon theta graph
has two vertices and three edges. With half-edge pairing `(0,3),(1,4),(2,5)`,
vertex rotations `(0,1,2),(3,4,5)` give one face of `sigma alpha`, hence
`chi=2-3+1=0` and orientable capped genus one. Reversing the second rotation
to `(3,5,4)` gives three faces, `chi=2`, and genus zero. The abstract graph
is unchanged and planar. Thus abstract planarity does not certify the
supplied rotation structure, much less arbitrary presentation thickenability.

A positive native example uses triangles `(0,1,2),(0,3,4)` at planar
coordinates `0,(1,0),(0,1),(-1,0),(0,-1)`. Both oriented double areas are one;
the triangles lie in opposite closed quadrants and intersect only at zero.
The edges `01,12,03,34` form a connected four-edge tree on five vertices.
Collapsing this tree in the cellular presentation leaves oriented chords
`02,04`. The two literal triangle boundary words are `x^-1,y^-1`, and native
move IDs `(0,1)` give the exact ordinary target. This is an explicitly embedded
PL 2-complex calibration, not a hard AC instance or an arbitrary embedding
recognition algorithm. Its full coordinates, rotation permutations, face
cycles, tree, words, and atomic certificate are retained in the receipt.

## Verification and remaining debt

Run the standard-library tests and deterministic receipt generator:

```
PYTHONDONTWRITEBYTECODE=1 python apoly/test_theory264_ac_receiver.py -v
PYTHONDONTWRITEBYTECODE=1 python apoly/theory264_ac_experiment.py
./lean-env.sh lake env lean EnvLean/Theory264AC.lean
```

The ten unit suites pass. The receipt checks 2,327 frozen move transitions
or rejections. `EnvLean/Theory264AC.lean` proves ordinary normal-closure
preservation, preservation along supplied typed paths, and additive path
length. The audited theorem dependencies are only `propext`,
`Classical.choice`, and `Quot.sound` (length uses only `propext`), with no
`sorryAx`. It does not formalize the Python reducer, Fox implementation,
stable moves, or a concrete Python-to-Lean certificate bridge.

Missing producers remain explicit: no triangulation/Pachner-to-stable-AC
compiler, no whole-conjecture termination or obstruction theorem, no free
quotient shortcut, no proof that spectral/Ricci features are AC invariants,
and no empirical learned-policy advantage. `automatic_promotions=0`.
