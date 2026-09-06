# Painted linearization and relative-index theorem

Status: operator and index ledger complete; regularity open. Date: 2026-09-06.

For the section

$$
\mathcal F(b,u)=(du-X_{K_b})^{0,1}_{j_\rho,J_b},
$$

the vertical linearization has real Cauchy--Riemann principal symbol:

$$
D_u\xi=(\nabla\xi-\nabla_\xi X_K)^{0,1}
+\text{the zeroth-order }(\nabla_\xi J_b)(du-X_K)\text{ term}.
\tag{1474.1}
$$

On boundary arc $i$, $\xi$ lies in $TL_i^{s,t,\varepsilon}$; across a paint
seam it obeys diagonal matching.  Adding parameter and stabilized conformal
variations gives

$$
D_{(b,u)}(\eta,\xi)=D_u\xi+(\partial_b\mathcal F)\eta,
\qquad
\operatorname{ind}D_{(b,u)}=operatorname{ind}D_u+\dim P
\tag{1474.2}
$$

on a smooth parameter stratum $P$.

For every one of the eight normalized ports, the three inputs have total
degree $3$ and the output $\omega$ has degree $2$.  In the fixed-domain
cohomological convention,

$$
\operatorname{ind}D_u=|x_{03}|-|x_{01}|-|x_{12}|-|x_{23}|=-1.
\tag{1474.3}
$$

The relative $J_3$ rank is therefore load-bearing:

| $J_3$ stratum | Relative domain rank | Expected dimension at fixed $(s,t,\varepsilon)$ |
|---|---:|---:|
| interior | 2 | 1 |
| any of six edges | 1 | 0 |
| vertex | 0 | -1 |

Thus the interior is the one-dimensional relation carrier, every $K_4$ or
$J_2$ facet is a rigid candidate coefficient, and a generic codimension-two
vertex contributes no extra count.  This is the analytic form of
boundary-of-boundary cancellation.

The index is constant on the positive-scale chamber: the intersections do
not cross, translation conjugates the operator, and Fredholm index is locally
constant.  Allowing $s$, $t$, or $\varepsilon$ to vary adds the corresponding
external family dimensions; those directions are not silently integrated
into coefficients.  The full positive-scale family has expected top
dimension $4$ on these ports.

Index zero does not imply surjectivity.  The $\varepsilon=0$ Morse fibre is
outside this ledger, and no count or orientation follows from the index
calculation alone.

Evidence:
[`evidence/painted-linearization-index-v1.json`](evidence/painted-linearization-index-v1.json).

> **Freeze evidence, not ontology.**
