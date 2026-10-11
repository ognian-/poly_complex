# Theory382 publication preparation

This is an engineering migration of the reviewed Theory381 serializers. Root
supplies and adjudicates every mathematical input. No preparation or selfcheck
publishes mathematics, changes aliases, appends the ledger, closes a campaign,
commits, pushes, or completes the enclosing Theory381–385 goal.

`campaign_context_v1.py` consumes the pinned actual clean predecessor capture
through `continuity-prep/adapter-input-v1.json`. The exact baseline, ledger count,
opening conservation counts, first work number, inherited service prefix, native
counts and frontier manifest numbers are derived from that capture and its
frozen predecessor evidence. No Theory381 opening count is reused as a sentinel.
The campaign paths intentionally remain frozen to Theory382 and predecessor381.

Root runs ordinary Python from the repository root:

```bash
python3 campaign-code/theory382/publication-prep/preflight_v1.py --missing
python3 campaign-code/theory382/publication-prep/preflight_v1.py --stage publish
python3 campaign-code/theory382/publication-prep/run_publication_v1.py all
python3 campaign-code/theory382/publication-prep/run_publication_v1.py all --apply
python3 campaign-code/theory382/publication-prep/run_publication_v1.py activate
python3 campaign-code/theory382/publication-prep/run_publication_v1.py activate --apply
```

`all` computes publication, record assembly and continuity in memory before
installing anything. `--apply` prechecks every destination, installs immutable
identical-or-new files, then atomically replaces the ledger with its exact
opening prefix plus consecutive root-reviewed events. A second completed append
fails safely. An interruption before the append can be finished by an identical
rerun; after the append, inspect conservation and proceed to activation. Do not
rerun continuity. The Git-local lock serializes this runner, but legacy writers
may not honor it. This is not a multi-file atomic transaction.

Activation requires the complete source, halo, trajectory, work and successor
artifacts. It accepts each alias only at the exact predecessor or new bytes;
each alias replacement is atomic and interrupted activation is repeatable.
Historical ledger references continue to pin their original byte prefixes.

The root input schemas match Theory381. `--missing` lists every required path.
The publication contract supplies record, coordinate, work and new-service
counts, and optionally the captured `first_work_number`. Work groups in
`root/record-assembly-input-v2.json` must partition all selected IDs once into
consecutive work numbers. Mathematical families, source imports, implementation
effort and halo decisions are supplied by root, never inferred from paper names.
The manual supports `{total}`, `{scoped}`, `{pending}`, `{new_records}`,
`{new_services}` and `{services}` substitutions.

This migration deliberately retains the existing conservative schema: scoped
results, zero automatic promotions, zero new native rules/interfaces, no broad
parent closure, no new pending companion facets, and evaluation-only trajectory
receipts. A changed policy needs explicit root review and a versioned migration.
The continuity serializer can preserve explicit whole-binding lifecycle changes,
but the inherited closure gate deliberately refuses new whole-binding discharges
until its conservation policy receives separate review. Completed local clauses
and still-pending broader parents remain distinct. Root-only decisions must
cover every operative binding, literal source action and proposed service.

Complete scopes use compact JSON, references to new payloads, and the strict
100,000,000-byte cap. This preparation does not copy the 97MB scope. All live
research, independent mathematical/runtime/publication review, literal manual
execution, official commitment checks and clean Git closure remain required.
The closure helper is in `../closure-prep/`; its stages never complete the goal,
including at Theory385. New native composition, training, broad closures, or
changed lifecycle assumptions cannot be smuggled in through engineering inputs.

Engineering tests cover the actual captured predecessor, changed-count fixtures,
hostile baseline mismatches, immutable installation, ledger races and duplicate
appends. A full live publication dry run awaits root's final mathematical inputs.
