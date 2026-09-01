# Work 674 — Metric provenance and charged fibre switches

Status: complete. Date: 2026-09-01.

Work 673's phantom shortcuts have a precise source.  A quotient path

\[
y_0\to y_1\to\cdots\to y_m
\]

chooses a source pair \((a_i,b_i)\in F_{y_i}\times F_{y_{i+1}}\) on every
leg.  The ordinary quotient cost is

\[
L_0=\sum_i d(a_i,b_i).
\tag{674.1}
\]

It silently permits \(b_i\ne a_{i+1}\) while charging zero for changing
representative inside the shared fibre.  Retaining the switch gives

\[
L_V=\sum_i d(a_i,b_i)+\sum_i d(b_i,a_{i+1}).
\tag{674.2}
\]

The difference is exactly forgotten vertical metric information.

## Two valuations of one provenance object

Each path term retains its labelled cross-fibre edges, labelled vertical
switches, edge cost, and switch cost.  Alternative terms form idempotent
addition; sequential terms concatenate and add costs.  Two valuations then
give:

\[
\nu_0=\min L_0,
\qquad
\nu_V=\min L_V.
\tag{674.3}
\]

The bounded reconstruction checks associativity, both distributive laws, and
both min-plus valuation laws directly.  It deliberately makes no completion
claim for infinitely many paths through zero-cost cycles.

For every tested source metric and simple quotient path:

- \(\nu_0\) is the sum of minimum fibre separations on its legs;
- \(\nu_V\) is never below the direct minimum between the outer fibres;
- minimizing over all simple quotient paths gives \(d_q\) under \(\nu_0\);
- minimizing under \(\nu_V\) recovers the direct fibre minimum \(w\).

The Work-673 control

```text
positions       0,1,7,8
partition       0,1,1,2
quotient path   2 -> 1 -> 0
loose value     2
charged value   8
vertical defect 6
```

shows the mechanism exactly: the two cheap legs use positions 7 and 1 in the
middle fibre, and their uncharged switch has length 6.

## Nested fold law

Sequential contraction of quotient blocks and direct contraction by the
composite partition give the same scalar path metric.  More strongly, before
scalarization the full labelled source kernel is merely regrouped.  Thus the
nested-fold law is already visible at three levels:

\[
\text{labelled provenance}
\longrightarrow
\text{min-plus path kernel}
\longrightarrow
\text{effective metric}.
\]

The scalar law does not make the scalar observer conservative; it says that
its particular loss is compositional.

The executable construction is
[`apoly/metric_provenance_transfer.py`](apoly/metric_provenance_transfer.py),
with evidence in
[`evidence/metric-provenance-transfer-v1.json`](evidence/metric-provenance-transfer-v1.json).

> **Freeze evidence, not ontology.**
