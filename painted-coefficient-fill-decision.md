# Painted coefficient fill decision

Status: fixed-positive analytic fill over $\mathbb F_2$; stronger layers
remain locked. Date: 2026-09-06.

Fix $s,t$ and $\varepsilon>0$, and choose the coherent ordinary regular data
of Work 1475 inside the admissible class of Work 1473.  On every normalized
port, the $J_3$ interior has expected dimension one and its six facets have
dimension zero.  Energy, no escape, and exactness give compactness; Ma'u's
gluing theorem applies to the regular isolated boundary factors.

Consequently the compactified moduli is a compact one-manifold with the six
painted facet species and the retained breaking strata as boundary.  Over
$\mathbb F_2$ its boundary has even cardinality.  After the minimal
projection, the $q_1$-breaking strata still exist geometrically but have zero
aggregate, leaving

$$
q_3^{\rm source}-q_3^{\rm target}-\delta F_2=0
\qquad\text{over }\mathbb F_2.
\tag{1480.1}
$$

This is the first scoped analytic painted fill.  It produces an unnamed
geometric point of the mod-$2$ $F_2$ solution fibre at every chosen fixed
positive datum.

It does **not** compute that point.  All twelve $F_2$ count coordinates and
the six mixed $q_3$ coordinates remain unevaluated.  In particular, nothing
identifies it—even modulo $2$—with the intrinsic mixed-degree section $S_0$.
Over $\mathbb Z$, the full equivariant family

$$
S_0+\operatorname{Mat}_2(\mathbb Z)
\tag{1480.2}
$$

remains visible.

The stronger fill levels are independently blocked:

- the normalized integral fixed-scale identity needs the five determinant
  squares of Work 1479;
- uniform adiabatic filling needs PA-LIN and PA-NL;
- reflection needs PA-Z2 and its spin/domain character; and
- a preferred gauge needs actual coefficient counts or another geometric
  selection principle.

The strict zero target facet, zero-aggregate breaking strata, and the full
torsor are retained.  $J_4/K_5$ remains locked because there is still no
integral adiabatic `PaintedPrismFiller`.

Evidence:
[`evidence/painted-coefficient-fill-decision-v1.json`](evidence/painted-coefficient-fill-decision-v1.json).

> **Freeze evidence, not ontology.**
