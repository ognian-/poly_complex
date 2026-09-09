# The metric interaction residual is a transported tensor

Status: exact rational matrix result. Date: 2026-09-09.

The cross term `2 dc de` is represented by
`R=[[0,1],[1,0]]`.  Under a shear `A`, the correct new matrix is

\[
 R'=A^{-T}RA^{-1}.
\]

For the witness `(1,2)`, `R'` preserves the quadratic value after coordinate
change while reusing the old matrix does not.  Their difference is an exact
connection-like correction receipt.  This proves covariance of the tensor,
not existence of a canonical global connection.

Evidence: [certificate](evidence/Metric-residual-covariance-v1.json).

