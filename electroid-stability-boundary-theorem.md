# Electroid stability boundary theorem

Status: exact countertheorem with a retained positive lane. Date: 2026-09-05.

Consider the circular-planar graph with boundary \(0,1,2\), interior vertex
\(s\), and edges \(01,0s,1s,2s\). The marked partition \(01|2\) is
noncrossing. In Lam's three-port concordance matrix, each of two coordinate
rows selects this partition alone. Hence the corresponding Plücker coordinate
is exactly

\[
 f=x_{01}x_{0s}+x_{01}x_{1s}+x_{01}x_{2s}+x_{0s}x_{1s}.
\tag{1}
\]

At \((x_{01},x_{0s},x_{1s},x_{2s})=(1,1,1,2)\), its Rayleigh difference
for \(x_{0s},x_{1s}\) is

\[
 \partial_{0s}f\,\partial_{1s}f-f\,\partial_{0s}\partial_{1s}f=-1,
\tag{2}
\]

and the corresponding edge covariance is \(1/25>0\). Therefore this
coordinate polynomial is not real stable. The ambient Lam vector is
nonnegative and satisfies the Plücker equations, so neither total positivity,
circular planarity, nor noncrossingness repairs arbitrary marked stability.

The positive lane remains exact: the all-singleton grove coordinate is the
root-contracted graphic spanning-tree polynomial and is stable. Stability is
therefore attached to the support constructor, not inherited from membership
in the electroid chart. No classification of all concordance sums is claimed.

> **Freeze evidence, not ontology.**
