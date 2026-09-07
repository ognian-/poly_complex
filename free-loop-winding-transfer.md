# Free-loop transfer is a divisibility fold with a lift fibre

Status: finite combinatorial shadow of the sourced transfer formula.
Date: 2026-09-07.

For an index-`n` inclusion of infinite cyclic groups, the source paper uses
Schlichtkrull's free-loop transfer.  On a winding component `a`, it has the
shape

\[
 (a,s)\longmapsto
 \begin{cases}
 0,&n\nmid a,\\
 \sum_{j=0}^{n-1}(a,s_j),&n\mid a,
 \end{cases}                                             \tag{1829.1}
\]

where the `s_j` are the `n` lifts under the power map of the circle.

The finite schema records the incidence without pretending to model the
circle continuously:

\[
 W_n(a)=\{0,\ldots,n-1\}\quad(n\mid a),
 \qquad W_n(a)=\varnothing\quad(n\nmid a).                \tag{1829.2}
\]

For successive indices `n,m`, the composite witness fibre is nonempty
exactly when `mn` divides `a`, and

\[
 W_n(a)\times W_m(a/n)\cong W_{mn}(a),
 \qquad (j,k)\longmapsto j+nk.                            \tag{1829.3}
\]

Thus transfer composition is already proof-relevant: equality of aggregate
weight `mn` does not supply the lift-label bijection.  The witness labels are
the residual.

This gives a direct Work2 attachment.  Winding components are topological
objects; divisibility is the rank-skipping base; lift labels form the fibre;
and equation (1829.3) supplies a higher comparison between nested and direct
folds.  It is not ordinary cellular pushforward, because some components are
killed and others branch.

