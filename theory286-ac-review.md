# Theory 286: independent paid-AC review

Reviewer: fresh blind/source-search agent, not the author of the AC producer.
No producer or historical evidence was edited. `automatic_promotions = 0`.

## Verdict and exact scope

Accept the frozen computational comparison within its declared receiver and
caps. An independently written literal14-move/free-reduction tracer checked
all186 attempted paths,2368 additional review steps and76 final arm certificates.
Every final certificate has the ordered target `((1,),(2,))`; intermediate
overlap-prefix certificates are not counted as successes. State digests,
resources, attempted prefixes, paid execution/replay counts and pins match.

All192 source/arm runs were also reexecuted with the actual atomic apply
function metered. Their results and paid call counts reproduce exactly, for
4736 additional audit calls. The selector was rerun with output captured in
memory and solver invocation disabled; all64 cases and the324 historical-orbit
exclusions reproduce. This checks the published deterministic selector, not a
second independent implementation of its orbit convention.

| Arm | Solved sources | Paid calls | Maximum calls on one source |
| --- | ---: | ---: | ---: |
| Direct | 18/64 | 770 | 158 |
| Overlap | 29/64 | 2046 | 174 |
| Direct then overlap | 29/64 | 1920 | 158 |

The two overlap-enabled arms solve the same sources. Both add11 and lose none
relative to direct on this cohort. These are fresh signed-unimodular inputs,
not pre-assumed trivial presentations or established hard AC challenges.

## Shared budget and retained regressions

The code gives each fallback stage `1024-used`, not a new1024 allowance.
An explicit mocked orchestration hostile paid800 in stage one and observed
exactly224 remaining for stage two, with total1024. This is a control-flow test,
not a mathematical AC certificate. Crucially, the actual frozen panel never
comes close to exhausting1024, so its outcome comparison alone would not test
binding shared-budget behavior.

Overlap has four source-level resource tradeoffs/regressions against direct:

| Source | Direct (atoms,peak,work) | Overlap (atoms,peak,work) |
| --- | --- | --- |
| `pair-5-8` | (11,11,77) | (12,11,67) |
| `pair-5-11` | (7,11,44) | (8,11,46) |
| `pair-7-4` | (10,15,76) | (11,15,78) |
| `pair-11-8` | (79,27,1353) | (70,30,1134) |

Direct-first fallback preserves the direct certificate on every direct-solved
source, but can forgo a shorter overlap certificate. It is first-success search,
not a Pareto archive or a theorem of optimal resource tradeoffs.

## Limits and reproducibility

The native limits are path96, peak96 and work8192. Checker calls include each
executed atom and a complete observed-prefix replay. Symbolic descent/recognizer
work is outside that counter and has only partial proxies; this is neither an
equal-CPU experiment nor a generic speedup claim. Empty/no-certificate outputs
are bounded by this producer, alphabet and caps, not no-path statements.

The isolated `apoly/theory286_ac_review.py` is a read-only reviewer with JSON
on stdout, run under the audited absolute-path Python launcher. Its pins and
all detailed results are in `theory286-ac-review.json`. The first inline audit
attempt compared runtime tuples to JSON lists; normalized JSON comparison
resolved that reviewer-only shape error without changing any input, producer,
or outcome. This correction is retained in the review receipt.

Reopen on a genuinely new explicit source family, changed construction
alphabet, native cap or checker signal. Do not generalize these64 results to
the AC conjecture, hard-instance resolution, arbitrary rank or completeness.
