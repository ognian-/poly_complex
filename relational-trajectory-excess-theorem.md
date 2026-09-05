# Relational trajectory-excess theorem

Status: proved over fields, with determinant-line coherence. Date: 2026-09-05.

For a Lagrangian relation \(R\subset U\oplus U^*\) and retained ports
\(B\subset U\), define the trajectory space

\[
 T_{U,B}(R)=\{r\in R:j_{U\setminus B}(r)=0\}.
 \tag{1}
\]

Projection to the retained potential/current coordinates has image the
reduced relation \(R_B\). Its kernel is

\[
 E_{U,B}(R)=R\cap U_{U\setminus B},
 \tag{2}
\]

the space of invisible forgotten-potential trajectories. Hence

\[
 0\longrightarrow E_{U,B}
 \longrightarrow T_{U,B}
 \longrightarrow R_B
 \longrightarrow0
 \tag{3}
\]

is exact. The trajectory excess \(e_{U,B}=\dim E_{U,B}\) is exactly the
nontransversality that makes top exterior contraction vanish. The endpoint
relation remains well-defined; the correct repair retains

\[
 \det T_{U,B}\cong\det E_{U,B}\otimes\det R_B,
 \tag{4}
\]

not an arbitrary scalar normalization of zero.

For a nested flag \(B\subset C\subset U\), direct trajectories are the
preimage of \(T_{C,B}\) under \(T_{U,C}\to R_C\). This gives exact sequences

\[
 0\to E_{U,C}\to E_{U,B}\to E_{C,B}\to0
 \tag{5}
\]

and therefore

\[
 e_{U,B}=e_{U,C}+e_{C,B},\qquad
 \det E_{U,B}\cong\det E_{U,C}\otimes\det E_{C,B}.
 \tag{6}
\]

These determinant isomorphisms are associative because they arise from
reassociation of the same exact filtered trajectory space. Direct and staged
endpoint relations are strictly equal, while their parented trajectory
factors remain visible.

The zero response graph provides the smallest nontransverse example: dropping
one port has one-dimensional excess, its naive exterior contraction is zero,
and its endpoint is still the zero graph on the retained port. This separates
semantic endpoint, trajectory fibre, and exterior presentation without
discarding any of them.

> **Freeze evidence, not ontology.**
