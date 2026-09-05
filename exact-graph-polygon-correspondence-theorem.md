# Exact graph polygon correspondence and associahedral boundary theorem

Status: guarded primary-source transfer plus native finite degree bookkeeping.
Date: 2026-09-05.

Use the generic four-function tuple selected in Work 1390 and require
\(0<\varepsilon<\varepsilon_0\). Fukaya--Oh Theorem 1.7 gives, with the
canonical metric-induced almost-complex structure, oriented diffeomorphisms

\[
 \mathcal M_g(T^2;\vec h,\vec p)
 \cong
 \mathcal M_J(T^*T^2;\vec L^\varepsilon,\vec p^\varepsilon)
\tag{1}
\]

between the generic gradient-tree and pseudoholomorphic-polygon moduli. This
is invoked through arity three; it is not reconstructed by finite search.

For three branes the conformal-domain carrier is \(K_3\), a point, and (1)
identifies the oriented triangle operation \(q_2\). For four branes the
carrier is

\[
 K_4\cong[0,1],\qquad
 \partial K_4=[q_2(-,q_2(-,-))]-[q_2(q_2(-,-),-)].
\tag{2}
\]

The two endpoints in (2) are **boundary species**. A full compactified moduli
space may have many points and components of either species. Each species is
a union of fiber products over the four intermediate generators in
\(CF(L_0,L_2)\) or \(CF(L_1,L_3)\); no claim that every port is one interval is
made.

With cohomological degree \(|p|=2-\operatorname{ind}(p)\), \(q_d\) has degree
\(2-d\), and the expected dimension is

\[
 |p_{0d}|-\sum_{r=1}^d|p_{r-1,r}|+d-2.
\tag{3}
\]

The finite layer enumerates 256 triangle ports across the four triples and
256 quadrilateral ports. It identifies 60 degree-admissible rigid triangle
ports and 28 one-dimensional quadrilateral signatures. The latter have 44
admissible intermediate generators on each associahedral route in aggregate,
but 16 signatures are unbalanced port-by-port: their raw multiplicities are
\(1:2\) or \(2:1\). This is a useful obstruction. Degree bookkeeping alone
cannot prove the boundary identity. Actual signed triangle counts and Koszul
orientation signs are load-bearing and remain supplied by the guarded
oriented comparison (1), not by candidate enumeration.

Thus the first higher composition is now a typed correspondence: gradient
trees and Floer polygons are distinct objects linked by a source-backed
oriented isomorphism, while \(K_4\) retains the composition boundary which an
unstructured equality would forget.

> **Freeze evidence, not ontology.**
