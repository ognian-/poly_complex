# Work 998 — a bounded affirmative sector of Question 6.24

Status: complete. Date: 2026-09-03.

The five-interface re-audit and spillover map are in
[apoly/kahler_five_interface_reaudit.py](apoly/kahler_five_interface_reaudit.py),
with evidence in
[evidence/Kahler-five-interface-reaudit-v1.json](evidence/Kahler-five-interface-reaudit-v1.json).

## Source theorem in a bounded sector

Let `K` be any non-Archimedean field, `Q` a finite strongly connected quiver,
and let a representation have `E_i=K` at every vertex and every arrow map
nonzero.  At `θ=0` it has no proper nonzero subrepresentation, hence is
stable.

For arbitrary weak ramps from the paper, its rank-one Kähler potential is
strictly convex on the quotient by common rescaling.  It is also coercive:
along either orientation of every nonconstant ray, strong connectivity
supplies an arrow difference tending to `+∞`, where the ramp is superlinear.
Therefore the potential has a unique critical point, which is a harmonic
norm constructed directly over `K`.

Consequently spherical completeness is unnecessary for this thin,
strongly-connected, `θ=0` sector.  Seven cycle panels verify the simplicity
and strong-connectivity combinatorics.  This is a genuine bounded affirmative
answer to Question 6.24, not a removal of the hypothesis from Theorem 6.23 in
general.

## Five-interface verdict

All 29 global source obligations remain open.  Seven receive bounded
advances: all three Question 6.24 obligations are proved in the sector above;
two presentation-independence obligations gain the exact nonlinear edge
refinement; and two harmonic-path obligations gain guarded rank-one
subquotient constructors and coercivity.  Conjecture 3.4 and Question 5.18
remain essentially untouched.

Ten typed spillovers enter the relation complex.  The strongest are:

- vertex norms, edge currents, and cycle holonomy give an object-per-
  dimension realization;
- infimal convolution is a nonlinear fold;
- inverse-ramp holonomy connects cycles to factor relations;
- cell-volume metrics control refinement coercivity; and
- uniqueness connects harmonic selection to Tate-aware descent.

EML and ETP spillovers remain candidate adapters until their domain/branch
and realization guards are supplied.

> **Freeze evidence, not ontology.**
