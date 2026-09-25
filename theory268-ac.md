# Theory268 AC — paid quotient transports and cost-labelled coherence

Baseline `92f9a812d3531a80878ff65ad541db0a6b7bcedf`. The main result is a
native, paid row-swap transport and a witnessed lift of row-swap quotient paths.
The small prospectively frozen search comparison changes discovery order but
does not establish overall acceleration: all arms solve12/12, the fold adds no
benefit over literal heat guidance, and guide preparation costs far more native
calls than it saves on this panel.

The [freeze](theory268-ac-freeze.json), SHA256
`8369e5dd3530746fbb03c20e851472e3754035cf69db717b01400261dad656bd`,
preceded every actual fresh-tuple comparison. [Full native evidence](theory268-ac.json)
retains paths, representative edges, fibre traces, all accepted search arcs,
paid alignment attempts, budgets and independent audits. The
[transport review](theory268-ac-transport-review.json) pins the evidence and
records theorem scope, costs and post-run hostile checks. No sibling source,
atlas, grammar or shared manifest was modified; no challenge was submitted.
`automatic_promotions=0`; main adjudication remains separate.

## 1. A native paid transposition

Let `S` be any validated fixed-rank tuple in ordinary rank two or the stable
rank-at-most-eight receiver. Fix two distinct row addresses. Call the shorter
row `r`, the other `s`, with lengths `m<=n`, and let `L` be total tuple length.
Ambient generator names do not change. The actual table operations give

```
(r,s) -> (rs,s) -> (rs,r^-1) -> (rsr^-1,r^-1)
      -> (rsr^-1,r) -> (s,r).
```

The first four arrows are right-multiplication by the other row, multiplication
by the inverse of the other row, right-multiplication, and inversion. In the
second step `s(rs)^-1=r^-1`; no commutation was used. If
`r=a_1...a_m`, the final arrow expands into exactly `m` native conjugations of
the first row by `-a_1,...,-a_m`. Since the convention is
`C_a(w)=a w a^-1`, their composite conjugates by `r^-1`. Every intermediate
free reduction is the receiver's own reduction, not an extra rewriting move.
All other rows are unchanged. If the two rows are literally identical, the
empty path already has the exact swapped endpoint; no distinct states are
identified for free.

This proves an actual certificate constructor, not just equality in a quotient.
Its bounds, including the initial state in work, are

```
A <= m+4
peak <= L+max(n,2m)
W <= (m+5)L+n+m^2+4m.
```

For the nonempty compiler, the successive total lengths are bounded by
`L, L+n, L+m, L+2m, L+2m`, followed by
`L+2(m-k)` for `k=1,...,m`. Summing proves the work bound. Cancellations can
only decrease these bounds; no minimality claim is made. Empty rows and legal
no-op atoms are included and charged.

For example `(y,x)->(x,y)` has the retained five-atom path
`[2,5,2,1,9]`, peak4 and work18. An atom cap4 or peak cap3 rejects this
particular alignment certificate. Its endpoints have the same row-swap orbit,
but orbit equality cannot supply a zero-cost ordered-target certificate.

More generally any permutation of `n` rows is a product of `d<=n-1`
transpositions, obtained from its cycle decomposition. Apply the compiler to
each addressed transposition and concatenate its certificates. If `M` is the
largest original row length, permutation endpoints retain total length `L` and
row-length multiset, so the coarse bounds are

```
A <= d(4+M),       peak <= L+2M,
W <= (d(M+4)+1)L+d(M^2+5M).
```

This is a constructive composition corollary for fixed rows, not a statement
about generator permutation, stabilization/deletion, or optimal sorting cost.

## 2. Cost-labelled naturality, not a free coherence rewrite

A row permutation `sigma` acts on inversion, multiplication and conjugation
by relabelling their **row** addresses. It leaves the ambient conjugating
generator letter unchanged. The coordinate definitions immediately give

```
sigma(apply(S,a)) = apply(sigma(S),sigma(a)).
```

