# Equivariant painted-prism closure verdict

Status: endpoint-complete and analytically stratified; full $3$-cell open.
Date: 2026-09-06.

The fixed endpoint dictionary upgrades both Morse/Floer endpoint edges and
their derived de Rham/Floer composites through arity three.  Consequently
the two endpoint triangles $T_0,T_1$ and the de Rham--Morse face $S_{DM}$
are now filled in their stated integral fixed-data scope.  Eight of the nine
prism edges are filled; the longitudinal Floer edge has positive-scale data
but no adiabatic/reflection closure.

The Morse--Floer face $S_{MF}$ is not accurately described by one open/closed
bit.  Its authority filtration is:

| Layer | Status |
|---|---|
| finite domain and integral coefficient carrier | filled |
| fixed-positive ordinary analytic $J_3$ relation over $\mathbb F_2$ | filled |
| fixed-positive normalized integral relation | open on DET5 |
| uniform adiabatic relation | open on PA-LIN and PA-NL |
| reflection-equivariant relation | open on PA-Z2 and the spin/domain character |

The oriented prism boundary remains

$$
\partial P=T_1-T_0-S_{DM}-S_{MF}+S_{DF}.
\tag{1482.1}
$$

The first three faces are filled.  $S_{DF}$ has fixed endpoint composites but
its interior is derived from the still-stratified $S_{MF}$ face and the
secondary naturality data.  A boundary formula does not manufacture either
face or the relative $3$-cell.

The primary completion horn is now four named items:

1. PA-LIN, the rescaled tree-spliced coercive estimate;
2. PA-NL, the uniform approximate-map and quadratic estimate;
3. PA-Z2, the fixed-locus signed regularity estimate; and
4. DET5, five independent determinant-gluing squares.

The secondary enrichment has two independent defects, SEC-DM and SEC-MF,
whose sum is the direct de Rham/Floer curvature.  They do not block the
fixed-positive mod-$2$ relation, but they do block the claimed identification
of Cartan, Morse, and Floer loop data.

No layer selects $S_0$, converts orientability into normalized signs, or
turns pointwise regularity into uniform scale.  The full integral adiabatic
`PaintedPrismFiller` does not exist yet, so $J_4/K_5$ remains locked.

Evidence:
[`evidence/equivariant-painted-prism-verdict-v1.json`](evidence/equivariant-painted-prism-verdict-v1.json).

> **Freeze evidence, not ontology.**
