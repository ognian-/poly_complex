# Cyclic operator and Connes obstruction

Status: native mixed-complex calculation. Date: 2026-09-11.

## Proposition 122.42

The raw twisted rotation is paracyclic:

\[
 t_n^{n+1}=\tau^{\otimes(n+1)},                          \tag{122.32}
\]

and already `t_1^2(e_1 tensor 1)=e_2 tensor 1`, not the input. Edgewise
subdivision resolves this only with the ambient finite-order action retained.

On `HH_n(A)`, Connes' operator satisfies

\[
 B(1[e|\cdots|e])=0,\qquad
 B(e[e|\cdots|e])=(n+1)1[e|\cdots|e],                  \tag{122.33}
\]

so its ranks in degrees `0,...,5` are `(1,0,1,0,1,0)`. The degreewise
`beta_n` cannot intertwine a zero operator on Tate. It would require
`B_T(eu^{2r})=u^{2r+1}` and zero otherwise; this candidate squares to zero,
but no chain/spectrum-level circle action realizing it has been constructed.

Thus the dimension match reveals rather than removes the first cyclic
obstruction.

> **Freeze evidence, not ontology.**

