# Invocation-local commitment evidence cache

`research_commitments_cached_v1.py` runs the original
`apoly/research_commitments.py` implementation with one temporary replacement:
contained local `check_ref` calls reuse an already verified digest while the
resolved path and `(device, inode, size, mtime_ns, ctime_ns)` remain identical.
The original checker source is pinned by SHA-256 and compiled from those exact
verified bytes. Its projection, scope, historical-frontier, closure, and command
logic remain unchanged. Nothing in the global checker is edited.

```sh
python3 campaign-code/theory387/continuity-cache/research_commitments_cached_v1.py \
  closure --scope PATH_TO_ORIGINAL_CLOSURE_SCOPE \
  --cache-report PATH_TO_CACHE_RECEIPT
```

`validate` is also supported with the original options. These commands call the
original `project`; direct Python users can install `LocalEvidenceCache` around
an unchanged `project` call and must call `finish` before accepting its result.

Every distinct local path/digest is validated by the original function at first
use and rehashed by that function at finish. Metadata and resolution are checked
before and after both reads, on every cache hit, and in a final metadata sweep.
A different expected digest never shares a cache hit. Changed files or symlink
targets fail conservatively, including equal-content replacements. Commit refs,
external refs, and external qualification witnesses delegate without caching.
Original stdout is buffered until the final evidence audit and original-checker
source audit succeed. A failed run cannot release an earlier buffered `PASS`.
No cache persists between invocations, and no authority is promoted.

This bounds ordinary concurrent filesystem changes using operating-system
metadata; it is not a filesystem snapshot or a defense against a privileged
adversary forging inode timestamps. Keep the evidence tree stable while checking.
The wrapper does not add validation for fields that the original checker ignores.

`test_cached_v1.py` exercises the actual original checker on small temporary
fixtures. Its 19 tests include project equality, byte-identical original
`validate`/`closure` outputs, preservation of a closure rejection, changed digest,
changed bytes with restored mtime, atomic replacement, symlink retargeting,
mutation during first validation and during final rehashing, withheld stdout,
and uncached external/commit references. `bounded-test-receipt-v1.json` records
the executed test result and code pins. It certifies these bounded checks only;
the root-owned actual closure output and cache receipt certify the real run.

The repeated-reference fixture makes 200 logical reference checks and performs
two original byte reads: first validation and final revalidation. Real savings
depend on the ledger's repeated references and are reported by the actual cache
receipt, not inferred from that fixture.