Consequently a fixed-rank native path `P:S->T` transports to a native path
`sigma(P):sigma(S)->sigma(T)`. It has exactly the same atom count and total
length at every step, hence the same peak and work. For rank-changing moves,
the table removes/relabels coordinates; this fixed-frame proof does not apply.

Let `C_S` and `C_T` be paid row-swap certificates at the two endpoints. Then
`C_S ; sigma(P)` and `P ; C_T` have the same literal endpoint `sigma(T)`.
Their costs remain different data:

```
A_left  = A(C_S)+A(P)       A_right = A(P)+A(C_T)
W_left  = W(C_S)+W(P)-L(S)
W_right = W(P)+W(C_T)-L(T).
```

Peaks are maxima of the corresponding constituent peaks. Thus the square is
endpoint coherence with separately labelled path costs, not permission to
replace either side for free under a cap.

The new finite challenge checks686 such squares on all49 literal rank-two
tuples of total length at most two and all14 ordinary moves. In272 cases the
`(atoms,peak,work)` triples differ. The first retained example starts at
`(1_empty,x)` and multiplies row0 by row1. Swapping first and transporting the
move costs `(5,2,8)`; multiplying first reaches `(x,x)`, where swapping is the
identity, and costs `(1,2,3)`. This also exposes a stabilizer: the row-swap
action is not free. It is not a two-sheeted bundle over every orbit.

## 3. Witnessed quotient paths lift without forgetting the fibre

Choose the lexicographically smaller of `(r,s)` and `(s,r)` as representative.
A quotient edge must contain an actual native move at its representative
source, its canonical target, and the target orientation. The compiler rejects
an unsupported endpoint, wrong source boundary or false orientation.

Suppose the current literal state is `epsilon*rep`, where `epsilon` is either
identity or row swap. Apply the edge's move after relabelling its row addresses
by `epsilon`. Equivariance proves that the resulting literal state belongs to
the specified target orbit. Retain this actual state and recompute its
orientation for the next step. At a fixed point either orientation represents
the same state; the implementation chooses zero, rather than asserting unique
fibre coordinates or a free action.

Induction lifts every finite witnessed quotient path from a supplied literal
start. A `k`-edge lift has exactly `k` native atoms, peak equal to the largest
representative total length, and work equal to the sum of all representative
total lengths including the initial one. There is no paid swap at every edge:
the orientation is **transported**, not erased. If the terminal literal state
is the swapped desired target, append the paid transposition. Writing target
row lengths `m_T<=n_T`, the bounds become

```
A <= k+4+m_T
peak <= max(prefix_peak, L(T)+max(n_T,2m_T))
W <= W_prefix+(m_T+4)L(T)+n_T+m_T^2+4m_T.
```

If the terminal orientation is already correct, no alignment is appended.
Actual path/peak/work caps are checked against the literal certificate; a
quotient path alone cannot waive them. This theorem makes the finite fold
usable as a guarded proposal interface, not as a cost-preserving identification
of distinct native states. A folded deduplication policy can still discard a
better terminal orientation and is not proved native-cost-optimal.

## 4. Frozen exact heat/fold comparison

The reservoir consists of all576 freely reduced ordered rank-two tuples of
total length exactly five with determinant `+/-1`. Twelve least salted hashes
were selected before search, without primitive-word, unique-occurrence,
reachability or solver-success filtering. They have no literal overlap with
Theory266/267 panels, but are in the same mathematical lineage. This is not a
whole-lineage or temporal holdout.

The proposal graph is the complete induced ordinary-move slice of total
length at most five:3241 literal vertices and7092 simple undirected edges.
Native parallel moves and no-ops remain charged search actions; only the
spectral observer merges parallel edges and deletes loops. There are1629
row-swap orbits, and maximum simple degree is11.

Let `L_graph` be its combinatorial Laplacian. The guide is the exact eight-step
lazy heat polynomial

```
h = (I-L_graph/22)^8 * 1_target-orbit.
```

No floating eigenvectors or spectral-gap estimates enter. It is a bounded
spectral filter, not a reachability theorem. Equitability of row swap means
the sparse orbit recurrence agrees with the literal recurrence; this identity
is checked exactly for every vertex. Guide values are integer numerators with
common denominator `22^8=54875873536`. Zero scores are never interpreted as
native nonreachability and never used as a rejection gate.

