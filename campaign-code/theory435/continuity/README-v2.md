# Theory435 detour hardening, version 2

All version1 files, scopes, staged ledger bytes and test receipts remain intact.
This version addresses the four issues in the independent continuity review.
It applies only to the original Theory435 opening and its actual closure.
Although closure checks a complete latest-prefix successor handoff, that successor
requires a separately reviewed continuation gate before another campaign opens.
There is no claim of generic successor re-entry support.

`detour_gate_v2.py` preserves the canonical projection, complete inherited scope,
three active questions, deferred-status guards and actual closure obligations.
It adds strict physical-path resolution through the existing segment adapter's
`contained` helper, including staged overlay destinations. Symlinked paths and
parents escaping the root cannot supply supplemental evidence.

Actual closure's `paper_to_execution` object must now contain:

- Finite, nonboolean integer/float `actual_units` and `implementation_units`.
  Total must be positive and implementation must lie between zero and total.
  The protected quarter is tested with exact rational comparison, avoiding
  floating overflow and subnormal underflow.
- A nonempty `rationale` string, `administration_and_writing_excluded: true`,
  and a nonempty `evidence` list of physical pins. Root and reviewers still decide
  whether the substantive work and exclusion claims are accurate.

`opening-proposal-v2.json` inherits the exact v1 scope, suffix and proposed
manifest. It explicitly pins the canonical checker, cache, canonical adapter and
segment adapter. `install_opening_v2.py` checks all four mandatory pins and every
additional declared proposal dependency before staging and again before any
installation. It also rechecks the admission pins after validation. This helper
can verify an already-installed exact opening; it does not republish a scope.

Root adoption uses a new admission naming physical pins `proposal`, `gate`, and
`install_helper` for the corresponding v2 files, plus root approval and pinned
independent review as documented in the v1 README. Then, if installation or
verification through the helper is appropriate:

```sh
python3 -B campaign-code/theory435/continuity/install_opening_v2.py --admission campaign-code/theory435/root/detour-opening-admission-v2.json
```

An opening already installed through the independently approved v1 helper need
not be reinstalled. Root can execute the hardened read-only gate directly:

```sh
python3 -B campaign-code/theory435/continuity/detour_gate_v2.py opening --scope campaign-code/theory435/continuity/execution-scope-v1.json
python3 -B campaign-code/theory435/continuity/detour_gate_v2.py closure --scope campaign-code/theory435/root/executed-detour-scope-v1.json
```

The closure command is expected to fail until actual events, evidence, honest
effort reconciliation and a complete successor have been recorded. Campaign
completion still does not certify the user's satisfaction or end the detour.

Fast changed-branch controls:

```sh
python3 -B campaign-code/theory435/continuity/test_detour_hardening_v2.py
```

These reject NaN, infinity, boolean/string counts, over-total or negative
implementation, zero total, sub-quarter work including subnormal underflow,
missing rationale/evidence, admitted administration, symlink escapes including
overlay bypasses, and missing/tampered declared dependencies. They verify the
original sealed artifacts remain byte-identical. They reuse the actual v1
historical opening receipt only for its unchanged canonical/conservation
branches; they are not a new full opening or positive closure replay. Root runs
the actual installed v2 opening separately. Mathematical pertinence and a complete
positive closure still require actual campaign evidence and independent review.
