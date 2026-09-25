# Theory263 — independent native-receiver review

This bounded review examines the comparison, metric-fold and leaf-tree
modules, their companion arguments, and their tests. It is advisory,
independent of the root author's construction, and not a new campaign or a
source-paper verification. The reviewer also authored the separate transport
lane; no claim of independence from that lane is made here.

## Mathematical verdict

No mathematical counterexample or false generality was found within the
stated native contracts.

For prescribed profunctor comparisons, evaluation of incoming/outgoing
equalities gives exactly the pointwise allowed sets. The transpose formula
tests all representatives through their actual coend classes. Naturality is
still checked on complete candidate maps; allowed sets alone are not treated
as a solution. Optional bijectivity is checked on the untransposed map, as it
must be. Exhaustive absence and candidate-budget interruption remain
distinct. The cost contract explicitly excludes coend and constraint-scan
cost and makes no CPU-equivalence claim.

For finite metric folds, all nonempty quotient blocks have positive
inter-block weights. Their shortest-path metric is the maximal metric making
the quotient nonexpanding. A descended observer's difference is bounded by
each raw edge and therefore by every quotient path, proving the stated
Lipschitz-graded transport equality. Distance functions attain the
reconstruction bound. The finite-real-valued observer restriction matters;
the displayed grade is not a definition for arbitrary partial-infinite
tropical functions. The note retains that restriction and does not claim the
full tropical-curve spectrum theorem.

For prescribed leaf sets, deleting the prescribed leaves leaves a tree on
the complement; their attachment choices are independent. Properness of the
leaf set and the n=2 boundary are handled correctly. This proves the direct
sum with internal prescribed-leaf edges as loops, the weighted factorization,
and the count |U|^(n-2). The empty reduced Laplacian when |U|=1 correctly has
determinant one. Signed scalar weights can cancel without changing the
combinatorial bases; no signed Pluecker or general hypergraph conclusion is
inferred. The matrix-tree elimination and independent Pruefer enumeration
agree on the tests, including signed and zero specializations.

## Added hostile and guard findings

The reviewer added one test to `tests/test_theory263_comparison.py` using a
genuine nonidentity C2 action. X is a singleton with trivial right action,
Z is a free two-point orbit, and H is the identity profunctor. A supplied
outgoing square permits both pointwise choices, but an equivariant map would
have to choose a fixed point of the free orbit. Both search routes therefore
reject all two candidate maps by naturality, with no pointwise conflicts.
Smaller budgets correctly stop without claiming absence, including the
backward residual charge. This is not a discrete-set-only calibration.

Finding G01: metric quotient validation previously materialized
`set(range(max(partition)+1))` before bounding the supplied labels. A
one-point invalid label could defeat the advertised small carrier bound by
forcing a huge allocation. The issue was reported before any source change.
The root author fixed it by requiring `max(partition)<n` first. A direct
post-fix check with label10^12 now rejects immediately with `GuardError`.
Malformed metric rational strings also reject with `GuardError`.

Finding G02 is a non-mathematical interface consistency note: the leaf-weight
parser's malformed-rational branch originally raised plain `ValueError`,
whereas the other typed guards use `GuardError`. It rejects the input rather
than accepting it. The root was notified so a search wrapper can catch the
broader exception or normalize the branch. The companion JSON records the
review snapshot and resolution state; this note does not claim a mathematical
obstruction from exception taxonomy.

## Validation and authority boundary

After the added category hostile and metric fix, the comparison suite passes
11 tests and the metric/tree suite passes14 tests. Direct diagnostics check
the extreme invalid label and malformed metric rational. The JSON pins the
reviewed module, argument and test bytes; later source edits require their
own update rather than retrospective changes to the review snapshot.

Only the comparison test and this review's files were changed by the
reviewer. All source fixes remained with the root author. There is no atlas
promotion, no source-paper authority promotion, and no whole-lineage holdout
claim. `automatic_promotions=0`.