All arms have384 online native applications and native caps
`(atoms,total length,work)=(40,5,600)`. The symbolic arm prioritizes total
length then FIFO. The guided arms prioritize descending heat numerator, total
length, FIFO. All expand actual native moves in order0..13 and retain
Pareto path-length/work labels. The folded arm deduplicates orbit keys while
retaining the chosen literal state and its orientation. Every arm is allowed
the same paid final alignment to the exact ordered target `(x,y)`.

| Arm,12 fresh cases | Successes | Online native calls | Returned atoms | Sum of certificate work |
|---|---:|---:|---:|---:|
| Symbolic length | 12 | 786 | 75 | 274 |
| Exact heat, literal | 12 | 632 | 73 | 284 |
| Exact heat, folded | 12 | 632 | 73 | 284 |

The two guided arms return identical certificates and use identical online
calls on every case: the fold adds no observed search benefit. Heat saves154
online native calls, but returns higher work on fresh-01, fresh-08 and fresh-10.
For example fresh-10 changes from56 discovery calls and certificate work12 to42
calls and work16. Discovery cost and returned proof cost are distinct objectives.

The guide requires45,374 native graph applications and69,768 folded integer
recurrence terms; an independent literal recurrence audit uses139,400 further
integer terms. These preparation/audit costs are outside the online quota and
explicit, not claimed free. Charging the graph preparation to one guided arm
on this panel gives46,006 native calls versus786 for the symbolic arm:45,220
more, before recurrence arithmetic. No all-in acceleration or amortized
benefit is established. Interpreter, heap, copying and arithmetic costs are
not equated by a native-call counter.

The nonunimodular `(x^2,y^2)` control returns no certificate in all arms, each
exhausting its capped component after56 calls. Its genuine obstruction is the
preserved abelianization `Z/2 + Z/2`, not bounded search failure. The swapped
target control uses five paid calls in every arm. A separate budget-four test
preserves its accepted partial alignment and returns no certificate.

## 5. Validation and authority

Eight unit tests cover217 new swap compilations,686 ordinary and396 rank-three
row-permutation equivariance checks, the686 paid naturality squares, fixed
points, false fibre labels, false zero-cost receipts, malformed permutations,
and native budget/peak rejection. All39 returned trial/control certificates
are independently replayed against the read-only sibling verifier with236
Fox-transport checks; five additional swap certificates add25 such checks.
Whole state traces, exact ordered endpoints, peaks, work and history digests
agree. Every returned path also round-trips through representative edge
witnesses and fibre tracking without changing its native certificate.

The paid-transposition, fixed-frame equivariance, cost-composition and finite
path-lifting statements have the derivations above. The specific paths,
counts, graph recurrences and checks are exact computational evidence. There
is no new Lean claim, Python-to-Lean bridge, complete higher-coherence
presentation, general AC result, or rank-changing transport theorem.

Reproduce without writing to the sibling:

```
PYTHONDONTWRITEBYTECODE=1 python apoly/test_theory268_ac.py -v
PYTHONDONTWRITEBYTECODE=1 python apoly/test_theory268_ac_transport.py -v
PYTHONDONTWRITEBYTECODE=1 python apoly/theory268_ac_experiment.py
```

The post-run transport challenge file is separately pinned in the review;
the frozen experiment implementation was not revised after seeing results.
No old search campaign or literature proof was replayed. No corpus intake was
needed for this local algebraic lane. Main integration owns the fresh blind
halo, corpus and other benchmark receipts.

The recurring proposal-policy lane receives exact paths, orientation debt,
caps, unsuccessful controls and preprocessing costs. At most one independent
mathematical family is added; there is no training, model-weight artifact or
RL/return-conditioned readiness claim. Strongest successor: cost-aware
representative policies that include terminal alignment debt, followed by
prospectively bounded harder tuples and fully charged amortization tests.
Rank-changing renumbering squares remain a separate native input obligation.
