# Theory273 AC: paid endpoint alignment, bounded negative scheduling result

## Outcome and authority

The newly frozen paid endpoint-alignment portfolio found exactly the same
9/12 fresh cases as both controls. It produced valid literal native paths,
including 16 genuinely signed worker certificates on the fresh panel, but
no additional solved case and no selected path-cost improvement over the
unsigned restart control. This is a bounded computational result about the
specified policy, not a negative theorem about endpoint alignment or AC.

All artifacts are advisory. `automatic_promotions = 0`. No native interface,
atlas, grammar, standing-client authority or current search default changed.

## Frozen scope and map

The baseline is `9818c18f346d2bcf818899c29c0610f5afb654ae`. The exact prospective
design is `theory273-ac-design.md`; the 26 source/code pins and the selected
data are in `theory273-ac-freeze.json`. Its SHA256 is
`ec3b24fa811e10652fee59d9c885755c92572a51b24a9c564fde733be0c48fef`.
It was installed before any new native test or experiment. There was one
successful freeze, one test invocation and one experiment build, with no
failed pilot, rerun, outcome-based adjustment or discarded native computation.

The panel consists of 12 new signed orbits at total length 8, selected by the
predeclared hash from 10,560 unimodular presentations. Excluding every source
orbit in the Theory265–272 freezes leaves 1,321 eligible signed orbits. The
experiment is conditioned on the inherited theorem, not blind to its claim.

Every arm uses literal target `T=((1,), (2,))`, native resource caps
`(A,B,W)=(7,10,58)`, and author-native-call ceiling 8192. Equal ceiling does
not mean equal consumed calls after early success. The two eight-worker arms
allocate exactly 1024 calls per worker and run all workers without reallocation.
Unsigned-eight deliberately repeats two orientations four times, and those
repetitions are not independent evidence. All native search and certificate
replay calls fit the ceiling; independent audit calls are separate and charged.

For the inherited signed action `F_g=I_e B_g`, a worker searches
`F_g(S) -> T`. With `q` negative output rows, it first deducts `2q` atoms and
`q*(L(S)+2)` work from its interior caps. If the interior word is `P`, the
returned word on the original source is

`J_(g^-1) · B_(g^-1)(P) · J_(g^-1)`.

Thus its source is exactly `S` and endpoint exactly `T`, not an orbit. The
interior target is always positive `T`, so the inherited unsigned C2 quotient
is valid there. Mixed-sign `B_(g^-1)(T)` appears only between native boundary
moves and is never treated as a quotient target. The all-eight inverse law,
including the non-involutive swapped mixed-sign actions, was checked separately.

The exact lifted costs are

`A_lift=A_inner+2q`, `B_lift=B_inner`,
`W_lift=W_inner+q*(L(S)+2)`.

The computational replay reserve is `2*A_inner_cap+2q`: one interior replay
and one entire lifted replay. The code does not cancel boundary inversions,
use a signed state key, or charge a macro as one atom. The inherited theorem
is Section 7 of `theory272-ac.md`, SHA256
`ba1196d42e42ff775b7566ead043118ce66a5722e4e45ce51a81bf764ff070e4`.

## Exact observations

| Arm | Fresh found | Fresh native calls, one repetition | All measured calls | Independent replay calls |
|---|---:|---:|---:|---:|
| C2 single | 9/12 | 26,736 | 106,185 | 130 |
| C2 unsigned-eight | 9/12 | 40,648 | 157,680 | 1,032 |
| C2 paid-alignment-eight | 9/12 | 63,428 | 224,976 | 566 |

“All measured” includes the fresh panel, four controls, two plain repetitions
and one traced-memory repetition. All repeated core outcomes were identical.
The paid arm uses about 2.37 times the single arm's native calls on the fresh
panel under this fixed all-workers policy, without improving its solved set.
There is no claim that another allocation or stopping policy behaves similarly.

