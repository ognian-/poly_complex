# Theory291 independent native-attacker review of Mellin, spectral and AC

Reviewer: the fresh native-realization subagent, independent of these three
implementations. Root alone admits claims. This is a bounded explicit audit,
not a replay ritual or an expansion of benchmark scope.

## Mellin: accept in the stated analytic/branch scope

Read `theory291-mellin.md` and the complete corresponding implementation.
Independently checked the Gamma(-n-h) sign, factorial and regular-factor
expansion; the logarithmic coefficients; the pole count between c=b/2 and
d=b+M-1/2; and the upward-right minus upward-left orientation. Euler beta's
inequality has the correct direction. The shifted Gamma argument lies in
[1/2,M+b/2]; recurrence denominators have modulus at least |t|, so dropping
them only for |t|>=1 is valid. Half-integer recurrence, both normalized tails
and the two normalized caps have the stated constants and decay. No simple-
pole replacement of q-fold poles or branch suppression was found.

As a separate numerical diagnostic (NOT proof), used b=3/2, p=q=2, M=2,
ell=1/5+i*pi/7, truncation24 and45-digit arithmetic. Independently integrated
both truncated vertical contours and reconstructed residues directly from
digamma/harmonic values. Absolute difference was
`1.95837413937272182046189445835625364115577879e-46`.
The written tail/cap argument, not this near-zero diagnostic, proves closure.

## Spectral: accept the conditional addressed-recovery theorem

Read the proof and complete implementation. In increasing length order, the
shortened neighbor is indeed the unique earliest support point for length>=2;
the three length-increasing prepend candidates include the center. Score16c²
versus c² makes the early stop exact under the inherited native family.
The bound includes the identity query and all cache misses. It does not pay
for the arithmetic cost of producing each oracle coefficient, which is
properly disclosed. Family membership, unknown phase and noisy inputs remain
outside the assertion.

Independent new probe: w=(2,-1,2,-1), scale7/3, phase-i and complex unitary
frame [[3/5,4i/5],[4i/5,3/5]]. It recovered the correct word with36 unique
callbacks, below the radius4 cap56, and scale squared49/9. A zero-address
budget made zero callbacks and returned budget-stop. No preload was used.
The code's cost receipt is defined for successful valid callback responses;
an exception/malformed nonnative callback raises instead of returning a full
failure-cost receipt. This does not weaken the scoped valid-family theorem,
but should remain explicit if a robust external-oracle service is later added.

## AC: accept the no-gain verdict in the declared word-cost model

Read the code, frozen design, proof and parent meter/search/completion code.
Cache keys include all changed-relator dependencies: kind, old word, ordered
other word and sign for multiplication, literal letter for conjugation.
Restoring a cached changed relator while retaining the partner is sound; the
source presentation is not quotiented. Lookup, hit assembly and writes are
charged. Native completion/replay bypasses the cache, and the monkeypatch is
restored in a finally block. Execution here is serial; no thread-safety claim.

Audited all84 frozen arm receipts: each declared modeled cost equals the sum
of phases and lies within budget. Independently replayed all3 certificates.
Re-executed all28 low-budget source/arm cases and matched status, total cost,
event digest, cache hits and cache misses exactly. The reproduced solve counts
are baseline0/1/1 and cache0/0/1 at2048/8192/32768, with cache hits59/643/3418.
Thus the prose negative verdict is faithful; materialization savings do not
become a solve-count, CPU-time, or total-work improvement claim.

## Verdict

No blocking mathematical or implementation defect found in these scoped
claims. No hard benchmark gate is discharged by this review. Native-field
zigzag/Work2 claims written by this reviewer require OTHER-agent review and
are not self-admitted here. Automatic promotions remain zero.

## Post-review AC counter clarification and resolved correction

The legacy `materialized_successors` counts returned successors, including
cache hits. Main added separate counters. Independent inspection found that
the initially proposed `returned-hits` formula still omitted a native word
already constructed when a subsequent cache-write charge exhausted budget.
Exactly7 frozen receipts had this one-word discrepancy. Main corrected
`native_successor_materializations` to use paid `preparation_native` event
counts and retained `completed_uncached_successors=returned-hits` separately.

Checked all84 corrected receipt arms against these formulas. Correct native
construction totals are baseline609/2492/8976 and cache341/1166/3174 at the
three budgets. Every one of the7 excess-over-completed cases is precisely
a cache-write budget stop. Search outcomes, costs, event digests and the
no-gain verdict are unchanged; no redundant search replay was needed.
The initial ambiguous counter version and final exact code/receipt pins are
retained in `theory291-review-aux-native.json`; this finding is resolved.
