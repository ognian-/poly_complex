# Minimal non-scalar BGP laboratories

Status: exact (A_3), dimension-((1,2,1)) atlas. Date: 2026-09-07.

Take the source fork

\[
 1\longleftarrow2\longrightarrow3,qquad
 (d_1,d_2,d_3)=(1,2,1),                                   \tag{MBL.1}
\]

with arrow rows (a,b:\mathbb C^2\to\mathbb C).  The two middle-vertex
Gram contributions are

\[
 P=a^*a,\qquad Q=b^*b.                                    \tag{MBL.2}
\]

This is the smallest chart with a genuine matrix interaction.  Four exact
laboratories are retained:

| chart | (a) | (b) | relation |
|---|---|---|---|
| orthogonal | ((1,0)) | ((0,2)) | (PQ=QP=0) |
| noncommuting | ((1,0)) | ((1,1)) | ([P,Q]) has rank (2) |
| parallel | ((1,0)) | ((2,0)) | commute, common channel |
| rank jump | ((0,0)) | ((1,0)) | left endpoint reflection guard fails |

Reflection at either endpoint preserves ((1,2,1)) when its adjacent arrow
is nonzero: the new endpoint is the one-dimensional kernel of a nonzero row.
Reflection at the middle instead has dimension

\[
 d'_2=2-\operatorname{rank}\begin{pmatrix}a\\b\end{pmatrix},               \tag{MBL.3}
\]

so it is zero on the orthogonal full-rank chart and jumps to one on the
parallel chart.  Root reflection alone cannot see this determinantal
stratification.

The orthogonal and hostile rows are the crucial paired experiment.  The
former admits a common eigenchannel decomposition and should inherit scalar
Lyapunov reasoning.  The latter has the same dimensions and live endpoint
BGP operations but introduces the commutator residual ([P,Q]).  Therefore a
failure there localizes the missing hypothesis rather than condemning all
higher rank.

Ten exact checks freeze ranks, guards, and strata.  No flow theorem has yet
been asserted.

> **Freeze evidence, not ontology.**
