# R11 closes for principal-unit descent and monomial folds

Status: guarded odd-prime and 2-adic finite analytic instances at Work 2138.

On the domains frozen in Work 2137, p-adic logarithm is an inverse
coordinate:

\[
 (U_p,\cdot)\mathrel{\mathop{\rightleftarrows}^{\log}_{\exp}}
 (L_p,+),
\]

with `U_p=1+pZ_p`, `L_p=pZ_p` for odd `p`, and
`U_2=1+4Z_2`, `L_2=4Z_2`.

## Domain-preserving fold theorem

For integral exponents `a_i`, the monomial fold

\[
 \mu_a(u_1,\ldots,u_r)=\prod_i u_i^{a_i}                         \tag{2138.1}
\]

preserves `U_p` and satisfies

\[
 \log\mu_a(u)=\sum_i a_i\log u_i.                                \tag{2138.2}
\]

Negative exponents are allowed because principal units are units.  This is
exactly the toric character law: monomial maps become integer-linear maps in
logarithmic coordinates.  Norms of finite multiplicative orbits are special
cases.

`R11::descent` is therefore admitted on the explicit inverse coordinate, and
`R11::fold` is admitted for monomial/multiplicative folds that preserve the
declared chart.  The statement is checked exhaustively modulo `81` and `64`,
including the exponent vector `(-2,3)`.

## Sharp hostile boundary

Generic additive folds do not preserve these domains.  At `p=3`, the two
principal units `1` and `1` add to `2`, which is not congruent to one mod
three.  At `p=2`, two odd principal units add to an even nonunit.  Hence no
rule may transfer an arbitrary poly-complex addition through `log`.

Full torus descent also needs the valuation and residue/sign coordinates of
Work 2137.  Principal log alone is conservative only on its principal-unit
fibre.

## Verdict on the old frontier

The two R11 requests are resolved as guarded native instances.  The global
meta-schema “every fold transports through every inverse coordinate” remains
false, and inverse-limit analytic convergence remains external to the finite
certificate.

> **Freeze evidence, not ontology.**  Multiplication receives a powerful
> linearizing adapter; addition remains an explicit domain obstruction.

