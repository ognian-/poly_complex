# The triangle Bergman fan is one tropical hyperrelation

The uniform rank-two matroid on three elements has one circuit
`C={0,1,2}`.  A tropical vector `w` is orthogonal to that circuit precisely
when

\[
 \min(w_0,w_1,w_2)
 \quad\text{is attained at least twice}.
\]

Modulo the diagonal lineality `(1,1,1)`, this locus is the tripod with
primitive rays

\[
 (1,0,0),\quad(0,1,0),\quad(0,0,1).
\]

Their sum is the lineality vector, so the quotient rays balance.  The finite
`{-1,0,1}^3` laboratory contains exactly 12 accepted weights and rejects
exactly those with a unique minimum.

This independently reconstructs Work 1714 from the tropical-hyperfield
circuit law, rather than importing its graphic-matroid implementation.  It
therefore identifies an actual adapter:

\[
 \text{matroid circuit}
 \longmapsto
 \text{hyperfield zero relation}
 \longmapsto
 \text{balanced Bergman cell}.
\]

Evidence: [clean certificate](evidence/triangle-Bergman-hyperfield-reconstruction-v1.json).

> **Freeze evidence, not ontology.**
