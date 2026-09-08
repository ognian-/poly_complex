# Nested EML branches form an addressed, not codiagonal, fold

Status: exact fourth-order transition calculation at Work 2083.

Give both logarithms in the nonlinear two-node EML macro their own deck
addresses:

\[
M_{n,m}(x,y)
=e^x-\Log_m(e^x-\log y-2\pi i n)
=N_n(x,y)-2\pi i m.
\tag{NB.83.1}
\]

The inner generator `(1,0)` has a nonlinear response in every homogeneous
jet layer through degree four.  The outer generator `(0,1)` is a central
value translation; it disappears from all positive homogeneous layers.  The
two generators nevertheless form a flat addressed `Z^2` action: all mixed
rectangles and all action-cocycle equations commute.

This flatness does **not** authorize the scalar fold

\[
\Sigma:\mathbb Z^2\longrightarrow\mathbb Z,\qquad(n,m)\mapsto n+m.
\tag{NB.83.2}
\]

Its kernel generator `(1,-1)` acts nontrivially in every jet layer.  In
particular `(n+1,m)` and `(n,m+1)` have the same codiagonal label but different
jets.  The correct nested fold therefore retains the two attachment
addresses and composes their transition cells; a single untyped branch
counter loses semantics.

There is a useful graded quotient: after deleting the value coordinate, the
positive response tower is insensitive to the central outer deck.  Thus the
outer branch is a residual at order zero, while the inner branch persists at
all tested orders.

The finite audit checks 14,580 orderwise cocycle equations and 180 mixed
rectangle equations.  It proves local action coherence, not a global scalar
branch.

Evidence: [nested-branch certificate](evidence/nonlinear-EML-nested-branch-tower-v1.json).
