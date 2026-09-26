# Theory277 — one bounded exact constructor, not a global theorem executor

The main-owned rule `weighted-root-exact` accepts a supplied
`WeightedRootInput` with exactly `weights`, `N`, `coefficient`: three literal
integers1..6, cyclic quotient size2..5, and the coefficient string `Z`.
It constructs the actual finite group-ring boundary, its integer Gram matrix,
rank and characteristic-polynomial pseudodeterminant. Separately it computes
the infinite group-trace first moment as a finite Laurent coefficient and
the finite normalized trace as the congruence-zero coefficient sum.

The output `WeightedRootExactCertificate` retains the alias guard, ordinary
zero determinant, omitted-kernel convention and exact input weights. It does
not execute an infinite operator, prove the Mellin law at runtime, bind an
arbitrary atlas record, or construct a building or Chow map. Its analytic
counterpart is the separately reviewed mathematical proof, not an elevated
runtime authority label.

For(2,2,2),(3,2,1),(4,1,1) at N=3, every pseudodeterminant is531441
and every normalized finite first moment is162, whereas the group-trace
first moments are90,120,168. This is an executable alias/fold warning.
Boolean integers, zero/large/fractional weights, wrong coefficients, extra
fields and out-of-range covers are rejected. Native checker budgets and
manual execution authorization remain inherited.

This adds one rule and one interface (80/86); the existing54 catalogue
objects are unchanged. New raw objects must be explicitly supplied. The
T277 prospective search experiment remains frozen on the parent79/85
receiver and cannot count this later manual addition as a search discovery.
Main admission requires independent review and current CLI validation.
`automatic_promotions=0`.
