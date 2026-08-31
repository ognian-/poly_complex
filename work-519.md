# Work 519 — nested right-Fox coherence and covariance

Status: complete. Date: 2026-08-31.

## Frozen convention

Fibers are columns, edge paths act on the left, and the rooted presentation
uses the right suffix Fox derivative.  Let

\[
F:u\to m,\qquad G:m\to r
\]

be noncommuting invertible rank-two transports.  The composite path \(fg\)
acts by \(GF\), not \(FG\).

Root normalization, followed by pullback through the vertex, edge, face and
3-cell frames, gives the source shell blocks

\[
\begin{array}{c|ccc}
C_{ab}&A&I&R\\[-2mm]
&I&-F&I
\end{array}
\qquad
\begin{array}{c|ccc}
C_{bx}&B&S&X\\[-2mm]
&I&I&-G
\end{array}
\]

and

\[
\begin{array}{c|ccc}
C_{\mathrm{composite}}&D&R&S\\[-2mm]
&I&-I&-F.
\end{array}
\]

The flat Peiffer column is zero: its \(R\) occurrences cancel, and its two
\(S\) occurrences both carry \(F\) because \(\rho(\partial R)=I\).

## Nested composition law

The direct shell is not the untyped sum of the three columns.  The middle
cell must first be transported from the \(u\)-fiber to the \(m\)-fiber:

\[
\boxed{
C_{\mathrm{direct}}
=C_{ab}+C_{bx}\circ F+C_{\mathrm{composite}}.}
\]

All intermediate blocks cancel, leaving

\[
C_{\mathrm{direct}}=(A:I,\ D:I,\ X:-GF).
\]

It satisfies \(d_2C_{\mathrm{direct}}=0\).  Replacing \(-GF\) by \(-FG\),
or assigning the Peiffer inverse occurrence an \(F^{-1}\) coefficient makes
\(d_2d_3\neq0\).  Omitting the middle \(F\) is subtler: it gives a different
column which is still a cycle because it is an untyped linear combination of
three valid columns.  Thus the chain law catches wrong fold order and wrong
whisker coefficients, while typed fiber composition is strictly necessary to
catch a missing inter-cell transport.

## Composed descent and covariance

All six boundary squares vanish at source, middle and root.  The nine chain
map squares for \(q_f,q_g,q_{fg}\) commute, and

\[
q_gq_f=q_{fg}
\]

in every degree.  For the nontrivial matrix panel the source ranks are
`(6,7,6)` and twisted profile is `(2,1,1,0)`; the two \(H_3\) dimensions are
the rank-two Peiffer zero-column fiber, while the familiar torsion-twisted
\(H_2,H_1\) directions survive.

Independent changes of the two fold frames are exact block changes of basis.
Face-base changes and simultaneous face/3-cell orientation reversals also
preserve both chain laws and ranks.  The nested formula is therefore
presentation-covariant, while its multiplication order remains observable.

~~~text
archive  evidence/nested-twisted-three-chain-v1.json
sha256   e138eb0d97c8d0f0587f49cd9a7d0703ed66697372e5b7b5612df63988d9a1a8
report   Coh_poly/work519-nested-twisted-three-chain/v1
digest   30cd728cae08bf4e462eba40aa07fd29324fd06a72043ea34b5d4683fc808211
~~~

> **Freeze evidence, not ontology.**
