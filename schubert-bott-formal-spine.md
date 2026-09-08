# Schubert--Bott formal spine

The stable finite mechanism layer of the Schubert--Bott campaign is now
formalized in Lean 4.33 in
[`SchubertBottSpine.lean`](env-lean/EnvLean/SchubertBottSpine.lean).  Its 44
theorems compile with warnings as errors and contain no `sorry`, `admit`, or
axiom declaration.

The formalized statements deliberately occupy the intersection of the
campaign's lineages:

- the type-A involution, braid, and distant-commutation mechanisms;
- the distinction between nilpotent nilHecke and idempotent 0-Hecke laws, and
  between general Coxeter histories and type-A Schubert geometry;
- projection and adaptive refinement of seven relative ranks by right and
  left descents;
- Cech coboundary closure, zero-mass residuals, scalar-blind profiles, and the
  first-coordinate multivariate partition-jet separator;
- rectangle/skew degree laws, the hostile multiplicity-two fibre, and the
  loss of multiplicity under the Newton/support shadow;
- explicit authority, smoothness, and horn-status separations; and
- the bounded inventory used by the campaign (30 flag objects, 21 braid
  edges, 242 retained proof leaves, 20 prospective cases, eight reconstructed
  promotions, and three open candidates).

The enumerative Schubert assertions are independently computed and pinned as
evidence inputs to the formal gate.  The Lean file proves their stable
algebraic mechanisms and guards; it does **not** turn bounded enumeration into
an arbitrary-rank theorem.  In particular, the canonical pipe/subword map,
the initial-ideal/subword Stanley--Reisner identification, and a stable
direct-sum repair remain open.

This is the intended authority split: finite native evidence determines what
happened in the laboratories, Lean fixes the reusable logical spine, and the
heuristic grammar supplies neither.

> **Freeze evidence, not ontology.**
