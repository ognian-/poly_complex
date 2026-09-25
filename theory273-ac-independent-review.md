# Theory273 — independent AC paid-alignment review

Advisory skeptical review; `automatic_promotions = 0`. Baseline
`9818c18f346d2bcf818899c29c0610f5afb654ae`. Reviewed the actual new
implementation, experiment driver, nine-test suite, prospective design,
freeze, raw outcomes, test receipt and synthesis. The companion JSON pins
these artifacts and retains the fresh bounded replay's complete states.

## Verdict

No blocking error found in target alignment, paid native costs, call ceilings,
finite-cap status semantics or the bounded negative synthesis. Independent
selection reconstruction reproduces the exact fresh panel. The data support
**no extra solved case and no selected-cost improvement over unsigned-eight**
for this particular all-workers policy. They do not support a general negative
claim about signed alignment, AC, alternate scheduling or larger caps.

No full experiment or test-suite rerun was performed. The review made exactly
ten fresh native word steps for one non-involutive signed worker. The original
recorded 499,728 native calls remain unchanged; including this separate review
gives 499,738. One exploratory read-only Node command had a syntax error before
execution; it made no native steps and was not an experiment.

## 1. Literal target and inverse boundary alignment

The native alphabet has fourteen moves: two row inversions, four right
multiplications with both signs, and eight single-letter conjugations.
Words are freely reduced after every step. The target is the exact ordered
positive pair ((1),(2)), not a signed or row-permuted orbit.

The implementation searches F_g(source)→T and transports the resulting path
using g inverse. The inverse formula permutes the signs along the inverse row
permutation. This matters for swapped mixed-sign actions, which are not
self-inverse. B_g, consisting only of row permutation and ambient signed
renaming, conjugates each native move to one native move; output row
inversions are supplied by separate literal prefix and suffix blocks.
The code's uncorrected move map implements B_g, not the non-equivariant F_g.

Thus the literal return word is J_(g^-1), B_(g^-1)(P), J_(g^-1).
During its middle portion the endpoint may be mixed-sign B_(g^-1)(T);
this is not accepted as the search target or used as a quotient target.
Every interior worker still searches to positive T. Its only state quotient
is the target-fixed unsigned C2 action. The six other signed actions are
never used as native state-merging keys.

Both inversion blocks are retained, even if adjacent inversions could cancel.
For q negative rows they add 2q atoms and q*(Lsource+2) work. They preserve
peak length. This is why simply transporting with g instead of g inverse,
or omitting boundary states from work, would fail.

## 2. All resource charges and finite-cap meanings

The interior caps are A=7-2q, B=10, W=58-q*(Lsource+2).
The reserve 2*A_inner+2q pays for an interior replay and a full literal
lift replay. Search calls, including rejected endpoints, consume the remaining
worker quota. Instrumentation wraps the actual native apply function around
the complete arm invocation and compares its count to the ledger.
Single-arm search reserves one final replay; both portfolio arms reserve two.

The scope is equal **ceilings**, not equal consumed calls. Every portfolio
worker receives 1024 calls, all eight run, unused allowance is not reallocated,
and success does not stop other workers. Signed source transformations and
canonicalization are non-native computation, reported separately; local wall
time includes their runtime. Native-call equality is not total-operation
or wall-time equality.

Only full-cap exhaustion by the identity worker may produce the arm-level
capped-infeasible status. Exhaustion of a sign worker with reduced interior
caps cannot do so. Hitting an online quota produces budget_stop. The three
unresolved fresh cases are quota stops, not capped infeasibility certificates.
The tiny unmerged oracle tests do not supply a full-cap negative oracle.

The engine retains (atoms,work) Pareto labels within C2 state orbits and enforces
peak caps on every actual step. Peak does not need an additional dominance
coordinate when every retained path already satisfies the same fixed peak cap
and the symmetry preserves subsequent lengths. Its priority is a heuristic;
the selected positive path is not asserted shortest or minimum work.

## 3. Fresh selection and exact historical-overlap scope

A separately implemented read-only JavaScript enumeration rebuilt freely
reduced words of total length eight, the unimodular exponent-sum filter,
all eight signed source actions, numeric lexicographic orbit representatives,
the fixed salt/hash order and first-per-orbit selection. It made no native
move applications.

