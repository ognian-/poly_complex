# Theory278 — supplied finite torus-fold constructor

`torus-fold-exact` accepts a literal TorusFoldInput: weights1..3, N2..4,
an integer2x2 matrix with entries-3..3 and nonzero determinant, coefficientZ.
It builds the pulled and standard integer boundary/Gram matrices, exact full
characteristic polynomials, ranks, pseudodeterminants, group Laurent moments
and finite traces. It retains the actual matrix and image moduloN, including
the constant finite-fiber multiplicity. Coprime matrices must preserve the
whole finite characteristic polynomial; the diagonal family is checked against
its independently derived product law.

The d=N=3 example collapses the finite boundary despite retaining the infinite
group-trace first moment. This is a supplied exact construction, not a cast of
an atlas source or a runtime proof of the infinite analytic law. Real weights
belong to the mathematical positive-operator theorem, not this integral input
sort. Singular maps, booleans, fractional weights, wrong coefficients, extra
fields and out-of-range inputs are rejected.

This adds one reviewed rule/interface to81/87; the54-object literal catalogue
is unchanged. This addition is separate from the frozen parent-backend search
experiment and is not a search-origin discovery. Independent review and actual facade execution
are prerequisites to admission. `automatic_promotions=0`.