The shared successes are fresh-00,01,02,04,07,08,09,10,11. Fresh-03,05,06 are
quota stops in every arm, not proofs of capped or unrestricted infeasibility.
All pairwise fresh success wins/losses are zero.

Fresh-01 is the only fresh case whose selected costs differ: C2 single returns
`(7,8,43)` while both portfolios return `(6,8,34)`. The improving worker is
the **unsigned swap**, already present in both controls, not a signed paid
worker. Its literal move word is `(1,4,0,3,1,4)`. The selected costs agree on
every other shared fresh success. No path is claimed shortest or minimum work.

The paid portfolio retains 34 fresh certificates, 16 with positive boundary
cost, and 56 certificates including controls. Unsigned-eight retains 96
certificates, with duplicates explicitly retained; C2 single retains 12.
All 164 interior/literal certificate pairs were independently replayed, with
full native states and all alternate move words stored in `theory273-ac.json`.
For the single arm, replaying the identical inner/outer path twice is charged
and explicitly not treated as two independent pieces of evidence.

Calibration, wrong-ordered source and negative-generator source are solved
by all arms. The wrong-ordered source is not accepted as the target: it needs
a six-atom native path. The nonunimodular source returns quota stops in all
arms; the search output is not upgraded to an obstruction proof. Wrong
requested targets are rejected before any native call in the unit tests.

## Resource and verification ledger

The single build took 35.9337 seconds excluding interpreter/import startup.
There were 144 measured arm invocations and 816 worker invocations, with
488,841 author-native calls and 1,728 inherited independent-kernel audit calls.
The nine frozen tests passed, adding 953 author-native and 8,206 independent
native calls. Total recorded native work is therefore 499,728 calls. Selection
and pin checking made zero native calls; no transition cache or offline graph
was constructed. First freeze generation's non-native CPU/memory and process
startup were not separately instrumented; they are not folded into the native
comparison. Build time includes selection reconstruction and source-pin checks.

| Arm | Two plain runs, all cases (s) | Memory-run time (s) | Max traced Python bytes |
|---|---:|---:|---:|
| C2 single | 1.9925 | 5.4101 | 6,368,225 |
| C2 unsigned-eight | 3.0206 | 8.4817 | 1,886,540 |
| C2 paid-alignment-eight | 4.2307 | 11.7660 | 2,022,757 |

These are local instrumentation observations, not robust speed or process-RSS
claims. Portfolios execute workers serially, so their traced maximum is not
the sum of simultaneous worker memories. Full call categories, unused quotas,
source-action/letter counts and canonicalizations are in the raw artifact.

Tests cover finite all-eight boundary transport, independently reconstructed
costs and endpoints, the inverse law, native move permutation, exact reserves,
instrumented call ceilings, malformed inputs, literal target guards, retained
alternate paths and tiny exhausted queues against the unmerged Theory270
oracle. The independent kernel is inherited, not a fresh mathematical lineage.
There is no full-cap negative oracle and no new formal-proof claim.

Raw evidence SHA256:
`26052e357cdcfe6cabc78e0491e02808f809fb58b42afb646ce33f5fd48875bd`.
Test receipt SHA256:
`ff4e3504821ea2093bc30c2dfdba6866d90b68fd1c1dd2adeac150ab94e2cb6f`.

## Residual and falsifiers

The frozen scheduling hypothesis has no positive fresh-case signal. Endpoint
alignment itself is realized exactly and survives this test. A signed worker
finding a new case at a separately frozen equal allowance would reopen the
policy question; so would new caps, worker allocation, stopping rules or a
different panel. The present evidence cannot choose the best such successor.

Concrete implementation falsifiers remain a wrong literal endpoint, incorrect
inverse group action, omitted replay call, cap violation, a changed frozen
dependency or a discrepancy with the independent kernel. None occurred in
this bounded run. Search and formal authority remain separate. The main agent
owns any campaign-level synthesis, benchmark statement or atlas publication.
