# Work 939 — harmonic-Catalan transport admits a nontrivial braided lift

Status: complete. Date: 2026-09-03.

The executable lift is
[apoly/braided_catalan_transport.py](apoly/braided_catalan_transport.py),
with evidence in
[evidence/braided-catalan-transport-v1.json](evidence/braided-catalan-transport-v1.json).

## Result

The identity

\[
A_x C^m=A_{x+m}
\]

survives every tested parenthesization after coefficients are assigned a
`Z/5` degree.  A bicharacter crossing contributes the formal phase
`q^(ab)`.  Its two block decompositions satisfy the hexagons, and all 125
degree triples satisfy Yang--Baxter.

This is not merely the scalar Catalan law with decorative labels.  Crossing
an `A` factor of degree two past a Catalan factor of degree one leaves every
coefficient unchanged but contributes phase `q^2`.  Crossing two identical
Catalan factors gives a nontrivial stabilizer phase.  Conversely, branch
winding descends from `Z` to phase in `Z/5` with a visible kernel.

The resulting factorization is therefore

\[
\text{exact braid path}\longrightarrow\text{graded phase}
\longrightarrow\text{scalar Catalan series},
\]

with a residual at each forgetting step.  No identification with the
classical q-Catalan families is claimed; that name would require a separate
coefficient theorem.

> **Freeze evidence, not ontology.**
