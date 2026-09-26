# Theory282 AC — independent native replay and skeptical bound review

Reviewer: the native-solid lane author, not the AC author. Advisory verdict:
accept the written abstract-bound and finite complete-family preservation
theorems in their stated scope, and accept the new finite receipts checked
below. `automatic_promotions=0`; root alone integrates admission.

## Mathematical reconstruction

The word-length induction is sound. Inversion preserves both length and
cyclic-core length. One-letter conjugation changes reduced length by at
most two and preserves the cyclic core. For multiplication, the two old
interval differences are valid lower bounds by the reverse triangle
inequality; their use does not assume the words commute. The updated
exponent norm supplies an additional lower bound and a valid new cyclic
floor. Word length has the parity of that norm, so rounding the lower
endpoint upward to this parity is safe. The code uses old upper endpoints
at the multiplication update, before enlarging the target upper endpoint.
The empty word and non-unimodular sources do not break these statements.

Taking maximum and sum of the resulting state-total lower bounds gives
lower bounds on peak and work, including source and endpoint. Exact atom
count remains the full proposed move-list length, including no-op atoms.
None of this derives group triviality from an exponent matrix.

For strict archive rejection, a completed verified witness below the lower
bound is strictly below the candidate's actual resource vector. Such a
candidate cannot affect the Pareto frontier or the prescribed lexicographic
selection. Equal vectors are not a strict witness, which preserves the
possibility of a different move-list tie-break. Later removal of a witness
by an improved completed witness preserves domination transitively.

The complete-family qualifier is essential. When the unpruned arm has no
reserve skips, skipping additional candidates only increases the reserve
available at each remaining position. Executed candidates therefore have
the same deterministic native prefix costs, and frontiers are preserved.
With reserve skips, neither equal explored families nor an unconditional
total-cost comparison is established. The manuscript and implementation
retain this distinction. The prospective table has no reserve skips, so
the theorem really applies to those data.

## Independent executable reconstruction

`apoly/theory282_ac_review.py` imports no author, producer, receiver, search,
or inherited replay module. It implements a new adjacent-pair-cancellation
reducer and literal fourteen-move interpreter, a separate immutable-state
abstract recurrence, strict Pareto comparison, and chronological decision
audit. It does not rerun the recognizer or any old experiment.

The review design was frozen before the replay. Its canonical digest is
`b341d06cdc48cf890c746f47f528bdcceedb6b025ece91aae023e298e13db635`.
The first run passed, with receipt digest
`60cdb37bfa8ca7088b34b07a1df9765086336eb6439ea8efc179711926c6b45b`.
No failed reviewer attempt was discarded. The author proof, design, full
new evidence, implementation interfaces and review script are SHA-pinned.
Every dependency recorded by the author's design was checked byte-for-byte.

The independent run reconstructed all 428 full proposed path occurrences
(228 distinct source/path pairs), using 18,517 new literal transitions.
Every path reaches exactly the positive ordered target. All supplied
coordinate maps and inverse maps were checked in both compositions, and
their inverse substitution reproduces each transformed source.

It separately replayed all 476 executed-or-stopped attempt occurrences in
both arms, using 12,640 additional transitions. It matched every literal
state history, endpoint, hash, peak and work. Each stopped attempt ends
precisely at its first cap violation, including that violating atom, and
its complete observed prefix receives the recorded second replay charge.
Every attempted length k is charged exactly 2k and every complete-reserve
condition is checked at its chronological location.

Across the full proposals, 18,945 abstract state enclosures were checked
against exact reduced words and cyclic cores. The independent recurrence
also matches every emitted abstract trace, rather than checking only its
last vector. Every pruning reason was reconstructed; strict domination
requires a witness already completed at that position, with the exact
reported path and vector. The recorded atom-cap skips count 48 across
both arms; the new arm's further omissions are 186 strict-dominance,
142 work-bound and four peak-bound rejections, including historical controls.

All 100 source/box comparisons reproduce both selected certificates and
the entire Pareto frontiers. The 96 prospective comparisons have the
reported 18/48 wide and 10/48 tight successes in each arm. Calls reconstruct
as 14,750 versus 4,036 in the wide box and 5,546 versus 542 in the tight
box. The two historical cost controls contribute 336 versus 70 calls and
two successes per arm; the two exact-obstruction controls contribute zero
calls and zero certificates. These independently checked totals agree
with the manuscript.

The reviewer made 31,157 new literal transitions. They are external review
cost, not hidden work inside either author's 4,096-call allowance. Repeated
box/arm occurrences remain repeated checks, not independent discoveries.
The author's separate short-path and reserve-control test execution was
read and its receipt preserved, but was not silently counted as this
reviewer's independent rerun. The frozen sampler and historical exclusions
were inspected as selection code/data; this review's replay does not claim
a new independent distributional experiment.

Exact commands (audited interpreter, working directory `/`):

```text
PYTHONDONTWRITEBYTECODE=1 /home/ogi-agent/.local/bin/glibc-local-run /home/ogi-agent/.local/share/mamba/envs/apoly-audit4/bin/python /home/ogi-agent/github/poly_complex/apoly/theory282_ac_review.py --design
PYTHONDONTWRITEBYTECODE=1 /home/ogi-agent/.local/bin/glibc-local-run /home/ogi-agent/.local/share/mamba/envs/apoly-audit4/bin/python /home/ogi-agent/github/poly_complex/apoly/theory282_ac_review.py --run-frozen /home/ogi-agent/github/poly_complex/theory282-ac-review-design.json
```

## Scope retained

The savings concern native execution/replay calls for a frozen finite
schedule family, not total CPU time or a general AC success-rate gain.
Abstract updates and source scans are separately reported and are not
free work. The internal dominance helper assumes verified same-source,
same-target certificates; it is not an arbitrary-dictionary verifier.
The native route producer is unchanged, and the longest prospective
stratum has no successes. No hard-instance result, generic recognizer,
stable-AC theorem, or formally verified free-group kernel follows.

No source mirror, authoritative atlas, grammar, current pointer, historical
evidence or author implementation was changed by this independent review.
