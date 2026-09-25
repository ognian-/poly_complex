# Theory260 publication integration review and live provenance hardening

This is a bounded secondary review of `apoly/theory260_publication.py` and
`apoly/theory260_search.py`, followed by a separately requested live wrapper.
The reviewer did not execute publication, modify its output files, change
frozen core code, or rerun a held-out efficacy experiment. Source-role
classification and mathematical authority remain main-agent adjudications;
`automatic_promotions = 0`.

## Publication review

One concrete pre-publication blocker was found: `verify()` requested the
nonexistent conditioned-halo field `hard_benchmark_discharges`. The actual
schema uses `hard_obligations_discharged`. The main agent corrected the
unrun publication builder. A subsequent read-only call of `verify()` passed.
No earlier published evidence was rewritten by this correction.

The inspected builder is compatible with the parent append-only formats:
grammar rows have ordinal/payload wrappers and a version-2 parent-linked
manifest; atlas collections retain ordinal/payload wrappers, per-segment
hashes and semantic target digests; coordinate metadata links to the parent's
JSONL and appends seven new records. The parent coordinate chain was read
and validated through all 485 records. Coordinate values and authority are
asserted unchanged while labels, review provenance, and guards are appended.

At review time there were 22 native planner rules and 32 publication specs,
all with distinct slugs and existing evidence paths. The expected deltas are:

| Collection | Parent | Added | Expected current |
| --- | ---: | ---: | ---: |
| Atlas nodes | 26861 | 38 | 26899 |
| Atlas edges | 28616 | 43 | 28659 |
| Atlas higher cells | 5709 | 4 | 5713 |
| Atlas proof routes | 169063 | 37 | 169100 |
| Atlas residual signatures | 5025 | 9 | 5034 |
| Grammar productions | 44360 | 32 | 44392 |
| Coordinates | 485 | 7 | 492 |

The higher-cell incidence lists refer to component edges created by the same
builder. The two historical Theory147 successor nodes, `t147-result-33` and
`t147-result-42`, exist in their original node delta. Source-role coverage is
111948 of the frozen historical denominator 279845, leaving 167897; these
counts are not constructor-binding or theorem-reproof counts. The builder's
main-input and registry hashes passed its read-only verification.

No authority promotion was found in the reviewed schema choices:

- All grammar additions retain `semantic_executable=False`, `executor=None`,
  and manual native API descriptions rather than automatic atlas bindings.
- The enriched and oplax rows remain source-scoped and lack native APIs.
- The general tower, derived arrow equivalence, and branching-family claims
  are distinguished from their bounded executable instances.
- Noninvertible equipment squares, arbitrary enriched replacements, and
  native geometric/solid realizations remain explicit residuals.
- Source-role review, finite mathematical mechanisms, and the separately
  identified Lean algebraic kernel are not represented as one authority class.

Limits: this review inspected builder/schema compatibility rather than
independently reconstructing the complete new atlas or checking every
mathematical source. Final delta materialization, public-link tests, current
index smoke tests, and checking the separately claimed Lean run are the main
agent's publication/closure lane. The presence of an evidence path alone is
not proof that its theorem is correctly implemented.

## Frozen wrapper findings

The frozen core correctly separates retrieved sources from explicitly
supplied constructor payloads. Its inner planner packet is digest-checked
and regenerated before execution. Its v2 outer/source/construction question
guard is retained. Two remaining integration issues were reported read-only:

1. `propose()` returned `self.pins` by reference. Mutating the returned
   dictionary could therefore mutate the engine's own pin state and defeat
   the intended original-snapshot check. This is a provenance-integrity
   issue, not a discovered false mathematical result from the exact receivers.
2. The original CLI delegated `--out` directly to the append-only installer,
   whose `ROOT / path` operation does not itself constrain absolute paths,
   parent traversal, or symlink escapes to the repository.

The frozen implementation was **not changed** to repair these findings.
All hashes listed by `implementation-freeze-v2.json` still matched in the
post-hardening audit. The original experimental record therefore continues
to describe exactly its frozen implementation.

## Separate live hardening layer

The requested live entry point is `apoly/theory260_live_search.py`, class
`AtlasConstructiveLiveSearch`. It subclasses the frozen strategy and adds:

- an immutable original pin snapshot, including the live wrapper's own hash;
- detached copies of returned envelopes, so their pin dictionaries cannot
  alias engine state;
- original-file hash checks and rejection of mutated engine/envelope pins;
- explicit envelope shape checks before delegating mathematical execution;
- repository-contained CLI output paths, rejecting every `..` component,
  absolute paths outside ROOT, directory destinations, and resolved symlink
  escapes. Absolute paths inside ROOT are allowed.

The existing append-only installer still handles safe outputs; files with
different existing contents are not overwritten. Unsafe output paths are
rejected before index construction, and containment is checked again just
before installation. This is a local CLI boundary, not a hardened filesystem
sandbox against a concurrent hostile process replacing directories between
checks. `--given` remains an explicitly selected read-only input path.

Neither planner rules, goal interpretation, ranking, candidate selection,
checker budgets, nor mathematical receivers are changed. Live envelopes state
that this is post-heldout provenance-only hardening and that no new
performance evaluation has been conducted. The publication may select this
wrapper as the current live API while retaining the old frozen experiment.

Command:
`PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=apoly python -m unittest test_theory260_live_search -v`.
Result: **9 tests passed**. Lightweight fake initialization avoids a full
atlas rebuild; an actual explicit one-step rational-chain plan checks that
the construction packet is identical to the core packet and still uses one
checker call. Other tests cover pin aliasing, snapshot mutation, file-hash
changes, malformed envelopes, mismatched questions, relative/inside absolute
outputs, traversal, symlink escape, early CLI rejection, and safe append-only
output plus engine cleanup. These are development safety tests, not new
mathematical-discovery or held-out performance results.

Live implementation SHA256:
`fb8b8291cb3cff7cbd1e0ca284293538126ed4864a910cdb1b2f5d01b34d4c1a`.
Test SHA256:
`0d6a5bc6bac7df711673eddaa8c8f51bffb2497bb4118a0ae789fd6de7faaa9a`.

## Main publication completion note

After the review-time table above, main integration added 24 Work provenance
nodes and 24 provenance edges so the fine-grained records are reachable from
the atlas. The actual publication therefore adds 62 nodes and 67 edges,
giving 26,923 nodes and 28,683 edges. All other table totals are unchanged.
These extra edges are evidence addresses, not new mathematical morphisms.

The first coordinate-build attempt exposed three records whose entire
two-field axis was absent, rather than merely mislabeled. No coordinate
delta was published by that failed attempt. The builder now appends exactly
the reviewed field axis for those two-column arrays and refuses other shapes;
four new publication tests cover absent/existing axes, shape rejection and
declaration authority. The original coordinates and values remain unchanged.
The successfully reconstructed publication contains seven clarifications.
