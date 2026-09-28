# Theory311 — independent review of the five native minimum orbits

Advisory review by the Hodge attacker, independent of residual candidate
selection and production code. Accepted only as a bounded exact lattice
result; no atlas mutation or automatic promotion.

The proof and frozen packet are sound. I independently checked the full
rank175 positive Gram, the integral unimodular coordinate change, and the
evenness of the **full radical extension**, not merely the five witnesses.
Its twice-lattice Hermite basis has determinant2^64; its divided Gram has
integral entries and even diagonal. This is what licenses skipping odd norms
in every entire parity coset.

All three native generators preserve Q exactly, have determinant±1 and
square1, satisfy the S4 Coxeter relations, and agree with the recorded
123-bit actions. All84 stored full175-coordinate vectors reproduce their
claimed norm, parity, native address, zero tail and zero first12 quotient
coordinates. Each generator word was replayed from its seed as a literal
integer vector, and every orbit was checked closed under every generator.
Each parity augments the rank48 frame image to49. The five complete orbits
are pairwise disjoint and disjoint from the old twelve.

The separate review script uses integer **twice-coordinates**, exact
rational triangular costs, and parity-constrained ranges. It does not call
the production `exact_coset_enumeration` routine. An integer radius strictly
larger than the exact square-root radius makes each local enumeration
complete; exact rational cost checks retain every admissible candidate.
The reviewed inherited LDL implementation is used only to obtain its exact
factorization, whose identity and positivity are rechecked.

The independent traversal gives no leaves through norm4 for the two norm6
seeds, with4479 and4520 nodes. It gives no leaves through norm6 for the
three norm8 seeds, with51244,51479 and55143 nodes. Positivity excludes zero
in nonzero parity classes; extension evenness excludes intermediate odd
norms; the stored witnesses attain the claimed6 or8. Integral isometries
then transport the *whole coset minimum*, not only its witness.

Thus the bounded result is36 new minimum-six and48 new minimum-eight
classes. With the old twelve, the registered zero-tail union has96 classes,
48 of minimum6. The producer correctly retains three incomplete norm10
candidates, unclassified parity classes, and the global zero-tail minimum
as open. There is no implication for effective algebraic half-cycles,
integral cycle saturation or a global all-coset oracle.

The successful review command was:

    PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=/home/ogi-agent/github/poly_complex/apoly
    /home/ogi-agent/.local/bin/sage -c "import runpy; runpy.run_path('/home/ogi-agent/github/poly_complex/apoly/theory311_hodge_residual_review.py',run_name='__main__')"

The first diagnostic execution exposed a review-script empty-sum coercion
(`int` zero lacks `.floor()`), fixed by specifying `QQ(0)` as the sum start.
It produced no mathematical result and did not alter production evidence.
The corrected complete run passed every assertion. The accompanying JSON
pins the reviewed proof, packet, production script and review script.
