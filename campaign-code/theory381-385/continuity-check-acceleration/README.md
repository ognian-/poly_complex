# Candidate run-local I/O adapter for the original commitment verifier

This administrative candidate is for root review before possible use in
Theory384/385. It does not alter `apoly/research_commitments.py`, produce a
campaign closure receipt, or rerun any actual mathematical ledger. It receives
zero paper-to-execution or mathematical research credit.

The adapter loads and executes the exact source bytes of
`apoly/research_commitments.py`, pinned to SHA-256
`fe05137e6f61d31505265acea0aba96967fb264745ff674d6bf63a1a6cb41fbb`
(16,529 bytes). It calls that module's original `main()`, with the original
argument parser, scope/project/closure functions and `check_ref` body.
A source mismatch fails before execution and is checked again before output.

Only the private `ObservedPath.read_bytes()` call while inside the original
`check_ref` is adapted: it returns a digest token whose `hexdigest()` is obtained
by streaming the actual file once. The module-local SHA-256 adapter recognizes
that token; every ordinary byte-string hash still uses `hashlib.sha256`.
This is safe only under the pinned implementation, in which this evidence-read
result is consumed immediately by SHA-256. No general `Path` or `hashlib`
function is monkeypatched, and the original function body is not rewritten.

Every reference still runs the original literal/resolved path containment,
qualification matching, witness, digest and commit guards. References include
the complete dictionary because qualification lookup compares it exactly.
Qualification JSON and `git show` output are deliberately uncached. Ledger,
scope, pointer and qualification reads return actual bytes/text and are
monitored for changes. Ordinary `check_ref` does **not** check `json_pointer` or
the declared byte count; this adapter does not add or advertise such checks.

The cache is local to one process/run and retains digest/identity metadata,
not evidence bytes. A cached read requires the same resolved target, device,
inode, mode, size, modification time and change time. Reference addresses and
contained symlinks are monitored separately. After the original CLI finishes,
the adapter replays every distinct full reference through the original guard
body, freshly hashes every observed file, repeats metadata/address checks, and
rechecks the source pin. Any detected change invalidates the complete run.
The original stdout, including `PASS`, stays buffered until these checks finish.

This is stricter than the original under concurrent mutation: replacement by
identical bytes or retargeting a symlink to an identical contained file rejects
the run. It is not an atomic filesystem snapshot or protection against a
privileged adversary falsifying filesystem metadata. Files must remain stable
through completion, and the ordinary final-check/use race still exists. The
adapter is intended as a standalone CLI process; its temporary `sys.argv` and
stdout redirection are not a concurrent in-process library API. CLI arguments
are forwarded unchanged; Python-only hooks exist for temporary fixture tests.

Fixture validation:

```sh
python campaign-code/theory381-385/continuity-check-acceleration/test_cached_verifier_v1.py
```

The fixture exercises all three actual CLI command branches (`list`, `validate`,
`closure`) on a complete two-event ledger, predecessor/closure/successor scopes,
manifest/pointer pins, and qualification/commit variants. It compares exact
stdout with the uncached original; hostile cases check wrong hashes, outside
symlinks, unreviewed/duplicate/incorrect qualifications, changed evidence,
changed scope and qualification registry, contained same-byte symlink retarget,
changed verifier source, and forced mismatch at the final full rehash. Invalid
`json_pointer` and ordinary byte-count metadata are deliberately accepted by
both executions, preserving the actual authority boundary.

`validate_adapter_v1.py` additionally creates one temporary repeated-evidence
fixture and freezes `fixture-review-receipt-v1.json`. Its timings are a local
synthetic observation, not a campaign speed guarantee. The receipt generator
refuses to overwrite an existing receipt.

Only after root review, an example invocation would be:

```sh
python campaign-code/theory381-385/continuity-check-acceleration/run_cached_verifier_v1.py closure --scope PATH_TO_CURRENT_SCOPE.json
```

No such actual campaign invocation has been run by this engineering task.
The current Theory383 uncached checker was left alone. Adoption, any authority
wording in future receipts, and source-pin refreshes remain root decisions.
