# Content-addressed scale nodes

Claim 148.103. Nodes are canonically hashed from label, fibre, scale, semantic anchor,
materialization state, and metadata.  Re-inserting the same record is
idempotent; changing one guard changes its address.  Persistence therefore
does not depend on process-local object identity.

> **Freeze evidence, not ontology.**
