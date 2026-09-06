# Painted energy and no-escape theorem

Status: proved for an explicit admissible-data class. Date: 2026-09-06.

Allow collar-compatible exact perturbations $r_i$ satisfying

$$
|r_i|,\ |\partial_xr_i|,\ |\partial_yr_i|\le\frac12.
\tag{1473.1}
$$

For $|s|\le1/2$, the Work 1467 graph family then obeys

$$
|p_x|\le11\varepsilon,qquad |p_y|\le14\varepsilon,qquad
|p|^2\le317\varepsilon^2<18^2\varepsilon^2.
\tag{1473.2}
$$

Choose domain-dependent Floer data that are product-like on all painted
collars, have uniformly bounded curvature integral $C_K$, and agree with the
flat canonical equation with $X_K=0$ whenever
$|p|\ge R>18\varepsilon_{\rm cap}$.  The radial maximum principle outside
the support then confines every solution to $|p|<R$.

At the 24 critical labels, every unperturbed pairwise primitive difference
has absolute value at most $15$; (1473.1) enlarges this to at most $16$.
The exact action--energy identity for the four-ended disk therefore gives the
coarse uniform bound

$$
E(u)\le64\varepsilon_{\rm cap}+C_K,
\tag{1473.3}
$$

and $E(u)\le64\varepsilon$ for the unperturbed equation.

Because $T^*T^2$ is exact, a sphere bubble has zero symplectic area.  On a
single graph,

$$
\lambda|_{L_i}=d\bigl(\varepsilon(h_i+r_i)\bigr),
$$

so a disk bubble with boundary on that graph also has zero area.  Both are
constant.  Thus the remaining compactification phenomena are Floer breaking,
the six $J_3$ splittings and their vertices, constant stable ghosts, and the
separately typed Morse/gradient-tree limit at $\varepsilon=0$.

This discharges energy and no-escape **inside the stated admissible class**.
It does not prove that a coherent regular perturbation family exists in that
class, and it supplies neither a right inverse nor orientations or painted
$F_2$ counts.

Evidence:
[`evidence/painted-energy-no-escape-v1.json`](evidence/painted-energy-no-escape-v1.json).

> **Freeze evidence, not ontology.**
