# Theory 242 independent reconstruction and scope review

The second-response proof was checked in two different forms. The staged
checker multiplies exact monomial dictionaries and performs a Griffiths
pole-four-to-three reduction. Independently, the hand calculation reduces
the first binary factor to `(5x⁴y²-3x²y⁴)/24`, and the remaining two
binary factors simply select the coefficient of `s^a t^(4-a)` in `hk`.
`apoly/theory242_independent.py` reconstructs the normalized 5-by-6
matrix by that coefficient rule without importing the primary checker.
The five independent rows give rank five; their diagonal equations have
maximal radical and a length-five *pure-slice* quotient. The positive
sum-class quadric gives an exact zero-response control. The uncomputed
mixed incidence Hessian is not silently assigned zero.

For the period packet, the Gamma factors are nonzero because all four
arguments lie strictly between zero and one and all difference-ray
factors have nonzero eighth-root frequencies. Character orthogonality
gives rank 49 over complex numbers. The independent finite-field test
uses an order-eight element of `F_17` and gives the same rank 49 and zero
phase average by a distinct elimination route. It verifies the finite
character incidence, not the transcendental Gamma identity or any
global rational comparison. The difference-ray product, unlike a
single quadrant, cancels its coordinate boundary faces.

For the fold, the three scalar checks are `(43, -6, 98)`, the deck tower
`r -> s=r⁴ -> t=s²`, and `128*49=98*64` for the exceptional tight frame.
The relative Chow correspondence proof uses the middle-factor
contraction in a threefold fibre product. The subgroup with order four
acts trivially on the selected sign lattice, so the loss occurs only
at `s -> t`. The rank-252 complement is *unresolved*; the review does
not label it transcendental. Rational projector descent is distinct
from anti-cycle descent, and neither makes the integral lattice
indivisible or clears its 2-primary defect.

All generated exact check panels report zero failures. The Lean file
compiles with no `sorryAx` and verifies only reusable ring identities.
The 14 search routes were manually adjudicated with zero automatic
promotions; no route crosses the same-family filtered comparison gap.

**Scope conclusion:** the selected Hodge benchmark gains a genuine
second-order obstruction and a local analytic witness, but classical
Hodge's arbitrary-class quantifier, mixed local scheme, and rational
filtered passage remain open. No historical work was replayed merely
for trust.
