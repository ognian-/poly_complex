# Theory291 — paid relator caching: correct sharing, no search gain

The frozen design tests ten inherited unresolved sources and four new signed-
orbit-disjoint unimodular sources at three budgets. Every cache key, lookup,
write and changed-word assembly is charged. The ordinary14 receiver and target
are unchanged; completion and independent replay do not use cached outputs.

Correctness follows directly from the local move formulas: inversion and
conjugation depend only on the changed relator and literal move data;
multiplication depends on both ordered relators and sign. A cache hit restores
that exact relator while retaining its partner. Thus it is computation sharing,
not a quotient-state identification or a new permitted AC move. The 196 literal
move checks and independent certificate replays complement this argument.

At budgets2048/8192/32768 the baseline solves0/1/1 sources and caching solves
0/0/1. Caching yields59/643/3418 hits, but pays enough overhead to delay the
one successful source at the middle budget. Both arms leave all ten inherited
sources unresolved. This is a useful negative: repeated words are present,
yet reuse alone is not an effective policy under this declared word-cost model.
No model confidence, uncharged preparation, CPU-time claim, or nonreachability
conclusion is attached. Full paths and the negative outcomes remain in the atlas.

Successor: a shared persistent word/DAG representation with an explicit cost
model could avoid repeated key traversal; compare only after charging intern
construction and source-to-certificate expansion. Merely making lookup free
would change the experiment, not improve this result.
