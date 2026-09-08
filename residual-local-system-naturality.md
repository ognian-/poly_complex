# Natural residuals are local systems, not spare labels

Status: finite local-system theorem established at Work 2095.

Let a chart groupoid have objects `i` and let the residual fibre over `i` be
`A_i`.  A natural residual supplies bijections

\[
 T_{ij}:A_i\longrightarrow A_j
\]

with

\[
 T_{ii}=1,\qquad T_{ji}=T_{ij}^{-1},\qquad
 T_{jk}T_{ij}=T_{ik}.                                    \tag{NR.1}
\]

Thus the residual is a functor into finite sets with bijections.  If every
fibre is coordinatized by a fixed set `A` through frames `h_i`, then

\[
 T_{ij}=h_jh_i^{-1}.                                     \tag{NR.2}
\]

Conversely, on a complete connected chart groupoid, a strict system is
recovered from one base chart by taking `h_i=T_{0i}`.  The exhaustive `S_3`
audit checks all `6^4=1296` choices of four frames and all 31,104 oriented
triangle equations.

The distinction from Work 2071 is exact.  On a two-point source with free
`C_2` action, the constant shadow plus a binary residual is conservative.
The observer is equivariant when the residual alphabet also carries the
swap, and is not equivariant when that alphabet is given the trivial action.
The same pointwise residual can therefore be sufficient and non-natural.

Define its triangle defect by

\[
 \kappa_{ijk}=T_{ik}^{-1}T_{jk}T_{ij}\in\operatorname{Aut}(A_i). \tag{NR.3}
\]

Equation (NR.1) is precisely `kappa=1`.  Work 2096 studies the nonzero case
and its coordinate invariance.

Evidence: [local-system certificate](evidence/Residual-local-system-naturality-v1.json).

