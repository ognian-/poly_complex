# Theory 252 — a native metric-chart descent obstruction

This is the prospective, answer-blind Q3 probe frozen in
[the search packet](theory252-search-freeze.json) before any exact graph
enumeration. The [finite checker](apoly/theory252_metric_descent.py) found a
five-vertex witness after 1,208 valid labelled chart triples. The complete
[certificate](theory252-metric-descent.json) retains chart and union distance
matrices; all 32 possible unit-edge simple supergraphs on the fixed five
vertices, retaining the chart edges, fail.

Take three connected unit-edge charts:

- (G_1: 0-1);
- (G_2: 0-2);
- (G_3: 1-4-3-2).

Their three pairwise overlaps are the single vertices (0,1,2),
respectively. Every overlap inclusion is an isometry and the literal triple
cocycle holds (the triple overlap is empty). Their vertex/edge pushout is the
five-cycle (0-1-4-3-2-0). Yet (d_{G_3}(1,2)=3), whereas the path
(1-0-2) has length 2 in the pushout. No native global graph containing
every declared chart edge can preserve (G_3)'s metric: additional positive
unit edges can only shorten distances further. This refutes the proposed
general sufficiency of pairwise metric agreement plus a triple cocycle,
already within a very small finite class.

There is a clean guarded replacement. Under the stated convention that the
vertex identifications are fixed, all chart edges must be retained at their
original lengths, and any extra edges have positive lengths, let (U) be the union graph on the vertex
pushout. A native global graph whose restrictions are distance-preserving
exists **if and only if** every chart embeds isometrically into (U). The
forward implication follows from (d_H\le d_U\le d_{G_i}) for any allowed
global (H\supseteq U); equality (d_H=d_{G_i}) forces equality in (U).
The reverse implication takes (H=U). This is a graph-metric descent
criterion, not merely a bounded empirical observation; the small checker
supplies an independently reproducible falsifier to the weaker guard.

The missing information is an **inter-chart shortcut residual**: for each
addressed chart pair (u,v), retain
\(d_{G_i}(u,v)-d_U(u,v)\ge0\) and a realizing shortcut path when nonzero.
In the witness it is (1) for the pair ((1,2)) in (G_3). This residual
is natural for a fold or atlas-gluing client, but preserving it does not
magically realize an isometric native global graph. The result is scoped to
finite positive weighted graphs with fixed identifications and original-length
edge retention; it does not decide geodesic-space, sheaf, or arbitrary chart
gluing questions.
