# The \(A_3\) sink/source orientation graph

Status: exact. Date: 2026-09-07.

Encode an orientation by the two edge signs on \(12\) and \(23\).  A BGP
orientation move may reverse all edges at a vertex only when that vertex is a
sink or source.  The four chambers and five undirected moves are

\[
\begin{array}{c}
C_+=1\to2\to3,\qquad C_-=1\leftarrow2\leftarrow3,\\
F_+=1\leftarrow2\to3,\qquad F_-=1\to2\leftarrow3,
\end{array}
\]

\[
C_+\overset{1}{-}F_+,quad C_+\overset{3}{-}F_-,quad
C_-\overset{3}{-}F_+,quad C_-\overset{1}{-}F_-,quad
F_+\overset{2}{-}F_-.                                      \tag{SOG.1}
\]

There are ten directed moves.  The graph is \(K_4\) with the chain-to-chain
edge removed, hence its cycle rank is two.  The vertex labels on paths are
part of the data: the orientation endpoint alone does not determine a root,
BGP, or derived transformation.

> **Freeze evidence, not ontology.**
