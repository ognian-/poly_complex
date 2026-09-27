# Theory292 — selective formal kernels

Three reusable Lean kernels compile against the repository's pinned toolchain:

- For an idempotent linear projection P, P(x-Px)=0.
- A decomposition x=y+z with Py=y and Pz=0 has uniquely determined
  components Px=y and x-Px=z.
- If a monoid detector g has g²=1 and g!=1, every odd power remains
  nontrivial.

These directly support the complement/residual interface and the inherited
odd-multiple filling obstruction. They do not formalize the geometric origin
of the actual projector, the Hodge filtration, field automorphisms, higher
Chow admissibility, or contour convergence. Their mathematical premises
remain supplied by the separately reviewed proofs. No sorry or Prop:=True
scope markers are used. Automatic promotions=0.
