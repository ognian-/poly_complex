# Theory267 — exact AC domains, witnessed exposure, and native path geometry

Baseline `adbdfe6c2d8649c8313ca526bf6851d23c9f1c9c`. This is a bounded
Andrews–Curtis lane, not associative/commutative rewriting. The prospective
[input freeze](theory267-ac-freeze.json) has SHA256
`a1a50bfcc5ad369d9be5e7f09da5f6cbb01a09f5d35cba805138a3e347bcba25`.
It preceded all comparison runs. The complete [v2 evidence](theory267-ac-v2.json)
pins local kernels, source inputs and the read-only sibling verifier and move
tables. No challenge was opened, searched or submitted; no sibling was changed.
No atlas or grammar changes are made by this advisory lane;
`automatic_promotions=0` and main-agent receiver-local adjudication remain.

The initial [receipt](theory267-ac.json) is retained, not overwritten. Its
mask/compiler counters omitted the second validation-letter pass (alphabet
checking after free reduction). V2 charges both actual traversals. The
mathematical masks, frozen inputs, quotas, proposal ordering and every
successful certificate are unchanged; the bounded masked-stop trace and
named-operation totals use V2. Another retained implementation failure counted
64 outgoing expansions instead of 64 acquired states, inadvertently allowing
extra depth-limit leaf scans. The implementation now counts every acquisition
state; the initial `fresh-10` miss and its 201 scans are disclosed, not used as
valid evidence under the frozen 64-state cap.

## 1. Exact legal masks are domain theorems, not search caps

A state is the literal ordered freely reduced tuple on its declared alphabet.
The native receiver validates this type first. On `ac-r2-v1` all fourteen
table rows are legal, including a move whose freely reduced endpoint is the
same state. On `sac-r8-v1`, with current rank `n`, the exact conditions are:

| Native move | Necessary and sufficient legal-domain condition |
| --- | --- |
| Invert row `i` | `i<n` |
| Multiply row `i` by row `j` with the table's sign | `i<n` and `j<n` |
| Conjugate row `i` by letter `a` | `i<n` and `abs(a)<=n` |
| Stabilize | `n<8` |
| Delete row `i` | `i<n`, row is the positive singleton `(g)`, and no other row contains either sign of `g` |

Proof is a complete case split on the frozen native `apply` implementation.
In each rank-preserving case no further precondition exists: empty words,
negative singletons, and length-increasing endpoints do not invalidate those
operations. For deletion, count occurrences of each absolute generator across
the tuple. Once row `i` is the positive singleton `g`, the other-row absence
condition is exactly `count[g]=1`. Deletion then performs the native addressed
row removal and generator renumbering, not arbitrary Tietze elimination.
Stabilization has precisely the rank-eight bound. This proves both directions
of `mask[m] iff apply(state,m) is defined` for every validated state, not merely
for the finite tested states.

In particular, if `d` is the number of deletable singleton rows, the stable
mask has exactly `4n^2-n+1_(n<8)+d` true entries. At rank zero only
stabilization is legal; at rank eight the rank guard still matters. A native
mask never looks at path, length, cumulative work or search history.
Consequently a legal action can be rejected later by a cost cap without
changing this theorem. No-op moves remain legal and are charged if attempted.

The implementation computes all support counts in one pass and evaluates the
14/257 predicates in native order. Its exact named preprocessing cost is
`3L+T` letter visits/predicates, where `L` is total input word length and `T`
is table size: `2L` for the existing validator's free-reduction and alphabet
passes, `L` for support counting, and `T` predicates. Tuple setup, arithmetic,
table construction and Python overhead are not claimed to be included. This
is an operation ledger, not a runtime complexity constant or CPU measure.

Independent sibling conformance covers **62,965 stable move checks** on 245
states (all 217 rank-two states of total length at most three plus rank 0–8,
positive/negative/empty/shared-generator fixtures). There are 6,415 legal and
56,550 illegal cases. Another 3,038 ordinary applications cover all fourteen
moves on the 217 states. Endpoints agree with the independent verifier for
every legal action. Malformed states are rejected before masking.

