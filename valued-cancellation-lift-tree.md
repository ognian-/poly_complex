# Cancellation depth is a nested witness tree

At precision one, the integers

\[
 2,\ 8,\ 26,\ -1
\]

all represent the same angular class `[-1]`.  Adding `1` produces

\[
 3,\ 9,\ 27,\ 0,
\]

so the same coarse input has witnesses of cancellation depth one, two,
three, and infinity.

Precision two separates `2` from the other three.  Precision three then
separates `8` from `26` and `-1`.  In general, at level `n`, the inputs
`-1` and `3^n-1` still agree while their sums with `1` are `0` and `3^n`.

This gives a literal nested residual fold:

\[
 H_3\longrightarrow H_2\longrightarrow H_1,
\]

whose direct and staged forgetting maps agree, while union over compatible
witness lifts retains all branches.  Each extra digit resolves one finite
cancellation layer; no finite stage selects the exact zero witness.

An infinite compatible branch can select a 3-adic unit only after an
inverse-limit effectivity/completeness theorem.  This is the exact boundary
between a truncation tower and a realized valued field.

Evidence: [lift-tree certificate](evidence/valued-cancellation-lift-tree-v1.json).

> **Freeze evidence, not ontology.**
