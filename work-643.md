# Work 643 — Residual-groupoid probe calculus

The residual action groupoid now has a finite exact calculus.  For a finite
\(G\)-set \(X\), the archive computes every orbit and every stabilizer and
checks

\[
|Gx|\,|G_x|=|G|,
\]

\[
|\pi_0[X/G]|=\frac1{|G|}\sum_{g\in G}|X^g|,
\]

and the groupoid integral of the constant unit weight,

\[
\boxed{
\sum_{[x]\in X/G}\frac1{|G_x|}=\frac{|X|}{|G|}.}
\]

Thus components, inertia, Burnside counting, and finite groupoid integration
are four compatible views of one certified action.  An invariant function on
\(X\) descends exactly when it is constant on every orbit; there are
\(2^{|X/G|}\) binary invariant functions.

The frozen control panel contains every affine action of \(C_r\) on
\(C_n\), for \(2\le n\le12\) and \(2\le r\le6\), whose generator

\[
x\longmapsto lx+c
\]

satisfies its declared order relation.  Free actions and actions with
nontrivial inertia both occur, so the formulas are checked across both
strata rather than only on torsors.

Eight probe types are now explicit:

1. components;
2. inertia;
3. invariant functions;
4. groupoid integration;
5. cotangent/deformation data;
6. lattice discriminant duality;
7. inverse-limit measures;
8. transfer traces.

The last four cannot be reconstructed from a finite orbit table.  A
cotangent probe requires an algebraic presentation, a discriminant probe an
integral lattice, a limit measure compatible bonding maps, and a transfer
trace a source-derived correspondence.  This typed separation prevents the
reflective layer from manufacturing missing structure.

The executable certificate is
[`apoly/residual_groupoid_probe_grammar.py`](apoly/residual_groupoid_probe_grammar.py),
with frozen evidence in
[`evidence/residual-groupoid-probe-grammar-v1.json`](evidence/residual-groupoid-probe-grammar-v1.json).

> **Freeze evidence, not ontology.**