## 2. Native prefixes extend the unique-occurrence producer

Let `P` be an explicitly checked rank-two native path from literal source `S`
to `T`. If `T` satisfies Theory266's determinant-`±1`, unique-occurrence
condition and its acquisition succeeds within its stated caps, that theorem
acquires an ambient-free-group unchanged-row witness. Theory265 expands each
factor into paid conjugations, multiplication and restoration; checked
singleton clearing then ends at the empty stable target. Concatenating `P`
with this stable certificate `C` is a native stable certificate from `S`.

This is a producer-closure statement, not an inference from quotient
equivalence. Every prefix atom is one of the actual first fourteen native
rows. In particular there is no free cyclic reduction, row permutation,
column operation, arbitrary defining relation, or invented Tietze step.
Ordinary prefixes embed into the stable table, but the final target is empty:
no ordinary rank-two trivialization is inferred.

If lengths include their own initial state, exact composition costs are

```
A(P C) = A(P) + A(C)
peak(P C) = max(peak(P), peak(C))
W(P C) = W(P) + W(C) - total_length(T).
```

The last formula subtracts the shared boundary only once. It follows by
partitioning the concatenated state list. Compiler guards include the already
spent prefix path length and work; final replay independently rechecks all
three quantities. Failed compiler atoms and unsuccessful acquisition scans
consume their respective quotas too. Prefixes to failed candidates, all
accepted search arcs (including duplicates), complete factor lists,
intermediate substitutions, emitted native paths, and negative stops remain
in the receipt.

The producer searches prefixes in native table order, total-length priority
and FIFO ties, with exact-state Pareto deduplication on path length and work.
It attempts acquisition on each popped state, including depth-limit leaves;
it visits at most 64 such states and uses at most three prefix atoms. These
are bounded construction caps, explicitly distinct from native legal masks.

One new example is the bare input

```
(x^-1 y^3 x^-1, x^-1 y x y x^-1).
```

Neither row initially has a unique-occurrence generator. The native prefix
`[6,10,3]` conjugates the first row by `x`, conjugates the second by `x`, then
multiplies the first by the second's inverse. Its exact endpoint is
`(y^2 x^-1 y^-1, y x y x^-2)`. Now `x` occurs once in the helper, yielding
the acquired defining word `x=y`. The other row is projected by exactly
checked factors through `y^3 x^-2`, `y^2 x^-1`, and `y`. The full retained
stable certificate has 38 atoms, peak total length 13, and work 266.
Searching the prefix consumed 252 native attempts; compiling the 35-atom
suffix consumes 35 more, not just the three atoms on the winning prefix.

## 3. Frozen comparison and honest cost boundary

The panel contains the twelve least salted SHA256 raw ordered pairs from
all 22,592 determinant-`±1` pairs of freely reduced lengths four/five.
The salt is frozen in the recipe. No pair was selected by unique occurrence,
native solvability, or eventual method success; no authored native paths were
input. There is no literal overlap with Theory266's panel, but it is the same
mathematical lineage, not a whole-lineage or temporal holdout.

All three arms receive the same literal tuple. They share 4,096 attempted
native applications, 16,384 named-operation charges, and native
`(path,total-length,work)` caps `(300,180,20000)`. Raw enumeration attempts
all 257 rows; exact-masked enumeration omits precisely the undefined ones;
exposure uses checked rank-two prefixes plus acquisition/compilation. Named
charges cover each native attempt, exact mask preprocessing, the acquired
witness's named scans/reductions/equality operations, the compiler's separate
witness validation and its accumulator-size measurement reductions.

These are equal **declared quotas**, not equal CPU or total Python work.
Raw `apply`'s internal loops, ordinary copying/arithmetic, input validation
outside the explicitly metered phases and interpreter overhead are not
counted. Final replay, independent sibling replay and Fox audit are separately
reported outside proposal quotas. Changing the unit weights can change which
cap binds; native-call reductions alone do not establish overall speedup.

