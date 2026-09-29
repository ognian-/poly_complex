# Theory323 bounded shared atlas cache

Maintenance baseline: repository commit `5fb4ad11d`. This is a derived-index
resource/lifecycle change, not a mathematical promotion. No historical source
file, canonical source, corpus mirror, or old cache was modified or deleted.

## Diagnosis

`persistent_federated_atlas.py` defaults to
`/tmp/poly-complex-atlas-cache`, has no retention limit, and creates a full
in-memory `FederatedAtlas` followed by an on-disk backup when a digest is absent.
`theory296_source.py` uses a different, prefix-keyed `theory260-...` subdirectory
and a constructor-only lock. The maintained chart CLI previously used the
persistent-atlas default. Thus source/chart paths could create separate copies;
old snapshots accumulated; the source lock did not protect chart construction
or lifetime eviction. This explains the mechanism for accumulation, not a
retrospective byte-for-byte attribution of the user's removed 31 GB.

## New adapter and integration API

`apoly/theory323_cache.py` exposes:

```python
cache = ManagedAtlasCache()  # optional explicit root/budget for callers/tests
atlas = ManagedPersistentFederatedAtlas(repository_root, manifest, cache=cache)
try:
    atlas.ids()              # inherited persistent/federated read API
finally:
    atlas.connection.close() # releases the lifetime read lease too
```

`cache_dir=` means the **new managed root**, not a historical leaf directory.
The adapter also supports `cache.open_atlas(...)` and atlas context management.
Source and chart wrappers must instantiate this same class; merely passing its
directory into the historical builder would bypass the resource guarantees.
The inherited query API and content-addressed payload checks are retained.

The default is the explicit absolute directory
`/home/ogi-agent/.cache/poly-complex/atlas-v2` (the user's
`~/.cache/poly-complex/atlas-v2`), with **2 GiB logical regular-file bytes and at
most three digest snapshots**. Each full manifest SHA-256 has one directory and
one published `index.sqlite`, shared independently of source/chart caller.
Root ownership markers pin the shared budget; incompatible policies reject.
To change policy, select a new dedicated root explicitly. No environment
variable or temporary-directory default silently redirects this cache.

## Resource and safety boundaries

- A root admission lock serializes accounting/builds. Each entry has an
  exclusive build/eviction lease and shared connection-lifetime read leases.
  Inactive least-recently-used entries can be removed; active entries cannot.
  The default admission-lock wait is bounded at 60 seconds, then rejects.
- Cold construction calls the inherited exact `FederatedAtlas._build` directly
  into disk SQLite. There is no `:memory:` projection or backup copy. SQLite's
  page cap is set from the remaining root budget, with journals disabled,
  memory-only temporary sort storage, and an 8 MiB SQLite page cache. The
  unpublished build file is included in accounting. A byte-cap failure removes
  that owned staging file and may retry after evicting an inactive snapshot.
- Source digests are verified for both warm and cold opens; cold construction
  rechecks them before publication. Cache metadata must match the manifest,
  source map, collection counts, and schema. Canonical payloads stay external.
- Only exact schema-marked directories and the explicitly enumerated regular
  derived filenames can be removed. Unowned roots, unrecognized children,
  directory/file symlinks, hardlinked files, foreign ownership, and writable
  group/other entries reject without pruning those targets. Deletion uses
  explicit `unlink` plus an empty-directory `rmdir`, never recursive deletion.
- Aborts release locks and close SQLite. Historical callers' existing
  `connection.close()` paths release shared leases; double close is harmless.
  An unsuccessful wrong-thread SQLite close does not release an active lease.

These guarantees concern cooperating same-user local processes on a filesystem
supporting POSIX `flock`. They are not a security boundary against a malicious
same-user process replacing paths or bypassing the API. The byte budget counts
logical file sizes, not filesystem directory/inode allocation or block
rounding. It does not bound canonical repository size, the operating system's
page cache, or the existing lexical indexes' memory. Callers must close their
connections explicitly; they must not mutate the read-only projection. No
claim is made that cached metadata itself proves a mathematical statement.

## Validation

Run the bounded fixtures without constructing the production atlas:

```sh
PYTHONPATH=apoly python -m unittest discover -s tests -p 'test_theory323_cache.py' -v
```

Seventeen tests cover exact table/payload equivalence to the historical
in-memory constructor; cold disk-only construction and warm reuse; two real
concurrent processes producing one build and one reuse; multiple active reader
leases; pressure/LRU admission; bounded SQLite failure and retry; abort cleanup;
source and manifest mutation; invalid-cache reconstruction; root policy and
digest-directory collisions; unknown files; symlinks and hardlinks; lock timeout;
wrong-thread close; and initialization-failure lease cleanup. These are
computational maintenance checks, not proof certificates. Production CLI
integration and its current-data receipts are the main campaign's separate
responsibility.
