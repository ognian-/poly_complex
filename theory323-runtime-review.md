# Theory323 operational runtime review

Review baseline: repository commit `3c4a2fda006974d3c41c75c24a2cbcd61ee954ea` plus
the in-progress Theory323 files. This is a bounded implementation review, not
a new mathematical campaign, promotion, or independent theorem proof.
`automatic_promotions = 0`. No historical evidence or corpus files were changed.

## Initial review and repaired findings

The initial review independently reproduced two defects and identified a
third constructor-pin gap. The main integrator authorized repair of the new
Theory323 files only.

1. `ManagedGlobalMechanismIndex` initially opened its atlas before loading the
   grammar, coordinates, and reviewed library without an exception cleanup
   boundary. Failure there escaped `DirectQuestionSearch`'s later cleanup.
   The integrator added a `BaseException` boundary closing the atlas connection.
   Independent fake-atlas regressions cover failed grammar parsing, interrupted
   coordinate parsing, and failed chart initialization; each closes exactly once.
2. The inherited `FederatedAtlas._build` updates `self.sources`, including the
   base-file digest. Changing the base after the cache's pre-build verification
   but before that builder ran was accepted under an unchanged root manifest.
   A temporary-fixture reproduction returned the changed payload while the
   manifest base digest differed from the reported source digest. The repair
   freezes expected base, delta, and manifest hashes from the manifest chain in
   independent immutable mappings, checks against those mappings after the
   inherited build, and rejects inconsistent builder-produced source metadata.
   Regressions cover changes immediately after chain validation and immediately
   before the inherited builder. Both reject; partial output and leases are
   cleaned up.
3. Digests first sampled after source-index construction could describe newer
   configured bytes than those indexed. The repair captures configured source
   pins before construction and auxiliary grammar/coordinate/library pins before
   parsing, then checks them afterward. Auxiliary handle source hashes are also
   checked. Regressions mutate the grammar during each constructor and require
   rejection plus connection closure. The public `DirectQuestionSearch.pins`
   key set is unchanged; extra auxiliary checks stay inside the constructor.

## Operational findings

- The current managed default is
  `/home/ogi-agent/.cache/poly-complex/atlas-v2`, with a shared 2 GiB logical-file
  byte cap and at most three owned snapshots. It does not adopt or remove the
  historical `/tmp` caches. Explicit historical backend configurations remain
  historical implementations, not a claim that their storage behavior changed.
- Source and chart views instantiate the same managed atlas implementation and
  key the same `index.sqlite` by the full configured root-manifest SHA-256.
  Cold construction is directly to disk, with SQLite page-count admission,
  journal/WAL disabled, memory temporary storage, and bounded retry after
  eviction. This is a disk bound, not a bound on all Python retrieval-index RAM
  or filesystem allocation-unit overhead.
- A root exclusive admission/build lock serializes cooperating writers. Shared
  entry leases last until the SQLite connection is successfully closed;
  inactive entries alone can receive the exclusive lease needed for eviction.
  Wrong-thread close retains a live lease, and the lock wait is bounded.
  Existing tests cover process contention, live-reader eviction rejection,
  inactive LRU eviction, partial-build interruption, pressure cleanup, invalid
  projection rebuilding, and post-lease-transfer constructor failure.
- Root ownership markers and exact entry layouts fail closed on unowned paths,
  unknown children, wrong shared budgets, symlinks, hardlinks, writable/foreign
  owned files, and unsafe root choices. Only validated derived files are
  removed. The implementation explicitly supports cooperating local processes
  on POSIX-flock filesystems; this review does not certify hostile concurrent
  filesystem replacement or distributed/network-lock semantics.
- `metadata_rows` and streamed reviewed rows preserve the inherited source
  field projections. Deterministic ranking remains the imported Theory267
  ranker; the source query/close methods remain inherited from Theory258.
  Annotation order remains the Theory267 erratum/bindings followed by Theory269
  clarifications. The change supplies neither new native operands nor authority.
- The managed chart adapter preserves the V3 ranking/registry methods while
  replacing storage and adding constructor cleanup. The operator CLI routes
  chart construction through it; source retrieval and explicit native execution
  remain separate modes.

## Validation and frozen receipt boundary

Commands run after the repairs:

```text
PYTHONPATH=apoly python -m unittest discover -s tests -p test_theory323_cache.py -v
PYTHONPATH=apoly python -m unittest discover -s tests -p test_theory323_source_safety.py -v
```

Result: 19 cache tests and 5 source-safety tests passed. These are bounded
computational/regression checks, not mathematical promotion.

Reviewed repaired code hashes:

| File | SHA-256 |
| --- | --- |
| `apoly/theory323_cache.py` | `1d90f793146c9e9083326533094b8e57c943c75a82d4301e45ac2f9329d1cab8` |
| `apoly/theory323_source_index.py` | `93c07c281e0971093b063ed3c4ca7f992ae097d4182e6be7f0a7aab2bd01a58f` |
| `apoly/theory323_source.py` | `7698b1a7fe19e18627d0fe75bdbc2514e39cef3007243ba73940490647d4454a` |

The existing `theory323-cache-integration.json` is internally consistent: its
source-probe digest matches the frozen probe, its source/chart paths and root
digests agree, source construction was cold, chart construction reused the
projection, and it records 16 ordered arm comparisons containing 48 result IDs
(eight queries, two arms, three IDs). Its scope is the same parent data and
unchanged rankers, not universal ranking equivalence or search-yield gain.
Its code pins predate these repairs and must remain historical evidence;
they do not validate the repaired implementation. A new append-only integration
receipt is required and belongs to the main integrator's final runtime freeze.

At this review stage, `theory323_services.py` still has a `PENDING` dependency
digest. Its fail-closed behavior is appropriate, but final live native service
readiness and the new atlas/grammar/runtime dependency freeze are not yet
certified by this initial review. A later review addendum may validate those
artifacts without rewriting this initial evidence boundary.
