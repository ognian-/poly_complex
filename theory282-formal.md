# Theory282 — selective reusable formal kernels

Four general theorems in `env-lean/EnvLean/Theory282Core.lean` are
kernel-checked with Lean 4.33.0 and Mathlib v4.33.0. The final command
`./lean-env.sh lake env lean EnvLean/Theory282Core.lean` exits zero without
warnings. The JSON pins the source/toolchain/project and records axiom output.
`automatic_promotions=0`.

1. `matrix_gram_determinant`: the determinant cancellation for the scalar
   two-by-two Gram symbol over every commutative ring.
2. `strict_dominance_through_lower_bound`: for any index type and natural-
   valued resource vectors, a completed vector strictly dominating a sound
   lower bound also strictly dominates the actual vector.
3. `certified_cap_rejection`: one violated lower-bound coordinate excludes
   coordinatewise feasibility of the actual resource vector.
4. `cubic_pinch_jet`: over any characteristic-zero field, truncated quadratic
   jet multiplication of three copies of
   `(1,-g,(g^2+z)/2)` and `(1,-L,L^2/2)` gives
   `(1,-(L+3g),((L+3g)^2+3z)/2)`.

The fourth theorem formalizes algebra of the independently reconstructed
pinch coefficients, not the claim that Gamma has those jets. The order
theorems assume a sound lower bound; they do not prove the Python abstract
transformer or the free-group inequalities that establish that premise.
The determinant theorem does not formalize functional calculus, trace
normalization, a Fuglede–Kadison determinant, or a finite-cover limit.

The two order theorems use no axioms. The ring/jet theorems use the standard
Lean/Mathlib axioms `propext`, `Classical.choice`, and `Quot.sound`. There is
no `sorry`, `native_decide`, new axiom or computational receipt substituted
for any of the theorem proofs.

Two compilations occurred. The first already checked all four declarations,
but reported three unused simp arguments. Its receipt is retained. Removing
only those redundant entries changed the source and justified the final
clean recompilation. No full historic Lean build was replayed.
