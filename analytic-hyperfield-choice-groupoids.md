# Analytic and hyperfield choices share an action-groupoid interface

Status: general typed comparison with exact finite audits at Work 2061.

Both branch choice and representative choice arise from a quotient map, so
both admit the same *shape*

\[
K\ltimes W_b\longrightarrow b,
\]

but not the same groupoid.  For logarithm branches, `K=Z` acts freely by
sheet translation and the nonlinear EML two-jet gives a faithful local
realization.  For `F7/{+/-1}` hyperaddition, `K=C2` acts diagonally on ordered
representative pairs.  Twenty-four of the 25 output fibres are free C2
torsors; the zero-plus-zero fibre is fixed and has C2 isotropy.

The comparison therefore exposes both a bridge and a separator.  Away from
stabilizers, each choice fibre is a kernel torsor and composition is inherited
from its kernel.  Yet integer winding is not sign change, analytic
continuation is not hyperaddition, and the singular hyperfield stabilizer has
no counterpart in the logarithm-sheet action.  Forgetting to output support
destroys precisely this distinction.

Evidence: [choice-groupoid certificate](evidence/analytic-hyperfield-choice-groupoids-v1.json).
