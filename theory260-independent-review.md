# Theory260 — independent skeptical receiver and planner review

Status: bounded pre-implementation-freeze review, with three concrete defects
fixed and regression-tested. No remaining blocker was found in the reviewed
scope. This is advisory receiver-local review, not authoritative atlas/grammar
adjudication or formal verification; `automatic_promotions = 0`.

## Independence and visibility

Thread-creation limits required reusing the fresh Theory260 blind-sentinel
instance. It retained the frozen baseline four-client obligations and its own
blind packet. It had not read Theory260 implementation or frontier conclusions
before receiving this review assignment. The review then inspected all four
implementation modules and their three mathematical notes. It did not read a
Theory260 held-out question/key deck, tune against held-out answers, consult
other reviewers' desired conclusions, or ingest external/mirrored literature.
This is independently authored post-blind review, not a new-instance review or
whole-lineage holdout. In particular, the source-paper attribution was not
reverified here; only the independently stated ordinary mathematics was audited.

## Concrete fixes before freeze

1. **Node cap admitted excess nodes.** With one supplied modular graph and
   `max_nodes=1`, planning returned two nodes. Supplied inputs above the cap
   also escaped the budget. Planning now rejects an oversized supplied list
   and stops before adding any node at capacity. A Boolean review limit is
   rejected as a noninteger budget.
2. **Valid reflected outputs could not feed the next rule.** A raw cochain
   object in degree `-32` produces a cone in degree `-33`; two valid rank-32
   blocks can produce a rank-64 cone block. Reflection constructed these
   correctly, but `reflected-target-chain` reparsed them using raw-input caps
   and rejected them. The adapter now uses explicitly derived one-cone bounds:
   absolute degree 33, per-degree rank 64, total rank 512. Public raw reflection
   input retains absolute degree/rank 32 and total rank 256. This does not
   authorize repeated unbounded reflection. The inherited rational chain
   contraction has no separate fixed degree/rank cap; malformed chain data
   still reject and each primitive call still consumes its checker unit.
3. **A digest did not authenticate an executable derivation.** Before the
   fix, a caller could erase a candidate's steps, recompute the packet digest,
   and obtain `constructed` with no computation and no result. Execution now
   regenerates the bounded plan from raw supplied objects, the current rule
   registry, goal provenance and frozen budgets. Full packet equality is
   required before selecting or executing an AST. `portfolio_limit` is recorded
   so the regeneration is unambiguous. Fresh attacks with rehashed empty steps,
   invented result type, nonexistent rule, and output-ID collision all reject.

The changed implementations are `apoly/theory260_planner.py` and
`apoly/theory260_reflection.py`. No prior evidence or authoritative manifest
was edited. Root must freeze the post-fix bytes rather than old hashes.

## Mathematical audit

**Finite coends and representability.** The variance and relation generator
are consistent: right action on P and left action on Q identify exactly the
two intermediate-arrow representatives. Connected components provide the
equivalence closure, and constancy on generator edges extends along paths.
Surjectivity of the quotient projection gives uniqueness. A fresh walking-
idempotent monoid test, not a group-action replay, has four raw pairs and
classes of sizes 1 and 3. Its factor map accepts list-valued codomain data
(only equality is needed) and rejects an unbalanced value. The same monoid
separates a two-element trivial presheaf from its two-element representable:
equal cardinality does not repair the action. The one-candidate budget stops;
the exhausted two-candidate search is an exact finite negative. Empty target
with nonempty source is correctly nonrepresentable even at budget zero.

**Finality.** Nonempty connected comma categories characterize ordinary Set
finality; terminal comma objects are sufficient, not necessary, for the
implemented homotopy certificate. A fresh one-object C3 category is ordinarily
final over a point, has rational H0=Q and H1=0, and still returns homotopy status
`unknown`. Its two-skeleton has spurious top H2; output only claims degrees
0 and 1 and explicitly marks the nested truncated calculation. This prevents
rational low-degree homology from becoming a contractibility certificate.

