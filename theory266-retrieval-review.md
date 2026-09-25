# Theory266 — prospective source-card diversification, mixed result

This is an advisory **source-card usefulness** experiment, not theorem search,
constructor execution, mathematical novelty, or a new training dataset.
`automatic_promotions = 0`. The main integrator adjudicates the receipt.

## Frozen question and implementation boundary

The main-authored twelve questions and equal four-card review cap are the
unchanged `theory266-retrieval-freeze.json`, SHA256
`90211aad6d515f1e738d908d9ec99fd4c793c54e379a07645c79fe4ff0ed90dd`.
They were authored before the intervention/results, but informed by
Theory265 and early Theory266 hypotheses. They are not blind mathematical
holdouts and contain no expected record IDs.

Before executing any actual question, this reviewer wrote and froze
`apoly/theory266_retrieval.py`, SHA256
`b1f25e03d9ef69529dd6708b2d3722b5eb81612165669790a7a77485391d4a53`.
The complete policy/dependency/tokenizer freeze is
`theory266-retrieval-implementation-freeze.json`, SHA256
`5f3831a867a7edcaff4c9ae7763f5c5923c28cba2f6be08801c35687923fd6a5`.
Only registry schema and aggregate role counts had been inspected, not
actual question results. Synthetic policy checks established preserved
top-two cards, strict dual novelty, disclosed fallback and empty-pool
abstention before execution.

Both arms use exactly the Theory265 reviewed source-role registry, containing
223,920 records, and the `TextIndex(concepts=True)` field projection used by
`theory260_search.ConfiguredQuestionSearch`. The fixed atlas/grammar/coordinate
manifests are pinned, but no metadata index, interpretation lowerer, planner,
later live search binding or constructor is instantiated in this experiment.
This is not a claim to query every unreviewed atlas record.

The baseline takes the top four cards from a lexical/concept top-64 pool.
The intervention preserves the first two in order. For each of the remaining
two slots, it takes the first unselected card whose **source-release surrogate
and exact relation-role string are both new** within the selected portfolio.
When this is unavailable, it takes the first unselected baseline candidate
and discloses that fallback. Scores and the 64-card pool are unchanged.

The source surrogate extracts a theory release number from the source path,
or uses its parent directory when absent. It is deliberately a crude
publication-origin variable. A different source file/release or role is
**not** an independent mathematical lineage or a proof of a distinct
mechanism. The rule was not changed after seeing results.

## Retained run and evidence-capture retry

`theory266-retrieval-run.json` is a lossless gzip/base64 JSON envelope. Its
SHA256 is `6fccae1c5c6d278783846de8b9c35e21f16f7cc797a1515b635a0eec7f680aa6`.
It retains all **768 full candidate cards**, source addresses and debts,
query terms, ranks, both portfolios, and intervention eligibility scans.
Its 2,279,059 uncompressed bytes have an embedded SHA256 and byte count;
these were checked before evaluation. Every retained candidate source-file
digest matches the frozen registry.

The initial query execution succeeded but its raw JSON exceeded the tool's
output-transport limit. The unchanged frozen experiment was repeated solely
to compress stdout before transport. This is an evidence-capture retry,
not a second independent trial, a retuned arm, or additional review budget.
No candidate cards were selectively dropped to fit the output cap.

There is an important **cross-process reproducibility limitation**: inherited
`TextIndex` accumulates floating scores while iterating frozenset query terms,
and `PYTHONHASHSEED` was unset, not pinned. The observed environment was
CPython 3.14.6. Both arms in the retained run share one exact ranked pool, so
their within-run comparison is unaffected. The retained pools and traces
are the exact audit object; bit-identical fresh-process rankings, especially
at floating ties, are not promised. Fixing this in a future experiment needs
a new prospective freeze, not an undisclosed revision of this one.

To inspect the full lossless payload without writing files:

