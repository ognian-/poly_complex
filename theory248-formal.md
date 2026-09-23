# Theory 248 — selective formal-proof boundary

The stable finite kernels suitable for Lean are the two-target
Jacobian-ring multiplication identity
\(Q_1P_1=Q_2P_5,\ Q_1P_3=Q_2P_7\) with the other four
products zero, the resulting rank-two map, and the
175/127/48 finite character census. These are exact
computational receipts in
[the relative checker](theory248-relative.json) and
[the nonline checker](theory248-nonline.json), **not**
kernel-checked theorems. Their statement does not require
formalizing Hodge theory.

The higher-value geometric claims—the reciprocal curve family,
relative Chow join, graph-period nonvanishing, and nonline surface
transfer—need developed algebraic-geometry infrastructure and
cannot honestly be represented by a numerical Lean shadow.
No new Lean file is added merely to mark campaign coverage.
The current environment exposes no runnable Lean or Lake binary,
so even a finite kernel file could not be compiled here.
Reopen when a Lean toolchain is available and a reusable finite
character/Jacobian-ring library can carry the exact statements.

Authority remains separated: exact Python finite arithmetic;
receiver-local algebraic proof; independently checked source scope;
no formal verification of the geometric theorem. Automatic
promotions: zero.