Raw baseline succeeds on **7/12**, masked baseline on **11/12**, and exposure
on **11/12**. Exposure acquires three initial guard misses, `fresh-00`, `-02`
and `-03`; their winning prefixes have lengths one, three and one. The other
eight exposure successes already meet the initial producer guard.
`fresh-10` is unreturned by all three frozen arms. Both supplied nontrivial
controls correctly lack an exposure certificate, one with abelianization
`Z/2 x Z/2` and the other with the independently rechecked nonidentity
degree-five permutation image of order 60. Their obstructions come from those
exact certificates, not from bounded search failure.

Where raw and masked baselines both succeed, they return the same native
certificate. Masking removes hundreds of invalid attempted calls but uses
**more named charges** on each shared success because preprocessing is paid.
The masked arm reaches additional states before its native quota; this is a
specific resource-allocation result, not a universal search improvement.
The exposure certificates are longer than all corresponding masked-baseline
certificates; a low discovery budget and a short returned proof are different
objectives. Full per-instance counts and all native traces are in V2.

## 4. A first native higher-coherence layer

For a fixed-rank native move `a`, let `W(a)` be its changed row and `R(a)`
the rows read to compute it. Inversion and generator-letter conjugation read
only their own row; multiplication reads target and source. If

```
W(a) intersect R(b) = empty = W(b) intersect R(a),
```

the two length-two native paths `a;b` and `b;a` have exactly the same literal
endpoint. Proof: neither first operation changes any input read by the other;
the two affected coordinates are distinct, and all other coordinates remain
fixed. Free reduction is applied to the same input word in either order.
This supplies actual checked square 2-cells. It is not a fixed-frame theorem
for stabilization/deletion, whose addresses and alphabets change.

The finite pilot checks all 50 ordered independent ordinary move pairs on
217 states: **10,850 square identities**. A rank-three square additionally
checks two multiplications sharing an unchanged read-only helper, showing
that disjoint read supports are unnecessary. Representative squares receive
independent sibling and Fox audits.

A genuine critical overlap occurs for `M: r0 -> r0 r1` and inversion `I` of
row 1. Starting at `(x,y)`, `M;I` ends at `(xy,y^-1)`, while `I;M` ends at
`(xy^-1,y^-1)`. They do not commute. There is nevertheless an exact typed
repair: `M;I = I;M_minus`, where `M_minus` multiplies by the current source
row's inverse. Algebraically `(r s,s^-1)=(r (s^-1)^-1,s^-1)` for arbitrary
ambient free-group rows. Both sides and the failed unmodified square are
preserved. This is neither global confluence nor a complete presentation of
the AC path groupoid.

Endpoint coherence does not erase cost. At source `(xy,y)`, inversion of row
0 and conjugation of row 1 by `x` commute, but their ordered paths have work
11 and 13. For any two commuting fixed-row moves the work difference is
the difference between their intermediate total lengths. Thus a higher cell
must carry each representative path's own work/peak labels; it cannot license
an uncharged replacement under a work cap.

## 5. Exact bounded move graph and equitable fold

The graph contains **all 217 literal ordered rank-two states of total word
length at most three**, with every ordinary move whose endpoint stays in
that slice. Every directed native arc, including loops, is retained with its
move id. For the spectral pilot only, parallel arcs are merged and loops
removed to obtain the undirected simple graph with 348 edges. Reverse
native witnesses exist for every edge because every ordinary move has a
rank-preserving inverse. This graph is an explicitly bounded observation,
not a quotient receiver or a replacement state space for search.

Orient edges by vertex index and form incidence `B`; with degree diagonal
`D_graph` and adjacency `A`, the exact rational/integer identity is
`L=B B^T=D_graph-A`. For every real vector `f`,

```
f^T L f = sum_{edges {i,j}} (f_i-f_j)^2 >= 0.
```

