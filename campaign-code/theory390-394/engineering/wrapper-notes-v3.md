# Commitment document-pin wrapper v3

`validate_commitments_v3.py` memoizes the exact official `check_ref` document-pin
predicate inside one invocation. It does **not** validate JSON pointers. The
official predicate does not interpret `json_pointer`, `uncompressed_*`, or a
contained noncommit reference's declared `bytes`; pointer-specific references
to the same unchanged document therefore reuse the same successful pin check.

Contained noncommit cache keys are `(root, normalized literal path, sha256)`.
Every use rechecks containment and the current raw path's resolved file identity
(resolved path, device, inode, mode, size, mtime, ctime). Resolving the raw path
preserves the official reader's behavior for symlinks followed by `..`; two such
paths sharing a normalized literal key cannot reuse a check for different
resolved files. A changed expected hash requires another official check.

External references retain complete reference identity and the official
qualification checks. Cache reuse requires an unchanged, contained registry and
witness; the initial registry stamp is retained through reparsing and witness
verification. A changed registry invalidates the cache before consulting its
old witness, allowing a legitimate replacement to remove that witness.
Commit references always invoke the official reader. Mutation
guards use explicit exceptions and remain active under `python -O`.

The wrapper pins the reviewed `check_ref` source digest and refuses to load after
that predicate changes until cache equivalence is reviewed. Caches never persist
across invocations. `original_checks` counts actual delegated calls, including
failed calls and qualified witness rechecks; cache hits are reported separately.

From the repository root:

```sh
python campaign-code/theory390-394/engineering/check_validation_cache_v3.py
python campaign-code/theory390-394/engineering/validate_commitments_v3.py validate --scope PATH
python campaign-code/theory390-394/engineering/validate_commitments_v3.py closure --scope PATH
```

Replace `PATH` with the intended existing commitment scope. The wrapper forwards
all official CLI arguments, including repeatable `--changed-line`. It preserves
the official command's JSON on stdout and reports cache counters on stderr.
Separate invocations start cold; even the official `list` command checks all
historical references. Run required checks at frozen phase boundaries rather
than using them as repeated progress polls.

The synthetic selfcheck retains all six v2 controls and adds document sharing
across different pointers, changed hashes, external full-reference identity,
symlink containment transitions, symlink/`..` collisions, registry mutation
during reparsing, and commit-reader delegation. These are engineering controls,
not a campaign closure receipt or mathematical promotion.
