# Which metric data survives clipping and residualization?

Status: exact finite theorem and obstruction at Work 2236.

Coordinate clipping \(c(r)=\min(1,r)\) is nonexpansive for every \(\ell^p\)
metric.  It is an isometry on the unsaturated chamber and collapses every
saturated tail.  With \(e(r)=\max(0,r-1)\), monotonicity gives the exact
coordinate identity

\[
|r-s|=|c(r)-c(s)|+|e(r)-e(s)|.
\]

Summing over coordinates proves that the augmented residual preserves the
original \(\ell^1\) metric exactly.  It does **not** preserve Euclidean
distance when visible and excess changes occur in the same coordinate.  For
\(r=0,s=2\), the original distance is \(2\), while the ordinary product
Euclidean distance between \((c,e)=(0,0)\) and \((1,1)\) is \(\sqrt2\).

Euclidean information can still be retained by a glued path metric that adds
the visible and tail segment lengths, or by keeping the cross term.  Thus the
answer is typed:

- exact before clipping;
- nonexpansive after clipping;
- exactly reconstructible with excess;
- isometric in the natural split \(\ell^1\)/path metric;
- not isometric in an uncorrected product \(\ell^2\) metric.

