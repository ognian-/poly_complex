This is an advisory, versioned byte-digest wrapper for the unchanged
`apoly/research_commitments.py`, pinned at SHA256
`fe05137e6f61d31505265acea0aba96967fb264745ff674d6bf63a1a6cb41fbb`.
It does not alter the historical checker or supply mathematical authority.
The original running checks are unaffected.

The wrapper executes the original `main` and its guards. An exact source anchor
changes only digest acquisition in `check_ref`: every reference-specific guard,
including the complete original external-qualification reference match, runs on
every invocation. Ordinary `bytes` and `json_pointer` fields retain their
original behavior; this is not a new JSON-pointer validator. Git `show` calls
are not cached, and each distinct full Git specification is checked again at
the final seal because a commit string can name a mutable reference.

A module-local Path subclass tracks the actual semantic reads of the ledger,
scope, pointer, historical manifests, successor scope and qualification registry.
Local digest reuse requires unchanged path resolution, device, inode, size,
mtime_ns, ctime_ns and mode. Reads check path and open-file identities before and
after hashing. Every distinct observed file is reread and hashed at completion,
followed by another path/stat sweep. Original successful stdout is captured and
released only after that seal and original/wrapper implementation checks pass.
This is a guarded validation epoch, not a filesystem transaction: callers must
keep the validation inputs stable and treat any snapshot-change rejection as a
failed run requiring investigation.

The digest cache retains no evidence byte bodies. Hashing streams in 1 MiB
chunks; metadata is bounded to 10,000 files, 20,000 path bindings and 4,096 Git
specifications. Direct semantic reads required by the original parser have a
512 MB per-file bound. No hashlib or global pathlib functions are monkeypatched.

After independent review and root authorization, run the original arguments
through the wrapper. Optional cache receipts are separate provenance; stdout
retains the exact original JSON shape. Receipt paths must be new files in an
existing contained repository directory.
Per-file stat/digest entries are historical snapshot observations, not promises
that mutable aliases will retain those bytes in later campaigns.

```sh
python3 -B campaign-code/theory399/continuity-review-followup/checker-cache-v1/checker_cache_v1.py \
  --cache-receipt campaign-code/theory399/continuity-review-followup/checker-cache-v1/actual-closure-cache-v1.json \
  closure --scope campaign-code/theory399/executed-scope-v1.json

python3 -B campaign-code/theory399/continuity-review-followup/checker-cache-v1/checker_cache_v1.py \
  --cache-receipt campaign-code/theory399/continuity-review-followup/checker-cache-v1/actual-successor-cache-v1.json \
  validate --scope planning/after-theory399/scope-v1.json
```

Fixture tests use temporary miniature repositories. They do not execute the
live campaign scope, replay mathematics, or replace an official receipt. Test
results and independent review are pinned separately before root use.
