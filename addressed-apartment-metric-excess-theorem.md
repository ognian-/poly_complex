# The addressed-apartment metric-excess theorem

Status: exact theorem at Work 2229.

For each nonnegative projective log ratio \(r\), define

\[
c(r)=\min(1,r),\qquad e(r)=\max(0,r-1).
\]

Then

\[
\boxed{r=c(r)+e(r)}.
\]

Coordinatewise, \(e>0\) only on the saturated face \(c=1\).  The pair
\((c,e)\) is the unique pair satisfying the clipping rule, nonnegative
excess, and this support condition.  For vectors, the identity holds in
every coordinate.

Fixing an apartment address and a base coordinate, the reconstructed ratios
determine a unique zero-sum logarithmic weight vector: take the base to be
zero, insert all ratios, and subtract their mean.  Hence

\[
(\text{address},\text{clipped fold},\text{excess})
\longleftrightarrow
(\text{address},\text{projective log weight})
\]

is a bijection on the addressed ordered chamber.

Moreover, for two scalar ratios, monotonicity gives

\[
|r-s|=|c(r)-c(s)|+|e(r)-e(s)|.
\]

Thus the excess preserves precisely the tail length lost by clipping.  The
theorem is local to one addressed apartment.  Work 2230 tests why removing
that hypothesis fails.

