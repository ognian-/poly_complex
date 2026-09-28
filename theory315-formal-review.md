# Theory315 selective formal-kernel review

Verdict: all five requested Lean kernels compile and have genuine proofs.
No `sorry`, `admit`, custom axiom, unsafe declaration, opaque placeholder,
or unchecked native oracle occurs in either file. This verifies the scoped
algebraic implications below, not the campaign's geometric or analytic
realizations. `automatic_promotions=0`.

## Compilation and syntax repair

The reported multiplication-file failure was reproduced:

    Theory315Multiplication.lean:27:30: unexpected token 'λ'; expected ')'

The remaining identifier `hλ` was parsed with the reserved lambda token.
It was renamed `hgap` in the hypothesis and its use. The mathematical
statement and proof were not weakened. Three `#print axioms` commands were
added so the multiplication proof dependencies are visible on every run.

Both commands then completed successfully:

    ./lean-env.sh lake env lean EnvLean/Theory315Multiplication.lean
    ./lean-env.sh lake env lean EnvLean/Theory315Geometry.lean

The repository toolchain is Lean4.33.0 with Mathlib pinned to v4.33.0.
The geometry file was inspected and compiled but not edited in this review.

## Verified statements and exact limits

1. `Theory315.multiplication_residual_composes`.
   For additive maps f,g and supplied binary operations, the multiplicative
   defect of g composed with f equals g applied to f's defect plus g's own
   defect on the f-images. The proof uses preservation of subtraction and
   additive cancellation. It does not assume the operations are associative
   or bilinear, prove a supplied map multiplicative, construct a fold, or
   establish any octonion identity.

2. `Theory315.associator_transport`.
   An additive map explicitly assumed to preserve the supplied binary
   products transports the associator exactly. The proof rewrites the four
   product occurrences and subtraction. It does not construct a product-
   preserving map or make the associator vanish.

3. `Theory315.finite_spectral_gap_bound`.
   For a finite set, nonnegative real q_i and real eigen_i bounded below by
   a supplied gap, it proves
   `gap * sum q_i <= sum eigen_i*q_i`.
   This is the finite weighted inequality used after a spectral decomposition
   has been supplied. It does not formalize the law-defect matrix, its
   spectrum0^14/8^1/20^7/24^35/36^7, orthogonal diagonalization, a square-root
   norm step, heat trace, or any von Neumann module. Those retain their
   written-proof and independently reconstructed exact-matrix authority.

4. `Theory315Geometry.corrected_two_face_square`.
   In a ring, given d^2=0, df+fd=0, f^2=dh+hd and vanishing fh,hf,h^2,
   it proves `(d+f-h)^2=0`. Here d is already the signed ordinary boundary.
   The proof expands the noncommutative polynomial and uses precisely the
   hypotheses. It does not create d,f,h, prove their native support or degree,
   construct a relative quotient, or extend the two-coordinate result to
   three or more directions.

5. `Theory315Geometry.cup_one_coboundary`.
   In a commutative ring, the needed explicit2-cocycle relations on the
   faces of an ordered4-simplex imply the degree-(2,2) cup-one coboundary
   coefficient identity. The proof substitutes those relations and checks
   the resulting polynomial identity. It fixes the local sign convention;
   it does not formalize an entire simplicial cap functor, terminal-face
   support, the20,161-simplex native model, or an algebraic/Chow comparison.

## Kernel dependency audit

The exact `#print axioms` outputs are:

| Theorem | Reported axioms |
|---|---|
| `multiplication_residual_composes` | `propext`, `Classical.choice`, `Quot.sound` |
| `associator_transport` | `propext`, `Classical.choice`, `Quot.sound` |
| `finite_spectral_gap_bound` | `propext`, `Classical.choice`, `Quot.sound` |
| `corrected_two_face_square` | `propext` |
| `cup_one_coboundary` | `propext`, `Quot.sound` |

These are Lean/Mathlib's standard logical foundations, not custom
mathematical axioms. No theorem reports `sorryAx`. The tactic proofs are
kernel-checked terms; compilation alone is not being substituted for the
native premise checks or source-domain verification.

Reviewed final file SHA-256 values:

- `env-lean/EnvLean/Theory315Multiplication.lean`:
  `6373315a3ec260cc9b478286cffebde3152adf2ede2c814b8686bc5d423d8f51`.
- `env-lean/EnvLean/Theory315Geometry.lean`:
  `a73f055360b5558e414fbddb6282634b31a255044e7be818eddedc789f471853`.

The only code change in this review is the multiplication identifier repair
and dependency-print commands. No publication, atlas/grammar change,
benchmark promotion or commit was performed.
