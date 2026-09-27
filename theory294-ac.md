# Theory294 native cyclic-stripping search branch

The native macro is implemented and fully charged, but it gives no solve
gain on this frozen panel. At budgets2048/8192/32768 both the atomic-only
baseline and native-strip arm certify0/1/1 of the four fresh cases. Both
leave all ten inherited cases unresolved at every budget. The single fresh
case solved at the upper two budgets is `fresh-3` in both arms. No policy
is made default and no panel replacement or outcome-driven retuning occurred.

The frozen design and source panel precede execution. Four new unimodular
sources are signed-orbit-disjoint from all earlier designs listed and
hashed in `theory294-ac-design.json`. Inherited cases are explicitly not
fresh. Unimodularity remains a necessary abelianization guard, not a
triviality theorem. Offline source generation is common to both arms and
disclosed outside online costs.

## Actual construction and native certificate

For a freely reduced relator w=a v a^-1, conjugation by a^-1 is one of the
fourteen ordinary legal AC moves and freely reduces to v. Repeating while
the endpoints are inverse, first on row0 then row1, yields a finite literal
native path. Each atom decreases total relator length by2. No cyclic-word
equivalence, free basis change, row permutation or stabilization is treated
as free. This operation appeared in Theory279/285; the new experiment is
its paid successor-branch integration into the fixed prefix-DAG search,
not an assertion of new group-theoretic machinery.

The macro records every intermediate DAG state and ordinary move. The
shared queue receives only its final state, while all fourteen ordinary
successors remain available from the original state subject to the same
budget. Every intermediate length contributes to native path-work and
every atom to depth. Interior states are not silently marked globally
seen. Direct cap tests cover depth, peak and intermediate path-work stops.

The synthetic constructor control

    ((2,2,1,-2,-2), (1,2,-1))

uses native move IDs(9,9,11) and reaches the exact ordered target((1),(2)).
Its total lengths are8,6,4,2, so the certificate has3 atoms, peak8 and
work20. The macro never substitutes a final-state-only work estimate of10
for this full trace. Ordinary uncached execution and replay plus a distinct
replayer validate the certificate.

## Paid outcomes and limits

Both arms use the same runner, canonical prefix DAG, literal state
deduplication, length/depth/atomic-path queue priority, input+4 peak window,
depth96 and path-work8192 caps. A necessary adapter test proves the new
atomic arm's status, phase costs, event digest and certificate agree with
Theory293's length arm on a synthetic input at three budgets. Historical
benchmark runs were not replayed merely as a trust ritual.

| budget | fresh solves atomic / macro | inherited solves atomic / macro | fresh modeled work atomic / macro |
| --- | --- | --- | --- |
| 2048 | 0 / 0 | 0 / 0 | 8191 / 8189 |
| 8192 | 1 / 1 | 0 / 0 | 30693 / 30898 |
| 32768 | 1 / 1 | 0 / 0 | 104422 / 104622 |

Totals near an exhausted budget can differ by the last indivisible event;
these are not evidence of a speed benefit. The macro admits2/2/3 fresh
branches and4 inherited branches at the three budgets, without increasing
certified solves. Its phase costs include word reads, endpoint tests, atom
planning, cap checks, actual native DAG transitions and trace storage.
Budget-interrupted macro attempts leave their already incurred costs in
the phase ledger; completed-attempt macro counters intentionally exclude
that interrupted attempt and say so in the receipt.

Four emitted certificates receive both native and independent post-run
replay. Nineteen recorded macro samples receive independent trace replay;
the receipt discloses additional review steps separately from online search
budgets. Online success already pays original-source uncached execution,
uncached replay, trace checks and certificate construction using the
completion reserve. A target without reserve is not a certified success.

Tariffs are a declared deterministic event model, not measurements of
primitive RAM steps or CPU time. Heap/hash internals remain outside the
model. Literal-state deduplication is also a finite-search design choice,
not a proof that every resource-superior alternative history is preserved.
No finite no-solve establishes an AC obstruction or says other native
macros cannot improve the search. Reopening conditions are a predeclared
different macro, representation, deduplication policy or larger budget.

Thirteen unit tests pass, including exact macro expansion, all signed first
letters/both rows, zero/paid budgets, phase-ledger conservation, all three
resource cap guards, baseline adapter equality and full frozen-panel
freshness/reproduction. `automatic_promotions = 0`.
