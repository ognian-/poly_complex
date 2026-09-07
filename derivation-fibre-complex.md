# Parallel proofs form finite derivation fibres

Status: exhaustive length-two enumeration. Date: 2026-09-07.

The 617 rule incidences compose to 810 typed length-two paths.  Folding a path
to its ordered start/end pair gives 737 fibres.  Seventy-two fibres contain
more than one path: 71 have multiplicity two and one has multiplicity three.
They contain 145 paths and determine 74 candidate pairwise higher cells.

Fifty-nine shells use different intermediate rules.  Fifteen use the same
intermediate rule through different input-slot incidences.  In either case,
the boundary

\[
 P\to Q_1\to R
 \quad\text{versus}\quad
 P\to Q_2\to R                                         \tag{DFC.1}
\]

does not prove equality of composites.  All 74 generated shells remain native
equality obligations.

This construction makes the fold reflective.  The map

\[
 \{\text{typed derivations}\}\longrightarrow
 \{\text{ordered endpoint pairs}\}                         \tag{DFC.2}
\]

has proof paths as fibres.  A higher cell records a relation *inside* one
fibre, while keeping both boundary paths.  It does not quotient them out.

There is one independently proved calibration cell: Work 1743's two
disjoint-support shrinking maps commute.  Its two orders and its native
metric/support proof are retained as a filled square.  It is not inferred
from the grammar counts.

The result is the first literal higher geometry of the project's own proof
system: rank-zero endpoint pairs, rank-one derivations, rank-two parallel
shells/fillers, with obstruction cells where a filler fails.  Ten exhaustive
checks freeze the fibre and shell counts.

> **Freeze evidence, not ontology.**
