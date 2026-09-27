# Selective kernel verification

EnvLean/Theory287Core.lean proves four reusable algebraic kernels: injective
right multiplication forces every power nonzero; the cleared third-order
resolvent numerator; a two-error triangle bound; and a scalar shifted-transfer
equation. The compiler and axioms output are pinned in theory287-formal.json.

In particular Lean does not establish the native tensor isomorphism or its
right-regularity hypothesis. Those are supplied by the separate written
condensed proof. Nor does it prove Hodge comparison, convergence of a contour,
functional calculus, finite-frame reconstruction or AC completeness. No
`sorry`, opaque proposition placeholder or deeper formalization claim is used.
