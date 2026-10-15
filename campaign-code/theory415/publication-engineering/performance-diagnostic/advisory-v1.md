# Recovered approved commitment-checker route

The safest immediate action is explicit reuse of the unchanged, already
root-admitted Theory397 v2 invocation cache on frozen Theory415 inputs. A new
checker or a Theory415 implementation campaign is unnecessary. This diagnostic
has not invoked the wrapper, terminated either original process, changed a
checker, or reported an unfinished original invocation as passing.

The exact historical authority is
`campaign-code/theory397/root/commitment-cache-adoption-v1.md`: “V2 is admitted
for explicit invocations on frozen inputs.” It follows independent review at
`campaign-code/theory397/commitment-checker-cache-review/advisory-v1.json`
(24 independent control groups) and author controls (32). Actual historical
cached closure and successor invocations exited zero in
`campaign-code/theory397/root/commitment-checker-invocations-v1.json`.
`campaign-code/theory398/root/opening-validation-provenance-v1.json` records
later reuse. The original author candidate packet predates this root admission;
its “pending” language does not negate the later explicit adoption.

The live canonical checker still has SHA256
`fe05137e6f61d31505265acea0aba96967fb264745ff674d6bf63a1a6cb41fbb`,
and the approved wrapper
`campaign-code/theory397/commitment-checker-cache/research_commitments_cached_v2.py`
still has SHA256
`ec080fa48b7d365d8a1550247f736fcdeb62af84e21b998e77df7da89f10b339`.
These are exactly the historical admitted pins. No dependency/version repair was
identified by source inspection.

The measured accounting population is the current 3,989-event, 98,393,845-byte
ledger: one `project(events, ROOT)` visits 107,472 direct evidence/origin
occurrences. There are 101,174 distinct full JSON reference objects but only 1,752
distinct `(path, commit, expected_sha256)` identities (also 1,752 literal paths).
Their declared lengths sum to 2,193,054,513,686 bytes per projection versus
1,429,457,096 bytes across those distinct identities. 815 occurrences lack a
declared length; 121 use commit references; seven have absolute or parent-path
address syntax. These are ledger enumeration and declared-length figures, not
measured disk I/O, full-run timing, or a completeness claim for recursive
qualification witnesses and additional scope/frontier checks.

The canonical `main` performs one full evidence-bearing projection before
dispatch; `closure_check` performs another. Thus closure's two direct projected
populations alone account for 4,386,109,027,372 declared bytes. Reusing only exact
full JSON pins would retain nearly all that redundant work because per-row JSON
pointers differ. The admitted v2 shares successful **content/digest identities**
while recording the original reference identities. It leaves `main`, `project`,
`validate_scope`, and `closure_check` unchanged.

Current compact ledger events remain ordinary `ResearchCommitmentEvent-v1`
events with preserved scheduling predicates. The cache has no campaign number,
event-count, or event-shape cutoff. Its only replacement is invocation-local
`check_ref`; it therefore accepts the same current JSON reference shapes and
calls the same canonical algorithm. The separate Theory415 ledger encoding
admission and exact expansion receipt remain necessary: canonical `project`
does not newly expand every retained semantic reference, and the cache does not
claim to add that verification.

For each distinct contained content/digest, v2 executes the canonical full-file
check on first use and again before releasing successful stdout. It rechecks
address containment, existence, root/path/symlink/file identities, expected
digest, and symbolic Git resolution under its documented guards. External
qualification still executes the original check on every call, with registry
bytes and contained witnesses watched. Failed final audits withhold apparent
PASS output. There is no persistent success cache or skip based on an old
campaign's receipt.

Freeze ledger, explicit executed/successor scopes, frontier pointer, canonical
checker, cache, historical admission/review, and qualification registry before
and after current calls. Record actual commands, exits and output pins, with
the unchanged wrapper identified explicitly. Root may run:

```bash
python -B campaign-code/theory397/commitment-checker-cache/research_commitments_cached_v2.py closure --scope campaign-code/theory415/executed-scope-v1.json > /tmp/theory415-cached-canonical-closure-v1.json
python -B campaign-code/theory397/commitment-checker-cache/research_commitments_cached_v2.py validate --scope planning/after-theory415/scope-v1.json > /tmp/theory415-cached-canonical-successor-v1.json
```

The root controls actual invocations and any later termination of redundant
original scans. Before publishing PASS, require successful wrapper exits and
matching frozen inputs. Keep original unfinished-run elapsed/CPU/I/O diagnostic
receipts and their actual eventual disposition separate. A cached canonical
invocation is an explicit approved route; it is not an unchanged uncached
invocation or a full uncached/cached differential replay.

The equivalence boundary remains the historical one: static supported JSON
references and ordinary filesystem/Git behavior. Concurrent evidence changes
can trigger stricter failure than the uncached checker. Metadata and final
rehashing are not an atomic snapshot; they do not exclude privileged metadata
forgery, hostile filesystems, Git object corruption, or writes after the final
observation. Ledger, pointer and scope reads outside `check_ref` need the root's
explicit frozen-input checks. Local `bytes` and `json_pointer` annotations keep
their original semantics; the original checker hashes full files and does not
silently turn these annotations into stronger validation.

For Theory416, retain discoverability by pinning this existing helper, its
historical root adoption and independent review, and the actual Theory415
invocation provenance in the opening's operational-helper inventory. Carry the
explicit cached command into closure guidance alongside the canonical command;
do not overwrite either historical file or change the canonical default merely
to avoid rediscovering it. Any future change in canonical source digest needs
a separately versioned, reviewed adapter. No research result, mathematical
closure, protected paper-to-execution credit, or successor opening is supplied
by this recovered maintenance route.