Consequently its kernel consists exactly of vectors constant on connected
components. The receipt lists 28 components and checked native spanning
forests. Their indicator vectors are killed by `L`; each forest contributes
`|component|-1` independent incidence columns, so rank is exactly 189 and
kernel dimension 28. `trace(L)=696` and `trace(L^2)=3312` are exact. No
floating-point eigensolver or spectral-gap estimate is involved. Components
of this finite induced slice do **not** imply nonreachability in the full
native graph: a connecting path may leave the length cap.

Literal row swap is an automorphism of this bounded unlabelled graph because
it permutes the fourteen native move types and preserves total length. It
does not become a free native move. Its 111 vertex orbits form an equitable
partition. Let `P` be the orbit-indicator inclusion matrix and
`D_fold=P^T P`, the diagonal matrix of orbit sizes. Define `Q` by counting
signed Laplacian entries from a representative vertex into each orbit.
The exact checked identities are

```
L P = P Q,
D_fold Q = Q^T D_fold,
(P z)^T L(P z) = z^T D_fold Q z.
```

Proof of equitability: the row-swap automorphism bijects neighbors in each
invariant orbit, making the counts independent of representative. The first
identity follows coordinatewise. Multiplying it by `P^T` and using symmetry
of `L` proves the second; the third is its quadratic form. `Q` need not be
symmetric in unweighted counting measure; it is self-adjoint for the
`D_fold` inner product. If `Qz=lambda z`, then nonzero `Pz` is an actual
`L` eigenvector, so the quotient spectrum is included in the finite graph's
spectrum. This statement concerns this finite rational matrix only.

For the frozen exact vector `z_k=k mod 7-3`, all three energies agree and
the exact Rayleigh quotient is **2866/841**. This is an identity check, not
an optimized eigenvector or a search policy. The fold has no asserted native
representative lifts and is never used to identify AC states. No spectral
nonreachability, infinite-graph spectrum, Ricci flow, or spectral acceleration
claim is made.

## 6. Validation, authority and successor

The tests verify the prospective freeze and disjoint literal panel, exact
mask conformance, malformed and cost-cap hostile cases, charged acquisition
equality with the necessary Theory266 kernel, strict native/named quotas,
the leaf-count regression, combined prefix/compiler path limits, raw-baseline
equivalence with Theory264, squares, overlap and exact graph identities.
All 29 successful comparison paths are independently replayed by the sibling,
with whole-trace, endpoint, peak and work agreement and **524 exact Fox
transport comparisons**. Seven two-atom higher-cell representative paths add
14 further Fox comparisons. This checks transport, not a Fox obstruction to
AC. No new Lean theorem or Python-to-Lean bridge is claimed.

Reproduce without writing to the sibling:

```
PYTHONDONTWRITEBYTECODE=1 python apoly/test_theory267_ac.py -v
PYTHONDONTWRITEBYTECODE=1 python apoly/theory267_ac_experiment.py
```

Authority classes remain separate: mask-domain and prefix-composition lemmas,
frame/critical-overlap equations, and Laplacian/fold identities have the
written derivations above; actual finite matrices, paths and counters have
exact computational evidence; these are not kernel-checked formal claims.
The recurrent policy lane receives typed trajectories, masks, rejected guards
and bounded stops. Generated paths are at most one independent successful
mathematical family, not eleven training examples. No model, RL or
return-conditioned training is enabled; whole-lineage/temporal holdouts and
training readiness remain absent. Main-campaign integration owns fresh halo,
read-only corpus intake and authoritative publication; this local lane imports
no literature theorem and changes no unrelated benchmark client.

The strongest successor is a cost-labelled native path 2-complex: extend the
fixed-frame squares to carefully addressed rank-changing critical pairs,
while retaining actual path costs and guarding any representative lifts.
Spectral/fold calculations may rank bounded proposals only after comparable
checker-budget testing. A broader prefix or witness grammar may reopen
`fresh-10`; neither a finite miss nor a disconnected bounded graph is a
mathematical obstruction. General witness acquisition, ordinary/stable AC,
native lifts for row-swap folds, arbitrary Tietze/handle/Pachner compilation,
and complete higher coherence remain open to this packet.