**Graph transfer.** The homotopy formula and strict composition of the
transferred H-coordinate maps are correct: inserting `1-ip=ds+sd` kills
both discrepancy terms using the chain-map equation and zero differential on
H. This does not make i,p,s natural. Fresh interval-plus-loop maps with
parameters `(a,b,c)=(5,2,-3)` and `(-2,7,4)` both have nonzero compatibility
defects. Their transferred H1 maps compose to multiplication by -12 while
the composite remains noncompatible. The ordinary-limit compatibility guard
survives. No all-tower claim follows from these finite inputs.

**Arrow reflection.** Both double-cone formulas have correct differential
and homotopy signs. A fresh nonzero-differential complex in degrees -2,-1,0
and the commuting square `f=2`, `f'=6`, `a=3`, `b=9` check naturality of
both displayed comparison directions. Additional checks verify `hj=0`,
`rh=0`, and `h²=0`, beyond the implementation's SDR equations. The reverse
map in TS need not be a strict arrow morphism: the test explicitly witnesses
`t != f r` while retaining `t j=f`. Thus the notes' objectwise homotopy
equivalence and localized conclusion are not being replaced by a false
strict inverse assertion. General admissible-poset cuts remain outside scope.

**Planner.** Fresh tests distinguish the construction-step cap from checker
execution budget and prohibit cross-origin preservation profiles. The cone
cochain degree labels survive conversion into homological indexing, including
the previously rejected degree -33. Intermediate receiver declarations are
not allowed as raw inputs. A reviewed structured caller still owns semantic
input interpretation; regeneration validates syntax and typed construction
history, not that a payload answers an arbitrary prose question.

## Validation and frozen review inputs

The independent test file contains 14 new tests (some with several attacks).
The full changed-dependency validation command was

```
PYTHONPATH=apoly python -m unittest test_theory260_independent test_theory260_equipment test_theory260_receivers test_theory260_reflection test_theory260_planner -q
```

Result: **66 tests passed**, 4.297 seconds. `git diff --check` passed on the
changed implementation and independent test files. Rerunning current module
tests was warranted by changed implementation dependencies, not a replay of
historical campaign generators. Correlated test cases remain mathematical
families, not independent statistical evidence.

| Reviewed file | SHA256 |
| --- | --- |
| `apoly/theory260_equipment.py` | `081d82464713597863ddd2faa3242ffcb1b71837637dd4df8135c1bb3f616b40` |
| `apoly/theory260_receivers.py` | `5113d292f832c38c396ac5c54d82002e6ecf33c0bfef78e03e94ffe2442d11e3` |
| `apoly/theory260_reflection.py` | `cbee85b5db42d15f4b6def4da8f7f1ba6dd3241f39cc4bbba3cfaf27080c7af2` |
| `apoly/theory260_planner.py` | `5b1241eb70d06bf34ffd8f6c45224d140c091fe036c4f4f3a5a61d61ad367ee8` |
| `apoly/test_theory260_independent.py` | `9acb44ff72222152c3ab16bedb5e5e7dbdf68649abc0c5561da09031277b4f52` |
| `theory260-equipment-mathematics.md` | `229b19042a0acf5c09493275d18a9c88f04b84cfe410217a6f1d29f1103f13ba` |
| `theory260-receiver-mathematics.md` | `9e483ba823a720d725b225d8b8f0a1c91f80533322efff0c0c79cc0ce5a35b90` |
| `theory260-arrow-reflection-theorem.md` | `0c54f9ec23a3cac1138723ae5dd15b885701c8efd8b366b9ac5175c3b7459f76` |

## Remaining boundaries

This review did not test the entire atlas, prove source-enriched equipment,
construct general categorical square/pentagon APIs, or decide arbitrary nerve
contractibility. Larger finite inputs can still incur expensive exact matrix
work even with a small checker-call count. A zero-order jet has no derivative
coefficient available; its derivative adapter's empty coefficient list/order
-1 must not be reported as a known numerical derivative. No standing hard
benchmark obligation is discharged by this review. Changed code, changed
receiver hypotheses, or a new failure signal should trigger a versioned
follow-up rather than rewriting this receipt.
