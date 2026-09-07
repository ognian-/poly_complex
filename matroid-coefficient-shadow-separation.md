# Support does not recover orientation

Two labelled real `2 x 4` matrices are compared:

\[
 M_+=( (1,0),(0,1),(1,1),(1,2)),
 \qquad
 M_-=( (1,0),(0,1),(1,1),(2,1)).
\]

All six maximal minors of both matrices are nonzero.  They therefore have
the same Krasner support matroid `U(2,4)` and the same trivial-valuation
tropical shadow.  Their sign chirotopes are

```text
M+ : + + + - - +
M- : + + + - - -
```

They are neither equal nor related by one global sign.  Both exact Pluecker
relations and both sign-hyperfield relations hold.

Hence the coefficient ladder is strict even inside realizable rank-two
matroids:

\[
 \text{exact Pluecker packet}
 \to \text{sign chirotope}
 \to \text{Krasner support}.
\]

This is a labelled separation, not a claim of non-isomorphism under every
relabeling or reorientation.  It also grants no converse realizability and
does not identify weak/strong matroids, tracts, hypersystems, and
hyperfields.

Evidence: [finite certificate](evidence/matroid-coefficient-shadow-separation-v1.json).

> **Freeze evidence, not ontology.**
