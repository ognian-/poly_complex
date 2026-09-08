# The pipe/multi-cluster fibrewise metric groupoid

Status: finite cocycle and metric theorem established at Work 2077.

Let `C_w` be the set of all level-at-most-three prefix charts for a fixed
bounded pipe class `P_w`.  A chart is addressed by its prefix choice, and the
transition from `c` to `d` carries the `i`-th pipe witness to the `i`-th
witness image.  These maps form a strict groupoid:

\[
T_{c,c}=1,qquad T_{d,c}=T_{c,d}^{-1},qquad
T_{d,e}T_{c,d}=T_{c,e}.
\tag{MC.77.1}
\]

All 2,581 ordered chart pairs and 33,175 ordered chart triples pass these
identities.  The cocycle is strict because occurrence addresses are retained;
it is a span-comparison groupoid over `P_w`, not a claim that the ambient
multi-cluster complexes are identical.

The metric result also extends.  For every chart and every pair of witnesses
in that chart,

\[
d_{K_{n,k}}(i_c(p),i_c(q))=d_{P_w}(p,q).
\tag{MC.77.2}
\]

There are 386 such chartwise tests, all exact.  Hence none of the 241 charts
acquires an ambient flip shortcut.  Twelve level-one charts also have a
two-step stabilization to level three; direct double-prefix insertion equals
the composite of the two recorded stabilization maps.

This yields a flat, fibrewise integral path metric on the addressed chart
groupoid.  It does **not** say that different ambient carriers are isometric,
that transition spans extend to ambient automorphisms, or that their standard
Euclidean realizations preserve lengths and angles.  Work 2078 tests that
stronger geometric question.

Evidence: [metric groupoid certificate](evidence/Pipe-multicluster-metric-groupoid-v1.json).
