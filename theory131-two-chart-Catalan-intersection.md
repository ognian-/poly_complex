# Theory 131 two-chart Catalan intersection

**Theorem 131.61.** On the common Catalan vertex set, the caterpillar wall and
Tamari charts have the same edge count

\[
 \frac{n-1}{2}C_n,
\]

but their common edges are exactly the rotations for which the subtree $A$
in $((A,B),C)$ is a leaf. Their number is

\[
 \binom{2n-2}{n-2},
 \qquad
 \frac{|E_{\rm common}|}{|E_{\rm chart}|}=\frac{n+1}{2n-1}.
\]

Indeed a leaf-guarded rotation changes precisely one adjacent $UD$ pair; the
converse follows by decoding the swapped Dyck pair. Pointing such a pattern
in a binary-tree context gives generating series
$x^2C(x)^2/\sqrt{1-4x}$, whose coefficient is the displayed binomial.
Enumeration verifies the formula through $n=8$.

The charts coincide only for $n\le2$; their partial edge overlap tends to one
half. This is a typed transition atlas, not an identification and not
unrestricted Hodge.

> **Freeze evidence, not ontology.**
