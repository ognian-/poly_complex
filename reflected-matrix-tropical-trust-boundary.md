# Reflected matrix--tropical computational trust boundary

Status: frozen. Date: 2026-09-07.

## Exact core

Campaign mathematics is split into three authority levels.

1. **Definition-level exact arithmetic.** Incidence matrices, Gaussian
   rational matrices, characteristic coefficients, polynomial supports,
   coefficient valuations, initial forms, matroid ranks, and balancing sums
   are computed over `int` and `Fraction` by
   `apoly/reflected_matrix_tropical_common.py`.
2. **Analytic hostile panels.** Complex phases, matrix functional calculus,
   and differential signs may use finite floating-point panels, always paired
   with a written symbolic derivation or labeled only as a counterexample
   witness.  No tolerance-based panel promotes a universal theorem.
3. **External exact reconstruction.** Sage 10.9 may recompute Gröbner bases,
   ideal dimensions, primality, and rational polyhedra.  Its report is an
   independently named backend receipt; it neither rewrites old evidence nor
   substitutes for the mathematical proof.

## Version boundary

The historical `apoly/tropical.py` has SHA-256
`b9dcd0056bb39b35d0e320501d89ea59f521e754663382eb81fcf5d756158eee`.
It drops coefficient valuations and its polygon helper does not normalize
zero, coefficient content, or common monomial factors before advertising a
factorization obstruction.  It is therefore left untouched and untrusted for
new prime claims.

The exact trivial-valuation implementation in `apoly/newton.py` remains valid
at its stated scope.  This campaign introduces a new versioned valued-term
representation rather than changing either historical contract.

## Reproducibility and independence

- Every evidence archive is deterministic JSON with a content digest.
- Every native artifact states its guards, residual, and nonclaim.
- The final reconstruction may import only general pre-campaign serialization
  helpers; it may not import campaign mathematics or replay historical Works.
- A source citation, CAS transcript, numerical panel, heuristic route, and
  independent reconstruction each have evidence authority only.  Promotion
  still requires an explicit argument in the native object.

This boundary is deliberately small enough to support discovery: it prevents
observer confusion without requiring old results to be replayed.

> **Freeze evidence, not ontology.**
