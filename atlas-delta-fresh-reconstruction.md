# Fresh-process atlas reconstruction

Status: exact with hostile controls. Date: 2026-09-10.

A new process reads only the Theory 108 parent, Theory 109 manifest, and five
delta streams. It reconstructs all five target collection counts and the
complete semantic digest without opening the target snapshot. Parsed output
is structurally identical to the sealed Theory 109 object, including its
archive seal.

Three mutations are rejected independently:

- a false parent digest;
- two reordered route records with a freshly recomputed file digest; and
- a truncated route suffix with a freshly recomputed file digest.

Thus file hashes alone are not doing the semantic work. Absolute ordinals,
target lengths, per-collection semantic digests, and the whole-object digest
form separate checks.

> **Freeze evidence, not ontology.**
