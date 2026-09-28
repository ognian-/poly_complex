# Theory296 — cold source construction review and bounded adapter

Baseline: `d4e7d57b680e3e63533b83b3830dd0bb9b1f069a`.
Authority: read-only code inspection, the main agent's frozen profile, an
explicitly authorized local implementation, and tiny-fixture exact parity
tests. `automatic_promotions=0`. No source card becomes a constructor input.

## Diagnosis confirmed by the completed profile

The profiled expression `live.source.query(...)` includes lazy source
construction. The Theory295 facade inherits the Theory270 `source` property,
which materializes the Theory269 eager source. Its Theory267 parent calls
Theory260 `ConfiguredQuestionSearch`, constructs ordinary metadata/reviewed
`TextIndex` objects, then reconstructs both as `DeterministicTextIndex`.
The latter changes `search`, not `__init__`: the same token extraction,
feature storage and postings insertion therefore run twice per channel.

The configured manifest has 238794 atlas records, 44789 grammar records
and 789 coordinates, hence 284372 metadata rows. Its registry contains
279845 reviewed rows. The redundant path therefore tokenizes
`2*(284372+279845)=1128434` source rows. This count was reconstructed before
the profile finished. The finished `theory296-source-probes.json` records
1128482 calls to `tokens`: the predicted index calls plus 48 other calls.

The measured cumulative costs under cProfile are:

| Profile entry | Calls | Cumulative seconds |
| --- | ---: | ---: |
| Lazy `source` | 1 | 1101.976 |
| `TextIndex.__init__` | 4 | 1000.953 |
| `tokens` | 1128482 | 877.220 |
| Token-filter generator | 50120733 | 685.815 |
| Configured source constructor | 1 | 535.628 |

Cumulative entries overlap and must not be summed. These measurements are
profiler-instrumented, not ordinary runtime or a statistical speedup claim.
During bounded inspection the process was CPU-bound; its open SQLite file
and absent constructor-lock descriptor indicated it had passed the locked
global-index construction at that instant. That observation was not a
Python stack sample. No second full source query was launched by this reviewer.

The SQLite cache stores atlas metadata, not the Python lexical indexes.
Grammar/coordinate validation remains a separate constructor cost. The
normal `QuestionSearch.query` does not call `GlobalMechanismIndex.retrieve`
or `bidirectional_questions`; their alias/path loops are not an explanation
for this particular measured cold path. Query `limit=4` limits the displayed
portfolio, not the full construction or matching-postings scan.

## Approved bounded migration

`apoly/theory296_source.py` defines `DirectQuestionSearch(config)` and
inherits `QuestionSearch.query` and `close` literally. It preserves:

- The digest-keyed cache directory, exclusive constructor lock, and the
  existing `GlobalMechanismIndex`/persistent SQLite validation.
- The exact atlas metadata fields, grammar/coordinate row texts, handles,
  source addresses, source digests, and reviewed-registry fields.
- The original deterministic ranker, tokenization, scores, tie-breaking,
  candidate-pool and display-cap semantics, and lowerer.
- The Theory267 rejected-coordinate warning and coordinate bindings,
  followed in the same order by Theory269 clarifications.
- All configured and lowerer pins, plus explicit additive pins for the
  three annotation artifacts and the new adapter implementation.

It constructs each `DeterministicTextIndex` once. Metadata rows are yielded
directly; gzip JSONL rows are decoded one at a time. The final indexes still
store their complete rows/features/postings: this is not a disk-backed or
constant-space index. Only the whole uncompressed registry byte buffer,
split-line list, full decoded source-row list, and duplicate lexical builds
are avoided. SHA-256 still reads compressed source bytes through the
inherited hash function; hash checks are not memoized or skipped.

`configured_source_pins` records the historical configured-source pin set.
`pins` extends that set with the annotation and implementation dependencies,
so `source_versions` intentionally has additional entries. Registry and
annotation changes during construction are rejected; inherited queries
rehash all pins on every call. Construction failure closes its SQLite
connection. No native engine is constructed by this source-only adapter;
the live facade retains responsibility for its separately pinned native
engine, authorization and issuance checks.

No historical implementation or current facade was edited by this reviewer.
The main agent owns wiring the adapter and comparing the five frozen full
questions to the baseline. That full comparison is not claimed by this
packet and must be recorded separately before adoption.

## Targeted validation

Six tests passed in 0.016 seconds in audited `apoly-audit4` Python with
`PYTHONDONTWRITEBYTECODE=1`. Fixtures replace only expensive data sources,
not the inherited old configured builder or either actual text index.

The independent historical arm constructs the original two `TextIndex`
objects, performs the old two deterministic rebuilds, and applies the
historical annotations. The candidate arm gives exactly equal rows,
features, postings and concept flags, then equal query fields for four
questions at three limits. Only elapsed time and the deliberately additive
source-version map are excluded from direct result equality. Tests also
verify literal inherited `query`/`close`, exactly two index constructions,
one-line-at-a-time iteration without `read()`, annotation precedence,
duplicate-ID/malformed-JSON rejection, inherited limit guards, all-pin
tampering rejection, construction-time registry-change rejection and
connection cleanup. These finite tests do not establish full-atlas ranking
parity or a measured migration speedup.

Separately, `theory296-relative-guard-validation.json` records the Boolean
input repair and six passing relative-module tests. That repair changes no
geometric theorem or relative-proof receipt.
