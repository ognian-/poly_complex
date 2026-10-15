Commitment events appended from Theory414 may retain `next_action`,
`revisit_triggers` and the full attempt row by exact references into the immutable
`root/ledger-append-proposal-v1.json`. Earlier ledger bytes are unchanged. The
ordinary commitment projection exposes these references in `next_action` and
attempt history; its status, watch fields and scheduling predicates are unchanged.
To display a complete event, use its ledger sequence:

```bash
python -B campaign-code/theory414/publication-engineering/compact_ledger_events_v1.py --sequence 3862
```

The reader verifies the pinned proposal and the compact row before returning the
original event. Sequence3862 is the first414 attempt after its change event.
The publication adapter separately checks coverage-row metadata and parent
identity, actual suffix size and exact reconstruction. The unchanged official
commitment checker retains its ordinary path/SHA evidence predicate. Neither
encoding nor expansion admits a mathematical result or closes a commitment.
