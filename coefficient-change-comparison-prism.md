# Coefficient reduction forms a Work2 comparison prism

Status: exact finite mapping-cone theorem. Date: 2026-09-07.

The relative norm/trace differential commutes with each coefficient
reduction:

\[
\begin{array}{ccc}
(\mathbb Z/3^r)^2&\xrightarrow D&(\mathbb Z/3^r)^2\\
\downarrow&&\downarrow\\
(\mathbb Z/3^{r-1})^2&\xrightarrow D&(\mathbb Z/3^{r-1})^2.
\end{array}                                             \tag{1887.1}
\]

Treating the commuting square as an attached 2-cell gives its mapping-cone
prism.  Exact enumeration for `9 -> 3`, `27 -> 9`, and direct `27 -> 3`
finds

\[
 (|H_2|,|H_1|,|H_0|)=(3,3,1)                           \tag{1887.2}
\]

in all three cases.  The adjacent `H2` and `H1` classes retain the Bockstein
lost by the direct homology map.  A fake reduction that forgets only the
second coordinate breaks the square already on `(0,1)`, so the attachment is
operative data rather than decoration.

Direct and nested coefficient changes have matching endpoint homology, but
their prisms remain distinct presentations until a higher comparison is
supplied.  This is the Work2 interpretation: squares are cells, mapping cones
measure their relative content, and a further coherence would occupy a
higher relative rank.

Evidence: [prism certificate](evidence/coefficient-change-comparison-prism-v1.json).

> **Freeze evidence, not ontology.**
