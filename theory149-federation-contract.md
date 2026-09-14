# Executable atlas federation contract

Claim 149.3. The canonical append-only JSONL atlas remains the source of truth.  A
federated adapter may index identifiers, ordinals, source offsets, selected
types, and adjacency, but loads payloads lazily from digest-checked source
segments and never duplicates the semantic corpus.  Cache validity is tied
to the root manifest digest.

> **Freeze evidence, not ontology.**
