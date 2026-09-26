# Theory283 — four selective reusable formal kernels

Four declarations in `env-lean/EnvLean/Theory283Core.lean` are kernel-checked
with the repository's Lean 4.33.0 and Mathlib v4.33.0 environment. The final
command `./lean-env.sh lake env lean EnvLean/Theory283Core.lean` exits zero
without warnings. `theory283-formal.json` pins the source, toolchain,
project file, exact statements and observed axiom output.
`automatic_promotions=0`.

1. Scalar-choice commutator independence over any ring, without assuming
   the ring commutative: adding s to a lift f changes no commutator with a
   when s and a commute.
2. Exact rational opposed-pole equality is equivalent to the displayed
   nonnegative-index sum equation, retaining both natural occurrence indices.
3. The receiver's rational shift bounds force both collision indices to be
   at most 64. This is the finite-enumeration bound, not a generic search
   cutoff or a claim about same-side coincidences.
4. The two cubic Laurent principal parts cancel their odd poles and leave
   exactly `L/t^2`, over every characteristic-zero field with t nonzero.

The first theorem uses only `propext`; the other three use the standard
Lean/Mathlib axioms `propext`, `Classical.choice`, and `Quot.sound`. No
`sorry`, `native_decide`, new axiom or vacuous `Prop True` statement appears.

These are algebraic kernels, not formal proofs of the broad campaign.
The commutator theorem assumes its commuting scalar difference and does
not construct the native mapping extension or prove its exact sequence.
The pole arithmetic does not prove the Python parser, gamma pole geometry,
convergence, analytic continuation or existence of a contour. The Laurent
identity does not establish that the gamma factors have the required
expansion. No spectral functional calculus or AC producer was formalized.

Two compilations occurred. The first already checked all four declarations
and printed their axioms, with one redundant tactic-sequence warning. Its
source hash and warning are retained in the append-only first-attempt
receipt. Removing only that combinator changed the source and justified
the second, clean compilation. No inherited formal experiment was replayed.
