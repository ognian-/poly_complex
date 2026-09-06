# Fixed-endpoint Morse--graph dictionary

Status: source-backed at two fixed endpoints; family extension open. Date:
2026-09-06.

At $s=0$ and $s=1/2$, choose one fixed generic four-tuple
$\widetilde h_i=h_i+r_i$ arbitrarily close to the explicit family of Work
1467. The same four functions are used on both sides:

$$
 f_{ij}=\widetilde h_j-\widetilde h_i,
 \qquad
 L_i^\varepsilon=\operatorname{graph}(\varepsilon d\widetilde h_i).
\tag{1468.1}
$$

Then every critical point has the exact intersection representative

$$
 p\longmapsto
 (p,\varepsilon d\widetilde h_i(p))
 =(p,\varepsilon d\widetilde h_j(p)).
\tag{1468.2}
$$

The dictionary also fixes primitive action, grading, orientation convention,
four triangle subtuples, and the single quadrilateral tuple. Fukaya--Oh's
fixed-data theorem therefore applies for a sufficiently small scale depending
on each selected endpoint tuple.

The construction starts from four vertex potentials, not six independent
pair functions. Consequently all four triangle identities

$$
 f_{ij}+f_{jk}=f_{ik}
\tag{1468.3}
$$

hold automatically. This cocycle constraint is load-bearing for realizing
Morse edge data by exact graphs.

The dictionary does not extend pointwise generic choices into a coherent
painted family. Still missing are one smooth generic perturbation over
$(s,t,J_3)$, collar compatibility at all painted faces, and a uniform scale.
In particular, fixed $K_3/K_4$ polygons do not yet supply $F_2$.

Evidence:
[`evidence/fixed-endpoint-graph-dictionary-v1.json`](evidence/fixed-endpoint-graph-dictionary-v1.json).

> **Freeze evidence, not ontology.**
