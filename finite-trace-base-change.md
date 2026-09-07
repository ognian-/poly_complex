# Trace and norm commute with base change while geometric fibres may change

Status: exact monic quadratic base-change theorem. Date: 2026-09-07.

For

\[
 B=\mathbb Z[t]/(t^2-d)
\]

and reduction `r_m:Z -> Z/m`, the multiplication matrix reduces entrywise.
Consequently the squares

\[
\begin{array}{ccc}
B&\xrightarrow{\operatorname{Tr},N}&\mathbb Z\\
\downarrow&&\downarrow\\
B\otimes\mathbb Z/m&\xrightarrow{\operatorname{Tr}_m,N_m}&\mathbb Z/m
\end{array}                                                \tag{1834.1}
\]

commute exactly.  Multiplication itself also commutes with this base change.

The comparison does not assert invariance of fibre geometry.  The
discriminant is `4d`; after reduction it may vanish.  For `d=2`, base change
to `F_2` turns `t^2-2` into `t^2`, a nonreduced algebra, although the trace
and norm squares still commute.

Thus a value-level Beck--Chevalley square can survive while separability,
nilpotents, isotropy, and witness geometry change.  Those changes form a
base-change residual and must be recorded separately.

