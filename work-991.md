# Work 991 — Čech–Witt–refinement totalization preserves the residuals it compares

Status: complete. Date: 2026-09-03.

The executable construction is
[apoly/cech_witt_refinement_totalization.py](apoly/cech_witt_refinement_totalization.py),
with frozen evidence in
[evidence/Cech-Witt-refinement-totalization-v1.json](evidence/Cech-Witt-refinement-totalization-v1.json).

## Result

Witt truncation and graph refinement are transition maps, not differentials.
Putting each in its honest two-term comparison cone and tensoring with the
augmented split Čech complex gives

\[
d_{\mathrm{tot}}=d_C+(-1)^q d_W+(-1)^{q+w}d_R,
\qquad d_{\mathrm{tot}}^2=0.
\]

Eight finite panels cover 7,920 typed basis states.  They verify the square-
zero identity, 7,920 Čech contraction identities, 23,760 Catalan/naturality/
axis-swap identities, and a Koszul chain isomorphism between the two orders of
the Witt and refinement axes.  Removing the signs causes 4,735 nonzero
squares, so this is not an accidental coordinate collapse.

The Čech extra degeneracy contracts the *descent-comparison* direction and
commutes with integral Catalan convolution.  It therefore permits Čech
elimination before or after the two comparison cones.  Crucially, it does not
say that the Witt-tail kernel or refinement-tail kernel vanishes: descent
returns the base Witt/refinement bicomplex with those residuals still visible.

## Consequence

We now have a precise three-way interchange law.  Čech descent, pro/Witt
truncation, and harmonic refinement can be assembled without confusing their
types, while `lim^1`, Tate, and denominator obstructions remain independent
effectivity gates.  This is the exact algebraic input needed for the next
completed-solid audit.

Scope remains the split finite Čech comparison and row-finite integral
operators.  Nonsplit effectivity and completed-solid hyperdescent are not
promoted here.

> **Freeze evidence, not ontology.**
