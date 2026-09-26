# Theory281 AC — independent paid-prefix and archive review

Advisory review by the solid-lane author, independent of the AC author.
Verdict: the paid accounting, finite-archive theorem and bounded-family
selection claim are sound under their printed guards. The new evidence
supports the two cap-recovery examples and the generic-panel null result.
No unrestricted AC result or general performance improvement is admitted.
Main owns adjudication; `automatic_promotions=0`.

## Proof and implementation boundary

For one attempted native path, the inherited emitter increments its call
counter once per actual literal atom, including no-ops and the first
cap-violating atom. It reserves two calls per emitted prefix length. The
new wrapper replays a stopped prefix under its *observed* box, recording a
prefix receipt rather than relabeling it a solved certificate. Successful
paths already receive complete target-checking replay. Thus an attempt
with k executed atoms costs exactly 2k author calls. A portfolio's prior
2A reserve suffices for all its executed prefixes, and summing the disjoint
attempt costs proves the printed global allowance inequality.

The resource vector includes the source length: peak is the maximum over
all states, and work is their sum, including both endpoints. Their
monotonicity under extending one path justifies first-violation rejection
of that path. It does not reject another coordinate path. The source must
already satisfy the initial caps. Insufficient full replay reserve is
correctly marked as unknown, not a mathematical path obstruction.

For a finite verified archive, repeatedly replace a dominated certificate
by a strict predecessor. The finite descent ends at an undominated member
which remains feasible in every coordinatewise upper box containing the
original. Strict dominance improves the author's `(A,W,B)` lexicographic
rank, so it cannot delete its feasible minimum. Distinct equal-cost paths
must remain because of the final path tie-break; the implementation does
retain them. Repeated paths may be deduplicated only because valid literal
certificates for the same source and path have identical resource vectors.
This is why `frontier` is not a verifier for arbitrary dictionaries.

The same descent proves idempotency and the incremental identity
`F(D union E)=F(F(D) union E)`. A removed path cannot become undominated
when new paths are added, and any new path it dominated is also dominated
by one of its retained predecessors. If a newly added path dominates that
predecessor, another finite descent gives the final witness. This preserves
the full path-level tie convention, not only a set of resource vectors.

The portfolio exhausts the enumerated recognized schedules precisely when
there is no allowance skip. Exact atom-cap rejection and monotone
first-violation rejection then leave no unknown candidate in that family;
the archive theorem preserves its optimum. The implementation's flag
correctly ignores exact atom-cap rejections but counts insufficient-reserve
skips. The claim does not extend to different schedules, deeper coordinates,
unrecognized primitive words, arbitrary AC paths or separately rerun boxes.
In particular larger caps may spend more allowance on earlier failures.

The general native transport theorem remains a stated Theory280 input;
I read its reconstruction/receiver interfaces but did not replay historical
searches. Every newly retained path below was checked independently, which
also verifies that no free coordinate change or endpoint relabeling has
entered these finite certificates.

## Independent evidence and exact accounting

`theory281-ac-review.py` imports no author AC code, recognizer, native
kernel or replay helper. It independently implements reduction, inversion,
the fourteen addressed literal moves, costs, history digests, Pareto
retention and cap selection. Its own design pins the author proof, code,
panel, supplement and review implementation before its checks.

The complete receipt independently verifies 118 new path/prefix occurrences
(107 distinct source/path pairs), with 59 completed certificates. It checks
every retained literal state against fresh replay, exact endpoints and
resource vectors for completions, first-violation location for stopped
work/peak prefixes, their separate prefix receipts, and construction-call
accounting. Failed C2 searches are not rerun; their unavailable internal
search transitions are not falsely claimed as independently checked.

On 512 abstract archives, the review checks 32,768 cap boxes, 2,816
incremental updates, idempotency/order invariance and 128 explicit
equal-cost/different-path cases. On the actual new archives it independently
checks 212 boundary boxes and reproduces both tight selections from the
wide-box supplement. These computational checks supplement the general
finite proofs above and do not create independent mathematical families.

Each successful review run used 1,793 independent literal transitions.
The first run passed but its displayed JSON was truncated by the tool
output budget, so the same frozen audit was repeated once to capture the
complete receipt. Both successful executions are accounted for: **3,586**
additional independent transitions, zero author-kernel calls, zero producer
or search reruns. No failed mathematical audit was discarded. The receipt
explicitly preserves this capture/replay accounting.

The generic panel recomputation confirms 2/32 successes in each arm and
author-call totals 120,267 (C2), 70 (atom-min), and 1,256 (paid Pareto).
Thus these data do not support generic improvement. The two post-panel
archives really retain incomparable cost vectors, and the tightened box
selects the stated alternative in each case. Their historical, conditioned
provenance is correctly separated from the generic panel.

All review execution used the absolute `apoly-audit4` interpreter through
`glibc-local-run` with bytecode disabled and absolute script paths. Evidence
was installed with `apply_patch`; author files were not changed. No mirror
source, atlas/grammar mutation, native search, learned training or hard
benchmark result is part of this review.
