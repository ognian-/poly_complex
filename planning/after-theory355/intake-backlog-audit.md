# Inherited relation backlog: recovery audit

Planning baseline: `f4564766c7bbf9889fea077131e16fdd41e01a2e`.
This is a records audit, not a new adjudication of the source mathematics.

**The failed thread did build the intended backlog before takeover.** Its
October 1 instructions and response explicitly paired source reading with
mechanism cards, cross-batch recombination and later receiver-local work.
Commit `724a0803b` introduced the census and backlog infrastructure. Its last
committed checkpoint was
`eb77871ef1072a6c89becf5a507e471ea635c915` on October 3. The frozen phase-IK
packet contains 1,842 reading receipts, 5,186 mechanism cards and 1,049 proposed
atlas contacts across 934 cards. See
[work-41371.md](../../work-41371.md) and
[phase-IK](../../literature/september-2026/snapshots/phase-ik-manifest.json).
The recovered rollout ends in an aborted turn after that checkpoint; later
phase-MA and phase-MX material must not be attributed to the failed thread.

The current, revision-resolved validated shards contain:

| Intake | Readings | Mechanism cards | Proposed contact rows |
| --- | ---: | ---: | ---: |
| September | 3,140 | 16,639 | 1,659 |
| October high-value | 1,833 | 1,479 | 412 |
| October additions after exact reuse | — | 132 | 28 |
| Combined, counting reused mechanism IDs once | — | 16,771 | 1,687 |

October reuses 1,347 September cards. These are candidate/card counts, not
counts of independent mathematical relations or proved constructions. Its
README's 28 contacts counts new contacts; it does not count all 412 contacts
in its reused and new cards.
Of the reused IDs, 165 have different revision-context fields because October
adoption drops predecessor links belonging to September. Their mathematical
payloads agree after removing only `supersedes_sha256` and `correction_reason`.
Both library head digests remain pinned; the combined view retains September's
original correction history rather than declaring the full rows byte-identical.

Cards retain operations, inputs, guards, residuals, cheap tests, hypotheses and
reopening conditions. They remain advisory and noncomposable, with
`automatic_promotions = 0`. That is the correct intake authority boundary.
September's depth attestations are 2,539 structural, 155 selected-deep and
446 incomplete readings; searchable coverage does not mean full proof review.
Later work records retain substantial receiver-local integration, including
Theories347–355, but the intake heads have no comprehensive join to subsequent
integration/disposition records. Reading, retrieval and later scoped proofs
were preserved; a reliable view of remaining relation work was missing.

There is also a recovery trap: September's immutable full snapshots end at
phase-MX (2,992 readings and 16,406 cards). The final 148 readings and 233 cards
are present in validated canonical shards. Importing only the last snapshot
would lose them. October has no corresponding full-snapshot directory.
The frontier therefore resolves all validated shards with the existing
`september_intake.resolve_revisions` rules, preserving correction chronology.
It pins their aggregate and resolved-head digests instead of copying 16,771
cards into another backlog.

The new [frontier ledger](../../discovery-frontier/README.md) adds the missing
join. Its selected relations reference stable card IDs or pinned source/work
records. Completed local questions leave the active view; residual questions
remain as separate, more precise entries. The full inherited source pool stays
available for future discovery. This initial join covers selected leads and
known outcomes; it is not an exhaustive retrospective adjudication of every
intake card. Intake itself does not become a deep-review campaign.

Forensic inputs include the read-only rollout at
`/home/ogi-agent/.codex/sessions/2026/08/20/rollout-2026-08-20T13-36-19-01a01ebe-3eb6-7860-8fee-e4c7afbc5735.jsonl`.
Only narrowly selected prose and checkpoint history were inspected; its large
tool-output stream is not copied here. The manifest records file digests,
resolved counts and the historical checkpoint pins. No historical snapshot,
source card or mirrored corpus was rewritten.
