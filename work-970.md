# Work 970 — Catalan convolution acquires a natural additive Witt lift

Status: complete. Date: 2026-09-03.

The exact reconstruction model is
[apoly/witt_catalan_reconstruction.py](apoly/witt_catalan_reconstruction.py),
with frozen evidence in
[evidence/Witt-Catalan-reconstruction-v1.json](evidence/Witt-Catalan-reconstruction-v1.json).

## Result

For the 3-typical truncated Witt object `W_3(Z)`, the ghost coordinates are

\[
 w_0=x_0,\quad w_1=x_0^3+3x_1,\quad
 w_2=x_0^9+3x_1^3+9x_2.
\]

Catalan convolution is integer-linear.  It therefore lifts canonically by
using repeated Witt addition and integer multiplication.  Equivalently, over
the torsion-free universal model its ghost square commutes:

\[
  w(T_C x)=T_C(w(x)).
\]

All 90 tested output vectors reconstruct integrally through length three.
The lift commutes with Witt truncation and with the full finite permutation
action used by the `S3` descent adapter.

## Why this closes the earlier additive boundary

The lift does **not** multiply by the Teichmueller vector `[C_n]`.
For an explicit vector, integer doubling, Teichmueller multiplication by
`[2]`, and coordinatewise doubling are three different operations.  The
correct Catalan coefficient is the integer acting on the Witt additive group.

Thus Witt reconstruction supplies an honest additive carrier unavailable to
raw multiplicative tilting data.  A characteristic-three control also shows
that ghost coordinates cease to be injective after reduction: the proof is
not ghost-coordinate transport over an arbitrary characteristic-`p` base.

This is a concrete Witt adapter, not yet a comparison theorem for a chosen
perfectoid tilt and not a prismatic result.  Those remain realization gates.

> **Freeze evidence, not ontology.**
