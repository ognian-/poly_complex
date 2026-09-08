# Matrix-Schubert ETP syzygy cells

Status: complete at Work 2037.

An ordered polynomial reduction trace now has a literal ETP constructor.  Its
boundary stores the coefficient ring, ordered ideal generators, S-pair
multipliers, occurrence-addressed contextual reduction steps, final
coefficient vector, and zero residual.  A cell is admitted only after

\[
\sum_k h_k g_k=0
\]

is recomputed from the retained vector.

Applied to all thirty bounded matrix-Schubert ideals, this produces 222
native proof cells over 107 ordered generators and 88 nontrivial reduction
steps.  This closes the old absence of a polynomial-syzygy ETP constructor in
the bounded sector.  It does not assert generic ETP completeness or identify
different reduction histories.

Evidence: [exact proof-cell packet](evidence/matrix-Schubert-ETP-syzygy-cells-v1.json).
