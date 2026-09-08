# Pipe/subword complement theorem

Status: complete at Work 2039.

For rank (n), order the staircase cells

\[
(r,c),\qquad 1\le r<n,\quad 1\le c\le n-r,
\]

rowwise with (c) decreasing.  Label ((r,c)) by
(s_{n-r-c+1}).  The resulting words are (121) and (123121).

A reduced pipe witness with cross set (C) maps to the complementary set of
positions

\[
F_C=\{0,\ldots,\tbinom n2-1\}\setminus C.
\]

Across all `S3/S4` classes this gives 48 distinct opposite-chamber subword
facets.  Its inverse recovers the cross set and pipe weight.  Symmetric
difference is preserved by complementation, so all 21 flip edges and all
three cycle directions agree literally.

This is the missing bounded SC06 map.  It is not inferred from the matching
counts and does not yet identify the six-position triangular carrier with
the type-`A3` associahedron.

Evidence: [exact map](evidence/pipe-subword-complement-map-v1.json).