It reproduces 10,560 raw presentations, 10,264 eligible literal presentations,
1,321 eligible signed orbits, all twelve selected sources and every selection
hash. The 110 frozen excluded orbits equal the recursive explicit-source
collection from Theory265–272 freezes plus calibration. All 26 frozen
dependency hashes match current bytes.

A schema-sensitive follow-up checked older data that the generic collector
does not read as explicit source fields. Theory265's freeze is parameterized
polygon data; its three outcome versions contain no selected-source overlap.
The only rank-two source orbit there outside the exclusion set is T itself,
which has total length two and is outside the length-eight candidate pool.
All 44 Theory269 excluded-literal-source entries are already covered by the
frozen exclusion set. No new search was needed for these checks.

This certifies novelty relative to these **recorded historical source orbits**,
not a whole-trajectory or whole-lineage holdout. It does not prove the new
states never appeared among historical search intermediates or every earlier
test. The algorithm, resource design and theorem are openly inherited; the
experiment is conditioned, not a claim of blind discovery.

Hashes and append-only installation establish current source integrity and
reconstructibility. They do not independently prove absence of all unrecorded
runs: the build's invocation counters are supplied constants, not an external
execution audit log. The one-freeze/one-build/no-retuning chronology remains
the author's campaign record, not a fact established solely by this reviewer.

## 4. Receipt reaggregation and signed/unsigned attribution

I independently reaggregated worker native-call categories, allocations,
unused quotas, transformed sources, inverse actions, measurement core hashes,
and retained certificate costs. All 144 measurements agree with their core
outcomes. All 164 retained interior/literal audit pairs have coherent recorded
state-count, peak and work arithmetic. This checks the retained histories'
arithmetic; only the bounded example below received a new transition replay.

| Arm | Fresh successes | Fresh calls, one repetition | All measured calls | Audit calls |
| --- | --- | --- | --- | --- |
| C2 single | 9/12 | 26,736 | 106,185 | 130 |
| Unsigned eight | 9/12 | 40,648 | 157,680 | 1,032 |
| Paid signed eight | 9/12 | 63,428 | 224,976 | 566 |

The retained certificate counts are 12,96,56 respectively. Sixteen paid
certificates on fresh cases have nonzero boundary cost. All eight-worker
control duplicates are exact repeats, not independent evidence.

All 48 selected minima agree with the declared ordering
(atoms,work,peak,word,worker-index). The only differing fresh selected cost
is fresh-01: single (7,8,43), both portfolios (6,8,34), word
(1,4,0,3,1,4). Its selected worker is the unsigned swap in both portfolios.
The signed mechanism receives no credit for that improvement.

All pairwise fresh solved sets are identical. The ~2.37 fresh-call ratio
paid/single is an observation about running this exact all-workers schedule,
not an intrinsic complexity comparison. Timing and traced Python memory
retain the disclosed local-instrumentation and serial-execution limitations.

## 5. Fresh bounded native replay of the inverse-action boundary

Chosen example: fresh-00, paid worker index5, with

    source = ((2,1,-2),(1,1,-2,-1,-1)),
    g      = ((1,0),(1,-1)),
    g^-1   = ((1,0),(-1,1)).

The fresh JavaScript native kernel imports neither the author receiver nor
the inherited audit kernel. It implements word inverse, free reduction, right
multiplication and signed conjugation directly. This is a separate
implementation check, not a new independent mathematical lineage.

The interior word (8,8,11,0) starts at
((-2,-2,-1,2,2),(1,2,-1)) and has state lengths 8,6,4,2,2.
It reaches literal T with (A,B,W)=(4,8,22).

The lifted word (0,11,11,9,1,0) starts at the original source and has state
lengths 8,8,6,4,2,2,2. It reaches literal T with (A,B,W)=(6,8,32).
Both full state digests match the receipts. The exact additional cost is
two atoms and ten work, q*(8+2), and both replayed paths satisfy their caps.
All ten reviewer-native steps are separately accounted above.

## 6. Bounded conclusion and reopening

The implemented paid endpoint alignment is valid in the unchanged native
receiver. The frozen portfolio gives no fresh-case or selected-cost gain
over its unsigned control, while retaining genuinely signed certificates.
Three quota stops remain. Alternative allocations, stopping rules, caps or
panels require new freezes; this test does not rank them.

No optimality, unrestricted infeasibility, signed native graph symmetry,
signed quotient, learned-policy benefit, statistical significance or standing
benchmark discharge is supported. No code, freeze, existing receipt, source
mirror, atlas or grammar was changed by this review.
