# Work 951 — the Catalan family extends p-adically, but not through multiplicative tilting alone

Status: complete. Date: 2026-09-03.

The executable boundary probe is
[apoly/padic_catalan_tilting_boundary.py](apoly/padic_catalan_tilting_boundary.py),
with evidence in
[evidence/padic-Catalan-tilting-boundary-v1.json](evidence/padic-Catalan-tilting-boundary-v1.json).

## Result

For fixed coefficient degree,

\[
A_x(n)=\binom{2n+x}{n}=\frac{P_n(x)}{n!}
\]

obeys the safe continuity estimate

\[
v_p(A_y(n)-A_x(n))\ge v_p(y-x)-v_p(n!).
\]

All 1,452 tests for `p=2,3,5` pass.  The factorial loss is real: explicit
counterexamples refute a naïve universal one-Lipschitz claim.  The Catalan
shift identity survives all 1,404 tested prime-power reductions, so each
coefficient extends continuously to `x in Z_p` and the full family extends
in the coefficientwise product topology.

Tilting meets a sharp boundary.  The exact Teichmüller shadow

\[
\mathbf F_3\to\mathbf Z/9
\]

is multiplicative but not additive.  Already the degree-one Catalan
convolution gives `Teich(2)=8` while the sum of two lifted products is `2`,
a defect of six modulo nine.  Consequently, topology and multiplicative
sharp data can cross the tilt, but additive Catalan convolution requires a
Witt/prismatic reconstruction cell.

P-adic continuity neither supplies spherical completeness nor constructs a
harmonic norm, so Kähler Question 6.24 remains open.

> **Freeze evidence, not ontology.**
