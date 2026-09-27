# Paid non-shortening AC acquisition under binding budgets

The frozen panel contains24 fresh signed-unimodular source pairs, six each at
lengths(5,6),(7,8),(9,10),(11,12), excluded against inherited signed orbits.
Unimodular abelianization is only a source filter, never a certificate of
triviality. The original-source permitted-move verifier is authoritative.

The new arm first runs the same overlap baseline. On failure it may pay for
one non-shortening relator-row move, then propose cyclic descent and a bounded
completion. Acquisition, execution and replay consume the same per-source
native-call reserve. It never accepts a quotient path without lifting it.

| Reserve per source | Baseline solved / calls | Row escape solved / calls |
|---|---:|---:|
|16|0 /84|0 /254|
|64|8 /646|9 /810|
|256|13 /984|14 /1140|

At64 the additional case is escape-5-2 (50 calls); at256 it is escape-7-1
(100 calls). The latter remains outside the baseline's solved set even at
256. The small reserve blocks actual completions; the16 and64 escape arms
record1411 and334 completion/acquisition budget stops respectively. These
counts include multiple rejected proposals and are not distinct source cases.

Every attempt was independently reconstructed from the original source with
literal states and resource totals. The source-level caps are equal, but
total used work is higher in the escape arm. This is a modest bounded gain,
not a speedup, a universal AC simplifier, or a hard named challenge solution.
At256 ten sources remain unsolved by this portfolio. Non-shortening
acquisition therefore deserves another typed-search lane, not a promotion
from finite success to connectivity of the full move complex.

Detailed design, paths, negative outcomes and costs are retained in
theory287-ac-design.json and theory287-ac.json; independent review is separate.