```python
import base64, gzip, hashlib, json
from pathlib import Path
e = json.loads(Path("theory266-retrieval-run.json").read_text())
b = gzip.decompress(base64.b64decode(e["payload_gzip_base64"]))
assert len(b) == e["uncompressed_bytes"]
assert hashlib.sha256(b).hexdigest() == e["uncompressed_sha256"]
run = json.loads(b)
```

## Manual source-card review

The reviewer read the full operative claim and retained debt for all
**60 question/card pairs** in the union of the two displayed portfolios.
One question-specific judgment is reused for a card shared by both arms.
Labels/rationales are retained in `theory266-retrieval-manual-review.json`;
the full arm-by-arm computation is `theory266-retrieval-evaluation.json`.

This review was arm-visible and performed by the intervention implementer.
It is subjective advisory evaluation, not blinded gold labeling. Underlying
mathematical source proofs were not reaudited merely because their cards
were retrieved. The five frozen outcome classes are retained. For descriptive
counts, the first three classes below are called useful; this is not a
certificate-success metric.

| Manual class | Baseline | Intervention |
| --- | ---: | ---: |
| Useful scoped mechanism | 0 | 1 |
| Useful missing input | 6 | 6 |
| Guard or obstruction | 7 | 7 |
| History only | 13 | 13 |
| Nonresponsive | 22 | 21 |
| Total displayed cards | 48 | 48 |

Useful-card counts are **13/48 versus 14/48**. Three questions gain, two
lose, and seven tie; any-useful-card coverage is 6/12 versus 8/12. Nine
portfolios change. These small, correlated and arm-visible differences do
not establish a general retrieval improvement or statistical significance.
Equal card caps do not imply equal reading time or equal CPU budgets.

The strongest concrete gain is R06: the intervention replaces a duplicate
denominator-work address with `T189-ROUTE-MATH-06`, which states the
uniformly bounded-denominator image of a localization/product comparison
and its stagewise/global cone, retaining its scoped coefficients. This is
a useful **old source-reading lead**, not a newly discovered theorem or
an instantiated constructor. R03 gains a boundary-versus-compact-cycle
guard; R01 gains a same-object rational cycle-class comparison obligation.

The regressions matter. R02 loses a nondegenerate-pairing input schema in
favor of an unrelated mod-two pairing carrier. R12 loses a direct
finite-additive-versus-perfectoid guard in favor of an unrelated Whitehead
wedge-comparison receipt. R05 exchanges repetitive perfectoid-debt cards
for a more explicit lim1/ML guard and a history address, without increasing
its useful-card count.

Both arms remain nonresponsive on the group-presentation witness/finite-image
questions R07–R08, and neither supplies a complete detector on R09 or a
coarsest statistical quotient on R10. These failures are not remedied by
the more varied source-origin portfolio and must not be hidden behind the
single denominator success.

Summed within-question source-release diversity rises 38→46 and exact-role
diversity 35→44. These are mechanically encouraged by the selection rule;
they are not independent evidence of mathematical usefulness. Repeated
missing-input cards can count separately in the descriptive card totals
while giving little new information, as explicitly noted in the labels.

## Hostile abstention and next bounded test

For both hostile questions R11–R12, both arms returned cards: **zero machine
retrieval abstentions**. The reviewer rejects the proposed guard-dropping
and finite-to-unbounded-perfectoid implications. Retrieved negative guards
are useful warnings, but this is not a learned or machine-verified semantic
abstention result. Every card remains non-executable, and no theorem,
constructor, atlas mutation or automatic promotion followed.

No model was trained. Source files/releases are not training lineages;
whole-lineage holdout and independent-family effective sample size are not
established. The temporal boundary is a frozen Theory265 snapshot queried
by frontier-informed Theory266 questions, not untouched temporal discovery.

The bounded conclusion is mixed: keeping the top two and diversifying two
slots can recover a useful historical mechanism lead, but also displaces
useful guards and leaves major lexical receiver confusions unchanged.
A successor should prospectively pin score accumulation/hash behavior,
review source mechanisms rather than publication origins, and use arm-blind
judgments on new questions. No such changed policy is evaluated here.
