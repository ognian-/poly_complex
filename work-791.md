# Work 791 — Lumpability unifies path integrals, EML, folds, and dynamics

Status: complete. Date: 2026-09-02.

[apoly/transfer_path_integral_fold.py](apoly/transfer_path_integral_fold.py)
builds a four-state weighted transfer system over the polynomial ring
`Q[q]`, together with a two-block fold. Evidence is frozen in
[evidence/transfer-path-integral-fold-v1.json](evidence/transfer-path-integral-fold-v1.json).

## The exact fold gate is lumpability

Let `Q` be the state-to-block incidence map, `T` the microscopic transfer
operator, and `B` the proposed block operator. Strong lumpability is exactly

\[
TQ=QB.
\]

It holds coefficientwise for the base polynomial system. Therefore

\[
T^nQ=QB^n
\]

for every `n`; seven iterates are checked directly. Fifty-six independent
path enumerations confirm that entries of `T^nQ` are the generating
polynomials of all microscopic trajectories ending in a block.

The polynomial variable has an EML interpretation:

\[
q^a=e^{a\theta}=E(a\theta,1).
\]

Thus the same polynomial path integral becomes a finite sum of exponential
action weights. Its value and first two action moments at `θ=0` are recovered
coefficientwise in six panels. The entire generating polynomial—and hence all
formal jets—is preserved by a lumpable fold.

## Failed folds retain an exact propagated residual

For `R=TQ-QB`, the near-lumpable perturbation satisfies

\[
\boxed{
T^nQ-QB^n
=\sum_{j=0}^{n-1}T^{n-1-j}RB^j.}
\]

All six tested powers agree exactly. This is the transfer-operator instance
of Work 783's twisted residual cocycle: failure need not be discarded; it can
be localized once and propagated through the outside dynamics.

Forty-eight single-entry mutations verify that `R=0` is equivalent to the
finite lumpability gate. Four balanced microscopic redistributions preserve
block aggregates and remain lumpable, showing that the fold forgets real
microstructure without losing block semantics.

## Dynamics and factorization

At `q=1`, the quotient Markov operator is

\[
\begin{pmatrix}2/3&1/3\\1/3&2/3\end{pmatrix}.
\]

All 45 trajectories satisfy exact convergence

\[
p_n-\tfrac12=3^{-n}(p_0-\tfrac12).
\]

Because the block subspace is invariant, the quotient characteristic
polynomial divides the four-state characteristic polynomial exactly. This
connects the dynamics fold to spectral factorization, while making no claim
that this finite example classifies general attractors.

## Reproduction

```bash
PYTHONPATH="$PWD/apoly" python3 -c \
  'import transfer_path_integral_fold as m; print(m.self_check())'
```

All 15 checks pass. Archive SHA-256:
`6747ccc8c47f165cb23e4b43b9f34aa113eff6df89cb034aba7f1c655c907e9c`.
Report digest:
`4408418876794d9b885da78299e21f2313f60ea9974ad653451a99163d5f2ab9`.

No historical Work was replayed.

> **Freeze evidence, not ontology.**
