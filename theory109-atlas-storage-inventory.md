# Theory 109 atlas storage inventory

Status: measured baseline. Date: 2026-09-10.

The sealed Theory 109 atlas occupies 25,337,708 bytes and 1,009,958
pretty-printed lines. Its parent is an exact prefix of all five ordered
collections. The new semantic suffix is only 93 nodes, 92 edges, 72 higher
cells, 2,084 routes, and 26 residual signatures; copying the prefix is
therefore the dominant snapshot cost.

Among all 46,417 retained routes, 2,283 store an explicit operation sequence.
Those sequences contain 11,091 operation occurrences. A deterministic shared
prefix trie contains only 2,280 nonroot transition nodes. This does not yet
measure encoded bytes, but proves substantial structural sharing is
available before compression or database indexing.

Every collection currently has unique record IDs. Ordered-prefix semantics,
not object-key order or database row order, is the representation invariant
that the adapter must preserve.

> **Freeze evidence, not ontology.**
