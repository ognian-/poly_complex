# Work 966 — factors descend as an equivariant orbit, not as fixed labels

Status: complete. Date: 2026-09-03.

The descent model is
[apoly/factor_orbit_descent.py](apoly/factor_orbit_descent.py), with frozen
evidence in
[evidence/factor-orbit-descent-v1.json](evidence/factor-orbit-descent-v1.json).

## Factor-orbit descent theorem

An invariant product does not imply componentwise descent of its factors.
The conservative factor object over the base is

\[
\boxed{
(\text{factor orbit},\text{semilinear action},
\text{permutation cocycle}),}
\]

or equivalently its orbit divisor/action groupoid.  Passing to invariant
polynomial coefficients is a further symmetric observer.

For `Q(sqrt(2))/Q`, conjugation exchanges the factors

\[
(t-\sqrt2)(t+\sqrt2)=t^2-2.
\]

Neither linear factor descends to `Q`, while their unordered orbit, its swap
cocycle, and the total polynomial do.  The ordered family is semilinearly
equivariant rather than componentwise fixed.  By contrast, `(t-1)(t+1)` is a
split control whose factors descend individually.

For three generic labelled factors, the full `S_3` orbit has six ordered
lifts but one symmetric coefficient tuple.  All elementary coefficients are
invariant and the permutation action composes exactly.  Forgetting the
cocycle therefore loses five lifts and all label transport.

This supplies the factorwise descent morphism requested by Theory 62, but its
target is the correct quotient stack/groupoid rather than a falsely fixed
factor list.  Work 967 can now ask where the orbit map ramifies: that question
is invisible after retaining only the total polynomial.

> **Freeze evidence, not ontology.**
