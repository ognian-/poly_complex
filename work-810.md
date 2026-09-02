# Work 810 — Twisted dynamics has two distinct descent gates

Status: complete. Date: 2026-09-02.

[apoly/twisted_fold_dynamics.py](apoly/twisted_fold_dynamics.py) tests a fresh
four-state transfer fixture against every `mu_4` state rephasing. Canonical
evidence is in
[evidence/twisted-fold-dynamics-v1.json](evidence/twisted-fold-dynamics-v1.json).

## Coefficients and operators do not descend for the same reason

For a fold projection `Q`, a diagonal local-system gauge `D`, and transfer
operator `T`, two equations must be typed separately:

\[
 DQ=Q\bar D,
 \qquad
 T^D Q=QB_D,
 \quad T^D=DTD^{-1}.
\]

The first says the coefficient system itself descends. The second says only
that the twisted dynamics preserves the folded subspace. Coefficient descent
implies operator descent in the fixture, but it is not necessary.

Among all 256 quarter-turn phase assignments:

- 16 descend canonically, and their quotient is
  `bar(D) B bar(D)^(-1)`;
- 16 further assignments fail coefficient descent but still give an exact
  operator fold through an internal sign symmetry;
- 224 have a nonzero fold residual.

The exact fold criterion in this bounded fixture is that the two within-block
phase differences agree and are either `0` or `2` modulo four. The extra sign
sector is explicitly fixture-dependent evidence, not a universal theorem.

## Dynamics and failed folds retain exact witnesses

All 32 exact folds commute with powers through degree six. For all 224 failed
assignments and powers one through six, the residual obeys

\[
(T^D)^nQ-QB_D^n
=\sum_{j=0}^{n-1}(T^D)^{n-1-j}
  (T^DQ-QB_D)B_D^j.
\]

Thus failure is propagated rather than discarded. The symmetry-induced
quotients need not be stochastic even though the untwisted transfer is; an
algebraic dynamics fold must not silently inherit probabilistic semantics.

The resulting reflective rule is sharper: carry separate residual slots for
coefficient/local-system descent and operator/dynamics descent.

## Reproduction

```bash
PYTHONPATH="$PWD/apoly" python3 -c \
  'import twisted_fold_dynamics as m; print(m.self_check())'
```

Archive SHA-256:
`352a1efedb3b638da0d2f536be16970495cfff048e978c850ea981142b52c8f3`.
Report digest:
`1782020c44aacf0674390ecad00d8d35d390469a89e7bb08ca80e2929a786b7c`.

No historical Work was replayed.

> **Freeze evidence, not ontology.**
