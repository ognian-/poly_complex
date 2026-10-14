# Read-only official commitment checker cache

The unchanged official checker is `apoly/research_commitments.py`, 16,529 bytes, SHA256 `fe05137e6f61d31505265acea0aba96967fb264745ff674d6bf63a1a6cb41fbb`. The wrapper verifies those bytes and executes that exact verified buffer as the imported module. It changes only the module's `check_ref` callable; its original implementation, main, projection, scope checks, closure predicates and JSON output remain intact. It writes no repository files.

The production ledger audit found 81,858 reference occurrences, 75,810 complete reference identities, and 1,683 distinct path/hash pairs. Of these, 74,120 occurrences carry `json_pointer`. A cache keyed only by the full reference would retain most first-pass hashing. Root therefore explicitly authorized a second cache for the exact ordinary-file predicate.

Every canonical full reference identity is recorded, including external/commit/symlink calls and recursively qualified witnesses. Eligible ordinary identities are tracked separately. The predicate key contains resolved root, literal and resolved file paths, expected SHA256, and device, inode, mode, size, mtime_ns and ctime_ns. Each call repeats containment, nonsymlink regular-file and metadata inspection. A hit receives a second snapshot; changed metadata delegates to the original checker. Only successful original checks with matching before/after snapshots enter the predicate cache. A fresh successful original call whose file changes during the check is returned as the original point-in-time success, without caching it; no atomic filesystem snapshot is claimed.

The original ordinary-file branch does not validate `bytes`, `json_pointer`, or other documentary fields. Their full identities remain distinct, but they may share its identical verified path/hash predicate. This wrapper makes no claim that these ignored fields were validated. An unseen predicate, changed expected hash, changed metadata, missing file or inspection failure invokes the original implementation. All refs containing any `commit` key are conservatively uncached, including falsey values. External address qualification and its recursive witness checks are uncached. Paths with any symlink component are uncached. Original failures propagate and are never cached.

Independent skeptical review exercised 26 controls, including same-size content change with restored mtime, renamed replacement, expected-hash changes, ignored bytes/pointer fields, symlink retarget, external qualification changes and recursion, git commit references, error nonmemoization, mutation during the first check, and malformed/uncanonicalizable ignored metadata. It found and prompted two pre-seal improvements: distinguish all canonical refs from eligible refs, and ASCII-escape canonical identities so ignored lone-surrogate metadata cannot break diagnostics. The final wrapper passes those controls.

The separate small fixtures invoke the original main and cached main for `list`, `validate` and `closure`; valid JSON stdout is byte-identical. Invalid scope and changed-evidence failures retain the same exception type and message. No production ledger replay was performed for these tests.

Usage preserves the original command and arguments:

```bash
python3 -B campaign-code/theory402/review-publication/memoized_commitment_check_v1.py closure --scope campaign-code/theory402/executed-scope-v1.json
python3 -B campaign-code/theory402/review-publication/memoized_commitment_check_v1.py validate --scope planning/after-theory402/scope-v1.json
```

Capture stdout as the official checker JSON and stderr separately as cache-execution diagnostics. For example, root may redirect them to new immutable closure and successor receipt filenames. Stderr emits a separate JSON summary with the exact official checker pin, cache scope, original/hit counts, canonical-reference identity digests, explicit ignored-metadata limitation and elapsed time. On failure the original exception remains a failure; the presence of a cache summary is never PASS evidence. Root should pin the wrapper, official checker, this engineering/independent review, exact command, exit code, stdout and stderr in a separate execution receipt.

No running uncached checker was interrupted by this work. Root decides whether to stop a redundant unfinished run after adopting this wrapper. The official closure and successor checks still must actually complete successfully.
