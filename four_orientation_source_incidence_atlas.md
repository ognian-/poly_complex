# Four-orientation source-incidence atlas

Status: proved for the scalar dimension-\((1,1,1)\) \(A_3\) quivers. Date:
2026-09-07.

For an arrow \(i\to j\), let its incidence column be \(e_j-e_i\).  In the
vertex order \((1,2,3)\), the four matrices are

\[
\begin{array}{c|c|c}
Q&B_Q&B_Q(p,q)\\ \hline
1\to2\to3&[-e_1+e_2,-e_2+e_3]&(-p,p-q,q)\\
1\leftarrow2\leftarrow3&[e_1-e_2,e_2-e_3]&(p,q-p,-q)\\
1\leftarrow2\to3&[e_1-e_2,-e_2+e_3]&(p,-p-q,q)\\
1\to2\leftarrow3&[-e_1+e_2,e_2-e_3]&(-p,p+q,-q).
\end{array}                                                     \tag{OSI.1}
\]

### Theorem 1 (source incidence in every orientation)

For scalar vertex spaces and arrow squared norms \((p,q)\), the paper's
degree-zero quiver curvature is

\[
 K_{\rm src}(Q)=\sum_{e\in Q_1}[R_e^*,R_e]
 =\operatorname{diag}(B_Q(p,q)).                                \tag{OSI.2}
\]

Every column has zero sum, so \(\operatorname{tr}K_{\rm src}=0\).  Each
orientation is a tree, hence \(B_Q\) is injective.  Reversing every arrow
replaces \(B_Q\) and its curvature vector by their negatives.  This theorem
uses the source sum of individual commutators and does not yet say anything
about the commutator of the summed adjacency matrix.

> **Freeze evidence, not ontology.**
